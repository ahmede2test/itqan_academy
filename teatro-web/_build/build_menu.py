"""TEATRO menu generator — single bilingual data source → menu.html + en/menu.html.

Run:  python3 build_menu.py
Nothing is hand-duplicated: items, groups, notes and covers are declared once.
"""

import html
import pathlib

# ── brand copy shared by both languages ─────────────────────────────────────
PHONE = "010 7055 5706"
WA = "https://wa.me/201070555706"

CUP = ('<svg viewBox="0 0 24 24"><path d="M4 4h16v6a6 6 0 0 1-6 6h-4a6 6 0 0 1-6-6V4zm2 2v4a4 4 0 0 0 8 0V6H6zm12 12H6v2h12v-2z"/></svg>')
ICED = ('<svg viewBox="0 0 24 24"><path d="M6 2h12l-1 7a5 5 0 0 1-4 4v7h3v2H8v-2h3v-7a5 5 0 0 1-4-4L6 2z"/></svg>')
TEA = ('<svg viewBox="0 0 24 24"><path d="M9 2h6l-1 3h2l-1 3h2L13 22h-2L7 8h2L8 5h2L9 2z"/></svg>')
JUICE = ('<svg viewBox="0 0 24 24"><path d="M12 2a5 5 0 0 0-5 5c0 2 1 3 1 5H6v2h12v-2h-2c0-2 1-3 1-5a5 5 0 0 0-5-5zm-4 14h8v2H8v-2zm2 4h4v2h-4v-2z"/></svg>')
EGG = ('<svg viewBox="0 0 24 24"><path d="M12 3c3 0 5 2 5 5s-2 4-2 6H9c0-2-2-3-2-6s2-5 5-5zm-4 13h8v2H8v-2zm2 4h4v2h-4v-2z"/></svg>')
PANCAKE = ('<svg viewBox="0 0 24 24"><path d="M4 16a8 8 0 0 1 16 0H4zm8-12a3 3 0 0 1 3 3H9a3 3 0 0 1 3-3z"/></svg>')
SPREAD = ('<svg viewBox="0 0 24 24"><path d="M3 10h18v2H3v-2zm2 4h14l-1 6H6l-1-6zm3-8h9v2H8V6z"/></svg>')
LEAF = ('<svg viewBox="0 0 24 24"><path d="M12 2C8 6 6 9 6 12a6 6 0 0 0 12 0c0-3-2-6-6-10z"/></svg>')
STARTER = ('<svg viewBox="0 0 24 24"><path d="M12 2 2 12h3v8h6v-6h2v6h6v-8h3L12 2z"/></svg>')
SOUP = ('<svg viewBox="0 0 24 24"><path d="M4 11h16a1 1 0 0 1 1 1 8 8 0 0 1-8 8h-2a8 8 0 0 1-8-8 1 1 0 0 1 1-1zm2-4c0-2 2-3 2-5 0 2 2 3 2 5H6zm8 0c0-2 2-3 2-5 0 2 2 3 2 5h-4z"/></svg>')
SANDWICH = ('<svg viewBox="0 0 24 24"><path d="M3 14h18v3a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3v-3zm2-8h6v6H5V6zm8 0h4v6h-4V6z"/></svg>')
DESSERT = ('<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm-1 5h2v6h-2V7zm0 8h2v2h-2v-2z"/></svg>')
HOOKAH = ('<svg viewBox="0 0 24 24"><path d="M6 3h12v4H6V3zM8 8h8v3H8V8zm-1 4h10l-1 10H8L7 12z"/></svg>')
FRUIT = ('<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zm0 4a6 6 0 1 1-6 6 6 6 0 0 1 6-6z"/></svg>')
MIX = ('<svg viewBox="0 0 24 24"><path d="M12 2 4 7v6c0 4 3.5 7 8 9 4.5-2 8-5 8-9V7l-8-5zm0 3 5 3v5c0 2.6-2 4.7-5 6.3C9 17.7 7 15.6 7 13V8l5-3z"/></svg>')
COAL = ('<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 1 0 10 10A10 10 0 0 0 12 2zM8 13l4-4 4 4H8z"/></svg>')
WIND = ('<svg viewBox="0 0 24 24"><path d="M12 3a9 9 0 1 0 9 9h-2a7 7 0 1 1-7-7V3zm1 3h2v6h-2V6z"/></svg>')

