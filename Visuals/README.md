# Visuals — الصور والمرئيات

## توليد الصور

- **ComfyUI** (GPL-3.0): الأسهل للأتمتة، فيه API محلي على `http://127.0.0.1:8188`.
- **Stable Diffusion WebUI** (AGPL-3.0): واجهة كاملة.
- **diffusers** (Apache-2.0): توليد من داخل سكربت بايثون.

موديلات مجانية مناسبة: SD 1.5، SDXL Turbo، Flux schnell (ترخيص Apache-2.0 للموديل المفتوح).

## إزالة الخلفية

```bash
pip install rembg
rembg i scene-01.png scene-01-nobg.png
```

## معالجة وكتابة على الصور

```python
from PIL import Image, ImageDraw, ImageFont
img = Image.open("scene-01.png").convert("RGB")
d = ImageDraw.Draw(img)
f = ImageFont.truetype("Templates/fonts/Cairo-Bold.ttf", 64)
d.text((60, 60), "عنوان المشهد", font=f, fill="white")
img.save("scene-01-title.png")
```

## تكبير وتحسين الجودة

```bash
realesrgan-ncnn-vulkan -i in.png -o out.png -n realesrgan-x4plus
```

## تصميم يدوي

GIMP (GPL-3.0) للصور، Inkscape (GPL-2.0) للفيكتور واللوجو، Krita (GPL-3.0) للرسم، Scribus (GPL-2.0) للبوسترات.

## مقاسات ثابتة

| الاستخدام | المقاس |
|---|---|
| ريلز / شورت / تيك توك | 1080 × 1920 |
| يوتيوب عادي | 1920 × 1080 |
| ثمبنيل يوتيوب | 1280 × 720 |
| مربع إنستجرام | 1080 × 1080 |

## قواعد

- أقصى 3 محاولات توليد للصورة الواحدة، وبعدها نستخدم أحسن واحدة.
- مفيش صور فيها وجوه حقيقية لأشخاص من غير إذنهم.
