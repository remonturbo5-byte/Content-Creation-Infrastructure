#!/usr/bin/env python3
"""
pipeline.py — مشغّل خط إنتاج المحتوى (مجاني بالكامل)

الاستخدام:
    python3 Templates/pipeline.py validate --job projects/ep-01/job.json
    python3 Templates/pipeline.py tts      --job projects/ep-01/job.json
    python3 Templates/pipeline.py subs     --job projects/ep-01/job.json
    python3 Templates/pipeline.py scenes   --job projects/ep-01/job.json
    python3 Templates/pipeline.py assemble --job projects/ep-01/job.json
    python3 Templates/pipeline.py burn     --job projects/ep-01/job.json
    python3 Templates/pipeline.py thumb    --job projects/ep-01/job.json
    python3 Templates/pipeline.py all      --job projects/ep-01/job.json

أي ملف job.json جاي من المكتب بيتنفذ زي ما هو، من غير تعديل في الكود:
كل المسارات النسبية بتتحل الأول جنب ملف الشغل، وبعدين من جذر المستودع.

مفيش أي أداة مدفوعة ومفيش أي مفتاح مكتوب في الملفات.
"""

from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path
from types import SimpleNamespace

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
    "font": "Templates/fonts/Tajawal-Bold.ttf",
    "thumb_title": "",
    "whisper_model": "small",
    "out_dir": None,
    "fit_to_audio": True,
    "caption_font": None,
    "caption_size": 18,
    "caption_margin_v": 60,
    "max_caption_seconds": 5,
    "max_caption_words": 9,
}


def log(msg: str) -> None:
    print(f"[pipeline] {msg}", flush=True)


def die(msg: str) -> None:
    print(f"[pipeline] خطأ: {msg}", file=sys.stderr, flush=True)
    raise SystemExit(1)


def need(cmd: str, hint: str = "") -> None:
    if shutil.which(cmd) is None:
        die(f"الأمر '{cmd}' مش موجود. {hint}")


def sh(args: list[str], cwd: Path | None = None) -> None:
    log("تنفيذ: " + " ".join(args[:6]) + (" ..." if len(args) > 6 else ""))
    p = subprocess.run(args, capture_output=True, text=True, cwd=str(cwd) if cwd else None)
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
def split_long_segments(segments, max_sec: float, max_words: int):
    """بيقسم أي مقطع طويل لمقاطع قصيرة مقروءة، والوقت بيتوزع بالنسبة لعدد الكلمات."""
    out = []
    for seg in segments:
        dur = seg.end - seg.start
        words = str(seg.text).split()
        if dur <= max_sec and len(words) <= max_words:
            out.append(seg)
            continue
        if not words:
            continue
        k = max(1, math.ceil(dur / max_sec), math.ceil(len(words) / max_words))
        k = min(k, len(words))
        per = len(words) / k
        for i in range(k):
            a = int(round(i * per))
            b = int(round((i + 1) * per)) if i < k - 1 else len(words)
            chunk = words[a:b]
            if not chunk:
                continue
            out.append(SimpleNamespace(
                start=seg.start + dur * (a / len(words)),
                end=seg.start + dur * (b / len(words)),
                text=" ".join(chunk),
            ))
    return out


def caption_segments(segments: list, job: dict, source: str) -> list:
    """تقسيم + تحقق موحّد لمقاطع الكابشن، على مسار whisper ومسار subtitles."""
    max_sec = float(job.get("max_caption_seconds", 5))
    max_words = int(job.get("max_caption_words", 9))
    if not segments:
        die("مفيش مقاطع ترجمة خالص — اتأكد من الصوت أو من ملف الترجمة")
    before = len(segments)
    segments = split_long_segments(segments, max_sec, max_words)
    longest = max((s.end - s.start) for s in segments)
    if len(segments) < 2:
        die(
            f"الترجمة ({source}) طلعت مقطع واحد بس — الكابشن هيفضل ثابت على الشاشة ومش مقروء.\n"
            "  الحل: اكتب النص في أكتر من سطر/جملة، أو جرّب whisper_model أكبر."
        )
    if longest > max_sec * 1.5:
        die(
            f"أطول مقطع {longest:.1f} ثانية (المسموح {max_sec:.0f}). الكابشن بالشكل ده هيتراكب.\n"
            "  الحل: قصّر الجمل أو جرّب whisper_model أكبر."
        )
    if before != len(segments):
        log(f"اتقسمت مقاطع طويلة: {before} ← {len(segments)}")
    log(f"عدد المقاطع ({source}): {len(segments)} — أطول مقطع {longest:.1f} ثانية")
    return segments


