"""Carousel 23: life update, 38 weeks pregnant (Arabic). Photo slides with text overlay.
Run: python3 build.py && node shot.js"""
import re
O = "#F2531E"
FOOT = ''
_OLD_FOOT = '<div class="foot"><img src="avatar.png"><div><b>Itscoachhiba</b><span>@itscoachhiba</span></div></div>'
ARROW = ''
_OLD_ARROW = '<svg class="swipe" viewBox="0 0 120 60"><path d="M100 30 H18 M40 10 L18 30 L40 50" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def clean(t):
    t = re.sub("[أإآ]", "ا", t)
    t = t.replace("،", "").replace(" ,", "").replace(",", "")
    t = t.replace("...", "").replace("…", "")
    return re.sub(r"[ \t]+", " ", t).strip()

# (photo, object-position, [paragraphs])
S = [
    ("p2_n.jpg", "center 95%", ["هاد الشهر كان اصعب واطول شهر مر عليي بحياتي",
        "تعب · تقل · ارهاق بشكل مستمر · طاقة صفر فعليا… بس مع هيك",
        "<b>مو مستوعبة انو ضل ايام قليلة وصير ام لاول مرة 🥹</b>",
        "بين الحماس والتوتر والانتظار عم حاول استوعب انو في بنت صغيرة رح تكون جزء من حياتنا قريبا"]),
    ("p3_n.jpg", "center 55%", ["ولسا كل ما امرق من جنب محل لبس للبيبي لازم اطلع وانا مشترية نص المحل",
        "<b>لانو في احلى من لبس البنوتات؟ 🥹💕🎀</b>"]),
    ("p4_n.jpg", "center 40%", ["<b>بالنسبة للشغل</b>",
        "صرلي اكتر من شهرين عم صور محتوى ليكون عندي مخزن كامل من محتوى مصور ومعدل لحتى اقدر انشره باول فترة لانو بعرف اديه رح يكون صعب بالبداية",
        "<b>عم حاول اني كون جاهزة قد ما بقدر!</b>"]),
    ("p5_n.jpg", "center 30%", ["من اكتر الاشياء اللي عم فكر فيها هالفترة هي كيف رح تكون حياتي بعد الولادة",
        "<b>كيف رح رتب وقتي؟ كيف رح ارجع للشغل؟ وكيف رح اقدر اعطي كل جانب من حياتي حقه؟</b>",
        "خصوصا انو الامومة تجربة جديدة كليا بالنسبة الي"]),
    ("p6_n.jpg", "center 85%", ["انا وزوجي تقريبا كل يوم منطلع منتمشى نجيب قهوة او ناكل شي برا واحيانا منطلع بس نغير جو",
        "<b>وحاسة انو هالفترة الها طعم خاص وعم نستمتع فيها كتير قبل ما تتغير كل تفاصيل حياتنا ❤️😆</b>"]),
    ("p7_n.jpg", "center 92%", ["<b>باختصار</b>",
        "في كتير اشياء بدي حققها بالسنة الجاية وافكار متحمسة اشتغل عليها",
        "عم استنى بنتي ونحضر لحياة جديدة 🤍",
        "<b>متحمسة اعرف كيف رح يكون هالفصل من حياتي</b>"]),
]

html = [f'''<section class="slide cov"><img class="bg" src="p1_n.jpg" style="object-position:center 84%"><div class="shade"></div>
<div class="txt cover"><div class="lu">Life update</div><p>{clean("صرت بالاسبوع الـ 38 من الحمل")}</p><p class="sm">{clean("اول طفل ومرحلة جديدة كليا بحياتي 🍼👩🏻‍💻🎬")}</p></div>{FOOT}{ARROW}</section>''']
for k, (img, pos, ps) in enumerate(S):
    body = "".join(f"<p>{clean(p)}</p>" for p in ps)
    cls = "slide last" if img == "p7_n.jpg" else "slide"
    html.append(f'<section class="{cls}"><img class="bg" src="{img}" style="object-position:{pos}"><div class="shade"></div><div class="txt">{body}</div>{FOOT}{ARROW if k < len(S)-1 else ""}</section>')

css = f'''@font-face{{font-family:P;font-weight:700;src:url(ibm-plex-sans-arabic-700.woff2)}}@font-face{{font-family:P;font-weight:700;src:url(ibm-plex-sans-arabic-latin-700.woff2);unicode-range:U+0000-00FF}}
@font-face{{font-family:P;font-weight:500;src:url(ibm-plex-sans-arabic-500.woff2)}}@font-face{{font-family:P;font-weight:500;src:url(ibm-plex-sans-arabic-latin-500.woff2);unicode-range:U+0000-00FF}}
*{{margin:0;box-sizing:border-box}}body{{background:#333}}
.slide{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P,"Noto Color Emoji";direction:rtl;background:#000}}
.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.shade{{position:absolute;left:0;right:0;bottom:0;height:72%;background:linear-gradient(transparent,rgba(0,0,0,.55) 35%,rgba(0,0,0,.85))}}
.txt{{position:absolute;left:80px;right:80px;bottom:190px;color:#fff;text-align:center;display:flex;flex-direction:column;gap:22px;text-shadow:0 2px 10px rgba(0,0,0,.5)}}
.txt p{{font-weight:500;font-size:44px;line-height:1.5}}
.txt b{{font-weight:700;color:#fff}}
.txt p:has(b){{color:{O}}}
.txt b{{color:{O}}}
.cover .lu{{font-weight:700;font-size:110px;color:{O};direction:ltr;line-height:1}}
.cover p{{font-weight:700;font-size:60px;line-height:1.3}}
.cover p.sm{{font-weight:500;font-size:42px}}
.foot{{position:absolute;left:60px;bottom:60px;display:flex;align-items:center;gap:22px;direction:ltr;color:#fff}}
.foot img{{width:104px;height:104px;border-radius:50%;border:3px solid #333}}
.foot div{{display:flex;flex-direction:column;text-align:left}}.foot b{{font-weight:700;font-size:40px}}.foot span{{font-weight:500;font-size:30px;color:#ddd}}
.cov .txt{{top:50%;bottom:auto;left:60px;right:60px;transform:translateY(-50%);text-align:center;gap:10px;text-shadow:0 3px 14px rgba(0,0,0,.85),0 0 40px rgba(0,0,0,.6)}}.cov .shade{{top:0;bottom:0;height:100%;background:radial-gradient(ellipse 75% 22% at 50% 50%,rgba(0,0,0,.55),transparent)}}.cov .lu{{font-size:96px!important;text-align:center}}.cov p{{font-size:50px!important}}.cov p.sm{{font-size:36px!important}}
.last .shade{{height:48%;background:linear-gradient(transparent,rgba(0,0,0,.5) 40%,rgba(0,0,0,.75))}}.last .txt{{bottom:70px;gap:14px}}.last .txt p{{font-size:40px}}
.top .shade{{top:0;bottom:auto;height:60%;background:linear-gradient(rgba(0,0,0,.85),rgba(0,0,0,.55) 60%,transparent)}}
.top .txt{{top:90px;bottom:auto}}
.top .foot,.top .swipe{{filter:drop-shadow(0 2px 8px rgba(0,0,0,.7))}}
.swipe{{position:absolute;right:70px;bottom:80px;width:110px}}'''
open("carousel.html", "w", encoding="utf-8").write(
    f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(html)}</body></html>')
