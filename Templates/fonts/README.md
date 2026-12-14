# fonts

المجلد ده فيه الخطوط اللي الكود بيرسم بيها الأغلفة ويحرق بيها الكابشن.

## الخط الافتراضي: Tajawal-Bold

خط عربي مجاني، ترخيص OFL-1.1 (`OFL.txt` جنبه). مجرّب بالعين على مقاس 1080: الحروف متصلة وواضحة.

الملف نفسه مش مرفوع في المستودع (ملف ثنائي)، وبيتنزّل مرة واحدة بأمر:

```bash
bash Templates/install.sh
```

الأمر بينزّل `Tajawal-Bold.ttf` من Google Fonts ويتأكد من بصمة SHA-256:
`0342ab6b74b6bd1b4b5bf7beda45a9734a2b3147a31e8a3a45b6a3417a52d9d7`

لو التنزيل فشل، `pipeline.py` بيدوّر على أول خط عربي متاح على الجهاز (Noto Naskh Arabic، Noto Sans Arabic، DejaVu Sans) وبيكمل عادي.

## مهم: الخطوط المتغيّرة (variable fonts) مش بتنفع للغلاف

خط **Cairo** من Google Fonts بييجي كملف متغيّر (`Cairo[slnt,wght].ttf`). Pillow بيرسمه بحروف منفصلة، لأن جداول الوصل (GSUB init/medi/fina) مش بتتطبق على الملف المتغيّر. جربنا كمان نسخة static بـfontTools — نفس المشكلة.

الخطوط اللي بتوصل صح ومجرّبة:
- **Tajawal** (الافتراضي)
- **Almarai**
- **Noto Sans Arabic** / **Noto Naskh Arabic**

## الكابشن المحروق

الكابشن بيتحرق بـFFmpeg/libass، وده بيلاقي الخط من النظام. الخطوط المجرّبة على الكابشن: **Noto Naskh Arabic**، **Noto Sans Arabic**، **DejaVu Sans**. (Tajawal بيرسم حروف ناقصة في libass، فمش بنستخدمه للكابشن.) تقدر تحدد خط معيّن بـ`caption_font` في `job.json`.