# ── the menu: declared ONCE, both languages ────────────────────────────────
MENU = [
    dict(
        id="bev", no="01", icon=CUP,
        ar=dict(name="مشروبات", en="Beverages", kk="Beverages", cover_cap="TEATRO BEV MENU",
                cover_alt="غلاف منيو المشروبات الرسمي",
                intro="القهوة هي قلب تياترو: إسبريسو مضبوط، حليب على البخار، وثلج بيلقط الطعم في الآيس. تحت القسم ده كل اللي بنقدّمه في الكوباية.",
                hint="المنيو كامل"),
        en=dict(name="Beverages", kk="BEV MENU", sub="BEV MENU", cover_cap="TEATRO BEV MENU",
                cover_alt="Official beverages menu cover",
                intro="Coffee is the heart of TEATRO — dialled-in espresso, steamed milk, and ice that locks the flavour in. Everything we pour sits under this section.",
                hint="Full menu"),
        cover="bev",
        hint=dict(ar="مشروبات", en="Beverages"),
        open_btn=dict(ar="اتفضل القايمة", en="See the list"),
        groups=[
            dict(icon=CUP, ar="قهوة ساخنة", en="Hot coffee", items=[
                ("إسبريسو ودوبيو", "Espresso · Doppio", ["قوي"], "Espresso · Doppio", ["Strong"]),
                ("أمريكانو", "Americano", ["خفيف"], "Americano", ["Smooth"]),
                ("كابتشينو", "Cappuccino", ["حليب مبخّر"], "Cappuccino", ["Steamed milk"]),
                ("لاتيه", "Latte", ["ناعم"], "Latte", ["Smooth"]),
                ("قهوة تركي", "Turkish", ["كلاسيك"], "Turkish coffee", ["Classic"]),
            ]),
            dict(icon=ICED, ar="بارد وثلج", en="Iced & cold", items=[
                ("آيس لاتيه", "Iced Latte", ["ثلج"], "Iced Latte", ["Iced"]),
                ("كولد برو", "Cold Brew", ["١٨ ساعة"], "Cold Brew", ["18 hours"]),
                ("فرابيه", "Frappé", ["مخفوق"], "Frappé", ["Blended"]),
                ("سبيشال البيت", "House Special", ["توقيعنا"], "House Special", ["Signature"]),
            ]),
            dict(icon=TEA, ar="شاي وأعشاب", en="Tea & herbs", items=[
                ("شاي أخضر", "Green Tea", ["خفيف"], "Green Tea", ["Delicate"]),
                ("شاي بالنعناع", "Mint Tea", ["منعش"], "Mint Tea", ["Refreshing"]),
                ("كركديه", "Hibiscus", ["بارد أو ساخن"], "Hibiscus", ["Hot or iced"]),
                ("ينسون وحلبة", "Anise · Fenugreek", ["بعد الأكل"], "Anise · Fenugreek", ["After meal"]),
            ]),
            dict(icon=JUICE, ar="عصائر طازجة", en="Fresh juices", items=[
                ("عصير برتقال", "Orange", ["طازج"], "Orange", ["Fresh"]),
                ("ليمون بالنعناع", "Lemon & Mint", ["منعش"], "Lemon & Mint", ["Refreshing"]),
                ("مانجو", "Mango", ["موسمي"], "Mango", ["Seasonal"]),
                ("عصير فواكه مشكّل", "Mixed Fruit Juice", ["أكثر طلبًا"], "Mixed Juice", ["Most ordered"]),
            ]),
        ],
        notes_ar=["أصناف الموسم بتتغيّر — اسأل عن الجديد", "سكر وثلج Light / Regular / Extra", "تيك أواي وتوصيل"],
        notes_en=["Seasonal items rotate — ask what's new", "Sugar & ice Light / Regular / Extra", "Takeaway & delivery"],
    ),
    dict(
        id="breakfast", no="02", icon=EGG,
        ar=dict(name="منيو الفطار", en="Breakfast", kk="Breakfast", cover_cap="TEATRO BREAKFAST",
                cover_alt="غلاف منيو الفطار الرسمي",
                intro="بنفتح ٩ الصبح ومعانا فطار حقيقي، مش ساندويتش سريع: بيض على مزاجك، بان كيك، وسفرة كاملة تقعد عليها.",
                hint="المنيو كامل"),
        en=dict(name="Breakfast", kk="BREAKFAST", sub="FROM 9 AM", cover_cap="TEATRO BREAKFAST",
                cover_alt="Official breakfast menu cover",
                intro="We open at 9 AM with a real breakfast, not a rushed sandwich: eggs your way, pancakes, and a full table spread worth sitting down for.",
                hint="Full menu"),
        cover="breakfast",
        hint=dict(ar="فطار", en="Breakfast"),
        open_btn=dict(ar="افتح الفطار", en="Open breakfast"),
        groups=[
            dict(icon=EGG, ar="بيض", en="Eggs", items=[
                ("بيض مقلي", "Fried Eggs", ["على مزاجك"], "Fried Eggs", ["Your way"]),
                ("أومليت بالجبن", "Cheese Omelette", ["نجم الفطار"], "Cheese Omelette", ["Breakfast star"]),
                ("شكشوكة", "Shakshuka", ["حار"], "Shakshuka", ["Spicy"]),
                ("بيض بالبسطرمة", "Pastrami Eggs", ["مميّز"], "Pastrami Eggs", ["Signature"]),
            ]),
            dict(icon=PANCAKE, ar="حلو", en="Sweet", items=[
                ("بان كيك بالعسل", "Honey Pancakes", ["طبق كبير"], "Honey Pancakes", ["To share"]),
                ("وافل", "Waffle", ["مع الشوكولاتة"], "Waffle", ["With chocolate"]),
                ("كريب", "Crepe", ["حشو على مزاجك"], "Crepe", ["Filling of choice"]),
            ]),
            dict(icon=SPREAD, ar="سفرة", en="The spread", items=[
                ("طبق السفرة الكامل", "Full Breakfast Spread", ["مخبوزات · جبن · مربى"], "Full Breakfast Spread", ["Breads · cheese · jam"]),
                ("فول وطعمية", "Foul & Falafel", ["مصري"], "Foul & Falafel", ["Egyptian"]),
                ("جبن مشكّل", "Cheese Platter", ["بارد"], "Cheese Platter", ["Chilled plate"]),
            ]),
            dict(icon=LEAF, ar="نباتي", en="Vegetarian", items=[
                ("بدائل نباتية", "Vegetarian Options", ["عند الطلب"], "Vegetarian Options", ["Ask the team"]),
            ]),
        ],
        notes_ar=["بيتقدّم لحد قبل الظهر", "أطباق مشاركة للسفرة", "بدائل نباتية عند الطلب"],
        notes_en=["Served until noon", "Sharing plates", "Vegetarian on request"],
    ),
    dict(
        id="food", no="03", icon=STARTER,
        ar=dict(name="الطعام", en="Food", kk="Food", cover_cap="TEATRO FOOD MENU",
                cover_alt="غلاف منيو الطعام الرسمي",
                intro="المطبخ بيشتغل وقت الطلب — مفيش حاجة متسخّنة من الصبح. من الشوربة السخنة لحد المشويات والحلويات.",
                hint="المنيو كامل"),
        en=dict(name="Food", kk="FOOD", sub="FOOD MENU", cover_cap="TEATRO FOOD MENU",
                cover_alt="Official food menu cover",
                intro="The kitchen cooks to order — nothing sits under a lamp. From a hot bowl of soup through the grills and onto dessert.",
                hint="Full menu"),
        cover="food",
        hint=dict(ar="طعام", en="Food"),
        open_btn=dict(ar="اختار طبقتك", en="Pick your dish"),
        groups=[
            dict(icon=STARTER, ar="مقبلات", en="Starters", items=[
                ("سمبوسة جبنة", "Cheese Sambousek", ["نباتي"], "Cheese Sambousek", ["Meat-free"]),
                ("سمبوسة لحمة", "Meat Sambousek", ["كلاسيك"], "Meat Sambousek", ["Classic"]),
                ("بطاطس بالجبن", "Cheesy Fries", ["للمشاركة"], "Cheesy Fries", ["To share"]),
            ]),
            dict(icon=SOUP, ar="شوربات", en="Soups", items=[
                ("شوربة فراخ بالكريمة", "Creamy Chicken Soup", ["الأكثر طلبًا"], "Creamy Chicken Soup", ["Most ordered"]),
                ("شوربة سي فود", "Seafood Soup", ["بحري"], "Seafood Soup", ["Seafood"]),
                ("شوربة لسان عصفور", "Orzo Soup", ["خفيفة"], "Orzo Soup", ["Comforting"]),
            ]),
            dict(icon=SANDWICH, ar="ساندويتشات وبرجر", en="Sandwiches & burgers", items=[
                ("برجر لحمة", "Beef Burger", ["الأنسب"], "Beef Burger", ["Best seller"]),
                ("برجر فراخ", "Chicken Burger", ["مقرمش"], "Chicken Burger", ["Crispy"]),
                ("كلوب ساندويتش", "Club Sandwich", ["كبير"], "Club Sandwich", ["Generous"]),
                ("شاورما", "Shawarma", ["مصري"], "Shawarma", ["Egyptian"]),
            ]),
            dict(icon=MIX, ar="أطباق رئيسية ومشويات", en="Mains & grills", items=[
                ("مشويات مشكّلة", "Mixed Grill", ["للمشاركة"], "Mixed Grill", ["To share"]),
                ("فراخ مشوية", "Grilled Chicken", ["على الفحم"], "Grilled Chicken", ["Charcoal grilled"]),
                ("طاجن", "Tagine", ["بطيء"], "Tagine", ["Slow cooked"]),
            ]),
            dict(icon=DESSERT, ar="حلويات", en="Desserts", items=[
                ("تشيز كيك", "Cheesecake", ["مع القهوة"], "Cheesecake", ["With coffee"]),
                ("براوني", "Brownie", ["شوكولاتة"], "Brownie", ["Chocolate"]),
            ]),
        ],
        notes_ar=["الأصناف دي متأكدة من صور المنيو الرسمية", "الأسعار على الغلاف الرسمي", "تيك أواي وتوصيل"],
        notes_en=["Confirmed from the official menu photography", "Prices on the official cover", "Takeaway & delivery"],
    ),
    dict(
        id="hookah", no="04", icon=HOOKAH,
        ar=dict(name="الشيشة", en="Hookah", kk="Hookah", cover_cap="TEATRO HOOKAH",
                cover_alt="غلاف منيو الشيشة الرسمي",
                intro="ركن الشيشة معمول للسهرة الهادية — فحم مضبوط، رأس جديد كل مرة، ونكهات بتتغير على مزاجك. مخصّص للمنطقة الخارجية.",
                hint="المنيو كامل"),
        en=dict(name="Hookah", kk="HOOKAH", sub="HOOKAH", cover_cap="TEATRO HOOKAH",
                cover_alt="Official hookah menu cover",
                intro="The hookah corner is built for a calm late evening — well-managed charcoal, a fresh bowl every time, and flavours mixed to your taste. Outdoor area only.",
                hint="Full menu"),
        cover="hookah",
        hint=dict(ar="شيشة", en="Hookah"),
        open_btn=dict(ar="شوف النكهات", en="See the flavours"),
        groups=[
            dict(icon=HOOKAH, ar="كلاسيك", en="Classic", items=[
                ("تفاحتين", "Double Apple", ["الأشهر"], "Double Apple", ["Most popular"]),
                ("نعناع", "Mint", ["منعش"], "Mint", ["Refreshing"]),
                ("عنبر", "Amber", ["دافي"], "Amber", ["Warm"]),
            ]),
            dict(icon=FRUIT, ar="فواكه", en="Fruit", items=[
                ("مانجا", "Mango", ["حلو"], "Mango", ["Sweet"]),
                ("عنب", "Grape", ["خفيف"], "Grape", ["Mellow"]),
                ("ليمون", "Lemon", ["حامض"], "Lemon", ["Citrus"]),
            ]),
            dict(icon=MIX, ar="ميكس", en="Mixes", items=[
                ("ميكس البيت", "House Mix", ["توصية الشيف"], "House Mix", ["Chef's pick"]),
                ("ميكس فواكه", "Fruit Mix", ["عدة نكهات"], "Fruit Mix", ["Multi-flavour"]),
            ]),
            dict(icon=COAL, ar="الخدمة", en="Service", items=[
                ("تغيير فحم", "Coal Refresh", ["وقت ما تحب"], "Coal Refresh", ["On request"]),
                ("رأس جديد", "Fresh Bowl", ["كل مرة"], "Fresh Bowl", ["Every time"]),
                ("منطقة الهوا الطلق", "Outdoor Area", ["جلسة مخصصة"], "Outdoor Area", ["Dedicated seating"]),
            ]),
        ],
        notes_ar=["تغيير فحم في أي وقت", "نكهات فواكه، نعناع، وميكس البيت", "مخصص للمنطقة الخارجية"],
        notes_en=["Coal refreshed any time", "Fruit, mint and house mix flavours", "Outdoor area only"],
    ),
]

