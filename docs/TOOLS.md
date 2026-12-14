# كتالوج الأدوات المجانية مفتوحة المصدر

كل الأدوات هنا مجانية ومفتوحة المصدر. الترخيص مكتوب جنب كل أداة عشان يبقى واضح إيه المسموح.

## 1) الأفكار والبحث وكتابة السكريبت

| الأداة | بتعمل إيه | الترخيص | الرابط |
|---|---|---|---|
| Ollama | تشغيل موديلات لغوية محلياً (Llama, Qwen, Mistral) من غير API بفلوس | MIT | https://github.com/ollama/ollama |
| llama.cpp | نفس الفكرة، أخف وأسرع على CPU | MIT | https://github.com/ggerganov/llama.cpp |
| trafilatura | سحب النص النضيف من أي صفحة ويب للبحث | Apache-2.0 | https://github.com/adbar/trafilatura |
| newspaper3k | استخراج مقالات وملخصات | MIT | https://github.com/codelucas/newspaper |
| yt-dlp | تنزيل فيديوهات/صوت من المنصات للمراجعة والاقتباس | Unlicense | https://github.com/yt-dlp/yt-dlp |
| SearXNG | محرك بحث خاص مستضاف محلياً | AGPL-3.0 | https://github.com/searxng/searxng |
| spaCy | تحليل نص، تصحيح، استخراج كلمات مفتاحية | MIT | https://github.com/explosion/spaCy |
| LanguageTool | تصحيح لغوي | LGPL-2.1 | https://github.com/languagetool-org/languagetool |

## 2) الصوت

| الأداة | بتعمل إيه | الترخيص | الرابط |
|---|---|---|---|
| edge-tts | تعليق صوتي أصوات طبيعية (فيه أصوات عربي مصري) من غير مفتاح | GPL-3.0 | https://github.com/rany2/edge-tts |
| Piper | TTS محلي سريع جداً، بيشتغل على CPU | MIT | https://github.com/rhasspy/piper |
| Coqui TTS | TTS متعدد الأصوات واللغات | MPL-2.0 | https://github.com/coqui-ai/TTS |
| faster-whisper | تفريغ صوتي سريع + توقيتات للكلمات | MIT | https://github.com/SYSTRAN/faster-whisper |
| WhisperX | تفريغ + توقيت دقيق + تمييز المتحدثين | BSD-2-Clause | https://github.com/m-bain/whisperX |
| Demucs | فصل الصوت عن الموسيقى | MIT | https://github.com/facebookresearch/demucs |
| noisereduce | تقليل الضوضاء | MIT | https://github.com/timsainb/noisereduce |
| FFmpeg (filters) | تنضيف، loudnorm، ضغط، تحويل صيغ | LGPL-2.1 | https://ffmpeg.org |

## 3) الصور والمرئيات

| الأداة | بتعمل إيه | الترخيص | الرابط |
|---|---|---|---|
| ComfyUI | توليد صور بنظام العقد (الأسهل للأتمتة) | GPL-3.0 | https://github.com/comfyanonymous/ComfyUI |
| Stable Diffusion WebUI | واجهة كاملة لتوليد الصور | AGPL-3.0 | https://github.com/AUTOMATIC1111/stable-diffusion-webui |
| diffusers | مكتبة بايثون لتوليد الصور داخل السكربت | Apache-2.0 | https://github.com/huggingface/diffusers |
| rembg | إزالة الخلفية | MIT | https://github.com/danielgatis/rembg |
| Pillow | قص، كتابة، تركيب، ثمبنيلات | MIT-CMU | https://github.com/python-pillow/Pillow |
| OpenCV | معالجة فيديو/صور، تتبع، تحسين | Apache-2.0 | https://github.com/opencv/opencv |
| Real-ESRGAN | تكبير وتحسين جودة الصور | BSD-3-Clause | https://github.com/xinntao/Real-ESRGAN |
| ImageMagick | أوامر سريعة للصور (convert/montage) | ImageMagick License | https://github.com/ImageMagick/ImageMagick |
| GIMP | تعديل صور يدوي متقدم | GPL-3.0 | https://github.com/GNOME/gimp |
| Krita | رسم وديجيتال آرت | GPL-3.0 | https://github.com/KDE/krita |
| Inkscape | تصميم فيكتور SVG | GPL-2.0 | https://github.com/inkscape/inkscape |
| Scribus | بوسترات ومطبوعات | GPL-2.0 | https://github.com/scribusproject/scribus |
| خطوط عربية | Tajawal (مرفوع في `Templates/fonts`) + Almarai، Noto Sans Arabic. ملاحظة: خط Cairo المتغيّر من Google Fonts بيرسم حروف منفصلة في Pillow، فمش بنستخدمه | OFL-1.1 | https://fonts.google.com |

## 4) الفيديو والأتمتة

| الأداة | بتعمل إيه | الترخيص | الرابط |
|---|---|---|---|
| FFmpeg | العمود الفقري: قص، دمج، ترجمة محروقة، تسريع | LGPL-2.1 | https://ffmpeg.org |
| MoviePy | مونتاج برمجي بايثون (نصوص متحركة، انتقالات) | MIT | https://github.com/Zulko/moviepy |
| auto-editor | قص السكتات الصامتة أوتوماتيك | Unlicense | https://github.com/WyattBlue/auto-editor |
| pysubs2 | تعديل ملفات الترجمة SRT/ASS بالكود | MIT | https://github.com/tkarabela/pysubs2 |
| OpenTimelineIO | تبادل التايم لاين بين البرامج | Apache-2.0 | https://github.com/AcademySoftwareFoundation/OpenTimelineIO |
| Blender | 3D + مونتاج عبر Video Sequence Editor | GPL-3.0 | https://github.com/blender/blender |
| Kdenlive | مونتاج واجهة رسومية | GPL-2.0 | https://github.com/KDE/kdenlive |
| Shotcut | مونتاج واجهة رسومية | GPL-3.0 | https://github.com/mltframework/shotcut |
| Manim | رسوم متحركة للشرح | MIT | https://github.com/ManimCommunity/manim |
| GitHub Actions | تشغيل كل ده أوتوماتيك على سيرفر مجاني | خدمة مجانية للمستودعات العامة | https://github.com/features/actions |

## 5) اللي مش بنستخدمه

- أي أداة مدفوعة أو ليها سعر بعد فترة تجريبية.
- أي أداة محتاجة كارت بنكي.
- أي أداة ترخيصها مش واضح أو مقفولة المصدر (source-available بس).
