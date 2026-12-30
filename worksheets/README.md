# مجلد أوراق العمل — دفتر T. Wad Refae

هذا المجلد (`worksheets/`) هو **مكان تخزين كل أوراق العمل** في هذا المستودع.

## قاعدة التخزين

- **أي ورقة عمل جديدة نعملها → تُخزَّن هنا داخل `worksheets/`** (ملف HTML و/أو PDF لكل ورقة).
- **جذر المستودع (`shop`) يبقى نظيفًا** — لا نضع أي ملفات مباشرة في الجذر، فقط هذا المجلد. (فارغ حاليًا لمحتوى قادم.)

## الترخيص

- كل ورقة عمل تحمل في تذييل **كل صفحة** سطر الترخيص: `© 2026 T. Wad Refae · CC BY-NC-ND 4.0` (نسب المصنَّف — غير تجاري — دون اشتقاق).
- ملفات PDF هنا تُولَّد من ملفات HTML، فعند تعديل أي ورقة نُعيد تصدير الـPDF بعدها.

## قاعدة المخرجات

- **المخرجات تُسلَّم دائمًا كملف PDF** — أي ورقة عمل جاهزة تُصدَّر PDF (صفحات A4 قياسية 210×297mm) وتُعطى بهذه الصيغة.

## المحتوى الحالي

| الملف | الوصف |
|---|---|
| `Worksheet design system·MD` | نظام التصميم الثابت لأوراق العمل (الألوان، الخطوط، البنية، البرومبت الجاهز) |
| `present-simple-worksheet.pdf` | ورقة عمل Present Simple (نموذج مرجعي أصلي) |
| `present-simple-1.pdf` / `.html` | Present Simple — المستوى ١ (تأسيسي: العادات والروتين) |
| `present-simple-2.pdf` / `.html` | Present Simple — المستوى ٢ (الحقائق الثابتة وأفعال الحالة) |
| `present-simple-3.pdf` / `.html` | Present Simple — المستوى ٣ (الجداول والمواعيد الثابتة) |
| `present-continuous-1.pdf` / `.html` | Present Continuous — المستوى ١ (أساسي) |
| `present-continuous-2.pdf` / `.html` | Present Continuous — المستوى ٢ (متوسّط) |
| `present-continuous-3.pdf` / `.html` | Present Continuous — المستوى ٣ (متقدّم) |

> لكل ورقة ملف `.pdf` (المخرجات) وملف `.html` (المصدر، للتعديل أو النشر كصفحة ويب).

## اصطلاح التسمية المقترح

- ورقة بمستوى واحد: `<الموضوع>-worksheet.<الامتداد>` — مثال: `reported-speech-worksheet.pdf`
- عند تعدّد المستويات (ورقة لكل صف): `<الموضوع>-1.pdf` للأسهل ثم `-2.pdf` للأصعب — مثال: `present-continuous-1/2/3.pdf`

> مرجع التصميم الكامل لأي ورقة جديدة موجود في ملف نظام التصميم أعلاه.

## مراجعات الوحدات (Unit Reviews)

ملفُّ مراجعةٍ PDF لكلِّ وحدة، يظهرُ في التطبيق تحتَ دروسِ الوحدة **بعدَ آخرِ درس** (بطاقة «مراجعة الوحدة»).

- **المحتوى:** `worksheets/unit_reviews/g<الصف>_u<الوحدة>.py` (قاموس `UNIT` لكلّ وحدة).
- **البناء:** `python3 worksheets/build_unit_reviews.py` ← يكتبُ `public/worksheets/unit-reviews/g<الصف>-u<الوحدة>-review.html`.
- **التصدير:** `NODE_PATH=$(npm root -g) node worksheets/export_unit_reviews.mjs` ← يُصدّرُ PDF بصفحات A4 ويتحقّقُ ألّا يفيضَ أيُّ تمرينٍ عن صفحتِه.
- **الظهور في التطبيق:** أضف/أضيفي رقمَ الوحدة في `src/data/unitReviews.js`.
- **الترتيب الثابت (إثراء — enrichment):** جدولُ المفردات (المعنى + المرادف/الضدّ) ← املأ الفراغ ← القطعة ← صح/خطأ ← اختيارٌ من متعدّد ← أسئلةُ الفهم ← على مَن يعودُ الضمير ← المرادفُ والضدُّ من القطعة ← شرحُ القواعد ← تمارينُ متدرّجةٌ على نمطِ الكتاب + «صحّح الأفعال» ← **سؤالُ كتابةٍ** حسبَ مهمّةِ الكتابةِ في الوحدة، يسبقُه شرحٌ مبسَّطٌ للمطلوب (خطوات + عباراتٌ تساعد).
- **التقسيم إلى صفحات تلقائيّ** داخلَ الصفحة (PAGINATE_JS): أيُّ سؤالٍ لا يتّسعُ ينتقلُ كاملًا إلى الصفحةِ التالية.
- **عمودُ المرادفِ/الضدّ:** نكتبُ المرادفَ أو الضدَّ **الشائعَ فقط**؛ فإن لم يكنْ للكلمةِ مرادفٌ أو ضدٌّ شائعٌ نتركُ الخانةَ «—» (طلبُ المعلّمة، ديسمبر 2026).
- **بلا مفتاحِ إجابات إطلاقًا** (طلبُ المعلّمة، ديسمبر 2026) — بخلافِ أوراقِ العملِ الأخرى.