# ── page chrome ────────────────────────────────────────────────────────────
NAV = {
    "ar": [("index.html", "الرئيسية"), ("menu.html", "المنيو"), ("about.html", "الحكاية"),
           ("visit.html", "زيارتنا"), ("reserve.html", "الحجز")],
    "en": [("index.html", "Home"), ("menu.html", "Menu"), ("about.html", "Our story"),
           ("visit.html", "Visit"), ("reserve.html", "Reserve")],
}

META = {
    "ar": dict(
        lang="ar", dir="rtl", root="", prefix="",
        title="المنيو | TEATRO تياترو — مشروبات · فطار · طعام · شيشة",
        desc="منيو تياترو شبين الكوم منظّم بالكامل: اختار القسم تشوف أصنافه فورًا — مشروبات، فطار، طعام، وشيشة. والغلاف الرسمي والحجز على واتساب.",
        ogt="المنيو | TEATRO تياترو",
        ogd="أربع منيوهات منظّمة — اختار القسم وشوف أصنافه. تياترو، شبين الكوم.",
        locale="ar_EG", lang_switch_href="en/menu.html", lang_switch_label="English",
        lang_switch_code="ar", flag=True,
        skip="تخطَّ إلى المحتوى", open="مفتوح يوميًا حتى ٢:٠٠ ص",
        nav_label="التنقل", book="احجز طاولة", burger="القائمة",
        kicker="أربع منيوهات في مكان واحد", h1="المنيو",
        lead="اختار القسم اللي انت عايزه — كل قسم بيفتح بأصنافه منظّمة قدامك، والغلاف الرسمي بضغطة واحدة. الأسعار الرسمية على الأغلفة لأن المنيو بيتحدّث كل موسم.",
        cta_book="احجز طاولة", cta_wa="اسأل على واتساب",
        tabs_label="أقسام المنيو", search_ph="دوّر على صنف…", search_label="ابحث في المنيو",
        no_results="مفيش صنف بالاسم ده", no_results_h="جرّب كلمة تانية، أو كلّمنا على واتساب وإحنا نقولك المتاح النهارده.",
        order_h="عايز تطلب أو تحجز؟",
        order_p="التوصيل وتيك أواي على نفس أرقام المكان، والحجز بيروح لرقم الحجوزات مباشرة — وأي استفسار عن صنف إحنا موجودين.",
        order_wa="اطلب على واتساب", order_book="احجز طاولة",
        quote="«لو دوّرت على صنف وملقيتهوش، اسألنا — بنجدد حسب الموسم.»",
        cite="TEATRO · Menus",
        results_for="نتايج البحث",
        jump="روح للأصناف", cover_hint="المنيو كامل",
        foot_addr="تياترو — شارع جمال عبد الناصر، أمام مبنى إدارة الجامعة، شبين الكوم، المنوفية.",
        foot_nav="الموقع", foot_contact="تواصل", foot_social="السوشيال",
        rights="جميع الحقوق محفوظة", owner="للمالك · Owner",
        close="إغلاق", book_short="احجز",
        item_no="صنف",
    ),
    "en": dict(
        lang="en", dir="ltr", root="../", prefix="../",
        title="Menu | TEATRO — Beverages · Breakfast · Food · Hookah",
        desc="The full TEATRO Shibin El Kom menu, organised: pick a section and its items open instantly — beverages, breakfast, food and hookah, with the official cover and WhatsApp booking.",
        ogt="Menu | TEATRO",
        ogd="Four organised menus — pick a section and its items open. TEATRO, Shibin El Kom.",
        locale="en_US", lang_switch_href="../menu.html", lang_switch_label="العربية",
        lang_switch_code="ar", flag=False,
        skip="Skip to content", open="Open daily until 2:00 AM",
        nav_label="Main", book="Book a table", burger="Menu",
        kicker="Four menus, one place", h1="The menu",
        lead="Pick the section you're after — it opens straight onto its organised items, with the official cover one tap away. Official prices live on the covers because the menu is refreshed each season.",
        cta_book="Book a table", cta_wa="Ask on WhatsApp",
        tabs_label="Menu sections", search_ph="Search the menu…", search_label="Search the menu",
        no_results="No item by that name", no_results_h="Try another word, or message us on WhatsApp and we'll tell you what's available today.",
        order_h="Want to order or book?",
        order_p="Delivery and takeaway run on the same venue numbers, and reservations go straight to the bookings line — we're here for any question about an item.",
        order_wa="Order on WhatsApp", order_book="Book a table",
        quote="“If you can't find something, ask us — we rotate with the season.”",
        cite="TEATRO · Menus",
        results_for="Search results",
        jump="Jump to items", cover_hint="Full menu",
        foot_addr="TEATRO — Gamal Abd El Nasser St., in front of the University administration building, Shibin El Kom, Menoufia.",
        foot_nav="Explore", foot_contact="Contact", foot_social="Social",
        rights="All rights reserved", owner="Owner",
        close="Close", book_short="Book",
        item_no="item",
    ),
}

