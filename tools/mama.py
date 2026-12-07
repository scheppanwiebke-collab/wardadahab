# Mama/Baby pages laid out after mamasachen.de's structure (own texts, own links, own photos).
# Image slots are numbered; the same numbers appear in the photo request PDF
# (/mnt/project-files/website-bilder/mamasachen-uebernahme-und-bilder.pdf). Put a file path in SLOTS to replace a placeholder.
from urllib.parse import quote

IG = "https://www.instagram.com/hagatmamarena"
PIN = "https://www.pinterest.com/hagatmamarena"
WA = "https://whatsapp.com/channel/0029Vb8s5zn3LdQQKSrxIc1N"
BASE = "https://hagatmamarena.circway.com/"

SLOTS = {
 "01": ("Hero", "صورة 01: تفاصيل البيبي", "img/hero-basket.jpg"),
 "02": ("Kachel Deals", "صورة 02: Instagram على الموبايل", "img/mama-parcels.jpg"),
 "03": ("Kachel Codes", "صورة 03: Coupon graphic", "img/tile-codes.jpg"),
 "04": ("Kachel Guides", "صورة 04: Guides graphic", "img/tile-guides.jpg"),
 "05a": ("Wer steckt dahinter 1", "صورة 05: ماما رينا مع ابنها", "img/mama-beach.jpg"),
 "05b": ("Wer steckt dahinter 2", "صورة 05: ماما رينا", "img/mama-pregnant.jpg"),
 "06": ("Newsletter", "صورة 06: وقت اللعب", "img/mama-stroller.jpg"),
 "07": ("Über mich Kopf", "صورة 07: ماما رينا وابنها", "img/mama-baby-bed.jpg"),
 "08": ("Über mich Pakete", "صورة 08: ماما رينا والطلبات", "img/mama-parcels.jpg"),
 "09": ("Ratgeber Titel", "صورة 09: Flatlay", None),
 "11": ("Unterseiten Kopf", "صورة 11", None),
}


def slot(n, ratio="4/3", cls=""):
    where, label, src = SLOTS[n]
    if src:
        return f'<img class="ph {cls}" style="aspect-ratio:{ratio}" src="{src}" alt="" loading="lazy">'
    return f'<span class="ph slot {cls}" style="aspect-ratio:{ratio}" role="img" aria-label="{label}"><span>{label}</span></span>'


GIMG = {'hospital-bag': 'guide-hospital', 'baby-care': 'guide-babycare', 'first-foods': 'guide-firstfoods', 'nursery-start': 'guide-nursery', 'travel-toddler': 'guide-travel', 'bath-time': 'guide-bath'}


def gimg(g, ratio):
    k = g["file"].replace(".html", "")
    return f'<img class="ph" style="aspect-ratio:{ratio}" src="img/{GIMG[k]}.jpg" alt="" loading="lazy">' if k in GIMG else slot("09", ratio)


def bg(n):
    src = SLOTS[n][2]
    return f"background-image:url({src})" if src else ""


