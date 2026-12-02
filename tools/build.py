#!/usr/bin/env python3
# Generates the Warda Dahab static site.
# out/site/      -> complete HTML documents, ready for any static host
# out/artifact/  -> index fragment for the preview page
import os, sys, html

BRAND = "وردة دهب"
BRAND_LATIN = "Warda Dahab"
UPDATED = "ديسمبر 2026"
OUT = sys.argv[1] if len(sys.argv) > 1 else "out"

FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&family=Reem+Kufi:wght@500;700&display=swap">'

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
.hero{background:var(--sea);color:var(--on-sea);position:relative;overflow:hidden}
.hero .wrap{padding-block:44px 64px;position:relative}
.hero::after{content:"";position:absolute;inset-inline-end:-70px;bottom:-150px;width:300px;height:300px;border-radius:50%;background:var(--gold);opacity:.95}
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
.btn{align-self:flex-start;background:var(--gold);color:#1B1403;font-weight:700;text-decoration:none;border-radius:10px;padding:10px 20px}
.btn:hover{filter:brightness(1.06)}
.foot{border-top:1px solid var(--line);color:var(--muted);font-size:.92rem}
.foot .wrap{padding-block:28px 40px;display:flex;flex-direction:column;gap:12px}
.foot nav{display:flex;flex-wrap:wrap;gap:6px 18px}
@media (max-width:520px){ body{font-size:16px} .hero::after{width:210px;height:210px;bottom:-120px;inset-inline-end:-60px} main{gap:44px} }
"""

NAV = [("index.html", "الرئيسية"), ("index.html#guides", "أدلة الشراء"), ("about.html", "عن الموقع"), ("contact.html", "تواصل معانا")]
FOOT = [("about.html", "عن الموقع"), ("disclosure.html", "الإفصاح عن العمولة"), ("privacy.html", "سياسة الخصوصية"), ("contact.html", "تواصل معانا")]

DISCLOSURE_SHORT = 'بعض الروابط في الموقع روابط تسويق بالعمولة لأمازون مصر. لو اشتريت من خلالها ممكن ناخد عمولة صغيرة من غير ما السعر يزيد عليك. <a href="disclosure.html">التفاصيل هنا</a>.'


def header(cur):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f'<header class="top"><div class="wrap"><a class="brand" href="index.html"><i></i>{BRAND}</a><nav class="nav" aria-label="القائمة">{nav}</nav></div></header>'


def footer():
    nav = "".join(f'<a href="{h}">{t}</a>' for h, t in FOOT)
    return (f'<footer class="foot"><div class="wrap"><nav aria-label="روابط">{nav}</nav>'
            f'<p>بصفتنا شريك في برنامج أمازون للتسويق بالعمولة، بنكسب من عمليات الشراء المؤهلة. الأسعار والتوافر بيتغيّروا، والمرجع دايمًا صفحة المنتج على أمازون مصر.</p>'
            f'<p>© 2026 {BRAND} · {BRAND_LATIN} · دهب، جنوب سيناء</p></div></footer>')


def page(fname, title, desc, body):
    head = (f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<meta name="description" content="{html.escape(desc)}">\n{FONTS}\n<style>{CSS}</style>\n')
    inner = f'<div dir="rtl" lang="ar">{header(fname)}{body}{footer()}</div>'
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


def render_block(b):
    if isinstance(b, list):
        return "<ul>" + "".join(f"<li>{x}</li>" for x in b) + "</ul>"
    return f"<p>{b}</p>"


for g in GUIDES:
    secs = "".join(f"<h2>{h}</h2>" + "".join(render_block(b) for b in blocks) for h, blocks in g["secs"])
    summ = "".join(f"<li>{x}</li>" for x in g["summary"])
    cta = ""
    if g["q"]:
        from urllib.parse import quote
        cta = f'<a class="btn" href="https://www.amazon.eg/s?k={quote(g["q"])}" rel="nofollow noopener" target="_blank">شوف المتاح على أمازون مصر</a>'
    body = (f'<main><article class="wrap narrow article">'
            f'<p class="crumb"><a href="index.html">الرئيسية</a> ‹ <a href="index.html#guides">أدلة الشراء</a> ‹ {g["tag"]}</p>'
            f'<h1>{g["title"]}</h1><p class="lead">{g["lead"]}</p>'
            f'<p class="meta">آخر تحديث: {UPDATED} · فريق {BRAND}</p>'
            f'<p class="note">{DISCLOSURE_SHORT}</p>'
            f'{secs}{g.get("extra", "")}'
            f'<div class="sum"><h2>الخلاصة</h2><ul>{summ}</ul></div>{cta}'
            f'</article></main>')
    page(g["file"], f'{g["title"]} | {BRAND}', g["excerpt"], body)

# ---------------------------------------------------------------- home
cards = "".join(
    f'<a class="card" href="{g["file"]}"><span class="tag">{g["tag"]}</span><h3>{g["title"]}</h3><p>{g["excerpt"]}</p><span class="more">اقرا الدليل ←</span></a>'
    for g in GUIDES)
home = f"""
<section class="hero"><div class="wrap">
<span class="place">من دهب، جنوب سيناء</span>
<h1>اشتري صح <span>من أول مرة</span></h1>
<p>{BRAND} موقع مصري بيساعدك تختار قبل ما تدفع. أدلة شراء بالعامية، مكتوبة بهدوء ومن غير تهويل: تبص على إيه، تتجنب إيه، وإمتى الأرخص يكفي.</p>
</div></section>
<main class="wrap">
<section id="guides">
<div class="sec-head"><h2>أدلة الشراء</h2><p>كل دليل بيجاوب سؤال واحد: أختار إزاي؟</p></div>
<div class="cards">{cards}</div>
</section>
<section>
<div class="sec-head"><h2>بنكتب إزاي</h2><p>أربع قواعد ماشيين عليها في كل دليل.</p></div>
<div class="how">
<div><h3>المواصفات قبل الماركة</h3><p>بنشرح الأرقام المكتوبة على العلبة ومعناها في الاستخدام الفعلي، عشان تقارن بنفسك.</p></div>
<div><h3>على قد السوق المصري</h3><p>ضمان محلي، قطع غيار، حِمل الكهربا، والحر. الحاجات اللي بتفرق هنا فعلًا.</p></div>
<div><h3>من غير ادّعاء</h3><p>مش بنقول جرّبنا منتج إلا لو جرّبناه فعلًا. ولما رأينا مبني على المواصفات بس، بنقول كده.</p></div>
<div><h3>العمولة مش بتغيّر الرأي</h3><p>ممكن ناخد عمولة لو اشتريت من رابط عندنا، والسعر عليك زي ما هو. ولو الأرخص يكفي، هنقولك.</p></div>
</div>
</section>
<section class="from">
<h2>ليه {BRAND}؟</h2>
<p>دهب معناها دهب، والوردة حاجة بتختارها بعناية. الموقع بيتكتب من دهب على البحر الأحمر، بين البحر والجبل، وده باين في المواضيع القريبة لقلبنا: الشمس، البحر، والصحرا. بس الأدلة لكل بيت في مصر، من المطبخ للموبايل.</p>
<p><a href="about.html">اعرف أكتر عن الموقع</a></p>
</section>
</main>
"""
page("index.html", BRAND, f"{BRAND}: أدلة شراء بالعامية المصرية تساعدك تختار صح على أمازون مصر. المطبخ، الإلكترونيات، العناية الشخصية، والرحلات.", home)

# ---------------------------------------------------------------- static pages
def simple(fname, title, desc, inner):
    page(fname, f"{title} | {BRAND}", desc,
         f'<main><article class="wrap narrow article"><h1>{title}</h1>{inner}</article></main>')

simple("about.html", "عن الموقع", f"مين ورا {BRAND} وبنكتب إزاي.", f"""
<p class="lead">{BRAND} موقع مصري مستقل لأدلة الشراء. هدفنا بسيط: تشتري الحاجة المناسبة ليك من أول مرة.</p>
<h2>إحنا فين</h2>
<p>الموقع بيتكتب من دهب في جنوب سيناء. مدينة صغيرة على البحر الأحمر، أقرب مول كبير منها على بُعد ساعات، فالشراء أونلاين عندنا مش رفاهية. ده اللي خلّانا ندقق في كل طلب قبل ما نطلبه، ومن هنا جت فكرة الموقع.</p>
<h2>بنكتب عن إيه</h2>
<ul><li>المطبخ والأجهزة المنزلية</li><li>الموبايلات وإكسسواراتها والإلكترونيات</li><li>العناية الشخصية والجمال</li><li>الرحلات، التخييم، والبحر</li></ul>
<p>وهنضيف أقسام تانية مع الوقت.</p>
<h2>بنكتب إزاي</h2>
<ul>
<li>بنبدأ من السؤال اللي الناس بتسأله فعلًا: أختار إزاي؟</li>
<li>بنشرح المواصفات ومعناها في الاستخدام اليومي</li>
<li>مش بنقول جرّبنا منتج إلا لو جرّبناه. ولما الرأي مبني على المواصفات وتجارب المشترين، بنوضّح ده</li>
<li>بنراجع الأدلة ونحدّثها، وتاريخ آخر تحديث مكتوب على كل دليل</li>
</ul>
<h2>الموقع بيكسب إزاي</h2>
<p>من روابط التسويق بالعمولة. لو اشتريت من رابط عندنا لأمازون مصر، ممكن ناخد عمولة صغيرة والسعر عليك مش بيتغير. التفاصيل في صفحة <a href="disclosure.html">الإفصاح عن العمولة</a>.</p>
<h2>لمين الموقع</h2>
<p>للكبار اللي بيشتروا لنفسهم ولبيوتهم. الموقع مش موجّه للأطفال تحت 13 سنة.</p>
""")

simple("disclosure.html", "الإفصاح عن العمولة", "إزاي الموقع بيكسب، وإيه علاقتنا بأمازون.", f"""
<p class="lead">عايزينك تعرف بوضوح الموقع ده بيكسب إزاي.</p>
<h2>روابط التسويق بالعمولة</h2>
<p>{BRAND} بيشارك في برنامج أمازون للتسويق بالعمولة في مصر. بصفتنا شريك في البرنامج، بنكسب من عمليات الشراء المؤهلة. يعني لو دوست على رابط عندنا واشتريت من أمازون مصر، ممكن ناخد نسبة صغيرة من أمازون.</p>
<h2>ده بيأثر عليك إزاي</h2>
<ul><li>السعر اللي بتدفعه زي ما هو، مش بيزيد</li><li>مش بناخد فلوس من ماركات عشان نكتب عنها</li><li>العمولة مش بتحدد إحنا بنرشّح إيه. لو الاختيار الأرخص يكفي، بنقول كده</li></ul>
<h2>الأسعار والتوافر</h2>
<p>الأسعار والعروض والتوافر على أمازون بتتغير في أي وقت. المرجع دايمًا هو صفحة المنتج على أمازون مصر وقت الشراء.</p>
<h2>علاقتنا بأمازون</h2>
<p>{BRAND} موقع مستقل. أمازون وشعارها علامات تجارية ملك شركة Amazon.com أو الشركات التابعة ليها. البيع والشحن والاسترجاع وخدمة العملاء مسؤولية أمازون والبائع، مش مسؤوليتنا.</p>
<p class="meta">آخر تحديث: {UPDATED}</p>
""")

simple("privacy.html", "سياسة الخصوصية", "بنجمع إيه وما بنجمعش إيه.", f"""
<p class="lead">باختصار: الموقع مش بيطلب منك أي بيانات شخصية.</p>
<h2>اللي بنجمعه</h2>
<p>مفيش تسجيل حسابات ولا نماذج ولا تعليقات على الموقع، فإحنا مش بنجمع اسمك ولا إيميلك ولا رقمك. شركة الاستضافة ممكن تسجّل بيانات تقنية عادية زي عنوان الـ IP ونوع المتصفح عشان الموقع يشتغل ويتأمّن.</p>
<h2>الروابط الخارجية</h2>
<p>لما تدوس على رابط لأمازون مصر بتنتقل لموقع أمازون، وهناك أمازون ممكن تستخدم ملفات تعريف الارتباط (كوكيز) عشان تعرف إن الزيارة جاية من عندنا. استخدامك لموقع أمازون بيخضع لسياسة الخصوصية بتاعتهم.</p>
<h2>الخطوط</h2>
<p>الموقع بيحمّل الخطوط العربية من خدمة Google Fonts، وده معناه إن متصفحك بيتصل بسيرفرات جوجل عشان يجيب ملفات الخط.</p>
<h2>الأطفال</h2>
<p>الموقع مش موجّه للأطفال تحت 13 سنة، ومش بنجمع بيانات منهم عن قصد.</p>
<h2>أسئلة</h2>
<p>لو عندك سؤال عن الخصوصية، كلّمنا من صفحة <a href="contact.html">تواصل معانا</a>.</p>
<p class="meta">آخر تحديث: {UPDATED}</p>
""")

simple("contact.html", "تواصل معانا", f"إزاي تكلّم فريق {BRAND}.", f"""
<p class="lead">عندك سؤال عن دليل، أو لقيت معلومة محتاجة تصحيح، أو عايزنا نكتب عن منتج معيّن؟ يهمّنا نسمع منك.</p>
<h2>إنستجرام</h2>
<p>ابعت لنا رسالة على حسابنا: <a href="https://www.instagram.com/sinaidesert" rel="noopener" target="_blank" dir="ltr">@sinaidesert</a></p>
<h2>بنرد إمتى</h2>
<p>بنحاول نرد في خلال يومين لتلاتة. لو سؤالك عن طلب أو شحنة أو استرجاع، ده عند خدمة عملاء أمازون مصر مباشرة، لأن البيع والشحن من عندهم.</p>
<h2>تصحيح المعلومات</h2>
<p>لو شفت غلطة في أي دليل، قول لنا اسم الدليل والمعلومة، وهنراجعها ونعدّلها ونحدّث تاريخ الدليل.</p>
""")

print("built", sorted(os.listdir(f"{OUT}/site")))