FLAG_SVG = ('<svg viewBox="0 0 16 12" aria-hidden="true"><rect width="16" height="12" fill="#012169"/>'
            '<path d="M0 0l16 12M16 0L0 12" stroke="#fff" stroke-width="2.4"/>'
            '<path d="M0 0l16 12M16 0L0 12" stroke="#C8102E" stroke-width="1.2"/>'
            '<path d="M8 0v12M0 6h16" stroke="#fff" stroke-width="4"/>'
            '<path d="M8 0v12M0 6h16" stroke="#C8102E" stroke-width="2.2"/></svg>')

WA_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2a10 10 0 0 0-8.6 15.1L2 22l5.05-1.32A10 10 0 1 0 12.04 2zm5.7 14.1c-.24.68-1.4 1.3-1.93 1.35-.5.05-1.1.1-1.78-.11a13 13 0 0 1-1.62-.6c-2.85-1.23-4.7-4.1-4.85-4.3-.14-.2-1.15-1.53-1.15-2.92 0-1.4.73-2.08 1-2.37.26-.3.57-.37.76-.37h.55c.18 0 .42-.06.65.5.24.58.8 2 .87 2.14.07.15.12.32.02.51-.1.2-.35.5-.53.7-.18.2-.3.3-.15.55.15.24.66 1.1 1.42 1.78.97.87 1.8 1.14 2.05 1.27.24.12.39.1.53-.06.15-.16.62-.72.78-.97.16-.24.32-.2.54-.12.22.08 1.4.66 1.64.78.24.12.4.18.46.28.05.1.05.6-.19 1.28z"/></svg>')