| الملف | الوحدة |
|---|---|
| `g5-u1-review` | Grade 5 · Unit 1 — New friends |
| `g5-u2-review` | Grade 5 · Unit 2 — Our country |
| `g5-u3-review` | Grade 5 · Unit 3 — Mini-Olympics |
| `g5-u4-review` | Grade 5 · Unit 4 — Holidays in Palestine |
| `g5-u6-review` | Grade 5 · Unit 6 — Basketball |
| `g5-u7-review` | Grade 5 · Unit 7 — Things around us |
| `g5-u8-review` | Grade 5 · Unit 8 — What I like doing and why |
| `g5-u10-review` | Grade 5 · Unit 10 — Ben and Amy’s holiday |
| `g5-u11-review` | Grade 5 · Unit 11 — The wolf’s shoes |
| `g5-u12-review` | Grade 5 · Unit 12 — Omar and Rania’s visit to Qalqilya |
| `g5-u13-review` | Grade 5 · Unit 13 — Ben’s blog |
| `g5-u15-review` | Grade 5 · Unit 15 — The ‘Best of Palestine’ tour |
| `g5-u16-review` | Grade 5 · Unit 16 — Can I use it? |
| `g5-u17-review` | Grade 5 · Unit 17 — What will happen? |
| `g6-u1-review` | Grade 6 · Unit 1 — My summer holiday |
| `g6-u2-review` | Grade 6 · Unit 2 — Good friends |
| `g6-u3-review` | Grade 6 · Unit 3 — Summer adventures |
| `g6-u4-review` | Grade 6 · Unit 4 — Films I like |
| `g6-u6-review` | Grade 6 · Unit 6 — Healthy food |
| `g6-u7-review` | Grade 6 · Unit 7 — The olive trees of Palestine |
| `g6-u8-review` | Grade 6 · Unit 8 — Signs around us |
| `g6-u10-review` | Grade 6 · Unit 10 — A visit to the Dead Sea |
| `g6-u11-review` | Grade 6 · Unit 11 — Exciting things to do |
| `g6-u12-review` | Grade 6 · Unit 12 — At the clinic |
| `g6-u13-review` | Grade 6 · Unit 13 — Where does rain come from? |
| `g6-u15-review` | Grade 6 · Unit 15 — Great explorers |
| `g6-u16-review` | Grade 6 · Unit 16 — My friends and why I love them |
| `g6-u17-review` | Grade 6 · Unit 17 — Good manners |
| `g7-u1-review` | Grade 7 · Unit 1 — Oh, hello! |
| `g7-u2-review` | Grade 7 · Unit 2 — World languages |
| `g7-u3-review` | Grade 7 · Unit 3 — Animal magic |
| `g7-u4-review` | Grade 7 · Unit 4 — Keep in touch! |
| `g7-u6-review` | Grade 7 · Unit 6 — Goal! |
| `g7-u7-review` | Grade 7 · Unit 7 — The craft show |
| `g7-u8-review` | Grade 7 · Unit 8 — The hike |
| `g7-u10-review` | Grade 7 · Unit 10 — Technology |
| `g7-u11-review` | Grade 7 · Unit 11 — Visiting a city |
| `g7-u12-review` | Grade 7 · Unit 12 — The arts and crafts of Palestine |
| `g7-u13-review` | Grade 7 · Unit 13 — Table manners |
| `g7-u15-review` | Grade 7 · Unit 15 — Embroidery |
| `g7-u16-review` | Grade 7 · Unit 16 — The talking world |
| `g7-u17-review` | Grade 7 · Unit 17 — Let’s go for a picnic |
| `g8-u1-review` | Grade 8 · Unit 1 — Hello World! |
| `g8-u2-review` | Grade 8 · Unit 2 — A taste of Palestinian culture |
| `g8-u3-review` | Grade 8 · Unit 3 — Going to a National Park |
| `g8-u4-review` | Grade 8 · Unit 4 — How to get healthy |
| `g8-u5-review` | Grade 8 · Unit 5 — People and games |
| `g8-u6-review` | Grade 8 · Unit 6 — Friends |
| `g8-u8-review` | Grade 8 · Unit 8 — Different people, different clothes |
| `g8-u9-review` | Grade 8 · Unit 9 — The world of food |
| `g8-u10-review` | Grade 8 · Unit 10 — Back home in Palestine |
| `g8-u11-review` | Grade 8 · Unit 11 — A Palestinian wedding |
| `g8-u12-review` | Grade 8 · Unit 12 — Finding out about names |
| `g8-u13-review` | Grade 8 · Unit 13 — When Islam came to Spain |
| `g9-u1-review` | Grade 9 · Unit 1 — Getting to Palestine |
| `g9-u2-review` | Grade 9 · Unit 2 — A Guest Is Coming |
| `g9-u3-review` | Grade 9 · Unit 3 — Something Is Not Right |
| `g9-u4-review` | Grade 9 · Unit 4 — A Great Leader |
| `g9-u5-review` | Grade 9 · Unit 5 — A Day in Istanbul |
| `g9-u6-review` | Grade 9 · Unit 6 — Palestinian Success Stories |
| `g9-u8-review` | Grade 9 · Unit 8 — What if? |
| `g9-u9-review` | Grade 9 · Unit 9 — Helping hands: making friends |
| `g9-u10-review` | Grade 9 · Unit 10 — Wildlife in danger |
| `g9-u11-review` | Grade 9 · Unit 11 — A garden for all |
| `g9-u12-review` | Grade 9 · Unit 12 — Be happy! |
| `g9-u13-review` | Grade 9 · Unit 13 — Good news from the hospital |

- الفصل الثاني: مصدرُ المفرداتِ والقواعدِ ومهمّةِ الكتابة هو جدولُ «Language overview» في دليلِ المعلّمِ لكلِّ صفّ، لأنّ أغلبَ دروسِه لم تُبنَ بعد. الوحدةُ التي لها مراجعةٌ تظهرُ في التطبيقِ حتّى قبلَ نشرِ دروسِها، ولها مدخلٌ (العنوانُ والصفحات) في `palbookMeta.js`.
