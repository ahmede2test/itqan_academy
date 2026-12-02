# TEATRO — الموقع الرسمي / Official website

موقع **تياترو** (شبين الكوم، المنوفية) — عربي وإنجليزي، بمنيو تفاعلي ولوحة مالك وأدوات QR.

The official TEATRO website: Arabic (RTL) and English (LTR), with an interactive
menu, an owner dashboard and printable table QR cards.

- **اللينك الحالي / Live:** <https://ahmede2test.github.io/itqan_academy/teatro-web/>
- **العربي:** `/index.html`
- **English:** `/en/index.html`

---

## التقسيم — Project structure

```
.
├── index.html              الرئيسية (AR)
├── menu.html               المنيو التفاعلي — تابات + بحث
├── about.html              الحكاية
├── visit.html              العنوان والاتجاهات
├── reserve.html            الحجز (واتساب)
├── 404.html                صفحة الخطأ
│
├── en/                     نفس الصفحات بالإنجليزي (LTR)
│   ├── index.html
│   ├── menu.html
│   ├── about.html
│   ├── visit.html
│   ├── reserve.html
│   └── 404.html
│
├── dashboard.html          لوحة المالك — مؤشرات وحجوزات (noindex)
├── kit.html                أدوات المالك — كل حاجة في صفحة
├── qr.html                 تابلوهات QR للطباعة (A4)
├── offer.html              عرض البيع لصاحب المكان
│
├── assets/
│   ├── css/                5 ملفات — نظام واحد مشترك
│   │   ├── style.css       الأساس (ألوان، تايبوغرافي، هيدر، فوتر)
│   │   ├── menu.css        المنيو بالتابات
│   │   ├── dashboard.css   لوحة المالك
│   │   ├── kit.css         أدوات المالك + صفحة العرض
│   │   └── qr.css          تابلوهات QR
│   ├── js/
│   │   ├── app.js          هيدر، منيو الموبايل، لايتبوكس، فورم الحجز، التقييم
│   │   ├── menu.js         كنترولر التابات + البحث
│   │   └── dashboard.js    منطق اللوحة (localStorage)
│   ├── fonts/              Cairo (woff2، مستضافة محليًا)
│   └── img/
│       ├── brand/          اللوجو، المونوجرام، كارت المشاركة
│       ├── menu/           أغلفة المنيو الرسمية (4)
│       └── qr/             أكواد QR (SVG/PNG)
│
├── _build/                 سكريبتات التوليد والفحص
│   ├── build_menu.py       يولّد menu.html + en/menu.html من مصدر واحد
│   ├── audit_repeats.py    يكشف أي جملة متكررة
│   ├── audit_sections.py   يكشف أي قسمين بيقولوا نفس الفكرة
│   └── bundle.py           يعمل نسخة أوفلاين في ملف واحد
│
├── _headers                هيدرز الأمان والكاش (Netlify/Cloudflare)
├── _redirects              روابط نضيفة (/menu بدل /menu.html)
├── sitemap.xml
├── robots.txt
├── site.webmanifest
├── PLAN.md                 خطة التطوير والمراحل
└── README.md
```

## قواعد المحتوى — Content rules

الموقع مبني على قاعدة واحدة: **مفيش جملة ولا فكرة متكررة**.

No page may repeat a sentence, a heading, or an idea. Every section owns one
topic and the next section starts a new one.

### الأقسام — one idea per section

| الصفحة | الأقسام (فكرة واحدة لكل قسم) |
|---|---|
| الرئيسية | الهيرو → المنوهات الأربعة → الحكاية (سطر) → المناسبات → التقييم → الزيارة → الحجز |
| المنيو | غلاف + تاب واحد لكل قسم: مشروبات / فطار / طعام / شيشة |
| الحكاية | الافتتاحية → الاسم → اللي بنعمله → اقتباس → الزيارة |
| الزيارة | العنوان والمواعيد → الاتجاهات → قبل ما تيجي |
| الحجز | ليه تحجز → التفاصيل → الفورم |

### التحقق — Verification

قبل أي نشر:

```bash
python3 _build/audit_repeats.py    # أي جملة اتكررت → exit 1
python3 _build/audit_sections.py   # أي قسمين بنفس الفكرة → exit 1
```

الاتنين لازم يرجّعوا `0`.

## التطوير — Development

مفيش build step. الملفات بتشتغل زي ما هي:

```bash
python3 -m http.server 8080        # من جذر المستودع
```

### المنيو

`menu.html` و `en/menu.html` **مش بيتكتبوا بإيد** — بيتولّدوا من `_build/build_menu.py`:

```bash
python3 _build/build_menu.py       # من جذر المستودع
```

كل الأصناف في قائمة `MENU` واحدة، وكل سطر فيه العربي والإنجليزي مع بعض عشان
مستحيل يختلفوا. عايز تضيف صنف؟ سطر واحد في `MENU` وإعادة التوليد.

### النسخة الأوفلاين

```bash
python3 _build/bundle.py           # → TEATRO-موقع-كامل.html (مش بيتحفظ في git)
```

## النشر — Deploy

الموقع ده ثابت 100% (static) — مفيش سيرفر ولا قاعدة بيانات.

**GitHub Pages:** ادفع على `main` وفعّل Pages من الإعدادات (Branch: `main`, Folder: `/`).
`_headers` و `_redirects` بيتقروا تلقائيًا على Netlify و Cloudflare Pages.

## الأمان — Security

- **CSP** على كل صفحة: `default-src 'self'`، مفيش `object-src`، `base-uri` و `form-action` مقفولين
- `referrer` → `strict-origin-when-cross-origin`
- مفيش `onclick` ولا سكريبت inline (كل الـ JS في ملفات خارجية)
- `X-Frame-Options` + `nosniff` + `Permissions-Policy` في `_headers`
- الحجز بيتبعت لواتساب — **مفيش بيانات بتتخزن على الموقع**

## بيانات المكان — Venue facts

- **العنوان:** شارع جمال عبد الناصر، أمام مبنى إدارة الجامعة، شبين الكوم، المنوفية ٣٢١١١
- **المواعيد:** يوميًا ٩:٠٠ ص — ٢:٠٠ ص
- **التليفون:** 010 7055 5706 · 010 7055 5708
- **الإيميل:** info@teatroegy.com
- **إنستجرام:** [@teatroegy](https://www.instagram.com/teatroegy/)
- **فيسبوك:** [TeatroEgyCom](https://www.facebook.com/TeatroEgyCom/)
- **الحجز:** [m.me/108740528481074](https://m.me/108740528481074)
- **الخريطة:** 30.5654345, 31.012266

## الحقوق — Rights

شوف `LICENSE`. الأصول البصرية (اللوجو، الأغلفة، الصور) ملك المكان ومش مرخّصة للاستخدام خارج الموقع.