WA_TEXT = {"ar": "عايز أحجز طاولة في TEATRO", "en": "I'd like a table at TEATRO"}
WA_ASK = {"ar": "استفسار عن المنيو", "en": "Question about the menu"}


def head(m):
    base = "https://ahmede2test.github.io/itqan_academy/teatro-web/"
    p = m["prefix"]
    return f'''<!DOCTYPE html>
<html lang="{m['lang']}" dir="{m['dir']}" data-root="{m['root']}">
<head>
<meta charset="UTF-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; font-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; connect-src 'self'; frame-src 'self'; base-uri 'self'; form-action 'self' https://wa.me; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{m['title']}</title>
<meta name="description" content="{m['desc']}">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TEATRO">
<meta property="og:locale" content="{m['locale']}">
<meta property="og:title" content="{m['ogt']}">
<meta property="og:description" content="{m['ogd']}">
<link rel="canonical" href="{base}{p}menu.html">
<meta property="og:url" content="{base}{p}menu.html">
<meta property="og:image" content="{base}assets/img/menu/food.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="manifest" href="{p}site.webmanifest">
<link rel="apple-touch-icon" href="{p}assets/img/brand/icon-192.png">
<link rel="alternate" hreflang="ar" href="{base}menu.html">
<link rel="alternate" hreflang="en" href="{base}en/menu.html">
<link rel="alternate" hreflang="x-default" href="{base}menu.html">
<link rel="icon" href="{p}favicon.png">
<link rel="preload" as="font" type="font/woff2" href="{p}assets/fonts/cairo-arabic-700-normal.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="{p}assets/fonts/cairo-arabic-400-normal.woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/style.css">
<link rel="stylesheet" href="{p}assets/css/menu.css">
</head>'''


