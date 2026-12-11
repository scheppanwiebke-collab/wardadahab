#!/usr/bin/env python3
# Generates the Hagat Mama Rena static site (formerly Warda Dahab).
# out/site/      -> complete HTML documents, ready for any static host
# out/artifact/  -> index fragment for the preview page
import os, sys, html, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import ART
PHOTO = {"desert-trip.html": ('img/sinai-mountains.jpg', 'جبال جنوب سينا وقت الغروب')}
def pic(f):
    if f in PHOTO:
        src, alt = PHOTO[f]
        return f'<img class="art photo" src="{src}" alt="{alt}" loading="lazy">'
    return ART[f]
from tools import TOOLS, CSS as TOOL_CSS, JS as TOOL_JS
import mama
PAGES = []

BRAND = "حاجات ماما رينا"
BRAND_LATIN = "Hagat Mama Rena"
# Amazon store ID. Old ID wardadahab-21 is closed; set the new one here when Amazon issues it, then rebuild.
TAG = "hagatmamarena-21"
def amz(url):
    return url + (("&" if "?" in url else "?") + "tag=" + TAG if TAG else "")
UPDATED = "ديسمبر 2026"
OUT = sys.argv[1] if len(sys.argv) > 1 else "out"
BASE = "https://hagatmamarena.circway.com/"
ICON = "data:image/svg+xml," + "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230D3B47'/%3E%3Ccircle cx='32' cy='34' r='16' fill='%23D9A22B'/%3E%3C/svg%3E"

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Lexend:wght@400;500;600&family=Readex+Pro:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@400;600&display=swap">'

CSS = """
/* Layout: one calm reading column on a sea-white ground; a deep Red Sea band with a gold sun carries the brand */
:root{
  --bg:#F2F6F6; --surface:#FFFFFF; --fg:#10272F; --muted:#51666D; --line:#D5E0E1;
  --sea:#0D3B47; --on-sea:#EAF3F3; --gold:#D9A22B; --gold-ink:#7A5607; --rose:#A82650;
  --display:"Reem Kufi","IBM Plex Sans Arabic","Noto Kufi Arabic",Tahoma,sans-serif;
  --body:"IBM Plex Sans Arabic","Noto Sans Arabic","Segoe UI",Tahoma,sans-serif;
}
@media (prefers-color-scheme: dark){ :root:not([data-theme="light"]){
  --bg:#0A1B20; --surface:#11272E; --fg:#E4EDED; --muted:#9DB2B7; --line:#24414A;
  --sea:#0F3440; --on-sea:#EAF3F3; --gold:#E5B548; --gold-ink:#EBC566; --rose:#F08AA8; color-scheme:dark } }
:root[data-theme="dark"]{
  --bg:#0A1B20; --surface:#11272E; --fg:#E4EDED; --muted:#9DB2B7; --line:#24414A;
  --sea:#0F3440; --on-sea:#EAF3F3; --gold:#E5B548; --gold-ink:#EBC566; --rose:#F08AA8; color-scheme:dark }
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--body);font-size:17px;line-height:1.85}
.wrap{max-width:1040px;margin-inline:auto;padding-left:max(18px,env(safe-area-inset-left,0px));padding-right:max(18px,env(safe-area-inset-right,0px))}
.narrow{max-width:720px}
a{color:var(--rose);text-underline-offset:.2em}
a:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:4px}
h1,h2,h3{font-family:var(--display);line-height:1.35;text-wrap:balance;margin:0}
p{margin:0}
.top{background:var(--sea);color:var(--on-sea)}
.top .wrap{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 20px;padding-block:14px}
.brand{font-family:var(--display);font-weight:700;font-size:1.45rem;color:var(--on-sea);text-decoration:none;display:flex;align-items:center;gap:10px}
.brand i{width:16px;height:16px;border-radius:50%;background:var(--gold);display:inline-block}
.nav{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:.95rem}
.nav a{color:var(--on-sea);text-decoration:none;padding-block:4px;border-bottom:2px solid transparent}
.nav a:hover,.nav a[aria-current="page"]{border-bottom-color:var(--gold)}
.hero{background:linear-gradient(270deg,rgba(10,42,51,.82) 0%,rgba(10,42,51,.5) 45%,rgba(10,42,51,0) 85%),url(img/dahab-sunset.jpg) center 70%/cover,var(--sea);color:#F4F8F8;position:relative;overflow:hidden}
.hero .wrap{min-height:min(62vh,460px);display:flex;flex-direction:column;justify-content:center}
.photo{object-fit:cover;aspect-ratio:16/9}
.about-photos{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin:0}
.about-photos figure{margin:0;display:flex;flex-direction:column;gap:6px}
.about-photos img{border-radius:14px;aspect-ratio:3/4;object-fit:cover;width:100%}
.about-photos figcaption{font-size:.88rem;color:var(--muted)}
.hero .wrap{padding-block:44px 64px;position:relative}
.hero::after{display:none;content:"";position:absolute;inset-inline-end:-70px;bottom:-150px;width:300px;height:300px;border-radius:50%;background:var(--gold);opacity:.95}
.hero h1{font-size:clamp(2.1rem,7vw,3.6rem);font-weight:700;max-width:14ch;position:relative;z-index:1}
.hero h1 span{color:var(--gold)}
.hero p{max-width:34em;margin-top:16px;font-size:1.08rem;position:relative;z-index:1}
.hero .place{display:inline-block;margin-bottom:14px;font-size:.9rem;font-weight:600;color:var(--gold);position:relative;z-index:1}
main{display:flex;flex-direction:column;gap:56px;padding-block:44px 64px}
.sec-head{display:flex;flex-direction:column;gap:6px;margin-bottom:22px}
.sec-head h2{font-size:1.7rem}
.sec-head p{color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:22px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--fg);min-width:0}
.card:hover{border-color:var(--gold)}
.tag{align-self:flex-start;font-size:.8rem;font-weight:700;color:var(--gold-ink);border:1px solid var(--gold);border-radius:999px;padding:1px 12px}
.card h3{font-size:1.25rem}
.card p{color:var(--muted);font-size:.97rem}
.card .more{margin-top:auto;color:var(--rose);font-weight:600}
.how{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:26px}
.how div{border-top:3px solid var(--gold);padding-top:14px;display:flex;flex-direction:column;gap:6px}
.how h3{font-size:1.12rem}
.how p{color:var(--muted);font-size:.97rem}
.from{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:26px;display:flex;flex-direction:column;gap:12px}
.from h2{font-size:1.5rem}
.article{display:flex;flex-direction:column;gap:20px}
.crumb{font-size:.9rem;color:var(--muted)}
.article h1{font-size:clamp(1.8rem,5.5vw,2.6rem)}
.lead{font-size:1.15rem;color:var(--muted)}
.meta{font-size:.88rem;color:var(--muted)}
.note{font-size:.92rem;background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:12px 16px;color:var(--muted)}
.article h2{font-size:1.4rem;margin-top:14px}
.article ul,.article ol{margin:0;padding-inline-start:1.3em;display:flex;flex-direction:column;gap:6px}
.sum{background:var(--sea);color:var(--on-sea);border-radius:14px;padding:22px 24px;display:flex;flex-direction:column;gap:10px}
.sum h2{margin:0;color:var(--gold)}
.sum a{color:var(--on-sea)}
.art{display:block;width:100%;height:auto}
.hero-art{margin:0;border-radius:16px;overflow:hidden}
.card{overflow:hidden}
.card-art{display:block;margin:-22px -22px 4px;}
.card-art .art{aspect-ratio:16/9;object-fit:cover}
.pick{border:2px solid var(--gold);border-radius:14px;padding:22px 24px;display:flex;flex-direction:column;gap:10px;background:var(--surface)}
.pick h2{margin:0;font-size:1.3rem}
.btn{align-self:flex-start;background:var(--gold);color:#1B1403;font-weight:700;text-decoration:none;border-radius:10px;padding:10px 20px}
.btn:hover{filter:brightness(1.06)}
.foot{border-top:1px solid var(--line);color:var(--muted);font-size:.92rem}
.foot .wrap{padding-block:28px 40px;display:flex;flex-direction:column;gap:12px}
.foot nav{display:flex;flex-wrap:wrap;gap:6px 18px}
@media (max-width:520px){ body{font-size:16px} .hero::after{width:210px;height:210px;bottom:-120px;inset-inline-end:-60px} main{gap:44px} }
"""

