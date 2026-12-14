#!/usr/bin/env python3
"""
pipeline.py — مشغّل خط إنتاج المحتوى (مجاني بالكامل)

الاستخدام:
    python3 Templates/pipeline.py tts      --job job.json
    python3 Templates/pipeline.py subs     --job job.json
    python3 Templates/pipeline.py scenes   --job job.json
    python3 Templates/pipeline.py assemble --job job.json
    python3 Templates/pipeline.py thumb    --job job.json
    python3 Templates/pipeline.py all      --job job.json

كل المراحل بتقرأ نفس ملف الشغل job.json وبتكتب في out/<project>/.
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

DEFAULT_JOB = {
    "project": "demo",
    "script": "script.md",
    "voice": "ar-EG-SalmaNeural",
    "rate": "+0%",
    "scenes": [],
    "seconds_per_scene": 6,
    "resolution": "1080x1920",
    "fps": 30,
    "music": None,
    "font": "Templates/fonts/Cairo-Bold.ttf",
    "thumb_title": "",
    "whisper_model": "small",
}


def log(msg: str) -> None:
    print(f"[pipeline] {msg}", flush=True)


def die(msg: str) -> "None":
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


def load_job(path: str) -> dict:
    p = Path(path)
    if not p.exists():
        die(f"ملف الشغل '{path}' مش موجود. اعمل نسخة من Templates/job.example.json")
    job = dict(DEFAULT_JOB)
    job.update(json.loads(p.read_text(encoding="utf-8")))
    out = ROOT / "out" / job["project"]
    out.mkdir(parents=True, exist_ok=True)
    job["_root"] = ROOT
    job["_out"] = out
    return job


def plain_script(path: Path) -> str:
    if not path.exists():
        die(f"السكريبت '{path}' مش موجود")
    text = path.read_text(encoding="utf-8")
    lines = []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("#") or s.startswith("```") or s.startswith("|"):
            continue
        s = s.replace("**", "").replace("__", "").replace("`", "")
        if s:
            lines.append(s)
    return "\n".join(lines).strip()


# ---------------------------------------------------------------- 1) الصوت
def cmd_tts(job: dict) -> None:
    need("python3")
    text = plain_script(ROOT / job["script"])
    txt = job["_out"] / "voice.txt"
    txt.write_text(text, encoding="utf-8")
    mp3 = job["_out"] / "voice.mp3"
    sh([
        sys.executable, "-m", "edge_tts",
        "--voice", job["voice"],
        "--rate", job.get("rate", "+0%"),
        "--file", str(txt),
        "--write-media", str(mp3),
    ])
    log(f"الصوت جاهز: {mp3}")


# ------------------------------------------------------------ 2) الترجمة
def cmd_subs(job: dict) -> None:
    try:
        from faster_whisper import WhisperModel  # type: ignore
    except ImportError:
        die("ثبّت المكتبة الأول: pip install faster-whisper")
    mp3 = job["_out"] / "voice.mp3"
    if not mp3.exists():
        die("مفيش voice.mp3 — شغّل مرحلة tts الأول")
    model = WhisperModel(job.get("whisper_model", "small"), device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(mp3), language=job.get("language", "ar"))
    srt = job["_out"] / "voice.srt"

    def stamp(t: float) -> str:
        h, rem = divmod(max(t, 0), 3600)
        m, s = divmod(rem, 60)
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s - int(s)) * 1000):03d}"

    with srt.open("w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, 1):
            f.write(f"{i}\n{stamp(seg.start)} --> {stamp(seg.end)}\n{seg.text.strip()}\n\n")
    log(f"الترجمة جاهزة: {srt}")


# ------------------------------------------------------------- 3) المشاهد
def cmd_scenes(job: dict) -> None:
    """بيتحقق من صور المشاهد، ولو ناقصة يعمل بدايل لونها ثابت عشان الخط ميقفش."""
    need("ffmpeg", "ثبّته: sudo apt-get install -y ffmpeg")
    scenes = [ROOT / s for s in job.get("scenes", [])]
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
def cmd_assemble(job: dict) -> None:
    need("ffmpeg", "ثبّته: sudo apt-get install -y ffmpeg")
    w, h = job["resolution"].split("x")
    fps = str(job.get("fps", 30))
    dur = str(job.get("seconds_per_scene", 6))
    out = job["_out"]

    list_file = out / "scenes.txt"
    if not list_file.exists():
        cmd_scenes(job)
    scenes = [Path(p) for p in list_file.read_text(encoding="utf-8").splitlines() if p.strip()]
    if not scenes:
        die("قائمة المشاهد فاضية")

    parts = []
    for i, s in enumerate(scenes):
        part = out / f"part-{i:02d}.mp4"
        sh([
            "ffmpeg", "-y", "-loop", "1", "-t", dur, "-i", str(s),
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

    voice = out / "voice.mp3"
    final = out / "final.mp4"
    if voice.exists():
        sh(["ffmpeg", "-y", "-i", str(silent), "-i", str(voice),
            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-shortest", str(final)])
    else:
        log("مفيش صوت — الفيديو هيطلع سايلنت")
        shutil.copy(silent, final)
    log(f"الفيديو جاهز: {final}")


# --------------------------------------------------------------- 5) الغلاف
def cmd_thumb(job: dict) -> None:
    try:
        from PIL import Image, ImageDraw, ImageFont  # type: ignore
    except ImportError:
        die("ثبّت المكتبة الأول: pip install Pillow")
    w, h = [int(x) for x in job["resolution"].split("x")]
    img = Image.new("RGB", (w, h), (12, 18, 26))
    draw = ImageDraw.Draw(img)
    title = job.get("thumb_title") or job["project"]
    font_path = ROOT / job.get("font", "")
    size = int(h * 0.06)
    try:
        font = ImageFont.truetype(str(font_path), size)
    except OSError:
        log(f"الخط مش موجود ({font_path}) — هستخدم الخط الافتراضي")
        font = ImageFont.load_default()
    wrapped = textwrap.fill(title, width=22)
    draw.multiline_text((int(w * 0.08), int(h * 0.35)), wrapped, font=font,
                        fill=(255, 255, 255), spacing=size // 3)
    out = job["_out"] / "thumb.png"
    img.save(out)
    log(f"الغلاف جاهز: {out}")


STAGES = {
    "tts": cmd_tts,
    "subs": cmd_subs,
    "scenes": cmd_scenes,
    "assemble": cmd_assemble,
    "thumb": cmd_thumb,
}


def main() -> None:
    ap = argparse.ArgumentParser(description="مشغّل خط إنتاج المحتوى المجاني")
    ap.add_argument("stage", choices=list(STAGES) + ["all"])
    ap.add_argument("--job", default="job.json", help="مسار ملف الشغل")
    args = ap.parse_args()

    job = load_job(args.job)
    log(f"المشروع: {job['project']}  |  المخرجات: {job['_out']}")

    if args.stage == "all":
        for name in ["tts", "subs", "scenes", "assemble", "thumb"]:
            log(f"--- {name} ---")
            STAGES[name](job)
        log("خلص كل حاجة ✔")
    else:
        STAGES[args.stage](job)


if __name__ == "__main__":
    main()