MAMA_CSS = """
/* Layout after mamasachen.de: pink bands, white rounded cards, plum pill buttons, photo heroes with a rounded pink panel */
:root{--pink:#BCC8A8;--plum:#4F6B45;--blush:#EFE8D8;--plum-ink:#2C3D27;--gold:#C9A44C}
body{font-family:"DM Sans","Readex Pro","IBM Plex Sans Arabic",Tahoma,sans-serif;font-size:16px;line-height:1.75;background:#fff;color:#1F2420}
h1,h2,h3,h4{font-family:"Lexend","Readex Pro",Tahoma,sans-serif;font-weight:500}
a{color:var(--plum)}
.top{background:var(--pink);color:var(--plum-ink);position:sticky;top:0;z-index:5}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-block:16px;flex-wrap:nowrap}
.logo{display:flex;flex-direction:column;line-height:1;text-decoration:none;color:var(--plum-ink)}
.logo b{font-family:"Readex Pro",sans-serif;font-weight:700;font-size:1.35rem}
.logo small{font-family:"Lexend",sans-serif;font-size:.72rem;letter-spacing:.14em;color:var(--plum)}
.pill{display:inline-block;white-space:nowrap;background:var(--plum);color:#fff!important;text-decoration:none;font-weight:600;border-radius:8px;padding:9px 18px;font-size:.92rem;border:0}
.pill:hover{filter:brightness(1.1)}
.menu{position:relative}
.menu summary{list-style:none;cursor:pointer;border:1.5px solid var(--plum-ink);border-radius:6px;width:40px;height:36px;display:grid;place-items:center;color:var(--plum-ink);font-size:1.2rem}
.menu summary::-webkit-details-marker{display:none}
.menu nav{position:absolute;inset-inline-end:0;top:46px;background:#fff;border-radius:14px;box-shadow:0 10px 30px rgba(44,61,39,.18);padding:10px;display:flex;flex-direction:column;min-width:230px}
.menu nav a{color:var(--plum-ink);text-decoration:none;padding:9px 12px;border-radius:8px}
.menu nav a:hover,.menu nav a[aria-current="page"]{background:var(--blush)}
.deskNav{display:none;gap:18px;white-space:nowrap;font-size:.9rem}
.deskNav a{color:var(--plum-ink);text-decoration:none;font-weight:500}
@media (min-width:1180px){.deskNav{display:flex}.menu{display:none}}
.top .logo{flex:0 0 auto}
.phero{position:relative;min-height:440px;background:#d8d3c4 center/cover no-repeat;display:flex;align-items:flex-end}
.phero>.slot{position:absolute;inset:0;align-items:flex-start;padding-top:40px;border-radius:0;border:0;aspect-ratio:auto!important;height:100%}
.phero .panel{position:relative;width:100%;background:rgba(79,107,69,.88);border-start-start-radius:0;border-start-end-radius:40px;color:#fff;padding:26px max(18px,calc((100% - 1040px)/2)) 30px}
.phero .panel small{font-size:.9rem}
.phero h1{font-size:clamp(1.8rem,5.5vw,2.8rem);color:#fff;margin:8px 0 10px;max-width:22ch}
.phero p{max-width:40em}
.phero .pill{margin-top:18px}
.band{background:var(--pink);padding-block:28px}
.band .wrap{display:flex;flex-direction:column;gap:26px}
.tile{background:#fff;border-radius:22px;text-align:center;padding:26px 22px 0;display:flex;flex-direction:column;align-items:center;gap:12px;overflow:hidden}
.tile h3{font-size:1.5rem}
.tile .arc{width:100%;border-radius:999px 999px 0 0;overflow:hidden;margin-top:12px;aspect-ratio:16/7}
.tile .arc .ph{height:100%;border-radius:0;border:0}
.tile .arc img[src*="tile-codes"]{object-position:center 62%}.tile .arc img[src*="tile-guides"]{object-position:center 38%}.tile .arc img[src*="parcels"]{object-position:center 30%}
.intro{padding-block:34px 4px;text-align:center}
.intro h2{font-size:clamp(1.5rem,4.5vw,2.1rem)}
.who{display:grid;grid-template-columns:1fr;gap:26px;padding-block:40px}
.circle{display:flex;gap:8px;justify-content:center}
.circle .ph{width:min(42%,190px);aspect-ratio:1/2!important;border:0}
.circle .ph:first-child{border-radius:999px 0 0 999px}
.circle .ph:last-child{border-radius:0 999px 999px 0}
.who small{font-size:.9rem}
.who h2{font-size:clamp(1.5rem,4.5vw,2.1rem);margin:8px 0 12px}
@media (min-width:860px){.who{grid-template-columns:1fr 1.2fr;align-items:center}.band .wrap{display:grid;grid-template-columns:repeat(3,1fr)}}
.news{position:relative;background:#cbc5b2 center/cover;padding:80px 18px 50px}
.news>.slot{position:absolute;inset:0;align-items:flex-start;padding-top:30px;border-radius:0;border:0;aspect-ratio:auto!important;height:100%}
.news .over{position:absolute;inset:auto 0 0 0;top:90px;background:rgba(79,107,69,.82);border-start-end-radius:40px}
.news .box{position:relative;max-width:380px;margin-inline:auto;background:rgba(246,241,230,.96);padding:22px;display:flex;flex-direction:column;gap:12px}
.news .box h2{font-size:1.6rem}
.news .box .pill{text-align:center}
.foot2{background:var(--pink);color:var(--plum-ink);text-align:center}
.foot2 .wrap{display:flex;flex-direction:column;gap:6px;padding-block:24px}
.foot2 a{color:var(--plum);text-decoration:none}
.foot2 .aff{background:#fff;color:#1F2420;padding:16px;font-size:.92rem}
.ph{display:block;width:100%;object-fit:cover}
.slot{background:repeating-linear-gradient(135deg,#F6F1E6 0 14px,#F1D0EA 14px 28px);color:var(--plum);display:flex;align-items:center;justify-content:center;text-align:center;border:1.5px dashed var(--plum);border-radius:18px;padding:10px;font-weight:600;font-size:.9rem}
.page{background:#FBF8F1}
.phero .pill,.news .pill[href*=instagram]{background:var(--gold)!important;color:#2C2205!important}
.band .tile h3,.band h2{color:var(--plum-ink)}
.sheet{background:#fff;border-radius:0 0 22px 22px;padding:28px 0 40px}
.sheet h1{font-family:"Lexend","Readex Pro",serif;color:var(--plum-ink);font-size:clamp(1.8rem,5vw,2.6rem);line-height:1.25}
.eyebrow{font-size:.78rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--plum-ink);margin:22px 0 10px}
.mchips{display:flex;flex-wrap:wrap;gap:10px}
.mchip{font:inherit;font-size:.95rem;background:#fff;border:1.5px solid var(--blush);color:#1F2420;border-radius:999px;padding:6px 16px;cursor:pointer}
.mchip[aria-pressed="true"]{background:var(--plum);border-color:var(--plum);color:#fff}
.subchips{display:flex;flex-wrap:wrap;gap:10px;border-top:1.5px dashed var(--blush);margin-top:14px;padding-top:14px}
.subchips[hidden]{display:none}
.subchips a{border:1.5px solid var(--blush);border-radius:999px;padding:6px 16px;text-decoration:none;color:#1F2420;font-size:.92rem}
.lists{background:#F6F1E6;border-radius:20px;padding:20px;margin-top:26px}
.lists h2{font-family:"Lexend","Readex Pro",serif;color:var(--plum-ink);font-size:1.35rem}
.lists p{font-size:.9rem;color:#5A5F55}
.lgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:12px;margin-top:14px}
.lgrid a{background:var(--blush);border-radius:14px;padding:14px;text-decoration:none;color:var(--plum-ink);display:flex;flex-direction:column;gap:14px;font-weight:600}
.lgrid a small{font-weight:400;font-size:.78rem}
.lgrid a[hidden]{display:none}
.cgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;margin-top:18px}
.coupon{background:#fff;box-shadow:0 2px 14px rgba(44,61,39,.1);display:flex;flex-direction:column;gap:10px;padding:0 0 18px;overflow:hidden}
.coupon .art{position:relative;aspect-ratio:16/10;background:var(--blush);display:grid;place-items:center;color:var(--plum);font-family:"Lexend","Readex Pro",sans-serif;font-size:1.4rem;font-weight:600}
.coupon .badge{position:absolute;top:14px;inset-inline-start:14px;background:#C9A44C;color:#2C2205;font-size:.85rem;font-weight:600;padding:2px 10px;border-radius:4px}
.coupon h3,.coupon p,.coupon details,.coupon .code,.coupon .pill{margin-inline:18px}
.coupon h3{font-size:1.1rem}
.coupon p{font-size:.92rem;color:#3a3a3a}
.coupon .code{border:2px dashed #E9C46A;background:#FFF3C4;text-align:center;font-weight:700;letter-spacing:.06em;padding:4px}
.coupon .pill{text-align:center;text-transform:uppercase;font-size:.82rem}
.glist{display:flex;flex-direction:column;gap:22px;margin-top:22px}
.gcard{background:#fff;box-shadow:0 2px 14px rgba(44,61,39,.1);padding:20px;display:flex;flex-direction:column;gap:12px}
.gcard h3{font-size:1.15rem}
.gcard p{font-size:.92rem}
.gcard .pill{align-self:flex-start}
@media (min-width:860px){.glist{display:grid;grid-template-columns:repeat(3,1fr)}}
.pbox{border:1px solid #eee;border-radius:12px;padding:18px;display:flex;flex-direction:column;gap:8px}
.pbox h3{font-size:1.1rem}
.pinit{border:2px solid var(--plum);border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:10px;align-items:flex-start}
.article .ph{border-radius:14px}
.sum{background:var(--blush)!important;color:var(--plum-ink)!important}.sum h2{color:var(--plum)!important}
.note{border-color:var(--blush)}
"""