NAV = [("index.html", "الرئيسية"), ("index.html#guides", "أدلة الشراء"), ("about.html", "عن الموقع"), ("contact.html", "تواصل معانا")]
FOOT = [("about.html", "عن الموقع"), ("disclosure.html", "الإفصاح عن العمولة"), ("privacy.html", "سياسة الخصوصية"), ("contact.html", "تواصل معانا")]

DISCLOSURE_SHORT = 'بعض اللينكات هنا لينكات عمولة من Amazon. لو اشتريتي من خلالها ممكن آخد عمولة صغيرة، من غير ما السعر يزيد عليكي. <a href="disclosure.html">التفاصيل هنا</a>.'


def header(cur):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f'<header class="top"><div class="wrap"><a class="brand" href="index.html"><i></i>{BRAND}</a><nav class="nav" aria-label="القائمة">{nav}</nav></div></header>'


def footer():
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in FOOT)
    return (f'<footer class="foot"><div class="wrap"><nav aria-label="روابط">{nav}</nav>'
            f'<p>بصفتنا شريك في برنامج أمازون للتسويق بالعمولة، بنكسب من عمليات الشراء المؤهلة. الأسعار والتوافر بيتغيّروا، والمرجع دايمًا صفحة المنتج على أمازون مصر.</p>'
            f'<p>© 2026 {BRAND} · {BRAND_LATIN} · دهب، جنوب سيناء</p></div></footer>')


# Paid-ad measurement without cookies or pixel.
# Ad links look like  …/air-fryer.html?utm_source=meta&utm_campaign=airfryer
# For such visits the Amazon button uses the Amazon tracking ID listed here for that campaign,
# so Amazon's reports show clicks and orders per campaign. Campaigns not listed keep the main tag.
# Create each tracking ID in the Amazon Associates account first, then add it here and rebuild.
AD_TAGS = {
    # "airfryer": "xxxxxxxx-21",
}
AD_JS = ("<script>(function(){var T=" + json.dumps(AD_TAGS) + ";var p=new URLSearchParams(location.search),c=p.get('utm_campaign')||'';"
         "if(p.get('utm_source')!=='meta'||!/^[a-z0-9_-]{1,40}$/.test(c))return;"
         "var q='utm_source=meta&utm_campaign='+c;"
         "document.querySelectorAll('a[href]').forEach(function(a){var h=a.getAttribute('href');"
         "if(h.indexOf('amazon.eg')>-1){if(T[c])a.setAttribute('href',/tag=/.test(h)?h.replace(/tag=[^&]+/,'tag='+T[c]):h+(h.indexOf('?')>-1?'&':'?')+'tag='+T[c]);}"
         "else if(!/^(https?:|mailto:|#)/.test(h)){var x=h.split('#');"
         "a.setAttribute('href',x[0]+(x[0].indexOf('?')>-1?'&':'?')+q+(x[1]?'#'+x[1]:''));}});})();</script>")


def og_img(fname):  # share image for link posts (Facebook card = Rena's own photo)
    if fname not in mama.OGIMG:
        return ""
    u = BASE + mama.OGIMG[fname]
    return (f'<meta property="og:image" content="{u}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{u}">\n')
