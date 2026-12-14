#!/usr/bin/env python3
"""
pipeline.py — مشغّل خط إنتاج المحتوى (مجاني بالكامل)

الاستخدام:
    python3 Templates/pipeline.py validate --job projects/ep-01/job.json
    python3 Templates/pipeline.py tts      --job projects/ep-01/job.json
    python3 Templates/pipeline.py subs     --job projects/ep-01/job.json
    python3 Templates/pipeline.py scenes   --job projects/ep-01/job.json
    python3 Templates/pipeline.py assemble --job projects/ep-01/job.json
    python3 Templates/pipeline.py thumb    --job projects/ep-01/job.json
    python3 Templates/pipeline.py all      --job projects/ep-01/job.json

أي ملف job.json جاي من المكتب بيتنفذ زي ما هو، من غير تعديل في الكود:
كل المسارات النسبية بتتحل الأول جنب ملف الشغل، وبعدين من جذر المستودع.

مفيش أي أداة مدفوعة ومفيش أي مفتاح مكتوب في الملفات.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp"}

DEFAULT_JOB = {
    "project": "demo",
    "script": "script.md",
    "voice": "ar-EG-SalmaNeural",
    "rate": "+0%",
    "language": "ar",
    "voice_file": None,
    "subtitles": None,
    "scenes": [],
    "seconds_per_scene": 6,
    "resolution": "1080x1920",
    "fps": 30,
    "music": None,
    "music_volume": 0.15,
    "font": "Templates/fonts/Cairo-Bold.ttf",
    "thumb_title": "",
    "whisper_model": "small",
    "out_dir": None,
    "fit_to_audio": True,
}


def log(msg: str) -> None:
    print(f"[pipeline] {msg}", flush=True)


def die(msg: str) -> None:
    print(f"[pipeline] خطأ: {msg}", file=sys.stderr, flush=True)
    raise SystemExit(1)


def need(cmd: str, hint: str = "") -> None:
    if shutil.which(cmd) is None:
        die(f"الأمر '{cmd}' مش موجود. {hint}")


def sh(args: list[str]) -> None:
    log("تنفيذ: " + " ".join(args[:6]) + (" ..." if len(args) > 6 else ""))
    p = subprocess.run(args, capture_output=True, text=True)
    if p.returncode != 0:
        tail = (p.stderr or p.stdout or "").strip().splitlines()[-6:]
        die("فشل الأمر:\n  " + "\n  ".join(tail))


def media_duration(path: Path) -> float | None:
    """مدة أي ملف صوت/فيديو بالثواني عن طريق ffprobe."""
    p = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True, text=True,
    )
    try:
        return float(p.stdout.strip())
    except (TypeError, ValueError):
        return None


def resolve(job: dict, value: str) -> Path:
    """بيحل المسار: الأول جنب ملف الشغل، وبعدين من جذر المستودع."""
    path = Path(value).expanduser()
    if path.is_absolute():
        return path
    jobdir = job.get("_jobdir")
    if jobdir is not None:
        cand = Path(jobdir) / path
        if cand.exists():
            return cand
    return ROOT / path


def load_job(path: str) -> dict:
    p = Path(path)
    if not p.exists():
        die(f"ملف الشغل '{path}' مش موجود")
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        die(f"ملف الشغل مش JSON سليم: {exc}")
    job = dict(DEFAULT_JOB)
    job.update(data)
    job["_jobdir"] = p.resolve().parent

    if job.get("out_dir"):
        od = Path(job["out_dir"]).expanduser()
        out = od if od.is_absolute() else ROOT / od
    else:
        out = ROOT / "out" / str(job["project"])
    out.mkdir(parents=True, exist_ok=True)
    job["_out"] = out
    return job


def plain_script(path: Path) -> str:
    if not path.exists():
        die(f"السكريبت '{path}' مش موجود")
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if s.startswith("#") or s.startswith("```") or s.startswith("|"):
            continue
        s = s.replace("**", "").replace("__", "").replace("`", "")
        if s:
            lines.append(s)
    text = "\n".join(lines).strip()
    if not text:
        die("السكريبت فاضي — مفيش نص يتقرأ")
    return text


def scene_files(job: dict) -> list[Path]:
    entries = job.get("scenes") or []
    if isinstance(entries, str):
        entries = [entries]
    files: list[Path] = []
    for entry in entries:
        p = resolve(job, str(entry))
        if p.is_dir():
            files.extend(sorted(x for x in p.iterdir() if x.suffix.lower() in IMAGE_EXT))
        else:
            files.append(p)
    return files


# ------------------------------------------------------------ 0) التحقق
def cmd_validate(job: dict) -> None:
    problems = []
    notes = []

    if not job.get("project"):
        problems.append("المفتاح project ناقص")
    if not job.get("script") and not job.get("voice_file"):
        problems.append("لازم script (نص) أو voice_file (تسجيل صوتي جاهز)")

    if job.get("voice_file"):
        vp = resolve(job, job["voice_file"])
        (notes if vp.exists() else problems).append(
            f"voice_file: {vp}" + ("" if vp.exists() else " (مش موجود)")
        )
    if job.get("subtitles"):
        sp = resolve(job, job["subtitles"])
        (notes if sp.exists() else problems).append(
            f"subtitles: {sp}" + ("" if sp.exists() else " (مش موجود)")
        )

    scenes = scene_files(job)
    if not scenes:
        problems.append("مفيش مشاهد (المفتاح scenes)")
    else:
        missing = [s.name for s in scenes if not s.exists()]
        notes.append(f"المشاهد: {len(scenes)} صورة" + (f" — ناقص {len(missing)}" if missing else " — كلها موجودة"))

    notes.append(f"المقاس: {job['resolution']} @ {job['fps']}fps، {job['seconds_per_scene']} ثانية للمشهد")
    notes.append(f"المخرجات: {job['_out']}")

    print("[pipeline] فحص ملف الشغل:")
    for n in notes:
        print(f"   ✔ {n}")
    for p in problems:
        print(f"   ✘ {p}")
    if problems:
        raise SystemExit(2)
    print("[pipeline] ملف الشغل سليم ✔")


# ---------------------------------------------------------------- 1) الصوت
def cmd_tts(job: dict) -> None:
    out = job["_out"]
    target = out / "voice.mp3"

    if job.get("voice_file"):
        src = resolve(job, job["voice_file"])
        if not src.exists():
            die(f"ملف الصوت '{src}' مش موجود")
        need("ffmpeg", "ثبّته: sudo apt-get install -y ffmpeg")
        sh(["ffmpeg", "-y", "-i", str(src), "-vn", "-ac", "1", "-ar", "44100",
            "-b:a", "192k", str(target)])
        log(f"الصوت من المكتب جاهز: {target}")
        return

    text = plain_script(resolve(job, job["script"]))
    (out / "voice.txt").write_text(text, encoding="utf-8")
    sh([
        sys.executable, "-m", "edge_tts",
        "--voice", job["voice"],
        "--rate", job.get("rate", "+0%"),
        "--file", str(out / "voice.txt"),
        "--write-media", str(target),
    ])
    log(f"الصوت جاهز: {target}")


# ------------------------------------------------------------ 2) الترجمة
def cmd_subs(job: dict) -> None:
    out = job["_out"]
    target = out / "voice.srt"

    if job.get("subtitles"):
        src = resolve(job, job["subtitles"])
        if not src.exists():
            die(f"ملف الترجمة '{src}' مش موجود")
        shutil.copy(src, target)
        log(f"الترجمة من المكتب جاهزة: {target}")
        return

    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        die("ثبّت المكتبة الأول: pip install faster-whisper")
    voice = out / "voice.mp3"
    if not voice.exists():
        die("مفيش voice.mp3 — شغّل مرحلة tts الأول")

    model = WhisperModel(job.get("whisper_model", "small"), device="cpu", compute_type="int8")
    segments, _info = model.transcribe(str(voice), language=job.get("language", "ar"))

    def stamp(t: float) -> str:
        h, rem = divmod(max(t, 0), 3600)
        m, s = divmod(rem, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s - int(s)) * 1000):03d}"

    with target.open("w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, 1):
            f.write(f"{i}\n{stamp(seg.start)} --> {stamp(seg.end)}\n{seg.text.strip()}\n\n")
    log(f"الترجمة جاهزة: {target}")


# ------------------------------------------------------------- 3) المشاهد
def cmd_scenes(job: dict) -> None:
    need("ffmpeg", "ثبّته: sudo apt-get install -y ffmpeg")
    scenes = scene_files(job)
    if not scenes:
        die("مفيش مشاهد في job.json (المفتاح: scenes)")
    w, h = job["resolution"].split("x")
    fixed = []
    for i, s in enumerate(scenes, 1):
        if s.exists():
            fixed.append(s)
            continue
        alt = job["_out"] / f"scene-{i:02d}-placeholder.png"
        log(f"مشهد ناقص: {s.name} — بعمل بديل مؤقت")
        sh(["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=0x101820:s={w}x{h}:d=1",
            "-frames:v", "1", str(alt)])
        fixed.append(alt)
    (job["_out"] / "scenes.txt").write_text("\n".join(str(p) for p in fixed), encoding="utf-8")
    log(f"المشاهد جاهزة: {len(fixed)}")


# -------------------------------------------------------------- 4) التركيب
def _build_audio(job: dict) -> Path | None:
    out = job["_out"]
    voice = out / "voice.mp3"
    if not voice.exists():
        return None
    music = job.get("music")
    if not music:
        return voice
    mp = resolve(job, music)
    if not mp.exists():
        log(f"ملف الموسيقى مش موجود ({mp}) — هكمل بالصوت لوحده")
        return voice
    mixed = out / "audio_mix.m4a"
    vol = str(job.get("music_volume", 0.15))
    sh(["ffmpeg", "-y", "-i", str(voice), "-stream_loop", "-1", "-i", str(mp),
        "-filter_complex", f"[1:a]volume={vol}[m];[0:a][m]amix=inputs=2:duration=first[a]",
        "-map", "[a]", "-c:a", "aac", "-b:a", "192k", str(mixed)])
    return mixed


def cmd_assemble(job: dict) -> None:
    need("ffmpeg", "ثبّته: sudo apt-get install -y ffmpeg")
    w, h = job["resolution"].split("x")
    fps = str(job.get("fps", 30))
    base_dur = float(job.get("seconds_per_scene", 6))
    out = job["_out"]

    list_file = out / "scenes.txt"
    if not list_file.exists():
        cmd_scenes(job)
    scenes = [Path(p) for p in list_file.read_text(encoding="utf-8").splitlines() if p.strip()]
    if not scenes:
        die("قائمة المشاهد فاضية")

    audio = _build_audio(job)
    dur = base_dur
    if audio is not None and job.get("fit_to_audio", True):
        total = media_duration(audio)
        if total and total > base_dur * len(scenes):
            dur = total / len(scenes)
            log(f"مدة الصوت {total:.1f} ثانية — كل مشهد هياخد {dur:.1f} ثانية عشان الفيديو يغطي التعليق")
    dur_s = f"{dur:.3f}"

    parts = []
    for i, s in enumerate(scenes):
        part = out / f"part-{i:02d}.mp4"
        sh([
            "ffmpeg", "-y", "-loop", "1", "-t", dur_s, "-i", str(s),
            "-vf", f"scale={w}:{h}:force_original_aspect_ratio=decrease,"
                   f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1",
            "-r", fps, "-c:v", "libx264", "-pix_fmt", "yuv420p", str(part),
        ])
        parts.append(part)

    concat = out / "concat.txt"
    concat.write_text("\n".join(f"file '{p}'" for p in parts), encoding="utf-8")
    silent = out / "video_silent.mp4"
    sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
        "-c", "copy", str(silent)])

    final = out / "final.mp4"
    if audio is None:
        log("مفيش صوت — الفيديو هيطلع سايلنت")
        shutil.copy(silent, final)
    else:
        sh(["ffmpeg", "-y", "-i", str(silent), "-i", str(audio),
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-shortest", str(final)])
    log(f"الفيديو جاهز: {final}")


# --------------------------------------------------------------- 5) الغلاف
FONT_NAMES = [
    "NotoSansArabic-Regular.ttf", "NotoSansArabic-Bold.ttf",
    "Cairo-Bold.ttf", "Cairo-Regular.ttf",
    "Amiri-Regular.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans.ttf",
]


def font_candidates(job: dict):
    """أول خط متاح: الخط المطلوب في job.json، بعده خطوط المستودع، بعده خطوط النظام."""
    seen = []
    if job.get("font"):
        seen.append(resolve(job, job["font"]))
    fonts_dir = ROOT / "Templates" / "fonts"
    if fonts_dir.is_dir():
        seen.extend(sorted(fonts_dir.glob("*.ttf")))
    for name in FONT_NAMES:
        seen.append(Path("/usr/share/fonts/truetype/noto") / name)
        seen.append(Path("/usr/share/fonts/truetype/dejavu") / name)
    for pat in ("NotoSansArabic*.ttf", "Cairo*.ttf", "Amiri*.ttf"):
        seen.extend(sorted(Path("/usr/share/fonts").rglob(pat)))
    uniq = []
    for c in seen:
        if c not in uniq:
            uniq.append(c)
    return uniq


def cmd_thumb(job: dict) -> None:
    try:
        from PIL import Image, ImageDraw, ImageFont  # type: ignore
    except ImportError:
        die("ثبّت المكتبة الأول: pip install Pillow")
    w, h = [int(x) for x in job["resolution"].split("x")]
    img = Image.new("RGB", (w, h), (12, 18, 26))
    draw = ImageDraw.Draw(img)
    title = job.get("thumb_title") or str(job["project"])
    size = int(h * 0.075)
    font = None
    for cand in font_candidates(job):
        try:
            font = ImageFont.truetype(str(cand), size)
            log(f"الخط المستخدم: {cand}")
            break
        except OSError:
            continue
    if font is None:
        log("مفيش خط عربي متاح — هستخدم الخط الافتراضي (العربي ممكن يطلع مربعات)")
        font = ImageFont.load_default()
    wrapped = textwrap.fill(title, width=18)
    box = draw.multiline_textbbox((0, 0), wrapped, font=font, spacing=size // 3, align="center")
    tw, th = box[2] - box[0], box[3] - box[1]
    draw.multiline_text(((w - tw) / 2, (h - th) / 2), wrapped, font=font,
                        fill=(255, 255, 255), spacing=size // 3, align="center")
    out = job["_out"] / "thumb.png"
    img.save(out)
    log(f"الغلاف جاهز: {out}")


STAGES = {
    "validate": cmd_validate,
    "tts": cmd_tts,
    "subs": cmd_subs,
    "scenes": cmd_scenes,
    "assemble": cmd_assemble,
    "thumb": cmd_thumb,
}

ALL_ORDER = ["validate", "tts", "subs", "scenes", "assemble", "thumb"]


def main() -> None:
    ap = argparse.ArgumentParser(description="مشغّل خط إنتاج المحتوى المجاني")
    ap.add_argument("stage", choices=list(STAGES) + ["all"])
    ap.add_argument("--job", default="job.json", help="مسار ملف الشغل (من المكتب أو من المستودع)")
    args = ap.parse_args()

    job = load_job(args.job)
    log(f"المشروع: {job['project']}  |  المخرجات: {job['_out']}")

    if args.stage == "all":
        for name in ALL_ORDER:
            log(f"--- {name} ---")
            STAGES[name](job)
        log("خلص كل حاجة ✔")
    else:
        STAGES[args.stage](job)


if __name__ == "__main__":
    main()
