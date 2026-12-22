#!/usr/bin/env python3
"""Build Ali Fathy's portfolio: hub + one page per project."""
import os, html

OUT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://alifathy20071010-eng.github.io"

def sp(en, ar, tag="span", cls=None):
    c = f' class="{cls}"' if cls else ""
    return f'<{tag}{c}><span lang="en">{en}</span><span lang="ar">{ar}</span></{tag}>'

def img(name, alt, cls="", sizes="100vw", eager=False, ratio=None):
    base = f"assets/shots/{name}"
    load = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{base}-1600.jpg" srcset="{base}-800.jpg 800w, {base}-1600.jpg 1600w" '
            f'sizes="{sizes}" alt="{html.escape(alt)}" {load} decoding="async"{cls}>')

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' fill='%230b0a09'/%3E%3Ctext x='32' y='43' "
           "font-family='Georgia,serif' font-size='26' fill='%23c9704a' text-anchor='middle'%3EAF%3C/text%3E%3C/svg%3E")

def head(title_en, title_ar, desc_en, desc_ar, og_image, css_prefix=""):
    title_en = title_en.replace("&amp;", "&")
    title_ar = title_ar.replace("&amp;", "&")
    desc_en = desc_en.replace("&amp;", "&")
    desc_ar = desc_ar.replace("&amp;", "&")
    return f"""<!doctype html>
<html lang="en" dir="ltr" data-title-en="{html.escape(title_en)}" data-title-ar="{html.escape(title_ar)}"
      data-desc-en="{html.escape(desc_en)}" data-desc-ar="{html.escape(desc_ar)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title_en)}</title>
<meta name="description" content="{html.escape(desc_en)}">
<meta name="theme-color" content="#0b0a09">
<meta property="og:title" content="{html.escape(title_en)}">
<meta property="og:description" content="{html.escape(desc_en)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE}/{og_image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{css_prefix}assets/css/site.css">
</head>
<body>
<div id="progress"></div>
"""

def header(active=None, prefix=""):
    items = [("index.html#work", "Work", "الأعمال", "work"),
             ("index.html#about", "About", "عني", "about")]
    parts = []
    for href, en, ar, key in items:
        cls = ' class="here"' if active == key else ''
        parts.append('<a href="' + prefix + href + '"' + cls + '>' + sp(en, ar) + '</a>')
    nav = "".join(parts)
    return f"""<header class="site-header">
  <div class="wrap header-in">
    <a class="brand" href="{prefix}index.html" aria-label="Ali Fathy — home">
      <span class="mono">AF</span><span class="name">Ali Fathy</span>
    </a>
    <nav class="nav">
      {nav}
      <button class="lang-btn" id="lang" type="button" aria-label="Switch to Arabic">العربية</button>
    </nav>
  </div>
</header>
"""

def footer(prefix=""):
    return f"""
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-cta reveal">
      <h2>{sp("Have a shop to build?", "عندك متجر عايز تبنيه؟")}</h2>
      <a class="mail" href="mailto:alifathy20071010@gmail.com">
        alifathy20071010@gmail.com <span class="arw">→</span>
      </a>
    </div>
    <div class="foot-note">
      <p>{sp(
        "The three storefronts are working demos: browsing, cart and checkout all run in the browser, and no real orders are placed.",
        "المتاجر التلاتة نماذج شغالة: التصفح والسلة والدفع كله بيشتغل في المتصفح، ومفيش طلبات حقيقية بتتعمل.")}</p>
      <div class="foot-links">
        <span>Ali Fathy · <span id="year">2026</span></span>
      </div>
    </div>
  </div>
</footer>
<script src="{prefix}assets/js/site.js"></script>
</body>
</html>
"""

