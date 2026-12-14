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

## 6) حالة التثبيت والاختبار الفعلي

كل أداة تحت جدولين: اللي اتجربت بتشغيل حقيقي (مش تثبيت بس)، واللي مش اشتغلت وليه. الاختبار اتعمل على جهاز لينكس بـCPU واحد و٢ جيجا رام من غير صلاحيات root، فالحاجات اللي محتاجة GPU أو تعريفات نظام أو مساحة كبيرة ليها ملاحظة واضحة.

### 6.1 اتثبتت واشتغلت بتجربة حقيقية

| الأداة | إثبات التجربة | ملاحظات |
|---|---|---|
| FFmpeg / ffprobe | فيديو ١٧.٧ ثانية بكابشن عربي محروق + استخراج فريمات | العمود الفقري، شغال |
| MoviePy 2.2.1 | mp4 من صورة، مدة ٢.٠ ثانية | شغال |
| pysubs2 1.8.1 | قراءة/كتابة SRT عربي + تقسيم المقاطع | شغال |
| auto-editor | — | **فشلت**: الملف التنفيذي المرفق محتاج GLIBC 2.38 والجهاز عليه 2.35. البديل: `ffmpeg` مع `silencedetect` |
| OpenTimelineIO 0.18.1 | ملف .otio بـ٣ كليبات ومدة محسوبة | شغال |
| edge-tts 7.4.2 | mp3 عربي مصري ٢.٢ ثانية من غير مفتاح | شغال |
| faster-whisper 1.2.1 | تفريغ + توقيتات (small: خطأ ٠٪ على تجربة الـ٣٢ كلمة) | شغال، `base` فيه أخطاء، `medium` بيموت OOM |
| WhisperX 3.8.6 | تفريغ مقطع ٦ ثواني بموديل tiny | شغال للتفريغ؛ تمييز المتحدثين محتاج توكن HuggingFace وقبول شروط pyannote |
| Piper 1.9.1 | صوت عربي `ar_JO-kareem-medium` (٦٣ ميجا) ← wav ٣.٣ ثانية | شغال على CPU، أسرع من edge-tts في التشغيل المحلي |
| Demucs | فصل ٦ ثواني صوت ← vocals + no_vocals في ١٢.٦ ثانية | شغال (أسرع من الزمن الحقيقي مرتين) |
| noisereduce 3.0.3 | تقليل ضوضاء: RMS من 0.076 لـ0.020 | شغال |
| rembg | إزالة خلفية من مشهد ١٢٨٠×٧٢٠ ← PNG بخلفية شفافة | شغال (موديل u2net ١٧٦ ميجا بينزل أول مرة) |
| Real-ESRGAN | تكبير 320×180 ← 1280×720 | شغال بس محتاج سطر توافق صغير مع torchvision الجديد (`functional_tensor`) |
| Pillow 12.3 | الثمبنيل بخط Tajawal | شغال |
| OpenCV 5.1.0 | قراءة/كتابة + Canny edge | شغال |
| ImageMagick | تحويل JPG + montage | شغال |
| diffusers 0.31.0 | خط SD صغير 32×32 | المكتبة شغالة، بس **توليد SD حقيقي مش ممكن على ٢ جيجا رام** |
| trafilatura 2.4.0 | سحب ٢٦٢٧ حرف عربي من صفحة أخبار | شغال |
| newspaper3k 0.2.8 | عنوان + نص من صفحة | شغال، أضعف من trafilatura في الصفحات العربية |
| yt-dlp 2026.10.21 | تنزيل mp4 (٢.٨ ميجا) | شغال |
| spaCy 3.8.21 | تقطيع عربي بـ`spacy.blank("ar")` + موديل `xx_ent_wiki_sm` | شغال؛ **مفيش موديل عربي مدرَّب في صفحة إصدارات spaCy** |
| LanguageTool 6.6 | فحص جملة عربية بقواعد ARABIC_* (كلها premium: false) | شغال، بس محتاج **Java 17** (الجهاز عليه 11، نزّلنا Temurin 17 بورتابل) |
| GitHub Actions | workflow `content-pipeline` مسجّل في المستودع | مجاني للمستودعات العامة |
| Ollama 0.40.22 | تشغيل محلي: `qwen2.5:0.5b` (٣٨٠ ميجا) طلّع جملة عربية كاملة على CPU | شغال من غير مفتاح ولا API مدفوع |

### 6.2 اتثبتت بس محتاجة مراجعة

| الأداة | الحالة |
|---|---|
| Coqui TTS 0.22.0 | بيتثبت وبيستورد، بس بينزّل numpy لـ1.22 وده بيكسر whisperx وdiffusers. **التوصية: Piper أو edge-tts للصوت**، وCoqui في بيئة منفصلة لو احتجناه |
| diffusers + transformers | لازم `transformers<5` و`diffusers==0.31` مع بعض؛ transformers 5 بيكسر استيراد diffusers |

### 6.3 مش اتثبتت وليه

| الأداة | السبب |
|---|---|
| manim | التثبيت فشل: محتاج مكتبات نظام (cairo / pango) وده محتاج root. البديل للرسوم التوضيحية: Pillow + ffmpeg |
| llama.cpp | مفيش بناء CPU جاهز لـx64 لينكس في الإصدارات الحالية (الموجود arm64 وcuda وs390x)، وبناء `llama-cpp-python` من المصدر بياخد أكتر من دقيقتين على CPU واحد. **البديل الشغال: Ollama** (شغال على نفس المحرك) |
| ComfyUI | محتاج استنساخ + موديلات بالجيجابايت؛ ٢ جيجا رام مش كفاية لتشغيل SD |
| Stable Diffusion WebUI | نفس السبب، وأتقل |
| SearXNG | محتاج Docker (مش متاح) وroot. البديل: trafilatura + yt-dlp + البحث المباشر |
| GIMP / Krita / Inkscape / Scribus / Blender / Kdenlive / Shotcut | برامج واجهة رسومية: مفيش root للتثبيت ومفيش شاشة. البديل في الأتمتة: ImageMagick، ffmpeg، Pillow |

### 6.4 قاعدة مهمة للتركيب

الأدوات دي بتتصادم في الإصدارات (Coqui TTS عايز numpy قديم، WhisperX عايز huggingface-hub قديم، diffusers عايز جديد). الحل: **بيئة افتراضية منفصلة لكل مجموعة**: واحدة للفيديو/الصوت الأساسي (ffmpeg + faster-whisper + edge-tts + pysubs2 + moviepy)، وواحدة للصور (diffusers/rembg/realesrgan)، وواحدة للتجارب التقيلة.
