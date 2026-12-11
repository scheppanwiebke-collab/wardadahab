# Mama/Baby pages laid out after mamasachen.de's structure (own texts, own links, own photos).
# Image slots are numbered; the same numbers appear in the photo request PDF
# (/mnt/project-files/website-bilder/mamasachen-uebernahme-und-bilder.pdf). Put a file path in SLOTS to replace a placeholder.
from urllib.parse import quote

IG = "https://www.instagram.com/hagatmamarena"
PIN = "https://www.pinterest.com/hagatmamarena"
WA = "https://whatsapp.com/channel/0029Vb8s5zn3LdQQKSrxIc1N"
FB = "https://www.facebook.com/profile.php?id=61597151140915"
BASE = "https://hagatmamarena.circway.com/"

SLOTS = {
 "01": ("Hero", "صورة 01: ماما رينا وابنها", "img/home-hammock.jpg"),
 "02": ("Kachel Deals", "صورة 02: Instagram على الموبايل", "img/mama-parcels.jpg"),
 "03": ("Kachel Codes", "صورة 03: Coupon graphic", "img/tile-codes.jpg"),
 "04": ("Kachel Guides", "صورة 04: Guides graphic", "img/tile-guides.jpg"),
 "05a": ("Wer steckt dahinter 1", "صورة 05: ماما رينا مع ابنها", "img/mama-happy-half.jpg"),
 "05b": ("Wer steckt dahinter 2", "صورة 05: ماما رينا", "img/mama-pregnant.jpg"),
 "06": ("Newsletter", "صورة 06: وقت اللعب", "img/mama-stroller.jpg"),
 "07": ("Über mich Kopf", "صورة 07: ماما رينا وابنها", "img/mama-baby-happy.jpg"),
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
:root{--pink:#E2EFEE;--plum:#1F6F78;--blush:#FBF6EE;--plum-ink:#143E44;--gold:#F2A38B}
body{font-family:"DM Sans","Readex Pro","IBM Plex Sans Arabic",Tahoma,sans-serif;font-size:16px;line-height:1.75;background:#FBF6EE;color:#1F2A2C}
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
.menu nav{position:absolute;inset-inline-end:0;top:46px;background:#fff;border-radius:14px;box-shadow:0 10px 30px rgba(20,62,68,.18);padding:10px;display:flex;flex-direction:column;min-width:230px}
.menu nav a{color:var(--plum-ink);text-decoration:none;padding:9px 12px;border-radius:8px}
.menu nav a:hover,.menu nav a[aria-current="page"]{background:var(--blush)}
.deskNav{display:none;gap:18px;white-space:nowrap;font-size:.9rem}
.deskNav a{color:var(--plum-ink);text-decoration:none;font-weight:500}
@media (min-width:1180px){.deskNav{display:flex}.menu{display:none}}
.top .logo{flex:0 0 auto}
.hhero{display:grid;background:var(--plum)}.hhero img{width:100%;aspect-ratio:5/4;object-fit:cover;object-position:center 35%;display:block}.hhero .panel{color:#fff;padding:28px 18px 34px;display:flex;flex-direction:column;justify-content:center}.hhero h1{color:#fff;font-size:clamp(1.9rem,5.5vw,3rem);margin:8px 0 12px;max-width:16ch}.hhero p{max-width:34em;margin:0 0 18px}.hhero .pill{align-self:flex-start;background:var(--gold)!important;color:#4A1F12!important}@media(min-width:900px){.hhero{grid-template-columns:1fr 1fr;min-height:560px}.hhero img{height:100%;aspect-ratio:auto}.hhero .panel{padding:48px 56px}}
.phero{position:relative;min-height:440px;background:#d8d3c4 center/cover no-repeat;display:flex;align-items:flex-end}
.phero>.slot{position:absolute;inset:0;align-items:flex-start;padding-top:40px;border-radius:0;border:0;aspect-ratio:auto!important;height:100%}
.phero .panel{position:relative;width:100%;background:rgba(31,111,120,.88);border-start-start-radius:0;border-start-end-radius:40px;color:#fff;padding:26px max(18px,calc((100% - 1040px)/2)) 30px}
.phero .panel small{font-size:.9rem}
.phero h1{font-size:clamp(1.8rem,5.5vw,2.8rem);color:#fff;margin:8px 0 10px;max-width:22ch}
.phero p{max-width:40em}
.phero .pill{margin-top:18px}
@media(min-width:900px){.phero{min-height:640px}.phero .panel{width:58%;padding:40px 48px 44px;margin-bottom:0}}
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
.circle{direction:rtl;display:flex;gap:8px;justify-content:center}
.circle .ph{width:min(42%,190px);aspect-ratio:1/2!important;border:0}
.circle .ph:first-child{border-radius:0;border-start-start-radius:999px;border-end-start-radius:999px}
.circle .ph:last-child{border-radius:0;border-start-end-radius:999px;border-end-end-radius:999px}
.who small{font-size:.9rem}
.who h2{font-size:clamp(1.5rem,4.5vw,2.1rem);margin:8px 0 12px}
@media (min-width:860px){.who{grid-template-columns:1fr 1.2fr;align-items:center}.band .wrap{display:grid;grid-template-columns:repeat(2,minmax(0,420px));justify-content:center}}
.news2{background:var(--pink);padding:48px 0}.news2 .wrap{display:grid;gap:24px;align-items:center;max-width:860px}.news2 img{width:min(260px,70%);aspect-ratio:1;object-fit:cover;border-radius:50%;margin-inline:auto;border:6px solid #fff}.news2 h2{font-size:1.7rem;margin:0 0 10px}.news2 p{margin:0 0 8px}.news2 .btns{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}.news2 .pill.ghost{background:#fff!important;color:var(--plum)!important;border:1.5px solid var(--plum)}@media(min-width:760px){.news2 .wrap{grid-template-columns:260px 1fr}}
.news{position:relative;background:#cbc5b2 center/cover;padding:80px 18px 50px}
.news>.slot{position:absolute;inset:0;align-items:flex-start;padding-top:30px;border-radius:0;border:0;aspect-ratio:auto!important;height:100%}
.news .over{position:absolute;inset:auto 0 0 0;top:90px;background:rgba(31,111,120,.82);border-start-end-radius:40px}
.news .box{position:relative;max-width:380px;margin-inline:auto;background:rgba(246,241,230,.96);padding:22px;display:flex;flex-direction:column;gap:12px}
.news .box h2{font-size:1.6rem}
.news .box .pill{text-align:center}
.foot2{background:var(--pink);color:var(--plum-ink);text-align:center}
.foot2 .wrap{display:flex;flex-direction:column;gap:6px;padding-block:24px}
.foot2 a{color:var(--plum);text-decoration:none}
.foot2 .aff{background:#fff;color:#1F2420;padding:16px;font-size:.92rem}
.ph{display:block;width:100%;object-fit:cover}
.slot{background:repeating-linear-gradient(135deg,#FBF6EE 0 14px,#F1D0EA 14px 28px);color:var(--plum);display:flex;align-items:center;justify-content:center;text-align:center;border:1.5px dashed var(--plum);border-radius:18px;padding:10px;font-weight:600;font-size:.9rem}
.page{background:#FBF8F1}
.phero .pill,.news .pill[href*=instagram]{background:var(--gold)!important;color:#4A1F12!important}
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
.lists{background:#FBF6EE;border-radius:20px;padding:20px;margin-top:26px}
.lists h2{font-family:"Lexend","Readex Pro",serif;color:var(--plum-ink);font-size:1.35rem}
.lists p{font-size:.9rem;color:#4E5B5D}
.lgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:12px;margin-top:14px}
.lgrid a{background:var(--blush);border-radius:14px;padding:14px;text-decoration:none;color:var(--plum-ink);display:flex;flex-direction:column;gap:14px;font-weight:600}
.lgrid a small{font-weight:400;font-size:.78rem}
.lgrid a[hidden]{display:none}
.cgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;margin-top:18px}
.coupon{background:#fff;box-shadow:0 2px 14px rgba(20,62,68,.1);display:flex;flex-direction:column;gap:10px;padding:0 0 18px;overflow:hidden}
.coupon .art{position:relative;aspect-ratio:16/10;background:var(--blush);display:grid;place-items:center;color:var(--plum);font-family:"Lexend","Readex Pro",sans-serif;font-size:1.4rem;font-weight:600}
.coupon .badge{position:absolute;top:14px;inset-inline-start:14px;background:#C9A44C;color:#4A1F12;font-size:.85rem;font-weight:600;padding:2px 10px;border-radius:4px}
.coupon h3,.coupon p,.coupon details,.coupon .code,.coupon .pill{margin-inline:18px}
.coupon h3{font-size:1.1rem}
.coupon p{font-size:.92rem;color:#3a3a3a}
.coupon .code{border:2px dashed #E9C46A;background:#FFF3C4;text-align:center;font-weight:700;letter-spacing:.06em;padding:4px}
.coupon .pill{text-align:center;text-transform:uppercase;font-size:.82rem}
.glist{display:flex;flex-direction:column;gap:22px;margin-top:22px}
.gcard{background:#fff;box-shadow:0 2px 14px rgba(20,62,68,.1);padding:20px;display:flex;flex-direction:column;gap:12px}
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
    items = [("index.html", "الرئيسية"), ("deals.html", "عروض Amazon"),
             ("whatsapp.html", "قناة WhatsApp"), (IG, "Instagram"), (FB, "Facebook"), (PIN, "Pinterest")]
    def a(h, t):
        ext = ' rel="noopener" target="_blank"' if h.startswith("http") else ""
        cur_attr = ' aria-current="page"' if h == cur else ""
        return f'<a href="{h}"{ext}{cur_attr}>{t}</a>'
    links = "".join(a(h, t) for h, t in items)
    return (f'<header class="top"><div class="wrap">'
            f'<a class="logo" href="index.html"><b>حاجات ماما رينا</b><small dir="ltr">HAGAT MAMA RENA</small></a>'
            f'<nav class="deskNav" aria-label="القائمة">{links}</nav>'
            f'<a class="pill" href="deals.html">عروض Amazon</a>'
            f'<details class="menu"><summary aria-label="القائمة">☰</summary><nav>{links}</nav></details>'
            f'</div></header>')


def footer_html():
    return ('<footer class="foot2"><div class="wrap">'
            '<a href="about.html">عن ماما رينا</a><a href="disclosure.html">الإفصاح عن العمولة</a><a href="privacy.html">سياسة الخصوصية</a><a href="contact.html">كلّميني</a>'
            f'<a href="{IG}" rel="noopener" target="_blank" dir="ltr">Instagram @hagatmamarena</a>'
            f'<a href="{FB}" rel="noopener" target="_blank" dir="ltr">Facebook</a><a href="{WA}" rel="noopener" target="_blank" dir="ltr">WhatsApp</a></div>'
            '<p class="aff">بصفتي شريكة في Amazon Associates، بكسب من عمليات الشراء المؤهلة.</p>'
            '<p class="aff" style="padding-top:0">© 2026 حاجات ماما رينا · Hagat Mama Rena · دهب، جنوب سينا</p></footer>')


def hhero(kicker, title, text, cta):
    # home: photo and text side by side (stacked on phones) so the faces are never covered
    return (f'<section class="hhero"><img src="{SLOTS["01"][2]}" alt="رينا وابنها">'
            f'<div class="panel"><small>{kicker}</small><h1>{title}</h1><p>{text}</p>{cta}</div></section>')


def phero(kicker, title, text="", cta="", n="01"):
    return (f'<section class="phero" style="{bg(n)}{";background-position:center top" if n in ("01", "07") else ""}">{"" if SLOTS[n][2] else slot(n)}<div class="panel">'
            f'<small>{kicker}</small><h1>{title}</h1>{f"<p>{text}</p>" if text else ""}{cta}</div></section>')


# Share images for single product pages (Facebook link posts, Wiebke 11.12.)
OGIMG = {"xylophon.html": "img/og-xylophon.jpg"}
def build(page, amz, BRAND, DISCLOSURE_SHORT, UPDATED, OLD_GUIDES):
    def s(q):
        return amz("https://www.amazon.eg/s?k=" + quote(q))
    ext = 'rel="nofollow sponsored noopener" target="_blank"'
    DEALS = amz("https://www.amazon.eg/deals")
    note = f'<p class="note">{DISCLOSURE_SHORT}</p>'

    # product topics: real picks from the cart review 07.12. (ASINs checked on amazon.eg)
    TOPICS = [
     ("newborn", "البيبي من 0 لـ 6 شهور", "🍼", "حاجات بسيطة بتشغل البيبي وبتساعده يكتشف الدنيا.", [
       ("B09K6NTX9L", "كروت أبيض وأسود للمولود، 30 كارت", "أول حاجة البيبي بيشوفها كويس. هدية حلوة للسبوع"),
       ("B07XC6YCC5", "فرشة مية للعب على البطن", "بتخلّي وقت البطن لعب بدل عياط"),
       ("B0B21ZM7LJ", "شخاليل شراب وأساور", "بتشجّعه يحرّك إيديه ورجليه"),
       ("B0B2LTDFP8", "كور حسية، 6 كور", "ملمس مختلف لكل كورة، سهل يمسكها"),
       ("B0BVVT73LP", "شخشيخة حلزونية للسرير والعربية", "بتتعلّق في أي مكان وبتسلّيه في المشاوير"),
       ("B0BYNDL3SW", "عضّاضة شكل ريموت", "للتسنين، وبيحبها لأنها شبه ريموت بابا"),
     ]),
     ("crawl", "الحبو من 6 لـ 12 شهر", "🐛", "لعب بتتحرك وبتشجّعه يزحف ويحبي.", [
       ("B092PY8R46", "كابوريا بتمشي وبتغني", "بتجري قدامه فيحبي وراها"),
       ("B0CYYVZQ2S", "كورة Busy Ball", "كورة بتتدحرج وفيها أنشطة كتير"),
       ("B08C56VWK9", "دودة بتحبي مع مزيكا", "بتتحرك ببطء، مناسبة لأول الحبو"),
       ("B0H38XF44N", "أخطبوط بيرقص", "مزيكا ونور، بتشد انتباهه"),
       ("B0FPD5YYJV", "واقي ركب للحبو", "مهم على السيراميك والبلاط"),
     ]),
     ("toys", "لعب من سنة لـ 3 سنين", "🧸", "لعب خشب وMontessori بتعيش معاه سنين.", [
       ("B09DG9YK7G", "إكسيليفون خشب، 8 نغمات", "الأكثر مبيعًا، وصوته حلو"),
       ("B07SVMZBSD", "InnyBin من Fat Brain Toys", "يدخّل ويطلّع الأشكال، بيعلّم التركيز"),
       ("B0DSB1XND4", "قوس قزح خشب Montessori، 6 قطع", "لعبة وديكور في نفس الوقت"),
       ("B094D42LRN", "لعبة فرز خشب Montessori", "الألوان والأشكال بطريقة بسيطة"),
       ("B0BGM5X49V", "قوس مهارات Montessori 7 في 1", "أنشطة كتير في لعبة واحدة"),
       ("B0CDH842K1", "مكعب أنشطة 6 في 1", "كل جنب فيه لعبة مختلفة"),
       ("B0GPM93LJB", "عربيات بتمشي بالضغط، 4 عربيات", "يضغط عليها فتجري لوحدها"),
       ("B0F9477CM7", "مكعب فرز الأشكال", "كلاسيكي ومفيد للإيد والعين"),
     ]),
     ("care", "الأكل والحمام", "🛁", "الحاجات اللي بتسهّل الأكل والحمام كل يوم.", [
       ("B0DBQ82S37", "مريلة بأكمام، قطعتين", "الأكثر مبيعًا، بتحمي الهدوم كلها"),
       ("B09Z33Q7YV", "منظف ببرونات وسكاتات", "مخصوص لحاجات البيبي"),
       ("B09F9XTW8V", "بانيو Twistshake اللي بيتطبق", "ده اللي عندنا في دهب. بيتطبق ويتشال ورا الباب"),
       ("B0041RRX6M", "كوبايات بط للحمام من Skip Hop", "بيملا ويفضّي، وبيحب الحمام أكتر"),
       ("B0F4RTRWR3", "قرد لعبة للحمام", "بيرش مية، ضحك مضمون"),
     ]),
     ("travel", "السفر مع طفل", "✈️", "حاجات صغيرة بتشغله في الطيارة والعربية والمطعم.", [
       ("B08YNLMZXZ", "كتاب تلوين بالمية مع قلم", "من غير ألوان ومن غير وساخة"),
       ("B09TXBRWY2", "سبينر بيلزق، 3 قطع", "بيلزق على ترابيزة الأكل أو شباك الطيارة"),
     ]),
     ("clothes", "اللبس والأمان", "👕", "لبس مريح وحاجات أمان للبيت.", [
       ("B0DHSF6J6Y", "بودي كم طويل، 3 قطع (12-18 شهر)", "قطن مريح، ماركة مصرية"),
       ("B0DHSF7DP6", "بودي كم طويل ديناصور، 3 قطع (2-3 سنين)", "نفس الجودة بمقاس أكبر"),
       ("B0C8J2XLCL", "طقم داخلي أبيض (4 سنين)", "قطن، للحضانة"),
       ("B07F32Y7S4", "أقفال أمان للدواليب، 10 قطع", "أول ما يبدأ يحبي، دي لازم"),
     ]),
    ]
    PCSS = """<style>
.tgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px;margin-top:14px}
.tgrid a{background:#fff;border:1.5px solid var(--blush);border-radius:16px;padding:16px;text-decoration:none;color:var(--plum-ink);display:flex;flex-direction:column;gap:6px;font-weight:600}
.tgrid a b{font-size:1.8rem;line-height:1}.tgrid a small{font-weight:400;color:#4E5B5D}
.plist{display:grid;gap:0 18px}@media(min-width:900px){.plist{grid-template-columns:1fr 1fr}}
.prow{direction:ltr;display:grid;grid-template-columns:96px minmax(0,1fr);gap:16px;align-items:center;background:#fff;border-radius:16px;padding:14px;margin-top:14px;box-shadow:0 2px 14px rgba(20,62,68,.08)}
.prow>div{direction:rtl}.prow .pimg{width:96px;height:96px;border-radius:12px;background:var(--blush);display:grid;place-items:center;font-size:2.6rem;overflow:hidden}
.prow .pimg img{width:100%;height:100%;object-fit:contain;background:#fff}
.prow h3{font-size:1.05rem;margin:0 0 4px}.prow .hc{display:inline-block;background:#FBF6EE;border:1px solid var(--gold);color:var(--plum-ink);border-radius:999px;padding:3px 12px;font-size:.8rem;margin:0 0 10px;white-space:nowrap}.prow p.hcs{font-size:.8rem;margin:-4px 0 10px}.prow p{margin:0 0 10px;font-size:.92rem;color:#4E5B5D}
@media(min-width:700px){.prow{grid-template-columns:140px minmax(0,1fr)}.prow .pimg{width:140px;height:140px}}
</style>"""
    PIMG = {}  # ASIN -> image URL from SiteStripe / Product Advertising API, once available
    OWN = {"B09F9XTW8V", "B0BX9VZZZY", "B01CKKOIZU", "B094DSPJQB"}  # things we own in Dahab; everything else came from Rena's own Amazon wishlist
    def prow(asin, name, why, icon):
        href = amz(f"https://www.amazon.eg/dp/{asin}")
        img = f'<img src="{PIMG[asin]}" alt="{name}" loading="lazy">' if asin in PIMG else f'<span aria-hidden="true">{icon}</span>'
        return (f'<article class="prow"><a class="pimg" href="{href}" {ext}>{img}</a>'
                f'<div><h3>{name}</h3><p>{why}</p>' +
                (f'<p class="hc" dir="ltr">Rena&#39;s honest check ✅</p><p class="hcs">عندنا في البيت</p>' if asin in OWN else '') + f'<a class="pill" href="{href}" {ext}>شوفيه على Amazon ←</a></div></article>')
    ALL = {a: (n, w, ic) for _, _, ic, _, items in TOPICS for a, n, w in items}
    ALL.update({  # things we really have at home (Wiebke 07.12.)
        "B0BX9VZZZY": ("بيبي مونيتور بكاميرا من HelloBaby", "بشوفه وهو نايم من أي أوضة في البيت", "📹"),
        "B01CKKOIZU": ("فرشة سنان للبيبي Jordan Step 1", "ناعمة ومقبضها سهل، أول فرشة سنان ليه", "🪥"),
        "B094DSPJQB": ("لعبة Curiosity Clutch من Baby Einstein", "سهل يمسكها ويعضّ فيها", "🧸"),
    })
    # Rena's 15 start products (cart review 07.12.), toys first
    START = ["B09F9XTW8V", "B0BX9VZZZY", "B01CKKOIZU", "B094DSPJQB", "B09DG9YK7G", "B07SVMZBSD", "B092PY8R46", "B0B2LTDFP8", "B09K6NTX9L", "B07XC6YCC5",
             "B0B21ZM7LJ", "B0BYNDL3SW", "B08YNLMZXZ", "B09TXBRWY2", "B0041RRX6M",
             "B0DBQ82S37", "B0DHSF6J6Y", "B0DHSF7DP6"]
    PICON = {"B09DG9YK7G": "🎵", "B07SVMZBSD": "🧩", "B092PY8R46": "🦀", "B0B2LTDFP8": "⚽", "B09K6NTX9L": "🃏",
             "B07XC6YCC5": "💧", "B0B21ZM7LJ": "🧦", "B0BYNDL3SW": "🦷", "B08YNLMZXZ": "🖍️", "B09TXBRWY2": "🌀",
             "B0041RRX6M": "🦆", "B09F9XTW8V": "🛁", "B0BX9VZZZY": "📹", "B01CKKOIZU": "🪥", "B094DSPJQB": "🧸", "B0DBQ82S37": "🍽️", "B0DHSF6J6Y": "👕", "B0DHSF7DP6": "🦖"}
    # Wiebke 07.12.: keep it small, only the products we are working on right now (own tracking ID each)
    KACHELN = [("B07HJ89ZL8", "dec2026_1-21", "كورة Oball", "img/prod-oball.jpg"),
               ("B01CKKOIZU", "dec2026_2-21", "فرشة سنان Jordan Step 1", "img/prod-zahnbuerste.jpg")]
    def kachel(asin, tag, name, photo):  # Rena's own photos of Theodor with the product
        href = f"https://www.amazon.eg/dp/{asin}?tag={tag}"
        return (f'<article class="prow"><a class="pimg" href="{href}" {ext}><img src="{photo}" alt="{name}" loading="lazy" style="object-fit:cover"></a>'
                f'<div><h3>{name}</h3><a class="pill" href="{href}" {ext}>شوفيه على Amazon ←</a></div></article>')
    plist = '<div class="plist">' + "".join(kachel(*k) for k in KACHELN) + '</div>'

    # Carousel 11.12. (Wiebke): Rena's own photos of Tito with the toys, each slide clickable, small sticker on the product, no prices, no bee socks
    # (asin, photo, sticker label, story line, dot x%, dot y%)
    KARUSSELL = [
        ("B0BCFSRQK9", "img/kar-puzzle.jpg", "بازل الأشكال الخشب", "القطع كبيرة وسهلة يمسكها بإيده الصغيرة.. وطبعًا لازم يجربها بسنانه الأول 😄", 60, 78),
        ("B094D42LRN", "img/kar-ringe.jpg", "لعبة الحلقات الخشب", "لسه بيتعلم يركّب الحلقات، بس لحد دلوقتي بيحب يعضّها أكتر", 74, 79),
        ("B09DG9YK7G", "img/kar-xylophon.jpg", "الإكسيليفون الملوّن", "أول مزيكا عملها لوحده.. ودوشة حلوة في البيت 🎶", 40, 78),
        ("B07HJ89ZL8", "img/kar-oball.jpg", "كورة Oball", "خفيفة وكلها فتحات، فبيعرف يمسكها من أي حتة", 54, 43),
        ("B09X9DPDBQ", "img/kar-armband.jpg", "خرز الأساور بالحروف", "ودي ليّا أنا: أسورة باسمه عملتها بنفسي من الخرز ده 🤍", 26, 31),
    ]
    KCSS = """<style>
.kar{padding:34px 0 6px}.kar h2{margin:0 0 6px}.kar .lead{margin:0 0 14px;color:#4E5B5D;max-width:40em}
.ktrack{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;padding:4px 2px 10px;scrollbar-width:none}.ktrack::-webkit-scrollbar{display:none}
.kslide{flex:0 0 min(78%,340px);scroll-snap-align:center;margin:0}
.kslide a{display:block;position:relative;border-radius:18px;overflow:hidden;box-shadow:0 4px 18px rgba(20,62,68,.14);text-decoration:none}
.kslide img{display:block;width:100%;aspect-ratio:3/4;object-fit:cover}
.kdot{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:#fff;border:3px solid var(--gold);box-shadow:0 0 0 0 rgba(242,163,139,.8);animation:kp 1.8s infinite}
@keyframes kp{70%{box-shadow:0 0 0 14px rgba(242,163,139,0)}100%{box-shadow:0 0 0 0 rgba(242,163,139,0)}}
.ktag{position:absolute;inset-inline:12px;bottom:12px;background:#fff;color:var(--plum-ink);border-radius:999px;padding:8px 14px;font-weight:700;font-size:.9rem;display:flex;justify-content:space-between;align-items:center;gap:8px;box-shadow:0 2px 10px rgba(0,0,0,.15)}
.ktag i{font-style:normal;background:var(--plum);color:#fff;border-radius:999px;padding:3px 10px;font-size:.78rem;white-space:nowrap}
.kslide figcaption{font-size:.92rem;color:#4E5B5D;margin:10px 4px 0}
.knav{display:flex;align-items:center;justify-content:center;gap:12px;margin-top:6px}
.knav button{border:1.5px solid var(--plum);background:#fff;color:var(--plum);border-radius:50%;width:38px;height:38px;font-size:1.1rem;cursor:pointer}
.kdots{display:flex;gap:6px}.kdots span{width:8px;height:8px;border-radius:50%;background:#C9D9DA}.kdots span.on{background:var(--plum)}
@media(prefers-reduced-motion:reduce){.kdot{animation:none}.ktrack{scroll-behavior:auto}}
</style>"""
    def kslide(i, asin, photo, label, line, x, y):
        href = amz(f"https://www.amazon.eg/dp/{asin}")
        return (f'<figure class="kslide"><a href="{href}" {ext} aria-label="{label}"><img src="{photo}" alt="تيتو و{label}" loading="{"eager" if i == 0 else "lazy"}">'
                f'<span class="kdot" style="left:{x}%;top:{y}%" aria-hidden="true"></span>'
                f'<span class="ktag">🛍️ {label}<i>شوفيها ←</i></span></a><figcaption>{line}</figcaption></figure>')
    KJS = """<script>(function(){var t=document.getElementById('ktrack');if(!t)return;var s=t.children,d=document.getElementById('kdots');
for(var i=0;i<s.length;i++)d.appendChild(document.createElement('span'));
function cur(){var r=t.getBoundingClientRect(),c=r.left+r.width/2,b=0,m=1e9;for(var i=0;i<s.length;i++){var q=s[i].getBoundingClientRect(),k=Math.abs(q.left+q.width/2-c);if(k<m){m=k;b=i}}return b}
function upd(){var c=cur();for(var i=0;i<d.children.length;i++)d.children[i].className=i==c?'on':''}
function go(n){var c=Math.max(0,Math.min(s.length-1,cur()+n));s[c].scrollIntoView({behavior:'smooth',block:'nearest',inline:'center'})}
document.getElementById('knext').onclick=function(){go(1)};document.getElementById('kprev').onclick=function(){go(-1)};
t.addEventListener('scroll',function(){clearTimeout(t._u);t._u=setTimeout(upd,60)});upd()})();</script>"""
    karussell = (f'{KCSS}<section class="kar wrap" id="karussell"><h2>أسبوع لعب مع تيتو 🧸</h2>'
                 f'<p class="lead">الأسبوع ده جربنا شوية لعب بسيطة في البيت، وتيتو قرر إن كل حاجة لازم تتجرب بالسنان الأول. اسحبي الصور، ولو عجبتك لعبة دوسي على الصورة وتشوفيها.</p>'
                 f'<div class="ktrack" id="ktrack">' + "".join(kslide(i, *k) for i, k in enumerate(KARUSSELL)) + '</div>'
                 '<div class="knav"><button type="button" id="kprev" aria-label="اللي قبلها">→</button><div class="kdots" id="kdots"></div>'
                 '<button type="button" id="knext" aria-label="اللي بعدها">←</button></div></section>' + KJS)

    # ------------------------------------------------------------ single product pages (link posts on Facebook, 11.12.)
    PPAGES = [("xylophon.html", "B09DG9YK7G", "img/p-xylophon.jpg", "الإكسيليفون اللي عمل عليه تيتو أول مزيكا 🎶",
               "اجروا يا بنات!! الإكسيليفون الخشب الملوّن اللي تيتو بيلعب عليه كل يوم",
               ["ألوانه بتشد عينه", "خشب، وسهل يخبط عليه بإيده الصغيرة", "أول مزيكا ليه.. ودوشة حلوة في البيت 🎶"])]
    for fn, asin, photo, title, lead, points in PPAGES:
        href = amz(f"https://www.amazon.eg/dp/{asin}")
        body = (f'<div class="page"><div class="sheet"><div class="wrap narrow" style="text-align:center">'
                f'<p class="hc" style="display:inline-block;border:1px solid var(--gold);border-radius:999px;padding:2px 12px;font-size:.8rem">إعلان</p>'
                f'<h1>{title}</h1><p>{lead}</p>'
                f'<a href="{href}" {ext}><img src="{photo}" alt="تيتو والإكسيليفون" style="width:min(100%,420px);border-radius:20px;display:block;margin:18px auto"></a>'
                f'<p><a class="pill" href="{href}" {ext} style="font-size:1.15rem;padding:14px 30px;background:var(--gold)!important;color:#4A1F12!important">شوفيه على Amazon ←</a></p>'
                '<ul style="text-align:start;max-width:28em;margin:22px auto">' + "".join(f"<li>{x}</li>" for x in points) + '</ul>'
                f'<p style="font-size:.85rem;color:#4E5B5D">الأسعار والعروض بتتغير، شوفي السعر على Amazon وقت الشراء.</p>'
                f'<p><a href="index.html#karussell">← كل لعب تيتو</a></p></div></div></div>')
        page(fn, f"{title} | {BRAND}", lead, body)

    # ------------------------------------------------------------ home
    home = hhero("حاجات ماما رينا", "أنا وابني، وكل اللي جربناه",
                 "أهلًا يا حبيبتي، أنا رينا. هنا هقولك زي ما بقول لأختي: إيه اللي في العروض دلوقتي، وإيه اللي يستاهل فلوسك.. وإيه اللي ميستاهلش.",
                 '<a class="pill" href="#karussell">تعالي شوفي ←</a>') + f"""
{karussell}
{PCSS}<section class="wrap" id="produkte" style="padding-top:34px"><h2>اللي جربناه أنا وابني في البيت</h2>
{plist}</section>
<section class="who wrap">
<div class="circle">{slot("05a")}{slot("05b")}</div>
<div><small>أنا مين؟</small><h2>ماما زيك، بس على البحر الأحمر</h2>
<p>أنا رينا، عايشة في دهب مع ابني الصغير. كل يوم بكتشف حاجة تسهّل اليوم أو تخلّيه يضحك، وبحب أحكيلك عنها زي ما بحكي لأختي.</p>
<p>ومش جاية أعلّم حد يا حبيبتي، أنا جاية أتعلّم معاكي.<br><span dir="ltr" lang="en">This is home now, and I learn from the mamas around me every day 🤍</span></p>
<p style="margin-top:16px"><a class="pill" href="about.html">اعرفيني أكتر</a></p></div>
</section>
<section class="news2"><div class="wrap">
<img src="img/mama-kiss-sq.jpg" alt="" loading="lazy">
<div><h2>تعالي نتكلم على Instagram 🤍</h2>
<p>هناك بتشوفي يومنا أنا وابني، ولما ألاقي حاجة حلوة بقولك عليها على طول.</p>
<p>محتاجة حاجة معيّنة؟ ابعتيلي وقوليلي، وأنا أدوّرلك زي ما بدوّر لنفسي.</p>
<p class="btns"><a class="pill" href="{IG}" rel="noopener" target="_blank">تابعيني على Instagram</a>
<a class="pill ghost" href="https://ig.me/m/hagatmamarena" rel="noopener" target="_blank">ابعتيلي رسالة</a></p></div>
</div></section>"""
    page("index.html", f"{BRAND} | عروض الماما والبيبي من Amazon",
         f"{BRAND}: عروض وقوايم للحمل والبيبي والطفل الصغير على Amazon.", home)

    # ------------------------------------------------------------ deals
    CATS = [("pregnancy", "الحمل"), ("baby", "البيبي"), ("toddler", "الطفل الصغير"), ("kids", "أطفال +3"),
            ("mama", "حياة الماما"), ("gifts", "هدايا"), ("ramadan", "رمضان والعيد")]
    LISTS = [
     ("pregnancy", "مخدة حمل", "pregnancy pillow"), ("pregnancy", "لبس حمل", "maternity dress"),
     ("pregnancy", "شنطة الولادة", "hospital bag maternity"), ("pregnancy", "كريمات علامات التمدد", "stretch marks cream pregnancy"),
     ("baby", "لبس المولود", "newborn baby clothes set"), ("baby", "الرضاعة والأكل", "nursing pillow"),
     ("baby", "عناية البيبي", "baby grooming kit"), ("baby", "وقت الحمام", "foldable baby bath"),
     ("baby", "أول أكل", "baby silicone feeding set"), ("baby", "عضّاضات التسنين", "baby teether"),
     ("toddler", "علب سناكس", "toddler snack cup"), ("toddler", "لعب تعليمية", "montessori toys toddler"),
     ("toddler", "السفر مع طفل", "toddler travel bag"), ("toddler", "جزم أطفال", "toddler shoes"),
     ("kids", "أول الحضانة", "kids backpack"), ("kids", "لانش بوكس", "kids bento lunch box"),
     ("gifts", "هدايا السبوع", "baby gift set newborn"), ("gifts", "هدايا للأطفال", "toddler gift"),
     ("gifts", "هدايا للماما", "gift for mom"), ("ramadan", "زينة رمضان", "ramadan decoration"),
     ("ramadan", "لبس العيد للأطفال", "kids eid dress"), ("toddler", "لعب الحمام", "baby bath toys"),
     ("mama", "شنطة البيبي", "diaper bag backpack"), ("mama", "منظّمات حاجات البيبي", "baby organizer storage"),
     ("mama", "دلع الماما", "skin care set women"), ("baby", "ترمومترات", "digital thermometer baby"),
    ]
    chips = "".join(f'<button type="button" class="mchip" data-v="{k}" aria-pressed="false">{t}</button>' for k, t in CATS)
    subs = "".join(f'<div class="subchips" data-v="{k}" hidden>' +
                   "".join(f'<a href="{s(q)}" {ext}>{t}</a>' for kk, t, q in LISTS if kk == k) + '</div>' for k, _ in CATS)
    tiles = "".join(f'<a data-v="{k}" href="{s(q)}" {ext}><span>{t}</span><small>القايمة كاملة على Amazon</small></a>' for k, t, q in LISTS)
    tgrid = "".join(f'<a href="deals-{k}.html"><b>{ic}</b>{t}<small>{len(items)} منتجات</small></a>' for k, t, ic, _, items in TOPICS)
    for k, t, ic, intro, items in []:  # topic pages paused (Wiebke 07.12.)
        body = (f'{PCSS}<div class="page"><div class="sheet"><div class="wrap narrow">'
                f'<p class="crumb"><a href="index.html">الرئيسية</a> ‹ <a href="deals.html">عروض Amazon</a></p>'
                f'<h1>{t}</h1><p>{intro} الأسعار بتتغير، فشوفي السعر على Amazon وقت الشراء.</p>'
                + "".join(prow(a, n, w, ic) for a, n, w in items) +
                f'<p style="margin-top:22px"><a href="deals.html">← كل المواضيع</a></p></div></div></div>')
        page(f"deals-{k}.html", f"{t} | {BRAND}", intro, body)

    deals = f"""{PCSS}<div class="page"><div class="sheet"><div class="wrap">
<h1>اللي جربناه أنا وابني</h1>
{plist}
</div></div></div>"""
    page("deals.html", f"عروض Amazon | {BRAND}", "عروض Amazon للحمل والبيبي والطفل الصغير والماما، مترتبة حسب الموضوع.", deals)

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

    # ------------------------------------------------------------ must haves
    MH = [
     dict(file="hospital-bag.html", en="Hospital Bag", title="شنطة الولادة: كل اللي هتحتاجيه",
          ex="القايمة اللي محتاجاها ليكي وللبيبي، من غير زيادات.",
          lead="جهّزي الشنطة من الأسبوع 34 تقريبًا. دي الحاجات اللي بجد هتحتاجيها ليكي وللبيبي.",
          items=[("قميص نوم بزراير للرضاعة", "nursing nightgown", "قفل من قدام يسهّل الرضاعة في المستشفى"), ("برا رضاعة", "nursing bra", "مريح ومن غير سلك"),
                 ("فوط ما بعد الولادة", "maternity pads", "خدي كمية كفاية لأول يومين"), ("شبشب وشراب", "women slippers", "أرضيات المستشفى ساقعة"),
                 ("لبس خروج للمولود", "newborn outfit", "مقاس المولود و0-3 شهور"), ("بامبرز مولود ومناديل", "newborn diapers", "باكو صغير يكفي"),
                 ("كرسي العربية للبيبي", "infant car seat", "لازم يكون جاهز قبل الخروج")],
          tips=["حطي ورق المستشفى والبطاقة في جيب لوحدهم فوق", "شنطة واحدة متوسطة أسهل من تلات شنط صغيرين", "جهّزي شنطة البيبي لوحدها عشان الكل يلاقي الحاجة بسرعة"]),
     dict(file="baby-care.html", en="Baby Care", title="عناية البيبي: هادية وآمنة",
          ex="طقم العناية اللي بنستخدمه كل يوم، من المقص لحد الكريم.",
          lead="مش محتاجة رف كامل. دول الأساسيات اللي بتخلّي العناية اليومية أسهل وأهدى.",
          items=[("طقم عناية للبيبي", "baby grooming kit", "مقص، فرشاة، ومِشط في شنطة واحدة"), ("ترمومتر رقمي", "digital thermometer baby", "أدق للبيبي الصغير"),
                 ("شفاط مناخير", "baby nasal aspirator", "للبرد والزكام"), ("كريم للحفاض", "diaper rash cream", "طبقة رفيعة كل تغيير"),
                 ("شاور جل لطيف للبيبي", "baby wash gentle", "من غير ريحة قوية"), ("فوطة بكابيشون", "hooded baby towel", "بتدفّي الراس بعد الحمام")],
          tips=["اختاري منتجات من غير ريحة قوية للأسابيع الأولى", "خلي طقم العناية في سلة واحدة جنب سرير التغيير", "اسألي دكتور الأطفال قبل أي منتج جديد للبشرة"]),
     dict(file="first-foods.html", en="First Foods", title="أول أكل للبيبي",
          ex="كل اللي محتاجاه لما البيبي يبدأ ياكل، من المعلقة للمريلة.",
          lead="أغلب الأطفال بيبدأوا أكل حوالين 6 شهور، والأهم تسألي دكتور الأطفال الأول. الأدوات دي بتخلّي البداية أسهل.",
          items=[("معالق سيليكون طرية", "baby silicone spoon", "طرية على اللثة"), ("مصاصة فاكهة", "baby fruit feeder", "فاكهة من غير خوف من الشرقة"),
                 ("طبق بيلزق", "baby suction bowl", "بيلزق في الترابيزة"), ("مريلة سيليكون بجيب", "silicone bib baby", "بيوفّر غسيل كتير"),
                 ("كوباية تعليم الشرب", "baby sippy cup", "بمسكتين"), ("كرسي أكل", "baby high chair", "بيتطبق لو المكان صغير")],
          tips=["السيليكون أسهل في الغسيل", "ابدأي بحاجة واحدة جديدة كل كام يوم", "اقعدي جنبه طول الأكل"]),
     dict(file="nursery-start.html", en="Nursery Start", title="أول يوم في الحضانة",
          ex="الشنطة الصغيرة اللي بتخلّي أول أسبوع في الحضانة أسهل.",
          lead="الحضانة بداية كبيرة. حاجات بسيطة مكتوب عليها اسمه بتفرق كتير في أول أسبوع.",
          items=[("شنطة ضهر صغيرة على مقاسه", "toddler backpack", "خفيفة ويقدر يشيلها لوحده"), ("لانش بوكس بخانات", "kids bento lunch box", "سهل يفتحه بنفسه"),
                 ("زمزمية مانعة للتسريب", "kids water bottle leak proof", "جرّبيها في البيت الأول"), ("ستيكرات بالاسم", "name labels kids clothes", "للهدوم والحاجات"),
                 ("طقم هدوم احتياطي", "toddler clothes set", "يفضل في الشنطة دايمًا")],
          tips=["اكتبي الاسم على كل حاجة، حتى الغطا", "خلي الطفل يختار لون الشنطة بنفسه", "أول يوم يكون قصير لو ينفع"]),
     dict(file="travel-toddler.html", en="Travel with Toddler", title="السفر مع طفل صغير",
          ex="من الطيارة للعربية: اللي بنشيله معانا في كل سفرية.",
          lead="إحنا ساكنين في دهب، فالمشاوير الطويلة جزء من حياتنا. دي القايمة اللي بتخلّي السفر أهدى.",
          items=[("عربية أطفال خفيفة للسفر", "lightweight travel stroller", "بتتطبق بإيد واحدة"), ("علب سناكس", "toddler snack cup", "من غير ما تتدلق"),
                 ("مخدة رقبة للأطفال", "kids neck pillow", "للنوم في العربية"), ("واقي شمس للأطفال", "kids sunscreen", "حماية عالية للبحر"),
                 ("قبعة شمس", "toddler sun hat", "بحزام تحت الدقن"), ("فرشة تغيير محمولة", "portable changing mat", "بتتطوي في الشنطة")],
          tips=["لعبة جديدة واحدة بتشتري لك ساعة هدوء", "السناكس في علب منفصلة أحسن من كيس كبير", "في جنوب سينا الشمس قوية، القبعة والواقي أساسيين"]),
     dict(file="bath-time.html", en="Bath Time", title="حمام البيبي من غير توتر",
          ex="البانيو اللي بيتطبق، والحاجات الصغيرة اللي بتخلّي الحمام لعب.",
          lead="في البيوت الصغيرة والسفر، البانيو اللي بيتطبق بيوفّر مكان كتير. إحنا بنستخدم واحد من Twistshake في دهب.",
          items=[("ترمومتر مية", "baby bath thermometer", "المية حوالين 37 درجة"), ("ألعاب حمام", "baby bath toys", "بتخلّي الحمام لعب"),
                 ("فوطة بكابيشون", "hooded baby towel", "دافية بعد الحمام"), ("كوز لشطف الشعر", "baby rinse cup", "المية ما تدخلش في عينه")],
          tips=["حضّري كل حاجة جنبك قبل ما تحطي البيبي", "متسيبيش البيبي لوحده في المية ولا ثانية", "الحمام قبل النوم بيهدّي كتير من الأطفال"],
          pick=("B09F9XTW8V", "بانيو Twistshake اللي بيتطبق", "ده البانيو اللي عندنا في دهب. بيتطبق ويتشال ورا الباب.")),
    ]
    for g in MH:
        boxes = ""
        if g.get("pick"):
            asin, name, why = g["pick"]
            boxes += (f'<h3 dir="ltr">{name}</h3><div class="pbox"><a href="{amz(f"https://www.amazon.eg/dp/{asin}")}" {ext} dir="ltr"><b>{name}</b></a>'
                      f'<p>{why}</p><a class="pill" href="{amz(f"https://www.amazon.eg/dp/{asin}")}" {ext} style="align-self:flex-start">شوفيه على Amazon</a></div>')
        for t, q, why in g["items"]:
            boxes += (f'<h3>{t}</h3><div class="pbox"><p>{why}</p>'
                      f'<a class="pill" href="{s(q)}" {ext} style="align-self:flex-start">الاختيارات على Amazon</a></div>')
        tips = "".join(f"<li>{x}</li>" for x in g["tips"])
        url = BASE + g["file"]
        pin = f"https://www.pinterest.com/pin/create/button/?url={quote(url, safe='')}&description={quote(g['title'])}"
        body = (f'<main><article class="wrap narrow article">'
                f'<p class="crumb"><a href="index.html">الرئيسية</a> ‹ <a href="guides.html">حاجات لازم للماما</a></p>'
                f'<h1>{g["title"]}</h1><p class="meta">آخر تحديث: {UPDATED} · ماما رينا</p>'
                f'{gimg(g, "4/5")}'
                f'<p class="lead">{g["lead"]}</p>{note}'
                f'<h2>اختياراتي</h2>{boxes}'
                f'<div class="sum"><h2>نصايح ماما رينا</h2><ul>{tips}</ul></div>'
                f'<div class="pinit"><h2>اعملي Pin للمقال ده</h2><p>عشان ماما تانية تلاقيه.</p><a class="pill" href="{pin}" rel="noopener" target="_blank">Pin on Pinterest</a></div>'
                f'<p class="meta">الاختيارات مبنية على استخدامنا وعلى المواصفات وتقييمات المشترين. راجعي السعر والتوافر وقت الشراء.</p>'
                f'</article></main>')
        page(g["file"], f'{g["title"]} | {BRAND}', g["ex"], body)

    gcards = "".join(f'<article class="gcard">{gimg(g, "4/3")}<h3>{g["title"]}</h3><p>{g["ex"]}</p><a class="pill" href="{g["file"]}">اقري أكتر</a></article>' for g in MH)
    old = "".join(f'<li><a href="{f}">{t}</a></li>' for f, t in OLD_GUIDES)
    guides = phero("حاجات لازم للماما", "حاجات لازم كل ماما تعرفها", n="01") + f"""<main class="wrap">
<div class="glist">{gcards}</div>
</main>"""
    page("guides.html", f"حاجات لازم للماما | {BRAND}", "قوايم للأم والبيبي: شنطة الولادة، العناية، أول أكل، الحضانة، السفر، الحمام.", guides)

    # ------------------------------------------------------------ whatsapp
    wa = phero("قناة WhatsApp", "العروض على WhatsApp، زي رسالة من أختك", n="01") + f"""<main class="wrap narrow">
<p style="margin-top:24px">في القناة ببعتلك العروض اللي تستاهل للماما والبيبي أول ما تنزل. من غير جروبات، ومن غير ما حد يشوف رقمك.</p>
<ul><li>بس اللي أنا نفسي كنت هشتريه</li><li>قوايم جديدة للماما والبيبي</li><li>تنبيه قبل مواسم التخفيضات: الجمعة البيضا ورمضان والعيد</li></ul>
<p style="margin-top:16px"><a class="pill" href="{WA}" rel="noopener" target="_blank">ادخلي قناة WhatsApp</a></p></main>"""
    page("whatsapp.html", f"قناة WhatsApp | {BRAND}", "قناة WhatsApp حاجات ماما رينا: العروض أول بأول.", wa)

    # ------------------------------------------------------------ about
    about = phero("عني", "تعالي نتعرّف", n="07") + f"""<main class="wrap narrow article">
<small style="margin-top:24px">أنا مين، وليه عملت الصفحة دي</small>
<h2>أهلًا يا حبيبتي، أنا رينا</h2>
<p>أنا ماما زيك، وبكبّر ابني الصغير في دهب على البحر الأحمر. اتربيت في ألمانيا، وهنا لقيت بيتي. كل حاجة بحكيلك عنها جربناها في البيت أو دوّرت عليها كويس، وبقولك اللي عجبني واللي ماعجبنيش، زي ما بقول لأختي.</p>
<p>ليه دهب؟ عشان بحب الدفا والشمس، وبحب الناس هنا وطيبتهم، وبحب الثقافة والحياة الهادية جنب البحر. هنا حسّيت إني في بيتي.</p>
<p>ومش جاية أعلّم حد يا حبيبتي، أنا جاية أتعلّم معاكي.<br><span dir="ltr" lang="en">This is home now, and I learn from the mamas around me every day 🤍</span></p>
<p>أغلب حاجات البيبي هنا بنطلبها أونلاين، فبقيت بدوّر وأقارن كتير. وقلت لنفسي: ليه ما أوفّرش عليكي التعب ده؟ عشان كده عملت حاجات ماما رينا، مكان صغير كده بينا، زي قعدة بنات.</p>
{slot("08", "16/9")}
<h2>مهمتي وقيمي</h2>
<h3>مهمتي</h3><p>إنك تعرفي إيه اللي يستاهل فلوسك.. وإيه اللي ميستاهلش، قبل ما تشتري.</p>
<h3>بيني وبينك</h3><ul><li>هقولك على طول لو جرّبت الحاجة بنفسي ولا لأ</li><li>مفيش حكم على حد، كل ماما أدرى ببيتها</li><li>مفيش أسعار مضروبة: السعر الحقيقي دايمًا على Amazon</li></ul>
<h2>وبكسب منين؟</h2>
<p>من لينكات Amazon. لو اشتريتي من لينك عندي، بيجيلي مبلغ صغير، والسعر عليكي زي ما هو بالظبط. التفاصيل في <a href="disclosure.html">الإفصاح عن العمولة</a>.</p>
</main>"""
    page("about.html", f"عن ماما رينا | {BRAND}", "مين ماما رينا، وليه حاجات ماما رينا موجودة.", about)