# ---------------------------------------------------------------- project data
PROJECTS = [
    dict(
        slug="forma", num="01", name="FORMA", accent="rgba(201,170,120,.22)",
        type_en="Storefront · Prints &amp; objects", type_ar="متجر · مطبوعات وخزف",
        card_en="An editorial store for framed prints and studio ceramics: product pages, cart drawer and checkout, in a warm print-catalogue look.",
        card_ar="متجر بأسلوب تحريري للمطبوعات المؤطرة والخزف: صفحات منتجات، سلة منسدلة، ودفع — بروح كتالوج مطبوع دافئ.",
        lede_en="An editorial storefront for a small design studio: limited-edition framed prints, hand-thrown ceramics and studio wear, built to read like a printed catalogue that happens to be shoppable.",
        lede_ar="متجر بأسلوب تحريري لاستوديو تصميم صغير: مطبوعات محدودة الإصدار، خزف مصنوع على الدولاب، وملابس من الورشة — مصمم ليُقرأ ككتالوج مطبوع، لكنه قابل للشراء.",
        meta=[("Year", "2026", "السنة", "٢٠٢٦"),
              ("Type", "Storefront", "النوع", "متجر"),
              ("Scope", "Design &amp; build", "النطاق", "تصميم وتنفيذ"),
              ("Pieces", "9 products", "المنتجات", "٩ منتجات")],
        what_en="FORMA sells Volume 04 — Clay &amp; Light: four prints, three ceramics and two pieces of studio wear, every one photographed in a real room. The brief was a shop that keeps the hush of a print catalogue: wide margins, small type, one serif, and nothing that shouts.",
        what_ar="فورما تبيع الإصدار الرابع — طين وضوء: أربع مطبوعات، ثلاث قطع خزف، وقطعتا ملابس من الورشة، كل واحدة مصوّرة في غرفة حقيقية. الفكرة كانت متجر يحافظ على هدوء الكتالوج المطبوع: هوامش واسعة، خط صغير، سيريف واحد، ومفيش حاجة بتزعّق.",
        built_en=[
            ("01", "Nine products across Prints, Objects and Wear, with category pages that count what is inside each one."),
            ("02", "Product pages with size and framing options on every print; the choice, the price and the framing note all carry into the cart."),
            ("03", "A cart drawer with quantity, removal and a free-shipping meter that counts down from $150."),
            ("04", "A checkout flow that states the demo plainly: taxes and shipping calculated, nothing charged."),
            ("05", "Studio, process, framing guide, shipping, returns and FAQ pages, so the brand reads as a real studio and not a template."),
        ],
        built_ar=[
            ("٠١", "تسع منتجات موزعة على مطبوعات وخزف وملابس، وصفحات أقسام بتعدّ اللي جواها."),
            ("٠٢", "صفحات منتجات فيها اختيار المقاس والتأطير لكل مطبوعة، والاختيار والسعر وملاحظة التأطير كلهم بينتقلوا للسلة."),
            ("٠٣", "سلة منسدلة فيها الكمية والحذف وشريط شحن مجاني بيعدّ تنازلي من ١٥٠ دولار."),
            ("٠٤", "خطوة دفع بتقول بصراحة إن ده نموذج: الضرائب والشحن بيتحسبوا، ومفيش أي مبلغ بيتخصم."),
            ("٠٥", "صفحات الاستوديو والعملية ودليل التأطير والشحن والاسترجاع والأسئلة الشائعة، عشان البراند يبان استوديو حقيقي مش قالب."),
        ],
        shots=[
            ("forma-shop", "FORMA — the shop grid", "شبكة المتجر", "The shop: nine pieces, filtered by Prints, Objects and Wear.", "المتجر: تسع قطع، مقسّمة على مطبوعات وخزف وملابس."),
            ("forma-product", "FORMA — product page", "صفحة المنتج", "A product page: the print, the edition note, size and framing, add to cart.", "صفحة منتج: المطبوعة، ملاحظة الإصدار، المقاس والتأطير، والإضافة للسلة."),
        ],
        cart=("forma-cart", "The cart drawer after adding a print: quantity, free-shipping meter, checkout.",
              "السلة بعد إضافة مطبوعة: الكمية، شريط الشحن المجاني، والدفع."),
        mobile=("forma-mobile", "FORMA at 390px", "فورما على الموبايل"),
        alt_hero="FORMA storefront homepage",
        cta_en="It is live and it works: open it, add a print to the cart, and take it to checkout. No account, no card, nothing charged.",
        cta_ar="الموقع شغال: افتحه، ضيف مطبوعة للسلة، وكمّل لحد الدفع. من غير حساب ولا كارت، ومفيش أي مبلغ بيتخصم.",
    ),
    dict(
        slug="offcut", num="02", name="OFFCUT", accent="rgba(180,220,60,.16)",
        type_en="Storefront · Streetwear", type_ar="متجر · ملابس شارع",
        card_en="Small-batch streetwear with size and colour variants, a drop banner, and a bag that keeps what you put in it.",
        card_ar="ملابس شارع بإنتاج محدود، بمقاسات وألوان، وبانر دروب، وسلة بتحتفظ باللي حطيته فيها.",
        lede_en="A small-batch streetwear label: eight pieces of heavy fleece, rigid denim and outerwear, cut in Portugal and Japan. Dark, fast, and built around a single drop.",
        lede_ar="براند ملابس بإنتاج محدود: ثماني قطع من الفليس الثقيل والدنيم الصلب والجاكيتات، مخيطة في البرتغال واليابان. غامق وسريع ومبني حول دروب واحد.",
        meta=[("Year", "2026", "السنة", "٢٠٢٦"),
              ("Type", "Storefront", "النوع", "متجر"),
              ("Scope", "Design &amp; build", "النطاق", "تصميم وتنفيذ"),
              ("Pieces", "8 products", "المنتجات", "٨ منتجات")],
        what_en="OFFCUT does not sell a catalogue, it sells Drop 01: eight pieces from a $38 merino beanie to a $185 field jacket, with a lookbook beside the shop. The design had to feel like a label that drops and sells out, not a department store.",
        what_ar="أوفكت مابتبيعش كتالوج، بتبيع دروب ٠١: ثماني قطع من بونيه ميرينو بـ٣٨ دولار لجاكيت فيلد بـ١٨٥ دولار، وجنبها لوك بوك. التصميم لازم يحسّسك إنه براند بينزّل ويخلص، مش متجر كبير.",
        built_en=[
            ("01", "Eight products across Tops, Bottoms, Outerwear and Accessories, with a lookbook page beside the shop."),
            ("02", "Size and colour variants on every product, chosen before add to bag, with the sold-out state handled."),
            ("03", "A bag that keeps its contents between visits, so a piece picked on a phone is still there on a laptop."),
            ("04", "Free-shipping meter against the $200 threshold, quantity control, removal, and a checkout that says the demo out loud."),
            ("05", "Sizing, shipping, returns and contact pages, plus the drop banner that carries the whole look."),
        ],
        built_ar=[
            ("٠١", "ثماني منتجات موزعة على توبات وبناطيل وجاكيتات وإكسسوارات، وجنبها صفحة لوك بوك."),
            ("٠٢", "مقاسات وألوان لكل منتج، بتتحدد قبل الإضافة للسلة، وحالة \"خلص\" متعاملة صح."),
            ("٠٣", "سلة بتحتفظ باللي فيها بين الزيارات، فالقطعة اللي اخترتها على الموبايل بتلاقيها على اللابتوب."),
            ("٠٤", "شريط شحن مجاني على حد ٢٠٠ دولار، وتحكم في الكمية والحذف، ودفع بيقول إنه نموذج بصراحة."),
            ("٠٥", "صفحات مقاسات وشحن واسترجاع وتواصل، وبانر الدروب اللي شايل شكل البراند كله."),
        ],
        shots=[
            ("offcut-shop", "OFFCUT — all pieces", "كل القطع", "The shop: eight pieces, numbered 01 to 08, each with its fabric and price.", "المتجر: ثماني قطع مرقّمة من ٠١ لـ٠٨، وكل واحدة بقماشها وسعرها."),
            ("offcut-product", "OFFCUT — product page", "صفحة المنتج", "A product page: size and colour first, then the fabric notes and the bag.", "صفحة منتج: المقاس واللون الأول، وبعدها تفاصيل القماش والسلة."),
        ],
        cart=("offcut-cart", "The bag with a heavy hoodie in it: size, colour, subtotal, demo notice.",
              "السلة وفيها هودي ثقيل: المقاس واللون والإجمالي وتنبيه النموذج."),
        mobile=("offcut-mobile", "OFFCUT at 390px", "أوفكت على الموبايل"),
        alt_hero="OFFCUT storefront homepage",
        cta_en="It is live: open it, pick a size, and take a piece to the bag and through checkout. No account, no card, nothing charged.",
        cta_ar="الموقع شغال: افتحه، اختار مقاس، وكمّل القطعة لحد السلة والدفع. من غير حساب ولا كارت، ومفيش أي مبلغ بيتخصم.",
    ),
    dict(
        slug="tolerance", num="03", name="TOLERANCE", accent="rgba(200,90,50,.20)",
        type_en="Storefront · Precision tools", type_ar="متجر · عدد دقيقة",
        card_en="A hand-tool catalogue built like a datasheet: SKUs, spec tables, and variant pricing on every product page.",
        card_ar="كتالوج عدد يدوية مبني زي ورقة مواصفات: أكواد، جداول مواصفات، وتسعير للمتغيرات في كل صفحة منتج.",
        lede_en="A precision hand-tool catalogue built like a datasheet: Sheffield-made planes, chisels, squares and calipers, each checked against granite and guaranteed for ten years.",
        lede_ar="كتالوج عدد يدوية دقيقة مبني زي ورقة مواصفات: مساحج وأزاميل وزوايا وقدد رقمية من شيفيلد، كل واحدة متأكَّدة على جرانيت ومضمونة عشر سنين.",
        meta=[("Year", "2026", "السنة", "٢٠٢٦"),
              ("Type", "Storefront", "النوع", "متجر"),
              ("Scope", "Design &amp; build", "النطاق", "تصميم وتنفيذ"),
              ("Items", "8 products", "المنتجات", "٨ منتجات")],
        what_en="TOLERANCE sells eight tools the way a 1970 workshop manual would list them: a figure number, a SKU, a tolerance, and where it was made. The design leans on rules, small caps and measured spacing instead of photography tricks.",
        what_ar="توليرانس بتبيع ثماني عدد بالطريقة اللي كان دليل ورشة في السبعينات بيكتب بيها: رقم شكل، كود، تفاوت، ومكان الصناعة. التصميم معتمد على الخطوط والحروف الصغيرة والمسافات المحسوبة، مش على حيل التصوير.",
        built_en=[
            ("01", "Eight items across Hand tools, Measuring and Workshop, laid out as FIG. 01 to FIG. 08 in one catalogue."),
            ("02", "Product pages that put the datasheet first: tolerance, material, made in, SKU and guarantee, above the buy controls."),
            ("03", "Variant pricing per item — steel and handle options — with the selection carried into the cart."),
            ("04", "A cart with a free-delivery threshold and a checkout that names itself a demo."),
            ("05", "Workshop notes, guarantee, sharpening, delivery, returns and trade-enquiry pages."),
        ],
        built_ar=[
            ("٠١", "ثماني عدد موزعة على عدد يدوية وقياس وورشة، مرتّبة من شكل ٠١ لشكل ٠٨ في كتالوج واحد."),
            ("٠٢", "صفحات منتجات بتحط ورقة المواصفات الأول: التفاوت، الخامة، بلد الصنع، الكود، والضمان — قبل أزرار الشراء."),
            ("٠٣", "تسعير للمتغيرات لكل قطعة — الصلب والمقبض — والاختيار بينتقل للسلة."),
            ("٠٤", "سلة بحد شحن مجاني، ودفع بيقول عن نفسه إنه نموذج."),
            ("٠٥", "صفحات ملاحظات الورشة والضمان والسن والتوصيل والاسترجاع واستفسارات التجار."),
        ],
        shots=[
            ("tolerance-shop", "TOLERANCE — the catalogue", "الكتالوج", "The catalogue: eight figures, each with its SKU and price.", "الكتالوج: ثمانية أشكال، وكل واحد بكوده وسعره."),
            ("tolerance-product", "TOLERANCE — product page", "صفحة المنتج", "A product page: the datasheet, the variants, then the cart.", "صفحة منتج: ورقة المواصفات، المتغيرات، وبعدها السلة."),
        ],
        cart=("tolerance-cart", "The cart with a bench plane in it: variant, subtotal, free delivery applied.",
              "السلة وفيها مسحج: المتغير والإجمالي والشحن المجاني مطبّق."),
        mobile=("tolerance-mobile", "TOLERANCE at 390px", "توليرانس على الموبايل"),
        alt_hero="TOLERANCE storefront homepage",
        cta_en="It is live: open the catalogue, read a datasheet, and take a tool through the cart and checkout. Nothing is charged.",
        cta_ar="الموقع شغال: افتح الكتالوج، اقرا ورقة مواصفات، وكمّل أداة لحد السلة والدفع. مفيش أي مبلغ بيتخصم.",
    ),
    dict(
        slug="extensions", num="04", name="Extensions Gallery", accent="rgba(220,150,70,.18)",
        type_en="Browser tools · 50 extensions", type_ar="أدوات متصفح · ٥٠ إكستنشن",
        card_en="Fifty Chrome extensions in one browsable gallery, each with its own page, real screenshots and install steps.",
        card_ar="خمسين إكستنشن كروم في معرض واحد، وكل واحد بصفحة خاصة وصور حقيقية وخطوات تركيب.",
        lede_en="Fifty Chrome extensions in one gallery: each with its own page, real screenshots of the interface, and the steps to install it.",
        lede_ar="خمسين إكستنشن كروم في معرض واحد: كل واحد بصفحة خاصة، وصور حقيقية من واجهته، وخطوات تركيب.",
        meta=[("Year", "2026", "السنة", "٢٠٢٦"),
              ("Type", "Browser tools", "النوع", "أدوات متصفح"),
              ("Scope", "Design &amp; build", "النطاق", "تصميم وتنفيذ"),
              ("Extensions", "50", "الإكستنشنز", "٥٠")],
        what_en="Fifty tools built for the browser — ad blocking, asset grabbing, page-to-API, workflow building, focus, downloads, translation, quizzes. The gallery is the index: one card per extension, one page per extension, and an install guide that works for someone who has never loaded an unpacked extension.",
        what_ar="خمسين أداة مبنية للمتصفح — حجب إعلانات، سحب أصول، تحويل صفحة لـAPI، بناء وورك فلوز، تركيز، تحميلات، ترجمة، وكويزات. المعرض هو الفهرس: كارت لكل إكستنشن، وصفحة لكل واحد، ودليل تركيب ينفع لواحد عمره ما ركّب إكستنشن يدوي.",
        built_en=[
            ("01", "An index of fifty extensions, one card each: name, what it does, and a screenshot from the extension's own interface."),
            ("02", "A page per extension with the full set of screenshots, the description and the install steps."),
            ("03", "A standalone install guide for loading an unpacked extension in Chrome, written for a first-timer."),
            ("04", "Arabic first with an English toggle, dark UI, laid out to be read on a phone."),
            ("05", "The whole gallery is static files — no build step, no server, fifty pages that just load."),
        ],
        built_ar=[
            ("٠١", "فهرس بخمسين إكستنشن، كارت لكل واحد: الاسم، وبيعمل إيه، وصورة من واجهة الإكستنشن نفسه."),
            ("٠٢", "صفحة لكل إكستنشن فيها كل الصور والوصف وخطوات التركيب."),
            ("٠٣", "دليل تركيب مستقل لتحميل إكستنشن غير مضغوط في كروم، مكتوب لواحد بيجرّب لأول مرة."),
            ("٠٤", "عربي أساسي مع زرار إنجليزي، واجهة غامقة، ومتظبط يتقرأ على الموبايل."),
            ("٠٥", "المعرض كله ملفات ثابتة — مفيش build ولا سيرفر، خمسين صفحة بتفتح على طول."),
        ],
        shots=[
            ("extensions-grid", "Extensions gallery — the index", "فهرس المعرض", "The index: fifty cards, each with a screenshot from the extension itself.", "الفهرس: خمسين كارت، وكل واحد بصورة من الإكستنشن نفسه."),
            ("extensions-detail", "Extensions gallery — one extension", "صفحة إكستنشن", "One extension's page: what it does, screenshots, and how to install it.", "صفحة إكستنشن: بيعمل إيه، الصور، وإزاي تركّبه."),
        ],
        cart=("extensions-install", "The install guide: loading an unpacked extension in Chrome, step by step.",
              "دليل التركيب: تحميل إكستنشن غير مضغوط في كروم، خطوة بخطوة."),
        mobile=("extensions-mobile", "The gallery at 390px", "المعرض على الموبايل"),
        alt_hero="Extensions gallery homepage",
        cta_en="It is live: open the gallery, pick an extension, and follow the install steps on its page. All fifty are built and working.",
        cta_ar="المعرض شغال: افتحه، اختار إكستنشن، وامشي على خطوات التركيب اللي في صفحته. الخمسين كلهم مبنيين وشغالين.",
    ),
]