MAMA_JS = """<script>(function(){var g=document.querySelector('.mchips');if(!g)return;
g.addEventListener('click',function(e){var c=e.target.closest('.mchip');if(!c)return;var on=c.getAttribute('aria-pressed')!=='true';
g.querySelectorAll('.mchip').forEach(function(x){x.setAttribute('aria-pressed','false')});var v=on?c.dataset.v:'all';if(on)c.setAttribute('aria-pressed','true');
document.querySelectorAll('.subchips').forEach(function(s){s.hidden=s.dataset.v!==v});
document.querySelectorAll('.lgrid a').forEach(function(a){a.hidden=v!=='all'&&a.dataset.v!==v});});})();</script>"""


def header_html(cur):
    items = [("index.html", "Home"), ("deals.html", "Amazon Deals"), ("codes.html", "Discount Codes"),
             ("guides.html", "Must Haves / Shopping Guides"), ("whatsapp.html", "WhatsApp Channel"), (IG, "Instagram"), (PIN, "Pinterest")]
    def a(h, t):
        ext = ' rel="noopener" target="_blank"' if h.startswith("http") else ""
        cur_attr = ' aria-current="page"' if h == cur else ""
        return f'<a href="{h}"{ext}{cur_attr} dir="ltr">{t}</a>'
    links = "".join(a(h, t) for h, t in items)
    return (f'<header class="top"><div class="wrap">'
            f'<a class="logo" href="index.html"><b>حاجات ماما رينا</b><small dir="ltr">HAGAT MAMA RENA</small></a>'
            f'<nav class="deskNav" aria-label="القائمة">{links}</nav>'
            f'<a class="pill" href="deals.html">Amazon Deals</a>'
            f'<details class="menu"><summary aria-label="القائمة">☰</summary><nav>{links}</nav></details>'
            f'</div></header>')


