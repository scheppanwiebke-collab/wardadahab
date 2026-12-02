# Small interactive helpers, one per guide. Static: no data leaves the page, nothing is stored except
# checklist ticks in the visitor's own browser (localStorage).

CSS = """
.tool{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:20px 22px;display:flex;flex-direction:column;gap:12px}
.tool h2{margin:0;font-size:1.25rem;display:flex;align-items:center;gap:10px}
.tool h2::before{content:"";width:12px;height:12px;border-radius:50%;background:var(--gold);flex:none}
.tool label{font-weight:600;font-size:.95rem}
.tool .row{display:flex;flex-wrap:wrap;gap:8px}
.chip{font:inherit;font-size:.95rem;border:1.5px solid var(--line);background:var(--bg);color:var(--fg);border-radius:999px;padding:6px 14px;cursor:pointer}
.chip[aria-pressed="true"]{border-color:var(--gold);background:var(--gold);color:#1B1403;font-weight:700}
.chip:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.tool input[type=range]{width:100%;accent-color:var(--gold)}
.tool .val{font-variant-numeric:tabular-nums;font-weight:700;color:var(--gold-ink)}
.answer{background:var(--sea);color:var(--on-sea);border-radius:10px;padding:14px 16px;font-size:1.02rem}
.answer b{color:var(--gold)}
.checks{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.checks label{font-weight:400;display:flex;gap:10px;align-items:flex-start;cursor:pointer}
.checks input{width:20px;height:20px;accent-color:var(--gold);flex:none;margin-top:5px}
.checks input:checked+span{color:var(--muted);text-decoration:line-through}
.prog{height:8px;border-radius:4px;background:var(--line);overflow:hidden}.prog i{display:block;height:100%;background:var(--gold);width:0;transition:width .2s}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}
@media (prefers-reduced-motion:reduce){.prog i{transition:none}}
"""

# Shared runtime: chip groups, ranges, checklists. Each tool declares data-* attributes and a compute function.
JS = r"""<script>(function(){
function each(s,f,r){(r||document).querySelectorAll(s).forEach(f)}
each('.tool',function(t){
 var fn=window['WD_'+t.dataset.tool];var out=t.querySelector('.answer');
 function state(){var s={};each('[data-group]',function(g){var on=g.querySelector('[aria-pressed="true"]');s[g.dataset.group]=on?on.dataset.v:null},t);
  each('input[type=range]',function(r){s[r.name]=+r.value;var v=t.querySelector('[data-show="'+r.name+'"]');if(v)v.textContent=(+r.value).toLocaleString('en-US')},t);return s}
 function run(){if(fn&&out)out.innerHTML=fn(state())}
 each('[data-group] .chip',function(c){c.addEventListener('click',function(){each('.chip',function(x){x.setAttribute('aria-pressed','false')},c.parentNode);c.setAttribute('aria-pressed','true');run()})},t);
 each('input[type=range]',function(r){r.addEventListener('input',run)},t);
 var cl=t.querySelector('.checks');
 if(cl){var key='wd-'+t.dataset.tool,saved={};try{saved=JSON.parse(localStorage.getItem(key)||'{}')}catch(e){}
  var boxes=cl.querySelectorAll('input'),bar=t.querySelector('.prog i'),cnt=t.querySelector('[data-count]');
  function upd(){var n=0;boxes.forEach(function(b){if(b.checked)n++});if(bar)bar.style.width=(100*n/boxes.length)+'%';if(cnt)cnt.textContent=n.toLocaleString('en-US')+' من '+boxes.length.toLocaleString('en-US')}
  boxes.forEach(function(b,i){b.checked=!!saved[i];b.addEventListener('change',function(){saved[i]=b.checked;try{localStorage.setItem(key,JSON.stringify(saved))}catch(e){}upd()})});upd()}
 run();
});
var f=document.querySelector('.filters');
if(f){f.addEventListener('click',function(e){var c=e.target.closest('.chip');if(!c)return;each('.chip',function(x){x.setAttribute('aria-pressed','false')},f);c.setAttribute('aria-pressed','true');
 each('.cards .card',function(k){k.hidden=c.dataset.v!=='all'&&k.dataset.cat!==c.dataset.v})})}
})();</script>"""