LIVE = {
    "forma": "https://alifathy20071010-eng.github.io/forma-store/",
    "offcut": "https://alifathy20071010-eng.github.io/offcut-store/",
    "tolerance": "https://alifathy20071010-eng.github.io/tolerance-store/",
    "extensions": "https://alifathy20071010-eng.github.io/extensions-gallery/",
}

# ---------------------------------------------------------------------- pages
def build_hub():
    cards = []
    for i, p in enumerate(PROJECTS):
        flip = " flip" if i % 2 else ""
        cards.append(f"""
<article class="project{flip}">
  <a class="p-media reveal" href="{p['slug']}.html" aria-label="{html.escape(p['name'])}">
    {img(p['shots'][0][0] if False else p['slug'] + '-hero', p['alt_hero'], sizes="(max-width:900px) 100vw, 58vw")}
  </a>
  <div class="p-body reveal" style="--d:120ms">
    <div class="p-index"><b>{p['num']}</b><span class="type">{sp(p['type_en'], p['type_ar'])}</span></div>
    <h3 class="p-title">{p['name']}</h3>
    <p class="p-desc">{sp(p['card_en'], p['card_ar'])}</p>
    <ul class="tags">{''.join('<li>' + sp(en, ar) + '</li>' for en, ar in TAGS[p['slug']])}</ul>
    <div class="p-actions">
      <a class="btn" href="{p['slug']}.html">{sp('View project', 'شوف المشروع')} <span class="arw">→</span></a>
      <a class="ghost" href="{LIVE[p['slug']]}" target="_blank" rel="noopener">{sp('Live site', 'الموقع المباشر')} <span class="arw">↗</span></a>
    </div>
  </div>
</article>""")

    marquee_items = ["FORMA", "OFFCUT", "TOLERANCE", "50 EXTENSIONS", "STOREFRONT DESIGN",
                     "FRONT-END BUILD", "CART &amp; CHECKOUT", "ARABIC / ENGLISH"]
    mq = "".join(f"<span>{x}</span>" for x in marquee_items)
    marquee = f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{mq}{mq}</div></div>'

    hero_words = ["I", "build", "<em>online stores</em>", "and", "browser", "tools."]
    words = "".join(f'<span class="word" style="--i:{n}">{w}</span>' for n, w in enumerate(hero_words))
    hero_ar = '<span class="word" style="--i:0">أبني <em>متاجر إلكترونية</em> وأدوات للمتصفح.</span>'

    idx_items = []
    for pr in PROJECTS:
        idx_items.append(
            '<li><a href="' + pr['slug'] + '.html"><b>' + pr['num'] + '</b><span>' + pr['name'] + '</span>'
            '<i>' + sp(pr['type_en'], pr['type_ar']) + '</i></a></li>')
    hero_index = '<ol class="hero-index">' + "".join(idx_items) + '</ol>'

    doc = head(
        "Ali Fathy — online stores &amp; browser tools",
        "علي فتحي — متاجر إلكترونية وأدوات للمتصفح",
        "Ali Fathy designs and builds online stores and browser tools: three storefronts with their own brands, and a gallery of fifty Chrome extensions.",
        "علي فتحي بيصمم ويبني متاجر إلكترونية وأدوات للمتصفح: ثلاثة متاجر بهويات مختلفة، ومعرض فيه خمسين إكستنشن كروم.",
        "assets/shots/forma-hero-1600.jpg",
    ) + header() + f"""
<main>
<section class="hero">
  <div class="hero-glow" aria-hidden="true"><i></i><i></i></div>
  <div class="wrap hero-in">
    <div class="hero-top">
      <p class="eyebrow">{sp('Portfolio — selected work, 2026', 'بورتفوليو — أعمال مختارة، ٢٠٢٦')}</p>
      <p class="eyebrow">{sp('Egypt · available for work', 'مصر · متاح للعمل')}</p>
    </div>
    <h1><span lang="en">{words}</span><span lang="ar">{hero_ar}</span></h1>
    {hero_index}
    <div class="hero-foot">
      <p class="hero-lead">{sp(
        "Three storefronts, each with its own brand and design language, and a gallery of fifty Chrome extensions. Designed and built end to end: product pages, carts, checkout, and the tools around them.",
        "ثلاثة متاجر، كل واحد بهوية ولغة تصميم مختلفة، ومعرض فيه خمسين إكستنشن كروم. تصميم وتنفيذ من الأول للآخر: صفحات المنتجات، السلة، الدفع، والأدوات اللي حواليها.")}</p>
      <div class="hero-cta">
        <a class="btn solid" href="#work">{sp('See the work', 'شوف الأعمال')} <span class="arw">↓</span></a>
        <a class="btn" href="{LIVE['forma']}" target="_blank" rel="noopener">{sp('Open a store', 'افتح متجر')} <span class="arw">↗</span></a>
      </div>
    </div>
  </div>
  <div class="scroll-cue" aria-hidden="true"><i></i>{sp('Scroll', 'انزل')}</div>
</section>

{marquee}

<section class="section" id="work">
  <div class="wrap">
    <div class="section-head">
      <h2>{sp('Selected work', 'أعمال مختارة')}</h2>
      <span class="count">{sp('04 projects · 2026', '٠٤ مشاريع · ٢٠٢٦')}</span>
    </div>
    <div class="work">{''.join(cards)}</div>
  </div>
</section>

<section class="section about" id="about">
  <div class="wrap about-grid">
    <div class="reveal">
      <p class="eyebrow" style="margin-block-end:18px">{sp('About', 'عني')}</p>
      <h2>{sp('Design and build, in one pair of hands.', 'تصميم وتنفيذ بإيد واحدة.')}</h2>
    </div>
    <div class="reveal" style="--d:120ms">
      <p>{sp(
        "I'm Ali Fathy, based in Egypt. I design and build storefronts: the brand, the product pages, the cart, and the small details that make a shop feel real — the shipping meter, the size picker, the framing note.",
        "أنا علي فتحي، من مصر. بصمم وأبني متاجر: البراند، صفحات المنتجات، السلة، والتفاصيل الصغيرة اللي بتخلّي المتجر حاسس إنه حقيقي — شريط الشحن، اختيار المقاس، وملاحظة التأطير.")}</p>
      <p>{sp(
        "The four projects here are working demos, not client work. I built them to show what a store looks like when the design and the code come from the same place.",
        "المشاريع الأربعة هنا نماذج شغالة، مش شغل عملاء. عملتها عشان أورّي شكل المتجر لما التصميم والكود يطلعوا من نفس المكان.")}</p>
      <ul class="skills">
        <li><span>{sp('Storefront design', 'تصميم متاجر')}</span><span>{sp('Brand · layout', 'هوية · تخطيط')}</span></li>
        <li><span>{sp('Front-end build', 'تنفيذ الفرونت')}</span><span>{sp('HTML · CSS · JS', 'HTML · CSS · JS')}</span></li>
        <li><span>{sp('Cart &amp; checkout', 'السلة والدفع')}</span><span>{sp('Variants · flows', 'متغيرات · مسارات')}</span></li>
        <li><span>{sp('Arabic &amp; English UI', 'واجهات عربي وإنجليزي')}</span><span>{sp('RTL · bilingual', 'RTL · لغتين')}</span></li>
        <li><span>{sp('Browser extensions', 'إكستنشنز للمتصفح')}</span><span>{sp('50 shipped', '٥٠ أداة')}</span></li>
      </ul>
    </div>
  </div>
</section>
</main>
""" + footer()

    return doc


