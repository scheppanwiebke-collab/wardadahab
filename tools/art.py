# Hand-drawn flat illustrations, one per guide. Fixed palette on a sea panel so they read in both themes.
SEA = "#0D3B47"; SEA2 = "#164F5E"; GOLD = "#D9A22B"; GOLD2 = "#F0C766"; ROSE = "#C8436B"; SAND = "#E9D3A6"; WHITE = "#F4F8F8"; INK = "#0A2A33"; MUTE = "#7FA3AC"

def frame(inner, label):
    return (f'<svg class="art" direction="ltr" viewBox="0 0 320 180" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="320" height="180" fill="{SEA}"/>{inner}</svg>')

ART = {}

ART["air-fryer.html"] = frame(f'''
<circle cx="262" cy="40" r="22" fill="{GOLD}" opacity=".9"/>
<rect x="40" y="150" width="240" height="8" rx="4" fill="{SEA2}"/>
<rect x="112" y="34" width="96" height="116" rx="26" fill="{WHITE}"/>
<rect x="124" y="46" width="72" height="20" rx="6" fill="{INK}"/>
<text x="160" y="61" font-family="monospace" font-size="13" fill="{GOLD2}" text-anchor="middle">180°</text>
<rect x="120" y="84" width="80" height="54" rx="12" fill="{SAND}"/>
<rect x="196" y="104" width="26" height="10" rx="5" fill="{INK}"/>
<g fill="{GOLD}"><rect x="134" y="98" width="10" height="26" rx="3" transform="rotate(-12 139 111)"/><rect x="150" y="96" width="10" height="28" rx="3"/><rect x="166" y="98" width="10" height="26" rx="3" transform="rotate(10 171 111)"/></g>
<g stroke="{MUTE}" stroke-width="3" fill="none" stroke-linecap="round"><path d="M140 26c-6-8 6-10 0-18"/><path d="M160 26c-6-8 6-10 0-18"/><path d="M180 26c-6-8 6-10 0-18"/></g>''', "قلاية هوائية")

ART["power-bank.html"] = frame(f'''
<rect x="40" y="150" width="240" height="8" rx="4" fill="{SEA2}"/>
<rect x="70" y="44" width="92" height="106" rx="16" fill="{INK}" stroke="{MUTE}" stroke-width="2"/>
<g fill="{GOLD}"><rect x="86" y="128" width="12" height="8" rx="2"/><rect x="102" y="128" width="12" height="8" rx="2"/><rect x="118" y="128" width="12" height="8" rx="2"/></g><rect x="134" y="128" width="12" height="8" rx="2" fill="{SEA2}"/>
<path d="M120 66l-18 28h14l-6 22 20-30h-14z" fill="{GOLD2}"/>
<path d="M162 96c30 0 30 40 60 40" stroke="{WHITE}" stroke-width="5" fill="none" stroke-linecap="round"/>
<rect x="206" y="58" width="56" height="96" rx="12" fill="{WHITE}"/>
<rect x="212" y="68" width="44" height="74" rx="6" fill="{SEA2}"/>
<rect x="222" y="96" width="24" height="12" rx="2" fill="none" stroke="{GOLD2}" stroke-width="2"/><rect x="224" y="98" width="14" height="8" fill="{GOLD2}"/>''', "باور بانك بيشحن موبايل")

ART["sunscreen.html"] = frame(f'''
<circle cx="250" cy="52" r="26" fill="{GOLD}"/>
<g stroke="{GOLD2}" stroke-width="4" stroke-linecap="round"><path d="M250 12v10"/><path d="M250 82v10"/><path d="M210 52h10"/><path d="M280 52h10"/><path d="M222 24l7 7"/><path d="M271 73l7 7"/><path d="M278 24l-7 7"/></g>
<path d="M0 140c50-14 90 6 160-6s110-4 160 4v42H0z" fill="{SAND}"/>
<path d="M0 132c50-12 100 6 160-4s110-6 160 2v8c-50-8-100-4-160 4S50 126 0 140z" fill="#2F8A96"/>
<rect x="92" y="58" width="56" height="92" rx="14" fill="{WHITE}"/>
<rect x="104" y="38" width="32" height="24" rx="5" fill="{ROSE}"/>
<rect x="100" y="86" width="40" height="30" rx="5" fill="{GOLD}"/>
<text x="120" y="106" font-family="sans-serif" font-weight="700" font-size="13" fill="{INK}" text-anchor="middle">50+</text>''', "واقي شمس على الشط")

ART["desert-trip.html"] = frame(f'''
<g fill="{WHITE}"><circle cx="40" cy="30" r="1.6"/><circle cx="90" cy="18" r="1.2"/><circle cx="140" cy="36" r="1.4"/><circle cx="200" cy="20" r="1.2"/><circle cx="62" cy="62" r="1.1"/><circle cx="180" cy="56" r="1.3"/></g>
<circle cx="262" cy="40" r="18" fill="{GOLD2}"/><circle cx="270" cy="34" r="16" fill="{SEA}"/>
<path d="M0 118l60-50 40 30 50-44 70 64 40-26 60 40v48H0z" fill="#5E4B3A"/>
<path d="M0 140c60-24 120-10 170-2s110-6 150-10v52H0z" fill="{SAND}"/>
<path d="M96 146l34-54 34 54z" fill="{GOLD}"/><path d="M130 92l-10 54h20z" fill="{INK}"/>
<path d="M210 150l6-14h16l6 14z" fill="{INK}"/><path d="M216 136c4-14 12-14 16 0" fill="{ROSE}"/><path d="M220 134c2-8 6-8 8 0" fill="{GOLD2}"/>''', "خيمة في صحرا سينا بالليل")