def write_srt(segments: list, target: Path) -> None:
    def stamp(t: float) -> str:
        h, rem = divmod(max(t, 0), 3600)
        m, s = divmod(rem, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s - int(s)) * 1000):03d}"

    with target.open("w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, 1):
            f.write(f"{i}\n{stamp(seg.start)} --> {stamp(seg.end)}\n{str(seg.text).strip()}\n\n")


def cmd_subs(job: dict) -> None:
    out = job["_out"]
    target = out / "voice.srt"

    # ---------------- مسار الترجمة الجاهزة من المكتب
    if job.get("subtitles"):
        src = resolve(job, job["subtitles"])
        if not src.exists():
            die(f"ملف الترجمة '{src}' مش موجود")
        try:
            import pysubs2  # type: ignore
        except ImportError:
            die("ثبّت المكتبة الأول: pip install pysubs2")
        try:
            subs = pysubs2.load(str(src))
        except Exception as exc:  # noqa: BLE001
            die(f"مش قادر أقرا ملف الترجمة '{src}': {exc}")
        raw = [
            SimpleNamespace(start=e.start / 1000.0, end=e.end / 1000.0, text=e.plaintext.strip())
            for e in subs if e.plaintext.strip()
        ]
        segments = caption_segments(raw, job, "subtitles")
        write_srt(segments, target)
        log(f"الترجمة جاهزة: {target}")
        return

    # ---------------- مسار التفريغ الآلي
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        die("ثبّت المكتبة الأول: pip install faster-whisper")
    voice = out / "voice.mp3"
    if not voice.exists():
        die("مفيش voice.mp3 — شغّل مرحلة tts الأول")

    model = WhisperModel(job.get("whisper_model", "small"), device="cpu", compute_type="int8")
    # نص السكريبت كـ prompt بيقلل أخطاء التفريغ — ولازم يبقى سطر واحد
    hint = None
    if job.get("script"):
        sp = resolve(job, job["script"])
        if sp.exists():
            hint = plain_script(sp).replace("\n", " ")[:800]
    segments, _info = model.transcribe(str(voice), language=job.get("language", "ar"),
                                       initial_prompt=hint)
    segments = caption_segments(list(segments), job, "whisper")
    write_srt(segments, target)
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
    shutil.copy(final, out / "final_nosubs.mp4")
    log(f"الفيديو جاهز: {final}")


# ------------------------------------------------- 5) حرق الترجمة على الفيديو
def arabic_font_family(job: dict) -> str:
    """اسم عائلة الخط للكابشن: من caption_font، أو من ملف الخط في job.json، أو أول خط عربي."""
    if job.get("caption_font"):
        return str(job["caption_font"])
    if job.get("font") and job.get("caption_use_job_font"):
        stem = resolve(job, job["font"]).stem  # Tajawal-Bold -> Tajawal
        for suffix in ("-Bold", "-Regular", "-Medium", "-SemiBold", "-Black", "-Light"):
            if stem.endswith(suffix):
                stem = stem[: -len(suffix)]
                break
        if stem:
            return stem
    families = []
    if shutil.which("fc-list"):
        p = subprocess.run(["fc-list", ":lang=ar", "family"], capture_output=True, text=True)
        for line in (p.stdout or "").splitlines():
            name = line.split(",")[0].strip()
            if name and name not in families:
                families.append(name)
    # خطوط مجرّبة بالعين على الكابشن المحروق (libass)
    for pref in ("Noto Naskh Arabic", "Noto Sans Arabic", "DejaVu Sans",
                 "Almarai", "Amiri", "Noto Kufi Arabic"):
        for name in families:
            if name.lower().startswith(pref.lower()):
                return name
    if families:
        return families[0]
    return "sans-serif"


def cmd_burn(job: dict) -> None:
    """بيحرق الترجمة جوه الفيديو (مش ملف srt لوحده)."""
    need("ffmpeg", "ثبّته: sudo apt-get install -y ffmpeg")
    out = job["_out"]
    src = out / "final_nosubs.mp4"
    if not src.exists():
        src = out / "final.mp4"
    if not src.exists():
        die("مفيش فيديو يتحرق عليه — شغّل assemble الأول")
    srt = out / "voice.srt"
    target = out / "final.mp4"
    if not srt.exists():
        log("مفيش ترجمة — الفيديو هيفضل من غير كابشن")
        if src != target:
            shutil.copy(src, target)
        return

    family = arabic_font_family(job)
    size = job.get("caption_size", 18)
    margin = job.get("caption_margin_v", 60)
    style = (f"FontName={family},FontSize={size},PrimaryColour=&H00FFFFFF,"
             f"OutlineColour=&H00000000,BorderStyle=1,Outline=2.5,Shadow=0,"
             f"Alignment=2,MarginV={margin}")
    log(f"الكابشن بخط: {family} (حجم {size})")
    fonts_dir = ROOT / "Templates" / "fonts"
    sub_filter = f"subtitles={srt.name}:force_style='{style}'"
    if fonts_dir.is_dir():
        sub_filter = f"subtitles={srt.name}:fontsdir={fonts_dir}:force_style='{style}'"
    sh([
        "ffmpeg", "-y", "-i", src.name,
        "-vf", sub_filter,
        "-c:v", "libx264", "-crf", "20", "-preset", "veryfast",
        "-c:a", "copy", target.name,
    ], cwd=out)
    log(f"الفيديو النهائي بالكابشن: {target}")


# --------------------------------------------------------------- 6) الغلاف
FONT_NAMES = [
    "NotoSansArabic-Regular.ttf", "NotoSansArabic-Bold.ttf",
    "Cairo-Bold.ttf", "Cairo-Regular.ttf",
    "Amiri-Regular.ttf", "DejaVuSans-Bold.ttf", "DejaVuSans.ttf",
]


def font_candidates(job: dict):
    """أول خط متاح: الخط المطلوب في job.json، بعده خطوط المستودع، بعده خطوط النظام."""
    seen = []
    fonts_dir = ROOT / "Templates" / "fonts"
    if job.get("font"):
        seen.append(resolve(job, job["font"]))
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
    lines = wrapped.splitlines()

    spacing = size // 3
    heights = []
    widths = []
    for line in lines:
        b = draw.textbbox((0, 0), line, font=font)
        widths.append(b[2] - b[0])
        heights.append(b[3] - b[1])
    tw = max(widths) if widths else 0
    th = sum(heights) + spacing * (len(lines) - 1 if lines else 0)
    y = (h - th) / 2
    for line, lw, lh in zip(lines, widths, heights):
        draw.text(((w - lw) / 2, y), line, font=font, fill=(255, 255, 255))
        y += lh + spacing
    out = job["_out"] / "thumb.png"
    img.save(out)
    log(f"الغلاف جاهز: {out}")


STAGES = {
    "validate": cmd_validate,
    "tts": cmd_tts,
    "subs": cmd_subs,
    "scenes": cmd_scenes,
    "assemble": cmd_assemble,
    "burn": cmd_burn,
    "thumb": cmd_thumb,
}

ALL_ORDER = ["validate", "tts", "subs", "scenes", "assemble", "burn", "thumb"]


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