TAGS = {
    "forma": [("Editorial", "تحريري"), ("Prints &amp; ceramics", "مطبوعات وخزف"),
              ("Cart drawer", "سلة منسدلة"), ("Checkout", "الدفع")],
    "offcut": [("Streetwear", "ملابس شارع"), ("Variants", "مقاسات وألوان"),
               ("Lookbook", "لوك بوك"), ("Persistent bag", "سلة محفوظة")],
    "tolerance": [("Datasheet UI", "واجهة ورقة بيانات"), ("Spec tables", "جداول مواصفات"),
                  ("Variant pricing", "تسعير المتغيرات"), ("Cart", "سلة")],
    "extensions": [("50 extensions", "٥٠ إكستنشن"), ("Gallery", "معرض"),
                   ("Install guide", "دليل تركيب"), ("Arabic / English", "عربي / إنجليزي")],
}


def build_project(p, nxt):
    meta = "".join(
        f'<div><dt>{sp(en, ar)}</dt><dd><span lang="en">{ven}</span><span lang="ar">{var}</span></dd></div>'
        for en, ven, ar, var in p["meta"]
    )
    built = "".join(
        '<li><b><span lang="en">' + num_en + '</span><span lang="ar">' + num_ar + '</span></b>'
        '<span><span lang="en">' + t_en + '</span><span lang="ar">' + t_ar + '</span></span></li>'
        for (num_en, t_en), (num_ar, t_ar) in zip(p["built_en"], p["built_ar"])
    )
    g1, g2 = p["shots"]
    doc = head(
        f"{p['name']} — Ali Fathy",
        f"{p['name']} — علي فتحي",
        p["card_en"],
        p["card_ar"],
        f"assets/shots/{p['slug']}-hero-1600.jpg",
        css_prefix="",
    ) + header(active="work") + f"""
<main>
<section class="p-hero" style="--glow:{p['accent']}">
  <div class="wrap">
    <nav class="crumbs">
      <a href="index.html">{sp('All work', 'كل الأعمال')}</a><span class="dot"></span><span>{p['num']}</span>
    </nav>
    <h1>{p['name']}</h1>
    <p class="lede">{sp(p['lede_en'], p['lede_ar'])}</p>
    <dl class="meta">{meta}</dl>
  </div>
</section>

<div class="wrap">
  <figure class="shot hero-shot reveal" style="margin:0">
    <div class="frame d-only">{img(p['slug'] + '-hero', p['alt_hero'], sizes="(max-width:1240px) 100vw, 1240px", eager=True)}</div>
    <div class="phone m-only">{img(p['mobile'][0], p['mobile'][1], sizes="80vw")}</div>
  </figure>
</div>

<section class="wrap">
  <div class="detail">
    <div class="reveal">
      <p class="eyebrow" style="margin-block-end:14px">{sp('What it is', 'إيه هو')}</p>
      <p>{sp(p['what_en'], p['what_ar'])}</p>
    </div>
    <div class="reveal" style="--d:100ms">
      <p class="eyebrow" style="margin-block-end:14px">{sp('What I built', 'عملت إيه')}</p>
      <ul class="built">{built}</ul>
    </div>
  </div>
</section>

<section class="wrap">
  <div class="gallery two">
    <figure class="shot reveal">
      <div class="frame">{img(g1[0], g1[1], sizes="(max-width:820px) 100vw, 46vw")}</div>
      <figcaption>{sp(g1[3], g1[4])}</figcaption>
    </figure>
    <figure class="shot reveal" style="--d:120ms">
      <div class="frame">{img(g2[0], g2[1], sizes="(max-width:820px) 100vw, 46vw")}</div>
      <figcaption>{sp(g2[3], g2[4])}</figcaption>
    </figure>
  </div>
</section>

<section class="wrap">
  <div class="gallery two" style="border-block-start:0;padding-block-start:0">
    <figure class="shot reveal">
      <div class="frame">{img(p['cart'][0], p['cart'][1], sizes="(max-width:820px) 100vw, 46vw")}</div>
      <figcaption>{sp(p['cart'][1], p['cart'][2])}</figcaption>
    </figure>
    <div class="reveal phone-col" style="--d:120ms;align-self:center">
      <p class="eyebrow" style="margin-block-end:16px">{sp('On a phone', 'على الموبايل')}</p>
      <div class="gallery phones">
        <figure class="shot" style="margin:0">
          <div class="phone">{img(p['mobile'][0], p['mobile'][1], sizes="(max-width:820px) 45vw, 220px")}</div>
          <figcaption>{sp(p['mobile'][1], p['mobile'][2])}</figcaption>
        </figure>
      </div>
    </div>
  </div>
</section>

<section class="wrap">
  <div class="gallery" style="border-block-start:0;padding-block-start:0;text-align:center;justify-items:center">
    <p class="reveal" style="max-width:46ch;color:var(--ink-dim);margin:0">{sp(p['cta_en'], p['cta_ar'])}</p>
    <a class="btn solid reveal" style="--d:80ms" href="{LIVE[p['slug']]}" target="_blank" rel="noopener">
      {sp('Open the live site', 'افتح الموقع')} <span class="arw">↗</span>
    </a>
  </div>
</section>

<section class="wrap">
  <div class="next">
    <span class="nx-label">{sp('Next project', 'المشروع التالي')}</span>
    <a href="{nxt['slug']}.html">
      <span class="nx-title">{nxt['name']}</span><span class="arw">→</span>
    </a>
  </div>
</section>
</main>
""" + footer()
    return doc


def main():
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_hub())
    for i, p in enumerate(PROJECTS):
        nxt = PROJECTS[(i + 1) % len(PROJECTS)]
        with open(os.path.join(OUT, f"{p['slug']}.html"), "w", encoding="utf-8") as f:
            f.write(build_project(p, nxt))
    print("built", len(PROJECTS) + 1, "pages")


if __name__ == "__main__":
    main()
