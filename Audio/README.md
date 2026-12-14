# Audio — التعليق الصوتي وتحسين الصوت والتفريغ

## التعليق الصوتي (TTS)

| الأداة | الترخيص | الاستخدام |
|---|---|---|
| edge-tts | GPL-3.0 | أصوات طبيعية من غير مفتاح، فيه `ar-EG-SalmaNeural` و `ar-EG-ShakirNeural` |
| Piper | MIT | محلي وسريع، مناسب للتشغيل الآلي الكبير |
| Coqui TTS | MPL-2.0 | أصوات متعددة، clone صوت |

```bash
python3 -m edge_tts --voice ar-EG-SalmaNeural \
  --file script.txt --write-media voice.mp3
```

## التفريغ والترجمة

```bash
python3 - <<'PY'
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, info = m.transcribe("voice.mp3", language="ar", word_timestamps=True)
for s in segs:
    print(f"{s.start:.2f} --> {s.end:.2f}  {s.text}")
PY
```

## تحسين الصوت بـ FFmpeg

```bash
# تنضيف + تسوية الصوت على -16 LUFS
ffmpeg -i voice.mp3 -af "afftdn=nf=-25,loudnorm=I=-16:TP=-1.5:LRA=11" -ar 44100 voice_master.wav
```

## فصل الصوت عن الموسيقى

```bash
demucs --two-stems=vocals voice.mp3
```

## المخرج

`voice.mp3` + `voice.srt` في مجلد المشروع. الترجمة تتولد من الصوت نفسه مش مكتوبة بالإيد.
