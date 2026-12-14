#!/usr/bin/env bash
# تثبيت كل الأدوات المجانية اللي المستودع محتاجها.
set -euo pipefail

echo "==> تثبيت FFmpeg"
if command -v apt-get >/dev/null 2>&1; then
  sudo apt-get update -y
  sudo apt-get install -y ffmpeg
elif command -v brew >/dev/null 2>&1; then
  brew install ffmpeg
else
  echo "ثبّت FFmpeg يدوي: https://ffmpeg.org/download.html"
fi

echo "==> تثبيت مكتبات بايثون"
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt

echo "==> تجهيز مجلدات المشروع"
mkdir -p out projects Templates/fonts

echo "==> تنزيل الخط العربي (Tajawal-Bold, OFL-1.1)"
FONT_DIR="Templates/fonts"
FONT_FILE="$FONT_DIR/Tajawal-Bold.ttf"
FONT_SHA="0342ab6b74b6bd1b4b5bf7beda45a9734a2b3147a31e8a3a45b6a3417a52d9d7"
FONT_URL="https://raw.githubusercontent.com/google/fonts/main/ofl/tajawal/Tajawal-Bold.ttf"

if [ -f "$FONT_FILE" ] && [ "$(sha256sum "$FONT_FILE" | cut -d' ' -f1)" = "$FONT_SHA" ]; then
  echo "    الخط موجود بالفعل."
else
  curl -fsSL -o "$FONT_FILE" "$FONT_URL" || echo "    تعذّر التنزيل — هيتم استخدام خط عربي من النظام"
  if [ -f "$FONT_FILE" ]; then
    got="$(sha256sum "$FONT_FILE" | cut -d' ' -f1)"
    if [ "$got" != "$FONT_SHA" ]; then
      echo "    تحذير: بصمة الخط مش مطابقة ($got) — هستخدم خط النظام بدل منه"
      rm -f "$FONT_FILE"
    else
      echo "    الخط نزل والبصمة مطابقة."
    fi
  fi
fi

echo ""
echo "تم. جرّب:"
echo "  cp Templates/job.example.json job.json"
echo "  python3 Templates/pipeline.py --help"