def header(m):
    p = m["prefix"]
    cur = ' aria-current="page"'
    nav = "".join(
        '<a href="%s"%s>%s</a>' % (h, cur if h == "menu.html" else "", t)
        for h, t in NAV[m["lang"]])
    flag = FLAG_SVG if m["flag"] else ""
    return f'''<body>

<a class="skip" href="#main">{m['skip']}</a>

<div class="topline"><div class="shell"><p class="topline__note"><span class="dot"></span>{m['open']}</p><div class="topline__right"><a class="topline__tel" href="tel:+201070555706" dir="ltr">{PHONE}</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div></div></div>
<header class="hdr"><div class="shell"><a class="logo" href="index.html" aria-label="TEATRO"><picture><source srcset="{p}assets/img/brand/monogram.webp" type="image/webp"><img src="{p}assets/img/brand/monogram.png" alt="" width="60" height="80"></picture><span class="logo-txt"><b>TEATRO</b></span></a><nav class="nav" id="nav" aria-label="{m['nav_label']}">{nav}</nav><div class="hdr__end"><a class="lang" href="{m['lang_switch_href']}" hreflang="{m['lang_switch_code']}">{flag}{m['lang_switch_label']}</a><a class="btn btn--light btn--sm" href="reserve.html">{m['book']}</a><button type="button" class="burger" aria-expanded="false" aria-controls="nav" aria-label="{m['burger']}"><i></i><i></i></button></div></div></header>'''