def chips(group, label, opts, default=0):
    b = "".join(f'<button type="button" class="chip" data-v="{v}" aria-pressed="{"true" if i == default else "false"}">{t}</button>' for i, (v, t) in enumerate(opts))
    return f'<label>{label}</label><div class="row" data-group="{group}" role="group" aria-label="{label}">{b}</div>'


def rng(name, label, lo, hi, step, val, unit):
    return (f'<label for="r-{name}">{label}: <span class="val" data-show="{name}">{val}</span> {unit}</label>'
            f'<input type="range" id="r-{name}" name="{name}" min="{lo}" max="{hi}" step="{step}" value="{val}">')


def tool(key, title, inner, fn=None):
    script = f"<script>window.WD_{key}=function(s){{{fn}}};</script>" if fn else ""
    ans = '<div class="answer" aria-live="polite"></div>' if fn else ""
    return f'{script}<section class="tool" data-tool="{key}"><h2>{title}</h2>{inner}{ans}</section>'


def checklist(key, title, items):
    lis = "".join(f'<li><label><input type="checkbox"><span>{x}</span></label></li>' for x in items)
    return tool(key, title, f'<p class="meta">علّم على اللي جهّزته. <span data-count></span></p><div class="prog"><i></i></div><ul class="checks">{lis}</ul>')


