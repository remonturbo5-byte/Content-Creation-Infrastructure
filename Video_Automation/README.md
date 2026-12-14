# Video_Automation — المونتاج التلقائي والترجمة وإنتاج الفيديو

## الأدوات

| الأداة | الترخيص | بتعمل إيه |
|---|---|---|
| FFmpeg | LGPL-2.1 | القص، الدمج، حرق الترجمة، تغيير الصوت |
| MoviePy | MIT | مونتاج برمجي: نصوص متحركة، انتقالات |
| auto-editor | Unlicense | قص السكتات الصامتة |
| pysubs2 | MIT | تعديل SRT/ASS بالكود |
| WhisperX | BSD-2-Clause | توقيت كلمات دقيق للترجمة |
| GitHub Actions | مجاني للمستودعات العامة | تشغيل الخط كله على سيرفر |

## أوامر جاهزة

```bash
# تجميع مشاهد ثابتة + الصوت
python3 Templates/pipeline.py assemble --job job.json

# حرق الترجمة على الفيديو
ffmpeg -i final.mp4 -vf "subtitles=voice.srt:force_style='FontName=Cairo,Fontsize=22'" \
  -c:a copy final_subbed.mp4

# تسريع/إبطاء خفيف
ffmpeg -i final.mp4 -filter:v "setpts=0.9*PTS" -an final_fast.mp4

# قص السكتات
auto-editor final.mp4 --output final_cut.mp4
```

## قالب التشغيل الكامل

`Templates/pipeline.py` فيه المراحل: `tts` → `subs` → `scenes` → `assemble` → `thumb`، وأمر `all` بيشغلهم كلهم.

```bash
python3 Templates/pipeline.py all --job job.json
```

## التشغيل التلقائي على GitHub

`.github/workflows/pipeline.yml` — من تاب Actions: Run workflow، اختار الملف والمرحلة، وبعدها نزّل الناتج من Artifacts.

## قواعد

- أي فيديو لازم يطلع بمقاس ثابت ومعدل إطارات ثابت (30fps).
- الصوت النهائي على -16 LUFS تقريباً.
- مفيش موسيقى محمية بحقوق في الناتج النهائي.