def tabs(m):
    out = []
    for i, sec in enumerate(MENU):
        t = sec[m["lang"]]
        sub = t.get("sub") or t["en"]
        out.append(
            f'<button type="button" class="mpt" role="tab" id="tab-{sec["id"]}" '
            f'aria-controls="panel-{sec["id"]}" aria-selected="{"true" if i == 0 else "false"}" '
            f'tabindex="{"0" if i == 0 else "-1"}" data-tab="{sec["id"]}">'
            f'<span class="mpt__no">{sec["no"]}</span>'
            f'<span class="mpt__tx"><b>{t["name"]}</b><i>{sub}</i></span>'
            f'</button>')
    return "\n      ".join(out)


def panel(m, sec, index):
    p = m["prefix"]
    t = sec[m["lang"]]
    g_html = []
    for g in sec["groups"]:
        items = []
        for row in g["items"]:
            ar_name, ar_en, ar_tags, en_name, en_tags = row
            name, en, tags = (ar_name, ar_en, ar_tags) if m["lang"] == "ar" else (en_name, "", en_tags)
            sub_en = f'<span class="mp-item__en">{html.escape(en)}</span>' if en else ""
            tag_html = "".join(f'<span class="mp-tag">{html.escape(x)}</span>' for x in tags)
            items.append(
                f'<li class="mp-item" data-search="{html.escape((ar_name + " " + ar_en + " " + en_name).lower())}">'
                f'<span class="mp-item__ico">{g["icon"]}</span>'
                f'<span class="mp-item__tx"><span class="mp-item__name">{html.escape(name)}{sub_en}</span>'
                f'<span class="mp-item__meta">{tag_html}</span></span></li>')
        gname = g[m["lang"]]
        gsub = g["en"] if m["lang"] == "ar" else ""
        gsub_html = f'<em>{html.escape(gsub)}</em>' if gsub else ""
        g_html.append(
            f'<div class="mp-grp"><h3 class="mp-grp__h">{html.escape(gname)}{gsub_html}</h3>'
            f'<ul class="mp-list">{"".join(items)}</ul></div>')

    notes = sec["notes_ar"] if m["lang"] == "ar" else sec["notes_en"]
    notes_html = "".join(f'<span class="mp-note">{html.escape(n)}</span>' for n in notes)
    hidden = "" if index == 0 else " hidden"

    return f'''<section class="mp-panel" id="panel-{sec['id']}" role="tabpanel" aria-labelledby="tab-{sec['id']}" tabindex="0"{hidden}>
      <div class="mp-panel__top">
        <div class="mp-panel__tx">
          <p class="mp-panel__kicker">{sec['no']} · {html.escape(t['kk'])}</p>
          <h2 class="mp-panel__h">{html.escape(t['name'])}</h2>
          <p class="mp-panel__intro">{html.escape(t['intro'])}</p>
          <div class="mp-panel__cta">
            <button type="button" class="btn btn--light btn--sm" data-lightbox="{p}assets/img/menu/{sec['cover']}.jpg" data-caption="{t['cover_cap']}" data-alt="{t['cover_alt']}">{html.escape(sec['open_btn'][m['lang']])}</button>
          </div>
        </div>
        <button type="button" class="mp-panel__cover" data-lightbox="{p}assets/img/menu/{sec['cover']}.jpg" data-caption="{t['cover_cap']}" data-alt="{t['cover_alt']}" aria-label="{html.escape(t['cover_alt'])}">
          <picture><source srcset="{p}assets/img/menu/{sec['cover']}.webp" type="image/webp"><img src="{p}assets/img/menu/{sec['cover']}.jpg" alt="{html.escape(t['cover_alt'])}" width="900" height="900" loading="lazy"></picture>
          <span class="mp-panel__cover-hint">{html.escape(sec['hint'][m['lang']])} ↗</span>
        </button>
      </div>
      <div class="mp-grps">
        {''.join(g_html)}
      </div>
      <div class="mp-notes">{notes_html}</div>
    </section>'''