ART["fan-or-cooler.html"] = frame(f'''
<circle cx="56" cy="44" r="20" fill="{GOLD}"/>
<rect x="40" y="152" width="240" height="8" rx="4" fill="{SEA2}"/>
<rect x="154" y="104" width="12" height="44" fill="{MUTE}"/><ellipse cx="160" cy="150" rx="34" ry="7" fill="{MUTE}"/>
<circle cx="160" cy="74" r="48" fill="none" stroke="{WHITE}" stroke-width="4"/>
<g fill="{GOLD2}"><ellipse cx="160" cy="52" rx="10" ry="20"/><ellipse cx="160" cy="52" rx="10" ry="20" transform="rotate(120 160 74)"/><ellipse cx="160" cy="52" rx="10" ry="20" transform="rotate(240 160 74)"/></g>
<circle cx="160" cy="74" r="8" fill="{INK}"/>
<g stroke="{MUTE}" stroke-width="3" fill="none" stroke-linecap="round"><path d="M224 56c14 0 14 10 30 10"/><path d="M228 76c14 0 14 10 34 10"/><path d="M224 96c14 0 14 10 30 10"/></g>''', "مروحة عمود")

ART["water-filter.html"] = frame(f'''
<rect x="40" y="152" width="240" height="8" rx="4" fill="{SEA2}"/>
<path d="M104 46h88l-8 106h-72z" fill="{WHITE}" opacity=".95"/>
<path d="M112 92h72l-5 56h-62z" fill="#5DB7C4"/>
<rect x="132" y="50" width="32" height="36" rx="6" fill="{MUTE}"/>
<path d="M192 64c22 0 26 22 26 40s-10 30-28 30" stroke="{WHITE}" stroke-width="8" fill="none"/>
<path d="M98 46l-14-8h24z" fill="{WHITE}"/>
<path d="M240 70c-10 16-14 24-14 30a14 14 0 0028 0c0-6-4-14-14-30z" fill="#5DB7C4"/>
<path d="M60 90c-6 10-9 15-9 19a9 9 0 0018 0c0-4-3-9-9-19z" fill="{GOLD}"/>''', "إبريق فلتر مية")

ART["earbuds.html"] = frame(f'''
<g stroke="{GOLD}" stroke-width="3" fill="none" stroke-linecap="round" opacity=".8"><path d="M54 70q10 20 0 40"/><path d="M40 60q16 30 0 60"/><path d="M266 70q-10 20 0 40"/><path d="M280 60q-16 30 0 60"/></g>
<rect x="104" y="96" width="112" height="62" rx="28" fill="{WHITE}"/><rect x="104" y="96" width="112" height="14" rx="7" fill="{MUTE}"/><circle cx="160" cy="134" r="4" fill="{GOLD}"/>
<g><circle cx="128" cy="62" r="20" fill="{WHITE}"/><circle cx="128" cy="62" r="9" fill="{INK}"/><rect x="122" y="66" width="12" height="34" rx="6" fill="{WHITE}"/></g>
<g><circle cx="192" cy="62" r="20" fill="{WHITE}"/><circle cx="192" cy="62" r="9" fill="{INK}"/><rect x="186" y="66" width="12" height="34" rx="6" fill="{WHITE}"/></g>''', "سماعات لاسلكية وعلبتها")

ART["snorkel.html"] = frame(f'''
<rect width="320" height="60" fill="#1F6E7C"/>
<path d="M0 60c40-8 80 8 120 0s80-8 120 0 60 6 80 2v4H0z" fill="#3FA0AE"/>
<path d="M0 180v-30c30-10 50 4 80-6s40-22 70-10 40 20 70 14 60-14 100-4v36z" fill="{SAND}"/>
<g fill="{ROSE}"><path d="M40 150c-4-20 4-30 0-46M40 120c8-6 14-6 18-14M40 132c-8-4-14-4-18-12" stroke="{ROSE}" stroke-width="6" stroke-linecap="round" fill="none"/></g>
<path d="M262 152c0-18 10-26 6-44" stroke="{GOLD}" stroke-width="6" stroke-linecap="round" fill="none"/><path d="M266 126c10-4 14-12 16-20" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" fill="none"/>
<rect x="104" y="76" width="112" height="50" rx="22" fill="{INK}"/>
<rect x="114" y="84" width="40" height="34" rx="14" fill="#9FD3DC"/><rect x="166" y="84" width="40" height="34" rx="14" fill="#9FD3DC"/>
<path d="M218 98h14V30" stroke="{GOLD}" stroke-width="8" fill="none" stroke-linecap="round"/><rect x="224" y="18" width="16" height="14" rx="4" fill="{ROSE}"/>
<g fill="{GOLD2}"><path d="M70 92l14-8v16z"/><ellipse cx="62" cy="92" rx="12" ry="7"/></g>''', "ماسك وسنوركل فوق الشعاب")

ART["amazon-safe.html"] = frame(f'''
<rect x="40" y="152" width="240" height="8" rx="4" fill="{SEA2}"/>
<path d="M92 76h108v74H92z" fill="{SAND}"/><path d="M92 76l20-22h108l-20 22z" fill="{GOLD2}"/><path d="M200 76l20-22v74l-20 22z" fill="{GOLD}"/>
<rect x="136" y="76" width="20" height="30" fill="{GOLD}"/>
<circle cx="228" cy="62" r="26" fill="{WHITE}"/><path d="M216 62l9 9 17-18" stroke="#2F8A6E" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<g fill="{GOLD2}"><path d="M60 50l3 7 7 1-5 5 1 7-6-4-6 4 1-7-5-5 7-1z"/><path d="M76 34l2 5 5 .5-4 3.5 1 5-4-3-4 3 1-5-4-3.5 5-.5z"/></g>''', "كرتونة شحنة مع علامة صح")