def page(fname, title, desc, body):
    head = (f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<meta name="description" content="{html.escape(desc)}">\n'
            f'<meta name="p:domain_verify" content="a66c9a9bd515650bdc7a27c9345fa2a5">\n'
            f'<link rel="icon" href="{ICON}">\n<link rel="canonical" href="{BASE}{"" if fname=="index.html" else fname}">\n'
            f'<meta property="og:title" content="{html.escape(title)}">\n<meta property="og:description" content="{html.escape(desc)}">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:locale" content="ar_EG">\n<meta property="og:url" content="{BASE}{"" if fname=="index.html" else fname}">\n{og_img(fname)}{FONTS}\n<style>{CSS}{TOOL_CSS}{mama.MAMA_CSS}</style>\n')
    inner = f'<div dir="rtl" lang="ar">{mama.header_html(fname)}{body}{mama.footer_html()}</div>{TOOL_JS}{AD_JS}'
    full = ('<!doctype html>\n<html lang="ar" dir="rtl">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            f'{head}</head>\n<body>\n{inner}\n</body>\n</html>\n')
    os.makedirs(f"{OUT}/site", exist_ok=True)
    open(f"{OUT}/site/{fname}", "w", encoding="utf-8").write(full)
    if fname == "index.html":
        os.makedirs(f"{OUT}/artifact", exist_ok=True)
        open(f"{OUT}/artifact/index.html", "w", encoding="utf-8").write(head + inner + "\n")


# ---------------------------------------------------------------- guides
GUIDES = [
 dict(
  file="air-fryer.html", tag="المطبخ", q="قلاية هوائية",
  title="إزاي تختار قلاية هوائية مناسبة لبيتك",
  excerpt="الحجم، القدرة، ديجيتال ولا يدوي، والضمان. اللي تبص عليه قبل ما تدفع.",
  lead="القلاية الهوائية بقت موجودة في بيوت كتير في مصر، بس الأحجام والأسعار متفاوتة جدًا والأسماء كلها شبه بعض. الدليل ده بيقولك تبص على إيه بالظبط قبل ما تدفع، من غير كلام تسويق.",
  secs=[
   ("ابدأ بالحجم مش بالماركة", [
     "أكتر غلطة إن الواحد يشتري حجم صغير عشان السعر، وبعدين يلاقي نفسه بيطبخ على مرتين وتلاتة.",
     ["فرد أو اتنين: من 2 لـ 3.5 لتر", "أسرة من 3 لـ 4 أفراد: من 4 لـ 5.5 لتر", "أسرة أكبر أو عزومات: 6 لتر وطالع، أو موديل بدرجين"],
     "وخلّي بالك: الأكل لازم يتفرد طبقة واحدة عشان يتحمّر كويس. يعني سلة واسعة ومسطحة أهم من الرقم المكتوب باللتر. بص على مقاسات السلة نفسها في المواصفات."]),
   ("القدرة بالوات", [
     "للأحجام المتوسطة، قدرة من 1400 لـ 1700 وات بتسخّن بسرعة وبتحمّر كويس. الأقل من كده هتستوي برضه، بس هتاخد وقت أطول.",
     "القلاية جهاز حِمله عالي. شغّلها على فيشة سليمة لوحدها، ومتحطهاش على مشترك واحد مع سخان أو غلاية."]),
   ("ديجيتال ولا يدوي؟", [
     "اليدوي ببكرتين، واحدة للحرارة وواحدة للوقت. أرخص، وأعطاله أقل، وأي حد في البيت يعرف يشغله.",
     "الديجيتال أدق في الحرارة ومعاه برامج جاهزة. البرامج دي مش ضرورية؛ المهم إنك تقدر تظبط الحرارة والوقت بنفسك. لو الفرق في السعر كبير، اليدوي يكفي ويزيد."]),
   ("السلة والتنضيف", [
     ["سلة بتتفك بسهولة وطلاء مانع للالتصاق", "شوف في المواصفات لو ينفع تتغسل في غسالة الأطباق، لو عندك واحدة", "نضّف بإسفنجة ناعمة بس. السلك والمعالق المعدن بيخدشوا الطلاء", "الشباك الزجاج اللي بيوريك الأكل حاجة لطيفة، مش أساسية"]]),
   ("الضمان وقطع الغيار", [
     "اسأل سؤالين قبل الشراء: الضمان من وكيل في مصر ولا لأ، ومدته قد إيه. واحتفظ بالفاتورة.",
     "السلة هي أكتر جزء بيتهلك. لو الماركة ليها قطع غيار متوفرة في مصر، دي نقطة قوية في صالحها."]),
   ("أخطاء بتبوّظ النتيجة", [
     ["تملى السلة للآخر. الهوا لازم يلف حوالين الأكل", "تنسى تقلّب أو تهز السلة في نص الوقت", "تحط زيت كتير. معلقة صغيرة بالفرشة كفاية", "تحط ورق زبدة أو فويل يسد فتحات السلة كلها"]]),
  ],
  summary=["اختار الحجم على قد أسرتك، وبص على مساحة السلة", "قدرة من 1400 لـ 1700 وات للأحجام المتوسطة", "اليدوي يكفي لو الميزانية محدودة", "ضمان محلي مكتوب وفاتورة"],
 ),
 dict(
  file="power-bank.html", tag="إلكترونيات", q="باور بانك",
  title="باور بانك: السعة الحقيقية، سرعة الشحن، وإيه اللي يتاخد في الطيارة",
  excerpt="ليه الـ 10,000 مش بتشحن موبايلك 3 مرات، وإزاي تختار الوات الصح.",
  lead="الباور بانك شكله منتج بسيط، بس الأرقام المكتوبة على العلبة بتلخبط. هنا شرح الأرقام دي بالبلدي، عشان تشتري اللي يكفيك بالظبط.",
  secs=[
   ("السعة: الرقم المكتوب مش اللي بيوصل لموبايلك", [
     "السعة بتتكتب بالمللي أمبير (mAh). بس جزء من الطاقة بيضيع في التحويل والحرارة، فاللي بيوصل لموبايلك فعليًا حوالي 60 لـ 70% من الرقم.",
     ["10,000 مللي أمبير: شحنتين تقريبًا لموبايل متوسط. خفيف ويتشال في الجيب", "20,000 مللي أمبير: حوالي 4 شحنات. مناسب للسفر والرحلات، بس أتقل بشكل واضح", "أكبر من كده: للّابتوب أو لأكتر من شخص. وزنه بيقرب من نص كيلو وأكتر"]]),
   ("سرعة الشحن بالوات", [
     "السرعة بتتقاس بالوات (W). من 18 لـ 20 وات كفاية لأغلب الموبايلات. لو موبايلك بيدعم شحن أسرع، دوّر على باور بانك بيدعم نفس التقنية المكتوبة في مواصفات موبايلك، زي PD أو QC.",
     "والكابل بيفرق. كابل ضعيف هيخلي أسرع باور بانك يشحن ببطء."]),
   ("المنافذ", [
     ["منفذ USB-C بيشتغل دخول وخروج، يعني كابل واحد يكفي", "منفذين خروج لو بتشحن جهازين مع بعض، وخد بالك إن السرعة بتتقسم بينهم", "مؤشر للشحن المتبقي، لمبات أو شاشة صغيرة"]]),
   ("السفر بالطيارة", [
     "الباور بانك مكانه شنطة اليد بس، مش الشنط اللي بتتشحن. والحد المتعارف عليه عند أغلب شركات الطيران 100 وات/ساعة من غير إذن، يعني تقريبًا 27,000 مللي أمبير.",
     "لازم السعة تكون مكتوبة على الباور بانك نفسه. وراجع شروط شركة الطيران قبل السفر، لأن بعض الشركات بتمنع استخدامه أثناء الرحلة."]),
   ("الأمان", [
     ["اشتري ماركة معروفة ليها ضمان. البطارية الرديئة خطر حقيقي", "سعة خيالية بسعر رخيص جدًا معناها إن الرقم مش حقيقي", "متسيبوش في العربية في الشمس، خصوصًا في الصيف", "لو انتفخ أو سخن زيادة عن العادي، وقّف استخدامه فورًا"]]),
  ],
  summary=["احسب على 60 لـ 70% من السعة المكتوبة", "10,000 للاستخدام اليومي، 20,000 للسفر", "وات الباور بانك يناسب اللي موبايلك بيدعمه", "في الطيارة: شنطة اليد بس، وتحت 100 وات/ساعة"],
 ),
 dict(
  file="sunscreen.html", tag="العناية الشخصية", q="واقي شمس",
  title="واقي الشمس في مصر: SPF كام، وكمية قد إيه، وتجدده إمتى",
  excerpt="الفرق بين 30 و50 أصغر مما تتخيل. الكمية وإعادة الوضع هما اللي بيفرقوا.",
  lead="إحنا في دهب، والشمس هنا مش هزار أغلب السنة. واقي الشمس من الحاجات اللي ناس كتير بتشتريها صح وتستخدمها غلط. الدليل ده عن الاتنين.",
  secs=[
   ("رقم الـ SPF معناه إيه", [
     "الـ SPF بيقيس الحماية من أشعة UVB، اللي بتسبب الحرق. SPF 30 بيحجب حوالي 97% منها، و SPF 50 حوالي 98%. يعني الفرق بينهم صغير.",
     "للاستخدام اليومي في المدينة، 30 مناسب. للبحر والصحرا والقعدة الطويلة في الشمس، خليه 50."]),
   ("دوّر على «واسع الطيف»", [
     "الـ SPF لوحده مش كفاية. أشعة UVA بتدخل أعمق في الجلد وليها دور في التصبغات وعلامات السن. دوّر على عبارة Broad Spectrum، أو علامة PA وجنبها علامات +. كل ما زادت العلامات زادت الحماية."]),
   ("الكمية: أكتر مما إنت متعود", [
     ["للوش والرقبة: خط بطول صباعين، السبابة والوسطى", "للجسم كله: حوالي 30 مل، يعني قد فنجان قهوة صغير", "متنساش الودان، ورا الرقبة، وضهر الرجلين"],
     "لو بتحط نص الكمية، بتاخد حماية أقل بكتير من المكتوب على العلبة."]),
   ("تجدده إمتى", [
     "كل ساعتين في الشمس، وبعد النزول في المية أو العرق الكتير، حتى لو مكتوب عليه مقاوم للمية. العبارة دي معناها إنه بيستحمل 40 أو 80 دقيقة في المية حسب المكتوب، مش طول اليوم."]),
   ("اختار على حسب بشرتك", [
     ["بشرة دهنية: قوام خفيف، جل أو فلويد، ومكتوب عليه إنه مش بيسد المسام", "بشرة جافة: قوام كريمي فيه ترطيب", "بشرة حساسة أو أطفال: واقي معدني، أكسيد الزنك أو ثاني أكسيد التيتانيوم، ومن غير عطر"]]),
   ("في البحر", [
     "لو نازل سنوركلينج أو غطس عند الشعاب، تيشيرت السباحة بكم طويل بيحميك أحسن من أي كريم وبيقلل الكمية اللي بتنزل في المية. وناس كتير هنا بتفضّل الواقي المعدني للسبب ده."]),
   ("الصلاحية والتخزين", [
     "بص على تاريخ الصلاحية، وعلى رمز العلبة المفتوحة اللي بيقولك يفضل صالح كام شهر بعد الفتح. ومتسيبوش في العربية أو في الشمس المباشرة؛ الحرارة بتبوّظ التركيبة."]),
  ],
  summary=["30 لليوم العادي، 50 للبحر والصحرا", "لازم يكون واسع الطيف", "صباعين للوش، وجدّد كل ساعتين", "الدليل ده معلومات عامة مش نصيحة طبية. لو عندك مشكلة جلدية اسأل دكتور"],
 ),
 dict(
  file="desert-trip.html", tag="رحلات وتخييم", q="مستلزمات تخييم",
  title="شنطة رحلة الصحرا في سينا: إيه اللي تاخده وإيه اللي تسيبه",
  excerpt="من ناس عايشة في دهب: المية، اللبس، الكشاف، وأهم حاجة بتتنسي.",
  lead="إحنا عايشين في دهب، والصحرا والجبال على بُعد دقايق. القايمة دي للّي طالع سفاري أو بايت ليلة تخييم في جنوب سينا لأول مرة، ومش عايز يشيل حاجة مالهاش لازمة.",
  secs=[
   ("المية أول حاجة", [
     "احسب على الأقل 3 لتر للفرد في اليوم، وأكتر في الصيف أو لو فيه مشي كتير. زمزمية بتتملى تاني أحسن من أزايز بلاستيك صغيرة هتشيل همّها وإنت راجع.",
     "وخد معاك أملاح معالجة الجفاف. كيس صغير وزنه ولا حاجة، وبيفرق جدًا لو حد تعب من الحر."]),
   ("اللبس: طبقات", [
     "الصحرا بتخدع. النهار حر والليل برد، والفرق بينهم كبير. وفي الشتا، في الجبال العالية ناحية سانت كاترين، الحرارة بالليل ممكن تنزل تحت الصفر.",
     ["تيشيرت خفيف بكم طويل للنهار، بيحمي من الشمس أحسن من الكت", "جاكيت أو فليس للّيل، حتى في الصيف خد حاجة خفيفة", "شال أو كوفية: للشمس، والتراب، والبرد", "طاقية ونضارة شمس"]]),
   ("الجزمة", [
     "جزمة مقفولة بنعل ماسك في الأرض. الشبشب والصندل المفتوح مش بتوع صخر ورمل سخن. ولو الجزمة جديدة، البسها كام يوم قبل الرحلة."]),
   ("الكشاف", [
     "كشاف راس مش كشاف إيد، عشان إيديك تفضل فاضية. ومعاه بطاريات احتياطي أو يكون بيتشحن. نور الموبايل مش بديل، وهيخلّص بطاريتك."]),
   ("النوم", [
     "لو المخيم مش موفّر، خد سليبنج باج. بص على درجة «الراحة» المكتوبة عليه مش درجة «الحد الأقصى»، واختار درجة أقل شوية من الجو المتوقع. ومرتبة خفيفة تحتيه بتعزل برد الأرض."]),
   ("حاجات صغيرة بتفرق", [
     ["باور بانك مشحون. مفيش كهربا ولا شبكة في أغلب الأماكن", "شنطة إسعافات صغيرة: بلاستر، مطهّر، مسكّن، وأدويتك الشخصية", "واقي شمس ومرطب شفايف", "مناديل مبلولة وكيس للزبالة. اللي طلع معاك يرجع معاك", "البطاقة أو الباسبور. فيه كماين على طرق جنوب سينا"]]),
   ("وأهم حاجة", [
     "اطلع مع دليل بدوي من أهل المنطقة. هما عارفين الطرق والمية والجو، والرحلة معاهم أأمن وأحلى بكتير."]),
  ],
  summary=["3 لتر مية للفرد في اليوم على الأقل", "طبقات لبس: النهار حر والليل برد", "جزمة مقفولة وكشاف راس", "كيس زبالة وبطاقتك الشخصية"],
  extra='<p>محتاج باور بانك للرحلة؟ اقرا <a href="power-bank.html">دليل الباور بانك</a>. ولواقي الشمس اقرا <a href="sunscreen.html">دليل واقي الشمس</a>.</p>',
 ),
 dict(
  file="amazon-safe.html", tag="نصايح شراء", q=None,
  title="إزاي تشتري من أمازون مصر وإنت مطمّن",
  excerpt="البائع، التقييمات، الضمان، والاسترجاع. سبع حاجات تراجعها قبل ما تدوس «اشتري».",
  lead="الشراء أونلاين مريح، بس الغلطة فيه بتكلف وقت ومشاوير. دي الحاجات اللي بنراجعها إحنا قبل أي طلب.",
  secs=[
   ("مين اللي بيبيع؟", [
     "في صفحة المنتج هتلاقي سطر بيقول المنتج بيتباع من مين وبيتشحن من مين. مش كل اللي على أمازون بيبيعه أمازون نفسه. لو البائع طرف تاني، ادخل على صفحته وشوف تقييمه وعدد التقييمات."]),
   ("اقرا التقييمات صح", [
     ["ركّز على التقييمات اللي عليها علامة «عملية شراء موثّقة»", "اقرا تقييمات الـ 3 نجوم. دي غالبًا أصدق حاجة، فيها المميزات والعيوب", "شوف صور العملاء مش صور البائع", "اتأكد إن التقييمات عن نفس المنتج ونفس الموديل"]]),
   ("قارن برقم الموديل مش بالاسم", [
     "منتجين اسمهم شبه بعض ممكن يكون الفرق بينهم كبير في المواصفات. انسخ رقم الموديل وقارن بيه، وراجع المواصفات المكتوبة في جدول التفاصيل."]),
   ("الضمان", [
     "اسأل: الضمان محلي من وكيل في مصر ولا دولي؟ ومدته قد إيه؟ الأجهزة الكهربائية والموبايلات بالذات، الضمان المحلي فيها بيفرق."]),
   ("الاسترجاع", [
     "سياسة الاسترجاع بتختلف من منتج لمنتج. اقراها في صفحة المنتج نفسها قبل الشراء، وخد بالك من المدة والشروط، خصوصًا في المنتجات الشخصية والملابس."]),
   ("السعر", [
     "نسبة الخصم المكتوبة مش دايمًا بتحكي الحكاية كلها. لو مش مستعجل، حط المنتج في القايمة وتابع سعره كام يوم. وفي مواسم العروض الكبيرة زي الجمعة البيضاء، قارن بالسعر اللي كنت شايفه قبلها."]),
   ("عند الاستلام", [
     "صوّر فيديو وإنت بتفتح الكرتونة، من أول اللزق لحد المنتج. لو فيه كسر أو حاجة ناقصة، الفيديو ده بيسهّل عليك الشكوى جدًا. واحتفظ بالكرتونة لحد ما تتأكد إن كل حاجة سليمة."]),
  ],
  summary=["اعرف مين البائع وتقييمه", "اقرا تقييمات الـ 3 نجوم والمشتريات الموثّقة", "ضمان محلي للأجهزة", "اقرا سياسة الاسترجاع قبل الشراء، وصوّر فتح الكرتونة"],
 ),
]


GUIDES[4:4] = [
 dict(
  file="fan-or-cooler.html", tag="البيت", q="مبرد هواء",
  title="مروحة ولا مبرّد هواء ولا تكييف؟ إزاي تختار لصيف مصر",
  excerpt="المبرّد بيشتغل كويس في الجو الناشف وبيتعب في الرطوبة. اعرف إيه اللي يناسب مدينتك.",
  lead="الصيف في مصر طويل، وفاتورة الكهربا بتعلى معاه. قبل ما تختار، اعرف كل جهاز بيبرّد إزاي، وإمتى بيشتغل كويس وإمتى بيخذلك.",
  secs=[
   ("المروحة: بتحرّك الهوا، مش بتبرّده", [
     "المروحة مش بتنزّل حرارة الأوضة. هي بتحرّك الهوا على جسمك فبتحس ببرودة. استهلاكها قليل جدًا، وده بيخليها أرخص حل للتشغيل طول اليوم.",
     ["مروحة سقف: لأوضة كاملة وبتوفّر مساحة", "مروحة عمود: تتنقل من أوضة لأوضة، ودوّر على واحدة بتلف يمين وشمال", "مروحة برج: شكلها أنضف وأهدى في الصوت، بس الهوا بتاعها أخف"]]),
   ("المبرّد: ممتاز في الجو الناشف بس", [
     "مبرّد الهوا بيمرّر الهوا على مية أو تلج، والمية لما بتتبخّر بتبرّد الهوا. الفكرة دي بتشتغل كويس لما الجو ناشف، زي الصعيد وجنوب سينا بعيد عن البحر.",
     "في الجو الرطب، زي إسكندرية والساحل، المية مش بتتبخّر بسهولة، فالتبريد بيضعف والأوضة بتبقى رطبة ومكتومة. لو إنت في مدينة ساحلية، فكّر مرتين.",
     ["سيب شباك مفتوح شوية والمبرّد شغال، عشان الرطوبة تخرج", "شوف حجم خزان المية: كل ما كبر قلّ ما تملاه", "نضّف الفلتر والخزان كل أسبوع عشان الريحة"]]),
   ("التكييف: الأقوى والأغلى", [
     "التكييف هو الوحيد اللي بيبرّد الأوضة فعلًا مهما كانت الرطوبة. بس سعره أعلى، وتركيبه محتاج فني، واستهلاكه للكهربا أعلى بكتير.",
     "لو هتشتري تكييف، القدرة بالحصان لازم تناسب مساحة الأوضة، واسأل عن نظام الإنفرتر لأنه بيوفّر في الاستهلاك على المدى الطويل. ده موضوع محتاج دليل لوحده."]),
   ("طيب أختار إيه؟", [
     ["ميزانية قليلة أو استخدام طول اليوم: مروحة", "جو ناشف وعايز تبريد أحسن من المروحة: مبرّد", "جو رطب أو حر شديد في أوضة نوم: تكييف لو الميزانية تسمح", "في كل الحالات: ستارة تقيلة على الشباك اللي عليه شمس بتفرق جدًا"]]),
  ],
  summary=["المروحة بتحرّك الهوا ومش بتبرّده", "المبرّد ممتاز في الجو الناشف وضعيف في الرطوبة", "التكييف الأقوى، وخلي القدرة على قد الأوضة", "مبرّد في الساحل؟ فكّر مرتين"],
 ),
 dict(
  file="water-filter.html", tag="البيت", q="فلتر مياه",
  title="فلتر المية للبيت: إبريق، حنفية، ولا مراحل تحت الحوض؟",
  excerpt="كل نوع بيشيل إيه، وبيتكلّف قد إيه في الشمعات على مدار السنة.",
  lead="ناس كتير في مصر بتشتري مية معدنية أو بتركّب فلتر. الاختيار بين أنواع الفلاتر بيفرق في الطعم والتكلفة، والأهم إنك تعرف كل نوع بيعمل إيه وبيعجز عن إيه.",
  secs=[
   ("الأنواع الأساسية", [
     ["إبريق فلتر: أرخص بداية، مش محتاج تركيب، بيحسّن الطعم والريحة. كميته محدودة", "فلتر على الحنفية: بيتركّب في دقايق، وفيه مفتاح للمية المفلترة والعادية", "فلتر مراحل تحت الحوض: من 3 لـ 7 مراحل. أقوى في التنقية، ومحتاج تركيب ومساحة", "فلتر تناضح عكسي (RO): بيشيل نسبة كبيرة من الأملاح الذائبة، بس بيهدر جزء من المية"]]),
   ("الشمعات هي التكلفة الحقيقية", [
     "سعر الفلتر نفسه مش هو الحكاية. اسأل: الشمعة بتتغير كل قد إيه، وبكام، ومتوفرة في مصر ولا لأ؟ احسب تكلفة سنة كاملة قبل ما تقارن بين نوعين.",
     "الشمعة اللي عدّى ميعادها مش بس بتبطّل تشتغل، دي ممكن تبقى مكان تتجمع فيه البكتيريا. التزم بالمواعيد المكتوبة."]),
   ("اعرف مياهك الأول", [
     "مش كل البيوت محتاجة نفس الحل. لو المشكلة في الطعم وريحة الكلور، فلتر كربون بسيط ممكن يكفي. لو عندك خزان على السطح أو مواسير قديمة، فلتر بمراحل أنسب. ولو عايز تعرف بالظبط، فيه أقلام بتقيس الأملاح الذائبة (TDS) بسعر قليل."]),
   ("قبل الشراء", [
     ["مساحة تحت الحوض لو هتختار مراحل", "ضغط المية في بيتك، لأن بعض الأنظمة محتاجة طلمبة", "التركيب: هل البائع بيركّب ولا محتاج سباك", "ضمان مكتوب على الجهاز، وتوفر الشمعات"]]),
  ],
  summary=["إبريق للطعم والبداية، مراحل للتنقية الأقوى", "احسب تكلفة الشمعات لسنة كاملة", "غيّر الشمعة في ميعادها", "اعرف مشكلة مياهك قبل ما تختار"],
 ),
 dict(
  file="earbuds.html", tag="إلكترونيات", q="سماعات بلوتوث",
  title="سماعات بلوتوث لاسلكية: إيه اللي يفرق فعلًا وإيه اللي كلام إعلانات",
  excerpt="البطارية، عزل الضوضاء، المايك في المكالمات، والمقاومة للعرق.",
  lead="السماعات اللاسلكية بقت في كل حتة وبكل الأسعار. هنا هتعرف تفرّق بين المواصفات اللي هتحس بيها في يومك والمواصفات اللي مكتوبة عشان العلبة تبقى أحلى.",
  secs=[
   ("البطارية: رقمين مش رقم واحد", [
     "هتلاقي رقم للسماعة لوحدها، ورقم تاني مع العلبة. الأهم في يومك هو رقم السماعة لوحدها. من 5 لـ 6 ساعات كفاية لأغلب الناس، ولو بتسافر كتير دوّر على أكتر.",
     "الأرقام دي بتتقاس على صوت متوسط ومن غير عزل ضوضاء. مع العزل، احسب أقل بساعة أو اتنين."]),
   ("عزل الضوضاء", [
     "العزل النشط (ANC) بيفرق جدًا في المواصلات والطيارة والأماكن الزحمة. لو أغلب استخدامك في البيت أو في الجيم، مش لازم تدفع زيادة عشانه."]),
   ("المايك في المكالمات", [
     "لو بتكلّم في الشارع كتير، ده أهم من جودة المزيكا. اقرا التقييمات بتاعة المكالمات تحديدًا، وشوف هل الناس بتقول إن الطرف التاني بيسمعهم كويس في الدوشة."]),
   ("مقاومة العرق والمية", [
     ["IPX4: بتستحمل العرق ورشّة مية. كفاية للجيم والجري", "IPX5 أو IPX7: أقوى، للي بيتمرّن في الشمس أو تحت المطر", "ولا واحدة فيهم معمولة للسباحة إلا لو مكتوب كده صراحة"]]),
   ("حاجات صغيرة بتفرق", [
     ["شحن USB-C عشان كابل واحد لكل حاجاتك", "مقاسات مختلفة من الأطراف السيليكون في العلبة. الثبات في الودن بيأثر على الصوت والعزل", "تحكم باللمس تقدر تغيّره من التطبيق", "التوصيل بجهازين في نفس الوقت، لو بتنقل بين الموبايل واللابتوب"]]),
  ],
  summary=["قارن بطارية السماعة لوحدها", "العزل النشط للمواصلات والسفر", "المايك أهم من المزيكا لو بتكلّم كتير", "IPX4 كفاية للجيم"],
 ),
 dict(
  file="snorkel.html", tag="رحلات وتخييم", q="ماسك سنوركل",
  title="ماسك وسنوركل لأول مرة: إزاي تختار طقم مريح ومش بيدخّل مية",
  excerpt="اختبار المقاس في 5 ثواني، والفرق بين الماسك الكامل والعادي، ونصايح من دهب.",
  lead="دهب من أحلى أماكن السنوركلينج في العالم، والشعاب على بعد خطوات من الشط. الطقم المناسب بيفرق بين ساعة ممتعة تحت المية وساعة بتطلّع فيها مية من الماسك كل دقيقتين.",
  secs=[
   ("اختبار المقاس في 5 ثواني", [
     "حط الماسك على وشك من غير ما تلبس الأستك. اسحب نفس خفيف من مناخيرك وسيب إيديك. لو الماسك فضل لازق في وشك لوحده، المقاس مناسب. لو وقع، مش مناسب لوشك مهما كان نوعه.",
     "ولو عندك دقن، ده بيخلّي المية تدخل أسهل. شوية فازلين على حرف الماسك ممكن يساعد."]),
   ("الماسك الكامل ولا العادي؟", [
     "الماسك الكامل اللي بيغطي الوش كله شكله مريح للمبتدئين، وبيخليك تتنفس من مناخيرك وبقك. بس لو الموديل رديء أو مش مقاسك، ممكن يتجمع فيه ثاني أكسيد الكربون. لو اخترته، اشتري ماركة معروفة ومتعملش بيه غطس تحت السطح.",
     "الماسك العادي مع السنوركل المنفصل هو الأكتر انتشارًا عند المدربين والغواصين. أسهل في تفريغ المية، وينفع تنزل بيه تحت السطح."]),
   ("العدسة والجلدة", [
     ["عدسة زجاج مقسّى (Tempered Glass) مش بلاستيك", "جلدة سيليكون طرية، مش بلاستيك ناشف", "لو نظرك ضعيف، فيه ماسكات بتقبل عدسات طبية"]]),
   ("السنوركل نفسه", [
     "السنوركل اللي في أعلاه صمام (Dry Top) بيقفل لو موجة غطّته، وده مريح جدًا للمبتدئين. والصمام اللي تحت بيسهّل طرد المية."]),
   ("الزعانف ومنع الشبّورة", [
     "الزعانف مش أساسية في الشعاب القريبة، بس بتوفّر مجهود كبير. ولمنع الشبورة على العدسة: افرك العدسة الجديدة من جوه بمعجون أسنان مرة واحدة واشطفها، وقبل كل نزلة استخدم سائل مانع الشبورة أو شوية شامبو أطفال مخفّف."]),
   ("احترم الشعاب", [
     ["متقفش على الشعاب ومتلمسهاش. اللي بيتكسر بياخد سنين يرجع", "متأكّلش السمك", "تيشيرت سباحة بدل كمية كبيرة من الكريم", "انزل من المداخل المحددة، ومتنزلش لوحدك لو مش واثق في عومك"]]),
  ],
  summary=["اختبار الشفط قبل أي حاجة", "عدسة زجاج مقسّى وجلدة سيليكون", "سنوركل بصمام علوي للمبتدئين", "متقفش على الشعاب"],
  extra='<p>طالع دهب؟ اقرا كمان <a href="sunscreen.html">دليل واقي الشمس</a> و<a href="desert-trip.html">شنطة رحلة الصحرا</a>.</p>',
 ),
]

PICKS = {
 "air-fryer.html": ("B0GD7K4M6Z", "Fresh Air Fryer FAF-D1500B، سعة 5 لتر", ["5 لتر: مناسبة لأسرة من 3 لـ 4 أفراد", "قدرة 1500 وات، في النطاق اللي بننصح بيه", "ماركة مصرية، والضمان والصيانة أسهل محليًا", "شاشة ديجيتال لضبط الحرارة والوقت"]),
 "power-bank.html": ("B0FRGNN2CR", "Anker باور بانك 10,000 مللي أمبير، 22.5 وات", ["10,000 مللي أمبير: حوالي شحنتين لموبايل متوسط", "22.5 وات: أسرع من الحد الأدنى اللي محتاجه أغلب الموبايلات", "منفذ USB-C ومعاه كابل", "أقل بكتير من حد الطيارة، ينفع في شنطة اليد"]),
 "sunscreen.html": ("B09SLF5ZH8", "La Roche-Posay Anthelios UVMune 400 Invisible Fluid SPF50+", ["SPF 50+ للبحر والصحرا", "واسع الطيف وبيغطي UVA الطويلة", "قوام سايل خفيف يناسب البشرة الدهنية والجو الحر", "من أكتر الواقيات تقييمًا على أمازون مصر"]),
 "desert-trip.html": ("B0B56HFXDM", "كشاف راس بيتشحن USB، قوة 300 لومن", ["كشاف راس: إيديك تفضل فاضية", "بيتشحن بالـ USB، يعني ينفع تشحنه من الباور بانك", "خفيف، ومناسب لليلة في المخيم", "تقييمات كتير من مشترين في مصر"]),
 "fan-or-cooler.html": ("B09T3SYPSX", "Tefal Silence Force VG4130EE مروحة عمود", ["مروحة عمود بتتنقل من أوضة لأوضة", "صوت هادي، مناسبة لأوضة النوم", "ريموت وتايمر لحد 8 ساعات", "استهلاك قليل مقارنة بالتكييف"]),
 "water-filter.html": ("B01MZZI7OI", "BRITA إبريق فلتر MAXTRA ومعاه 3 شمعات", ["إبريق: أسهل بداية ومش محتاج تركيب", "بيقلل الكلور والجير، يعني طعم وريحة أحسن", "3 شمعات في العلبة، والشمعات البديلة متوفرة على أمازون مصر", "من أكتر الفلاتر تقييمًا على الموقع"]),
 "earbuds.html": ("B0GNSJBNQM", "Soundcore R60i NC سماعات لاسلكية بعزل نشط", ["عزل ضوضاء نشط للمواصلات والسفر", "6 مايكات للمكالمات", "من Soundcore التابعة لـ Anker", "سعر متوسط مقارنة بالسماعات اللي فيها عزل"]),
 "snorkel.html": ("B0CVX11NH9", "طقم ماسك وسنوركل للكبار، عدسة زجاج مقسّى", ["عدسة زجاج مقسّى مانعة للشبورة", "سنوركل بصمام علوي (Dry Top) ضد دخول المية", "ماسك عادي مع سنوركل منفصل، زي ما بننصح", "اعمل اختبار الشفط أول ما يوصلك"]),
}


def render_block(b):
    if isinstance(b, list):
        return "<ul>" + "".join(f"<li>{x}</li>" for x in b) + "</ul>"
    return f"<p>{b}</p>"


for g in GUIDES:
    secs = "".join(f"<h2>{h}</h2>" + "".join(render_block(b) for b in blocks) for h, blocks in g["secs"])
    summ = "".join(f"<li>{x}</li>" for x in g["summary"])
    cta = ""
    pk = PICKS.get(g["file"])
    if pk:
        asin, name, why = pk
        lis = "".join(f"<li>{x}</li>" for x in why)
        cta = (f'<section class="pick"><span class="tag">اختيار مناسب</span><h2>{name}</h2>'
               f'<p>اخترناه لأنه بيطابق اللي في الدليل ده:</p><ul>{lis}</ul>'
               f'<p class="meta">مش جرّبناه بنفسنا. الاختيار مبني على المواصفات وتقييمات المشترين على أمازون مصر. راجع السعر والتوافر وقت الشراء.</p>'
               f'<a class="btn" href="{amz(f'https://www.amazon.eg/dp/{asin}')}" rel="nofollow sponsored noopener" target="_blank">شوفه على أمازون مصر</a></section>')
    if g["q"]:
        from urllib.parse import quote
        cta += f'<p><a href="{amz('https://www.amazon.eg/s?k=' + quote(g["q"]))}" rel="nofollow sponsored noopener" target="_blank">أو شوف كل الاختيارات المتاحة على أمازون مصر</a></p>'
    body = (f'<main><article class="wrap narrow article">'
            f'<p class="crumb"><a href="index.html">الرئيسية</a> ‹ <a href="guides.html">حاجات لازم للماما</a> ‹ {g["tag"]}</p>'
            f'<h1>{g["title"]}</h1><p class="lead">{g["lead"]}</p>'
            f'<p class="meta">آخر تحديث: {UPDATED} · فريق {BRAND}</p>'
            f'<figure class="hero-art">{pic(g["file"])}</figure>'
            f'<div class="sum"><h2>باختصار</h2><ul>{summ}</ul></div>'
            f'{TOOLS.get(g["file"], "")}'
            f'<p class="note">{DISCLOSURE_SHORT}</p>'
            f'{secs}{g.get("extra", "")}{cta}'
            f'</article></main>')
    page(g["file"], f'{g["title"]} | {BRAND}', g["excerpt"], body)

# ---------------------------------------------------------------- mama pages (home, deals, codes, guides, whatsapp, about)
mama.build(page, amz, BRAND, DISCLOSURE_SHORT, UPDATED, [(g["file"], g["title"]) for g in GUIDES])

# ---------------------------------------------------------------- static pages
def simple(fname, title, desc, inner):
    page(fname, f"{title} | {BRAND}", desc,
         f'<main><article class="wrap narrow article"><h1>{title}</h1>{inner}</article></main>')

simple("disclosure.html", "الإفصاح عن العمولة", "إزاي الموقع بيكسب، وإيه علاقتي بـ Amazon.", f"""
<p class="lead">عايزاكي تعرفي بوضوح الموقع ده بيكسب إزاي.</p>
<h2>لينكات Affiliate</h2>
<p>{BRAND} مشترك في برنامج Amazon Associates. لو دوستي على لينك عندي واشتريتي من Amazon، ممكن آخد نسبة صغيرة من Amazon.</p>
<h2>ده بيأثر عليكي إزاي</h2>
<ul><li>السعر اللي بتدفعيه زي ما هو، مش بيزيد</li><li>مش باخد فلوس من براندات عشان أكتب عنها</li><li>العمولة مش بتحدد أنا برشّح إيه. لو الأرخص يكفي، بقول كده</li><li>على Instagram بكتب #إعلان على كل بوست فيه لينكات</li></ul>
<h2>الأسعار والتوافر</h2>
<p>الأسعار والعروض والتوافر على Amazon بتتغير في أي وقت. المرجع دايمًا صفحة المنتج على Amazon وقت الشراء.</p>
<h2>علاقتي بـ Amazon</h2>
<p>{BRAND} موقع مستقل. Amazon وشعارها علامات تجارية ملك Amazon.com أو الشركات التابعة ليها. البيع والشحن والاسترجاع وخدمة العملاء مسؤولية Amazon والبائع.</p>
<p class="meta">آخر تحديث: {UPDATED}</p>
""")

simple("privacy.html", "سياسة الخصوصية", "بجمع إيه ومش بجمع إيه.", f"""
<p class="lead">باختصار: الموقع مش بيطلب منك أي بيانات شخصية.</p>
<h2>اللي بيتجمع</h2>
<p>مفيش تسجيل حسابات ولا فورمز ولا تعليقات على الموقع، فأنا مش بجمع اسمك ولا إيميلك ولا رقمك. شركة الاستضافة ممكن تسجّل بيانات تقنية عادية زي عنوان الـ IP ونوع المتصفح عشان الموقع يشتغل ويتأمّن.</p>
<h2>اللينكات الخارجية</h2>
<p>لما تدوسي على لينك لـ Amazon أو WhatsApp أو Instagram بتنتقلي لموقعهم، وهناك بتسري سياسة الخصوصية بتاعتهم. Amazon ممكن تستخدم Cookies عشان تعرف إن الزيارة جاية من عندي.</p>
<h2>الإعلانات</h2>
<p>ممكن توصلي للموقع من إعلان على Facebook أو Instagram. لينك الإعلان فيه اسم الحملة بس. لو دوستي بعدها على لينك Amazon، بيتبعت لـ Amazon اسم الحملة عشان أعرف أنهي إعلان كان مفيد. مفيش Cookies من عندي، ولا Pixel، ولا بيانات شخصية بتتخزن.</p>
<h2>الخطوط</h2>
<p>الموقع بيحمّل الخطوط من Google Fonts، يعني المتصفح بيتصل بسيرفرات Google عشان يجيب ملفات الخط.</p>
<h2>أسئلة</h2>
<p>لو عندك سؤال عن الخصوصية، كلّميني من صفحة <a href="contact.html">كلّميني</a>.</p>
<p class="meta">آخر تحديث: {UPDATED}</p>
""")

simple("contact.html", "كلّميني", "إزاي تكلّمي ماما رينا.", f"""
<p class="lead">عندك سؤال، أو محتاجة حاجة معيّنة؟ ابعتيلي يا حبيبتي، بحب أسمع منك.</p>
<h2>Instagram</h2>
<p>ابعتي لي رسالة على <a href="https://www.instagram.com/hagatmamarena" rel="noopener" target="_blank" dir="ltr">@hagatmamarena</a></p>
<h2>WhatsApp Channel</h2>
<p>العروض أول بأول: <a href="{mama.WA}" rel="noopener" target="_blank">ادخلي قناة WhatsApp</a></p>
<h2>هرد عليكي إمتى؟</h2>
<p>بحاول أرد عليكي في خلال يومين تلاتة. الطلبات والشحن والاسترجاع عند خدمة عملاء Amazon مباشرة، لأن البيع والشحن من عندهم.</p>
<h2>لقيتي غلطة؟</h2>
<p>قولي لي اسم الصفحة والمعلومة، وهراجعها وأصلّحها.</p>
""")

PAGES.append("404.html")
simple("404.html", "الصفحة دي مش موجودة", "الصفحة مش موجودة", '<p class="lead">ممكن الرابط اتغير أو فيه غلطة في الكتابة.</p><p><a class="btn" href="index.html">ارجع للرئيسية</a></p>')
urls = "".join(f"<url><loc>{BASE}{'' if f=='index.html' else f}</loc></url>" for f in sorted(os.listdir(f"{OUT}/site")) if f.endswith(".html") and f!="404.html")
open(f"{OUT}/site/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+urls+'</urlset>')
open(f"{OUT}/site/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
print("built", sorted(os.listdir(f"{OUT}/site")))