TOOLS = {
 "air-fryer.html": tool("fryer", "احسب الحجم المناسب",
   rng("p", "عدد الأفراد اللي هتطبخ لهم", 1, 8, 1, 4, "أفراد"),
   "var p=s.p,l=p<=2?'من 2 لـ 3.5 لتر':p<=4?'من 4 لـ 5.5 لتر':'6 لتر وطالع، أو موديل بدرجين';"
   "return 'الحجم المناسب: <b>'+l+'</b>. ودوّر على سلة واسعة ومسطحة، عشان الأكل يتفرد طبقة واحدة.'"),
 "power-bank.html": tool("pb", "هيشحن موبايلك كام مرة؟",
   rng("b", "سعة الباور بانك", 5000, 30000, 5000, 10000, "مللي أمبير") + rng("ph", "بطارية موبايلك", 3000, 6000, 500, 4500, "مللي أمبير"),
   "var n=s.b*0.65/s.ph,r=Math.round(n*10)/10;var fly=s.b>27000?' <br>تنبيه: السعة دي ممكن تعدّي حد الـ 100 وات/ساعة في الطيارة.':'';"
   "return 'حوالي <b>'+r.toLocaleString('en-US')+' شحنة كاملة</b> (على أساس إن 65% من السعة بتوصل لموبايلك).'+fly"),
 "sunscreen.html": tool("sun", "أنهي واقي يناسبك؟",
   chips("skin", "نوع بشرتك", [("oily", "دهنية"), ("dry", "جافة"), ("sens", "حساسة أو أطفال")]) +
   chips("use", "هتستخدمه فين", [("city", "يوم عادي في المدينة"), ("sea", "بحر أو صحرا")], 1),
   "var t={oily:'قوام خفيف، جل أو فلويد، مكتوب عليه إنه مش بيسد المسام',dry:'قوام كريمي فيه ترطيب',sens:'واقي معدني، أكسيد الزنك أو ثاني أكسيد التيتانيوم، ومن غير عطر'}[s.skin];"
   "var spf=s.use==='sea'?'SPF 50، ومقاوم للمية، وجدّده كل ساعتين وبعد كل نزلة':'SPF 30 كفاية، وجدّده لو هتقعد في الشمس';"
   "return 'دوّر على: <b>'+t+'</b>.<br>الحماية: <b>'+spf+'</b>. وفي كل الحالات لازم يكون واسع الطيف.'"),
 "desert-trip.html": checklist("desert", "قايمة الشنطة: جهّز وعلّم", [
   "3 لتر مية على الأقل لكل فرد", "أملاح معالجة الجفاف", "تيشيرت بكم طويل", "جاكيت أو فليس للّيل", "شال أو كوفية",
   "طاقية ونضارة شمس", "جزمة مقفولة", "كشاف راس وبطاريات", "باور بانك مشحون", "شنطة إسعافات صغيرة",
   "واقي شمس ومرطب شفايف", "مناديل مبلولة وكيس زبالة", "البطاقة أو الباسبور"]),
 "fan-or-cooler.html": tool("cool", "إيه اللي يناسبك؟",
   chips("air", "الجو عندك", [("dry", "ناشف (الصعيد، القاهرة صيفًا، جنوب سينا)"), ("humid", "رطب (إسكندرية، الساحل، المدن على البحر)")]) +
   chips("budget", "الميزانية", [("low", "محدودة"), ("mid", "متوسطة"), ("high", "تسمح بتكييف")]),
   "if(s.budget==='high')return '<b>تكييف</b> بقدرة على قد مساحة الأوضة، ويفضّل إنفرتر عشان الاستهلاك.';"
   "if(s.air==='dry'&&s.budget==='mid')return '<b>مبرّد هواء</b>. هيشتغل كويس في الجو الناشف، وسيب شباك مفتوح شوية.';"
   "if(s.air==='humid'&&s.budget==='mid')return '<b>مروحة كويسة</b> أحسن من مبرّد في الرطوبة. المبرّد هنا هيزوّد الكتمة.';"
   "return '<b>مروحة</b>: أرخص في السعر والتشغيل. ستارة تقيلة على الشباك اللي عليه شمس هتفرق كمان.'"),
 "water-filter.html": tool("water", "فلترك المناسب",
   chips("issue", "إيه اللي مضايقك في المية؟", [("taste", "الطعم وريحة الكلور"), ("tank", "خزان سطح أو مواسير قديمة"), ("salt", "أملاح وجير عالي")]) +
   chips("home", "السكن", [("rent", "إيجار، مش عايز تركيب"), ("own", "ملك، أقدر أركّب")]),
   "if(s.home==='rent')return s.issue==='taste'?'<b>إبريق فلتر</b> هيحل مشكلة الطعم والريحة من غير أي تركيب.':'<b>فلتر على الحنفية</b> بيتركّب ويتفك في دقايق، وأقوى من الإبريق.';"
   "return {taste:'<b>إبريق فلتر</b> أو فلتر حنفية يكفي. مش محتاج مراحل.',tank:'<b>فلتر مراحل تحت الحوض</b>، من 3 لـ 5 مراحل.',salt:'<b>فلتر تناضح عكسي (RO)</b>، وخد بالك إنه بيهدر جزء من المية.'}[s.issue]+' واحسب تمن الشمعات لسنة.'"),
 "earbuds.html": tool("ear", "إيه الأهم ليك؟",
   chips("use", "أكتر استخدام", [("commute", "مواصلات وسفر"), ("calls", "مكالمات كتير"), ("gym", "جيم وجري")]),
   "return {commute:'ركّز على <b>عزل الضوضاء النشط (ANC)</b> وبطارية 6 ساعات وطالع للسماعة لوحدها.',calls:'ركّز على <b>المايكات</b>: اقرا تقييمات المكالمات تحديدًا قبل الصوت.',gym:'ركّز على <b>الثبات في الودن</b> ومقاومة <b>IPX4</b> على الأقل. العزل مش ضروري.'}[s.use]"),
 "snorkel.html": checklist("snorkel", "قبل ما تنزل المية", [
   "عملت اختبار الشفط والماسك ثابت من غير أستك", "العدسة متجهزة ضد الشبورة", "السنوركل متركّب على الجنب الشمال",
   "تيشيرت سباحة أو واقي معدني", "عارف مدخل النزول ومش نازل لوحدك", "متفق مع نفسك: مفيش وقوف ولا لمس للشعاب"]),
 "amazon-safe.html": checklist("amazon", "راجع قبل ما تدوس «اشتري»", [
   "عرفت مين البائع وشفت تقييمه", "قريت تقييمات الـ 3 نجوم والمشتريات الموثّقة", "قارنت برقم الموديل مش بالاسم",
   "عرفت نوع الضمان ومدته", "قريت سياسة الاسترجاع", "قارنت السعر بالأيام اللي فاتت", "هصوّر فيديو وأنا بفتح الكرتونة"]),
}