def footer(m):
    p = m["prefix"]
    return f'''<footer class="foot"><div class="shell"><div class="foot__grid"><div class="foot__brand"><picture><source srcset="{p}assets/img/brand/logo-full.webp" type="image/webp"><img src="{p}assets/img/brand/logo-full.png" alt="TEATRO" width="120" height="156"></picture><p>{m['foot_addr']}</p></div><div class="foot__col"><h4>{m['foot_nav']}</h4><a href="menu.html">{"المنيو" if m['lang'] == "ar" else "Menu"}</a><a href="about.html">{"الحكاية" if m['lang'] == "ar" else "Our story"}</a><a href="visit.html">{"زيارتنا" if m['lang'] == "ar" else "Visit"}</a><a href="reserve.html">{"الحجز" if m['lang'] == "ar" else "Reserve"}</a></div><div class="foot__col"><h4>{m['foot_contact']}</h4><a href="tel:+201070555706">010 7055 5706</a><a href="tel:+201070555708">010 7055 5708</a><a href="mailto:info@teatroegy.com">info@teatroegy.com</a></div><div class="foot__col"><h4>{m['foot_social']}</h4><a href="https://www.facebook.com/TeatroEgyCom/" target="_blank" rel="noopener">Facebook</a><a href="https://www.instagram.com/teatroegy/" target="_blank" rel="noopener">Instagram</a><a href="https://m.me/108740528481074" target="_blank" rel="noopener">Messenger</a></div></div><div class="foot__end"><p>© <span data-year>2026</span> TEATRO — {m['rights']}.</p><p class="tag"><a href="{p}kit.html" style="color:var(--muted)">{m['owner']}</a> &nbsp;✦&nbsp; Enjoy the golden vibes</p></div></div></footer><div class="float"><a class="wa" href="{WA}?text={WA_TEXT[m['lang']].replace(' ', '%20')}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_ICON}</a><a class="book" href="reserve.html">{m['book_short']}</a></div><div class="lightbox" id="lightbox" role="dialog" aria-modal="true" hidden><button type="button" class="lightbox__x" aria-label="{m['close']}">✕</button><figure><img src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7" alt=""><figcaption></figcaption></figure></div>
<script src="{p}assets/js/app.js" defer></script>
<script src="{p}assets/js/menu.js" defer></script>
</body>
</html>
'''


def build(m):
    panels = "\n\n    ".join(panel(m, s, i) for i, s in enumerate(MENU))
    first_id = MENU[0]["id"]
    return f'''{head(m)}
{header(m)}

<main id="main">

  <section class="mp-hero">
    <div class="shell">
      <p class="kicker">{m['kicker']}</p>
      <h1 class="h1">{m['h1']}</h1>
      <p class="lead">{m['lead']}</p>
      <div class="mp-hero__cta">
        <a class="btn btn--light" href="reserve.html">{m['cta_book']}</a>
        <a class="btn btn--outline" href="#panel-{first_id}" data-jump>{m['jump']}</a>
      </div>
    </div>
  </section>

  <noscript><style>.mp-bar{{display:none}}.mp-panel[hidden]{{display:block !important}}</style></noscript>

  <div class="mp-bar">
    <div class="shell mp-bar__in">
      <div class="mpt-wrap" role="tablist" aria-label="{m['tabs_label']}">
        {tabs(m)}
      </div>
      <label class="mp-search">
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15.5 14h-.79l-.28-.27a6.5 6.5 0 1 0-.7.7l.27.28v.79l5 4.99L20.49 19zm-6 0A4.5 4.5 0 1 1 14 9.5 4.5 4.5 0 0 1 9.5 14z"/></svg>
        <input type="search" id="menuSearch" placeholder="{m['search_ph']}" aria-label="{m['search_label']}" autocomplete="off">
      </label>
    </div>
  </div>

  <div class="shell mp-body">

    {panels}

    <div class="mp-empty" id="menuEmpty" hidden>
      <b>{m['no_results']}</b>
      <p>{m['no_results_h']}</p>
    </div>
  </div>

  <section class="mp-order">
    <div class="shell mp-order__in">
      <div><h2>{m['order_h']}</h2><p>{m['order_p']}</p></div>
      <div class="mp-order__cta">
        <a class="btn btn--light" href="{WA}?text={WA_ASK[m['lang']].replace(' ', '%20')}" target="_blank" rel="noopener">{m['order_wa']}</a>
        <a class="btn btn--outline" href="tel:+201070555706" dir="ltr">{PHONE}</a>
        <a class="btn btn--outline" href="reserve.html">{m['order_book']}</a>
      </div>
    </div>
  </section>

  <section class="quote">
    <div class="shell" data-reveal>
      <picture><source srcset="{m['prefix']}assets/img/brand/monogram.webp" type="image/webp"><img src="{m['prefix']}assets/img/brand/monogram.png" alt="" aria-hidden="true" width="40" height="54" loading="lazy"></picture>
      <blockquote>{m['quote']}</blockquote>
      <cite>{m['cite']}</cite>
    </div>
  </section>

</main>

{footer(m)}'''


if __name__ == "__main__":
    root = pathlib.Path(__file__).resolve().parent.parent
    (root / "menu.html").write_text(build(META["ar"]), encoding="utf-8")
    (root / "en" / "menu.html").write_text(build(META["en"]), encoding="utf-8")
    print("menu.html + en/menu.html rebuilt from one source")
