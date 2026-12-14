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

echo ""
echo "تم. جرّب:"
echo "  cp Templates/job.example.json job.json"
echo "  python3 Templates/pipeline.py --help"