def footer_html():
    return ('<footer class="foot2"><div class="wrap">'
            '<a href="about.html">عن ماما رينا</a><a href="disclosure.html">الإفصاح عن العمولة</a><a href="privacy.html">سياسة الخصوصية</a><a href="contact.html">كلّميني</a>'
            f'<a href="{IG}" rel="noopener" target="_blank" dir="ltr">Instagram @hagatmamarena</a></div>'
            '<p class="aff">بصفتي شريكة في برنامج Amazon Associates، بكسب من عمليات الشراء المؤهلة. الأسعار والتوافر بيتغيّروا، والمرجع دايمًا صفحة المنتج على Amazon.eg.</p>'
            '<p class="aff" style="padding-top:0">© 2026 حاجات ماما رينا · Hagat Mama Rena · دهب، جنوب سينا</p></footer>')


def phero(kicker, title, text="", cta="", n="01"):
    return (f'<section class="phero" style="{bg(n)}">{"" if SLOTS[n][2] else slot(n)}<div class="panel">'
            f'<small>{kicker}</small><h1>{title}</h1>{f"<p>{text}</p>" if text else ""}{cta}</div></section>')


def build(page, amz, BRAND, DISCLOSURE_SHORT, UPDATED, OLD_GUIDES):
    def s(q):
        return amz("https://www.amazon.eg/s?k=" + quote(q))
    ext = 'rel="nofollow sponsored noopener" target="_blank"'
    DEALS = amz("https://www.amazon.eg/deals")
    note = f'<p class="note">{DISCLOSURE_SHORT}</p>'

    # ------------------------------------------------------------ home
    home = phero("Mama finds من Amazon مصر", "Deals للبيبي والـ Toddler والماما",
                 "بدوّر بنفسي كماما عشانك، عشان تلاقي أحسن العروض وتعرفي إيه اللي بجد يستاهل تشتريه.",
                 '<a class="pill" href="deals.html">شوفي الـ Amazon Deals ←</a>') + f"""
<div class="intro wrap"><h2>أحسن Deals ونصايح وخصومات للماما</h2></div>
<section class="band"><div class="wrap">
<div class="tile"><h3>Amazon Deals</h3><p>هنا هتلاقي أحسن عروض Amazon.eg للماما، عشان ما يفوتكيش أي عرض.</p><a class="pill" href="deals.html">شوفي العروض</a><div class="arc">{slot("02")}</div></div>
<div class="tile"><h3>Discount Codes</h3><p>Coupons وأكواد خصم، عشان توفّري زيادة.</p><a class="pill" href="codes.html">شوفي الأكواد</a><div class="arc">{slot("03")}</div></div>
<div class="tile"><h3>Shopping Guides</h3><p>الماما محتاجة إيه بجد؟ هنا الـ Must Haves بتوعي.</p><a class="pill" href="guides.html">اتفرّجي على الأفكار</a><div class="arc">{slot("04")}</div></div>
</div></section>
<section class="who wrap">
<div class="circle">{slot("05a")}{slot("05b")}</div>
<div><small>مين ورا حاجات ماما رينا</small><h2>ماما بتكبّر البيبي بتاعها على البحر الأحمر</h2>
<p>أنا رينا، ماما عايشة في دهب على البحر الأحمر. هنا بشاركك الحاجات اللي بجد سهّلت حياتي مع البيبي، بكل صراحة وبكل حب.</p>
<p style="margin-top:16px"><a class="pill" href="about.html">اقري أكتر</a></p></div>
</section>
<section class="news" style="{bg('06')};background-position:center 60%"><div class="box"><h2>ما يفوتكيش أي Deal!</h2><p>الـ Deals كل يوم على الـ WhatsApp Channel وعلى Instagram.</p>
<a class="pill" href="{IG}" rel="noopener" target="_blank">Follow على Instagram</a>
<a class="pill" href="{WA}" rel="noopener" target="_blank" style="background:#fff;color:var(--plum)!important">Join WhatsApp Channel</a></div>
</section>"""
    page("index.html", f"{BRAND} | Mama & Baby Deals من Amazon مصر",
         f"{BRAND}: Deals وMust Haves للحمل والبيبي والـ Toddler على Amazon.eg، بالعامية المصرية.", home)

    # ------------------------------------------------------------ deals
    CATS = [("pregnancy", "Pregnancy"), ("baby", "Baby"), ("toddler", "Toddler"), ("kids", "Kids 3+"),
            ("mama", "Mama Life"), ("gifts", "Gifts"), ("ramadan", "Ramadan & Eid")]
    LISTS = [
     ("pregnancy", "Pregnancy pillow", "pregnancy pillow"), ("pregnancy", "Maternity wear", "maternity dress"),
     ("pregnancy", "Hospital bag", "hospital bag maternity"), ("pregnancy", "Stretch mark care", "stretch marks cream pregnancy"),
     ("baby", "Newborn clothes", "newborn baby clothes set"), ("baby", "Nursing & feeding", "nursing pillow"),
     ("baby", "Baby care kit", "baby grooming kit"), ("baby", "Bath time", "foldable baby bath"),
     ("baby", "First foods", "baby silicone feeding set"), ("baby", "Teethers", "baby teether"),
     ("toddler", "Snack cups", "toddler snack cup"), ("toddler", "Learning toys", "montessori toys toddler"),
     ("toddler", "Travel with toddler", "toddler travel bag"), ("toddler", "Toddler shoes", "toddler shoes"),
     ("kids", "Nursery start", "kids backpack"), ("kids", "Lunch boxes", "kids bento lunch box"),
     ("gifts", "Baby shower gifts", "baby gift set newborn"), ("gifts", "Toddler gifts", "toddler gift"),
     ("gifts", "Mama gifts", "gift for mom"), ("ramadan", "Ramadan decor", "ramadan decoration"),
     ("ramadan", "Eid outfits kids", "kids eid dress"), ("toddler", "Bath toys", "baby bath toys"),
     ("mama", "Diaper bag", "diaper bag backpack"), ("mama", "Baby organizers", "baby organizer storage"),
     ("mama", "Mama self care", "skin care set women"), ("baby", "Thermometers", "digital thermometer baby"),
    ]
    chips = "".join(f'<button type="button" class="mchip" data-v="{k}" aria-pressed="false" dir="ltr">{t}</button>' for k, t in CATS)
    subs = "".join(f'<div class="subchips" data-v="{k}" hidden>' +
                   "".join(f'<a href="{s(q)}" {ext} dir="ltr">{t}</a>' for kk, t, q in LISTS if kk == k) + '</div>' for k, _ in CATS)
    tiles = "".join(f'<a data-v="{k}" href="{s(q)}" {ext}><span dir="ltr">{t}</span><small>القايمة كاملة على Amazon.eg</small></a>' for k, t, q in LISTS)
    deals = f"""<div class="page"><div class="sheet"><div class="wrap">
<h1>أحسن Deals النهارده للماما</h1>
<p>بختارها لك بنفسي كماما. الأسعار بتتغير، فشوفي السعر على Amazon.eg وقت الشراء.</p>
<p class="eyebrow">بتدوّري على إيه؟</p>
<div class="mchips" role="group" aria-label="الفئات">{chips}</div>{subs}
<p style="margin-top:20px"><a class="pill" href="{DEALS}" {ext}>كل عروض النهارده على Amazon.eg ←</a></p>
<section class="lists"><h2>قوايمي على Amazon</h2><p>الاختيار كامل حسب الموضوع، على Amazon.eg مباشرة.</p><div class="lgrid">{tiles}</div></section>
{note}
</div></div></div>{MAMA_JS}"""
    page("deals.html", f"Amazon Deals | {BRAND}", "عروض Amazon.eg للحمل والبيبي والـ Toddler والماما، مترتبة حسب الفئة.", deals)

    # ------------------------------------------------------------ codes
    COUP = [
     ("Coupon", "Coupons على صفحة المنتج", "دوري على مربع Coupon تحت السعر على Amazon.eg. دوسي Apply قبل ما تضيفي المنتج للعربة.", "الخصم بيتخصم أوتوماتيك في الـ Checkout. مش محتاجة كود.", "NO CODE", DEALS, "للعروض"),
     ("Deal", "Lightning Deals", "عروض لوقت قصير وكمية محدودة.", "لو لقيتي حاجة من القايمة بتاعتك في الـ Lightning Deals، متستنيش كتير لأن الكمية بتخلص.", "NO CODE", DEALS, "للعروض"),
     ("Sale", "مواسم التخفيضات", "أكبر التخفيضات بتيجي في White Friday وقبل رمضان وقبل العيد، في مصر والخليج.", "هفكّرك على Instagram قبل كل موسم، مع قايمة باللي يستاهل.", "SOON", IG, "Follow"),
     ("قريب", "أكواد من البراندات", "بتكلم مع براندات للأم والبيبي في مصر.", "أول ما يبقى فيه كود، هيبقى هنا بالكود والرابط.", "SOON", None, ""),
    ]
    cards = ""
    for badge, title, short, more, code, link, btn in COUP:
        b = f'<a class="pill" href="{link}" {ext}>{btn}</a>' if link else ""
        cards += (f'<article class="coupon"><div class="art"><span class="badge">{badge}</span><span dir="ltr">Amazon.eg</span></div>'
                  f'<h3>{title}</h3><p>{short}</p><details><summary>اعرفي أكتر</summary><p>{more}</p></details>'
                  f'<div class="code" dir="ltr">{code}</div>{b}</article>')
    codes = phero("خصومات للماما", "Discount Codes حصرية", n="01") + f"""<main class="wrap">
<p style="margin-top:24px">هنا هتلاقي قريب أكواد لمواقع ومنتجات حلوة. ودي لسه البداية!</p>
<div class="cgrid">{cards}</div>{note}</main>"""
    page("codes.html", f"Discount Codes | {BRAND}", "إزاي توفّري على Amazon.eg: Coupons وLightning Deals ومواسم التخفيضات.", codes)

    # ------------------------------------------------------------ must haves
    MH = [
     dict(file="hospital-bag.html", en="Hospital Bag", title="Hospital Bag: شنطة الولادة كاملة",
          ex="القايمة اللي محتاجاها ليكي وللبيبي، من غير زيادات.",
          lead="جهّزي الشنطة من الأسبوع 34 تقريبًا. دي الحاجات اللي بجد هتحتاجيها ليكي وللبيبي.",
          items=[("قميص نوم بزراير للرضاعة", "nursing nightgown", "قفل من قدام يسهّل الرضاعة في المستشفى"), ("Nursing bra", "nursing bra", "مريح ومن غير سلك"),
                 ("فوط ما بعد الولادة", "maternity pads", "خدي كمية كفاية لأول يومين"), ("شبشب وشراب", "women slippers", "أرضيات المستشفى ساقعة"),
                 ("لبس خروج للمولود", "newborn outfit", "مقاس Newborn و0-3 شهور"), ("Newborn diapers ومناديل", "newborn diapers", "باكو صغير يكفي"),
                 ("كرسي العربية للبيبي", "infant car seat", "لازم يكون جاهز قبل الخروج")],
          tips=["حطي ورق المستشفى والبطاقة في جيب لوحدهم فوق", "شنطة واحدة متوسطة أسهل من تلات شنط صغيرين", "جهّزي شنطة البيبي لوحدها عشان الكل يلاقي الحاجة بسرعة"]),
     dict(file="baby-care.html", en="Baby Care", title="Baby Care Must Haves: عناية هادية وآمنة",
          ex="طقم العناية اللي بنستخدمه كل يوم، من المقص لحد الكريم.",
          lead="مش محتاجة رف كامل. دول الأساسيات اللي بتخلّي العناية اليومية أسهل وأهدى.",
          items=[("Baby grooming kit", "baby grooming kit", "مقص، فرشاة، ومِشط في شنطة واحدة"), ("ترمومتر رقمي", "digital thermometer baby", "أدق للبيبي الصغير"),
                 ("Nasal aspirator", "baby nasal aspirator", "للبرد والزكام"), ("كريم للحفاض", "diaper rash cream", "طبقة رفيعة كل تغيير"),
                 ("Baby wash لطيف", "baby wash gentle", "من غير ريحة قوية"), ("فوطة بكابيشون", "hooded baby towel", "بتدفّي الراس بعد الحمام")],
          tips=["اختاري منتجات من غير ريحة قوية للأسابيع الأولى", "خلي طقم العناية في سلة واحدة جنب سرير التغيير", "اسألي دكتور الأطفال قبل أي منتج جديد للبشرة"]),
     dict(file="first-foods.html", en="First Foods", title="First Foods: أول أكل للبيبي",
          ex="كل اللي محتاجاه لما البيبي يبدأ ياكل، من المعلقة للـ Bib.",
          lead="أغلب الأطفال بيبدأوا أكل حوالين 6 شهور، والأهم تسألي دكتور الأطفال الأول. الأدوات دي بتخلّي البداية أسهل.",
          items=[("معالق سيليكون طرية", "baby silicone spoon", "طرية على اللثة"), ("Fruit feeder", "baby fruit feeder", "فاكهة من غير خوف من الشرقة"),
                 ("Suction bowl", "baby suction bowl", "بيلزق في الترابيزة"), ("Bib سيليكون بجيب", "silicone bib baby", "بيوفّر غسيل كتير"),
                 ("كوباية تعليم الشرب", "baby sippy cup", "بمسكتين"), ("كرسي أكل", "baby high chair", "بيتطبق لو المكان صغير")],
          tips=["السيليكون أسهل في الغسيل", "ابدأي بحاجة واحدة جديدة كل كام يوم", "اقعدي جنبه طول الأكل"]),
     dict(file="nursery-start.html", en="Nursery Start", title="Nursery Start: أول يوم في الحضانة",
          ex="الشنطة الصغيرة اللي بتخلّي أول أسبوع في الحضانة أسهل.",
          lead="الحضانة بداية كبيرة. حاجات بسيطة مكتوب عليها اسمه بتفرق كتير في أول أسبوع.",
          items=[("Backpack صغيرة على مقاسه", "toddler backpack", "خفيفة ويقدر يشيلها لوحده"), ("لانش بوكس بخانات", "kids bento lunch box", "سهل يفتحه بنفسه"),
                 ("زمزمية مانعة للتسريب", "kids water bottle leak proof", "جرّبيها في البيت الأول"), ("Name labels", "name labels kids clothes", "للهدوم والحاجات"),
                 ("طقم هدوم احتياطي", "toddler clothes set", "يفضل في الشنطة دايمًا")],
          tips=["اكتبي الاسم على كل حاجة، حتى الغطا", "خلي الطفل يختار لون الشنطة بنفسه", "أول يوم يكون قصير لو ينفع"]),
     dict(file="travel-toddler.html", en="Travel with Toddler", title="Travel with Toddler: السفر مع طفل صغير",
          ex="من الطيارة للعربية: اللي بنشيله معانا في كل سفرية.",
          lead="إحنا ساكنين في دهب، فالمشاوير الطويلة جزء من حياتنا. دي القايمة اللي بتخلّي السفر أهدى.",
          items=[("Travel stroller خفيفة", "lightweight travel stroller", "بتتطبق بإيد واحدة"), ("علب سناكس", "toddler snack cup", "من غير ما تتدلق"),
                 ("مخدة رقبة للأطفال", "kids neck pillow", "للنوم في العربية"), ("واقي شمس للأطفال", "kids sunscreen", "SPF 50 للبحر"),
                 ("قبعة شمس", "toddler sun hat", "بحزام تحت الدقن"), ("Portable changing mat", "portable changing mat", "بتتطوي في الشنطة")],
          tips=["لعبة جديدة واحدة بتشتري لك ساعة هدوء", "السناكس في علب منفصلة أحسن من كيس كبير", "في جنوب سينا الشمس قوية، القبعة والواقي أساسيين"]),
     dict(file="bath-time.html", en="Bath Time", title="Bath Time: حمام البيبي من غير توتر",
          ex="البانيو اللي بيتطبق، والحاجات الصغيرة اللي بتخلّي الحمام لعب.",
          lead="في البيوت الصغيرة والسفر، البانيو اللي بيتطبق بيوفّر مكان كتير. إحنا بنستخدم واحد من Twistshake في دهب.",
          items=[("ترمومتر مية", "baby bath thermometer", "المية حوالين 37 درجة"), ("ألعاب حمام", "baby bath toys", "بتخلّي الحمام لعب"),
                 ("فوطة بكابيشون", "hooded baby towel", "دافية بعد الحمام"), ("كوز لشطف الشعر", "baby rinse cup", "المية ما تدخلش في عينه")],
          tips=["حضّري كل حاجة جنبك قبل ما تحطي البيبي", "متسيبيش البيبي لوحده في المية ولا ثانية", "الحمام قبل النوم بيهدّي كتير من الأطفال"],
          pick=("B09F9XTW8V", "Twistshake Foldable Baby Bath", "ده البانيو اللي عندنا في دهب. بيتطبق ويتشال ورا الباب.")),
    ]
    for g in MH:
        boxes = ""
        if g.get("pick"):
            asin, name, why = g["pick"]
            boxes += (f'<h3 dir="ltr">{name}</h3><div class="pbox"><a href="{amz(f"https://www.amazon.eg/dp/{asin}")}" {ext} dir="ltr"><b>{name}</b></a>'
                      f'<p>{why}</p><a class="pill" href="{amz(f"https://www.amazon.eg/dp/{asin}")}" {ext} style="align-self:flex-start">على Amazon.eg</a></div>')
        for t, q, why in g["items"]:
            boxes += (f'<h3>{t}</h3><div class="pbox"><p>{why}</p>'
                      f'<a class="pill" href="{s(q)}" {ext} style="align-self:flex-start">الاختيارات على Amazon.eg</a></div>')
        tips = "".join(f"<li>{x}</li>" for x in g["tips"])
        url = BASE + g["file"]
        pin = f"https://www.pinterest.com/pin/create/button/?url={quote(url, safe='')}&description={quote(g['title'])}"
        body = (f'<main><article class="wrap narrow article">'
                f'<p class="crumb"><a href="index.html">Home</a> ‹ <a href="guides.html">Must Haves</a> ‹ {g["en"]}</p>'
                f'<h1>{g["title"]}</h1><p class="meta">آخر تحديث: {UPDATED} · ماما رينا</p>'
                f'{gimg(g, "4/5")}'
                f'<p class="lead">{g["lead"]}</p>{note}'
                f'<h2>الـ Must Haves بتوعي</h2>{boxes}'
                f'<div class="sum"><h2>نصايح ماما رينا</h2><ul>{tips}</ul></div>'
                f'<div class="pinit"><h2>اعملي Pin للمقال ده</h2><p>عشان ماما تانية تلاقيه.</p><a class="pill" href="{pin}" rel="noopener" target="_blank">Pin on Pinterest</a></div>'
                f'<p class="meta">الاختيارات مبنية على استخدامنا وعلى المواصفات وتقييمات المشترين. راجعي السعر والتوافر وقت الشراء.</p>'
                f'</article></main>')
        page(g["file"], f'{g["title"]} | {BRAND}', g["ex"], body)

    gcards = "".join(f'<article class="gcard">{gimg(g, "4/3")}<h3>{g["title"]}</h3><p>{g["ex"]}</p><a class="pill" href="{g["file"]}">اقري أكتر</a></article>' for g in MH)
    old = "".join(f'<li><a href="{f}">{t}</a></li>' for f, t in OLD_GUIDES)
    guides = phero("Mama Must Haves / Shopping Guides", "حاجات لازم كل ماما تعرفها", n="01") + f"""<main class="wrap">
<div class="glist">{gcards}</div>
<section class="from"><h2>أدلة تانية للبيت والسفر</h2><ul>{old}</ul></section></main>"""
    page("guides.html", f"Must Haves | {BRAND}", "قوايم Must Haves للأم والبيبي: شنطة الولادة، العناية، أول أكل، الحضانة، السفر، الحمام.", guides)

    # ------------------------------------------------------------ whatsapp
    wa = phero("WhatsApp Channel", "الـ Deals على WhatsApp أول بأول", n="01") + f"""<main class="wrap narrow">
<p style="margin-top:24px">في الـ Channel بتوصلك أحسن الـ Deals للأم والبيبي أول ما تنزل، من غير جروبات ومن غير ما حد يشوف رقمك.</p>
<ul><li>Deals مختارة، مش كل حاجة</li><li>قوايم جديدة للـ Must Haves</li><li>تنبيه قبل مواسم التخفيضات: White Friday ورمضان والعيد</li></ul>
<p style="margin-top:16px"><a class="pill" href="{WA}" rel="noopener" target="_blank">Join WhatsApp Channel</a></p></main>"""
    page("whatsapp.html", f"WhatsApp Channel | {BRAND}", "WhatsApp Channel حاجات ماما رينا: الـ Deals أول بأول.", wa)

    # ------------------------------------------------------------ about
    about = phero("عني", "اعرفي مين ورا حاجات ماما رينا", n="07") + f"""<main class="wrap narrow article">
<small style="margin-top:24px">أنا مين، وليه الصفحة دي موجودة</small>
<h2>أهلًا، أنا رينا</h2>
<p>أنا ماما، وبكبّر ابني الصغير في دهب على البحر الأحمر. اتربيت في ألمانيا، وجبت معايا من هناك حاجة مهمة: الصراحة. أي حاجة برشّحها لك، جرّبتها بنفسي أو دوّرت عليها كويس، ورأيي فيها بقوله زي ما هو.</p>
<p>ليه دهب؟ عشان بحب الدفا والشمس، وبحب الناس هنا وطيبتهم، وبحب الثقافة والحياة الهادية جنب البحر. هنا حسّيت إني في بيتي.</p>
<p>وعشان أغلب حاجات البيبي هنا بنطلبها أونلاين، بقيت بدوّر وأقارن كتير. فقلت ليه ما أشاركش ده معاكي؟ عشان كده عملت حاجات ماما رينا: مكان صغير مليان حاجات بحبها، لكل ماما في مصر والخليج.</p>
{slot("08", "16/9")}
<h2>مهمتي وقيمي</h2>
<h3>مهمتي</h3><p>إن كل ماما في مصر والخليج تلاقي الحاجة الصح من أول مرة، من غير ما تضيّع وقت وفلوس.</p>
<h3>قيمي</h3><ul><li>بقول بوضوح لو جرّبت حاجة بنفسي ولا لأ</li><li>من غير Mom-shaming، كل ماما بتعمل اللي يناسب بيتها</li><li>مفيش أسعار مضروبة: السعر الحقيقي دايمًا على Amazon.eg</li></ul>
<h2>الموقع بيكسب إزاي</h2>
<p>من روابط Amazon.eg. لو اشتريتي من لينك عندي، ممكن آخد عمولة صغيرة، والسعر عليكي زي ما هو. التفاصيل في <a href="disclosure.html">الإفصاح عن العمولة</a>.</p>
</main>"""
    page("about.html", f"عن ماما رينا | {BRAND}", "مين ماما رينا، وليه حاجات ماما رينا موجودة.", about)
