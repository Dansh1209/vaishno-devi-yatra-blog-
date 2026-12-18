#!/usr/bin/env python3
import json, html, os, re, pathlib
ROOT=pathlib.Path(__file__).parent
BASE="https://vaishno-devi-yatra-blog.vercel.app"
T=json.load(open('/tmp/T.json'))
def e(s): return html.escape(str(s),quote=True)
SLUGS=["vaishno-devi-winter-yatra-guide","first-time-vaishno-devi-darshan-guide","vaishno-devi-helicopter-booking-guide","best-time-budget-stay-katra-trip","vaishno-devi-yatra-parents-children-guide"]
DATES=["2026-12-18","2026-12-17","2026-12-16","2026-12-15","2026-12-14"]
posts=[]
for i,slug in enumerate(SLUGS):
    en=T['en']['posts'][i]
    bodies={}
    for lang in ['en','hi','pa','gu','bn']:
        p=T[lang]['posts'][i]
        bodies[lang]=f"<h2>{e(p[2])}</h2><p><em>{e(p[3])}</em></p>"+"".join(f"<p>{e(x)}</p>" for x in p[4])
    posts.append(dict(slug=slug,date=DATES[i],cat=en[1],title=en[2],desc=en[3],img="/images/"+slug+".jpg",bodies=bodies))
from content_new import NEW_POSTS, UPDATES
posts = NEW_POSTS + posts
# sort by date desc, new first within same date
posts.sort(key=lambda p:p['date'],reverse=True)

FOOTER='''<footer class="sitefoot"><div class="wrap">
<p class="jai">🌸 जय माता दी | Jai Mata Di 🌸</p>
<p class="mantra2">ॐ ऐं ह्रीं क्लीं चामुण्डायै विच्चे 🙏</p>
<p>Free multilingual guide for Maa Vaishno Devi devotees — daily darshan, yatra updates, trains, facilities and planning.</p>
<nav class="footlinks" aria-label="Quick links"><a href="/">Home</a><a href="/blog/">Blog</a><a href="/updates/">Daily Updates</a><a href="/blog/shrine-board-facilities-rooms-aarti-fares-guide/">Facilities</a><a href="/blog/trains-to-katra-vaishno-devi-guide/">Trains</a><a href="/blog/long-weekend-long-leave-vaishno-devi-yatra-planning-2027/">Long Leave Planner</a></nav>
<p class="follow">Follow us</p>
<div class="foot-social">
<a class="soc ig" href="https://www.instagram.com/vaishnodevibhakti" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r="1" fill="currentColor" stroke="none"/></svg><span>Instagram<br><b>@vaishnodevibhakti</b></span></a>
<a class="soc th" href="https://www.threads.net/@vaishnodevibhakti" target="_blank" rel="noopener" aria-label="Threads"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.2c5.5 0 9.8 4.3 9.8 9.8s-4.3 9.8-9.8 9.8S2.2 17.5 2.2 12 6.5 2.2 12 2.2Zm3.9 7.1c-.5-1.2-1.5-2-2.8-2.1-1.9-.2-3.4 1.3-3.6 3.4-.1 1.5.7 2.8 2 3.2 1.1.3 2.2-.1 2.9-1 .5.6 1.3.8 2 .4.9-.5 1.2-1.7.7-2.7-.2-.4-.5-.7-.9-.9.1-.5 0-1-.3-1.3Zm-2.1 3.2c-.3.6-1 .9-1.7.7-.7-.2-1.1-.9-1-1.7.1-1.2.9-2 1.9-1.9.6.1 1 .5 1.2 1-.4.2-.7.5-.9.9.3.3.5.7.5 1Z"/></svg><span>Threads<br><b>@vaishnodevibhakti</b></span></a>
<a class="soc fb" href="https://www.facebook.com/vaishnodevibhakti" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M14.5 21v-7h2.4l.4-3h-2.8V9.1c0-.9.3-1.5 1.6-1.5h1.4V4.9c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8V11H9v3h2.6v7h2.9Z"/></svg><span>Facebook<br><b>@vaishnodevibhakti</b></span></a>
</div>
<p class="copy">© 2026 Vaishno Devi Bhakti · Official bookings only at <a href="https://www.maavaishnodevi.org/" target="_blank" rel="noopener">maavaishnodevi.org</a> · Shrine Board helpline <a href="tel:18001807212">1800-180-7212</a></p>
</div></footer>'''

EXTRA_CSS='''
.sitefoot{background:linear-gradient(160deg,#3d0806,#5e0f0b 55%,#7a1a10);color:#f7e8d5;padding:2.2rem 0 6rem;text-align:center;border-top:3px solid #d99a2b}
.sitefoot a{color:#ffd98a}.mantra2{color:#f2c14e;font-weight:700}.footlinks{display:flex;flex-wrap:wrap;gap:.6rem;justify-content:center;margin:1rem 0}.footlinks a{background:rgba(255,255,255,.08);padding:.45rem .9rem;border-radius:999px;text-decoration:none}
.follow{letter-spacing:.15em;text-transform:uppercase;color:#f2c14e;font-weight:800}
.foot-social{display:flex;flex-wrap:wrap;gap:.8rem;justify-content:center;margin:.8rem 0 1.2rem}
.soc{display:flex;align-items:center;gap:.6rem;background:#fff;color:#5e0f0b!important;text-decoration:none;padding:.6rem 1rem;border-radius:14px;text-align:left;box-shadow:0 4px 14px rgba(0,0,0,.25)}
.soc svg{width:28px;height:28px;flex:none}.soc.ig svg{color:#d62976}.soc.th svg{color:#111}.soc.fb svg{color:#1877f2}.copy{font-size:.9rem;opacity:.9}
.crumbs{font-size:.9rem;margin:1rem 0}.crumbs a{color:#8c1d18}
.article{max-width:820px;margin:0 auto;padding:0 1rem 3rem}.article h1{font-size:clamp(1.7rem,5vw,2.6rem);line-height:1.2;color:#5e0f0b}.article h2{color:#7a1a10;margin-top:1.8rem}.article h3{color:#8c1d18}
.article table{width:100%;border-collapse:collapse;margin:1rem 0;font-size:.95rem;display:block;overflow-x:auto}.article th,.article td{border:1px solid #e3c9a8;padding:.55rem .7rem;text-align:left;vertical-align:top}.article th{background:#f7e8d5}
.heroimg2{width:100%;border-radius:18px;margin:1rem 0}
.langbar{display:flex;flex-wrap:wrap;gap:.5rem;margin:1rem 0}.langbar button{padding:.55rem 1rem;border-radius:999px;border:2px solid #d99a2b;background:#fff;font-weight:700;cursor:pointer;min-height:44px}.langbar button[aria-pressed=true]{background:#5e0f0b;color:#ffd98a}
.sharebar{display:flex;flex-wrap:wrap;gap:.6rem;margin:1.2rem 0}.sharebar a,.sharebar button{padding:.65rem 1.1rem;border-radius:999px;border:0;font-weight:800;text-decoration:none;cursor:pointer;min-height:44px}.wa{background:#25d366;color:#06351a}.copybtn{background:#f2c14e;color:#5e0f0b}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:1rem}.card{background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 4px 16px rgba(94,15,11,.12)}.card img{width:100%;height:160px;object-fit:cover}.card .b{padding:1rem}.card a{color:#5e0f0b;text-decoration:none}
.upd{background:#fff;border-left:5px solid #d99a2b;border-radius:12px;padding:1rem 1.2rem;margin:1rem 0;box-shadow:0 3px 12px rgba(94,15,11,.1)}
.searchbox{width:100%;padding:.9rem 1rem;border-radius:999px;border:2px solid #d99a2b;font-size:1rem;margin:1rem 0}
.prod{background:#fff8ee;border:1px solid #e3c9a8;border-radius:14px;padding:1rem;margin:.8rem 0}.prod a.btn{display:inline-block;background:#ff9900;color:#111;padding:.6rem 1.1rem;border-radius:999px;font-weight:800;text-decoration:none}
'''

def head(title,desc,url,img,ld):
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#5e0f0b"><meta name="author" content="@vaishnodevibhakti"><meta name="keywords" content="Vaishno Devi, Jai Mata Di, Katra, darshan, yatra guide">
<meta name="geo.region" content="IN-JK"><meta name="geo.placename" content="Katra"><meta name="geo.position" content="32.9916;74.9319"><meta name="ICBM" content="32.9916, 74.9319">
<meta property="og:locale" content="en_IN"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}">
<link rel="alternate" hreflang="en" href="{url}"><link rel="alternate" hreflang="hi" href="{url}"><link rel="alternate" hreflang="pa" href="{url}"><link rel="alternate" hreflang="gu" href="{url}"><link rel="alternate" hreflang="bn" href="{url}"><link rel="alternate" hreflang="x-default" href="{url}"><meta name="google-site-verification" content="HC9vh4omynU1zKfY_kpExN_I54m8WO6K5tqLlJDyxCM" />
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="index, follow">
<link rel="canonical" href="{url}"><link rel="stylesheet" href="/styles.css"><style>{EXTRA_CSS}</style>
<meta property="og:type" content="article"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{img}"><meta property="og:site_name" content="Vaishno Devi Yatra Blog">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}{img}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head>'''

def header():
    return '''<body><header class="top"><div class="wrap"><div class="topin">
<a class="brand" href="/">🪔 Vaishno Devi <span>Yatra Blog</span></a>
<nav class="main" aria-label="Sections"><a href="/">Home</a><a href="/blog/">Blog</a><a href="/updates/">Updates</a><a href="/blog/trains-to-katra-vaishno-devi-guide/">Trains</a><a href="/blog/shrine-board-facilities-rooms-aarti-fares-guide/">Facilities</a></nav>
</div><div class="langs" role="group" aria-label="Language"><a href="/">EN</a><a href="/">हिंदी</a><a href="/">ਪੰਜਾਬੀ</a><a href="/">ગુજરાતી</a><a href="/">বাংলা</a></div></div></header>'''

BOTTOM='''<nav class="bottomnav" aria-label="Quick navigation"><a href="/">Home</a><a href="/blog/">Blog</a><a href="/updates/">Updates</a><a href="/blog/trains-to-katra-vaishno-devi-guide/">Trains</a><a href="/blog/vaishno-devi-yatra-essentials-amazon-guide/">Essentials</a></nav>'''

def share(url,title):
    from urllib.parse import quote
    return f'''<div class="sharebar"><a class="wa" href="https://wa.me/?text={quote(title+' '+url)}" target="_blank" rel="noopener">💬 Share on WhatsApp</a>
<button class="copybtn" type="button" onclick="navigator.clipboard.writeText('{url}');this.textContent='✅ Link copied'">🔗 Copy link</button></div>'''

# post pages
for p in posts:
    url=f"{BASE}/blog/{p['slug']}/"
    ld={"@context":"https://schema.org","@type":"BlogPosting","headline":p['title'],"description":p['desc'],"datePublished":p['date'],"dateModified":"2026-12-18","image":BASE+p['img'],"url":url,"inLanguage":["en","hi","pa","gu","bn"],"author":{"@type":"Organization","name":"Vaishno Devi Bhakti"},"publisher":{"@type":"Organization","name":"Vaishno Devi Bhakti","sameAs":["https://www.instagram.com/vaishnodevibhakti","https://www.facebook.com/vaishnodevibhakti","https://www.threads.net/@vaishnodevibhakti"]}}
    langs=[('en','EN'),('hi','हिंदी'),('pa','ਪੰਜਾਬੀ'),('gu','ગુજરાતી'),('bn','বাংলা')]
    langbar='<div class="langbar" role="group" aria-label="Language">'+"".join(f'<button type="button" data-l="{c}" aria-pressed="{str(c=="en").lower()}">{n}</button>' for c,n in langs)+'</div>'
    sections=""
    for c,n in langs:
        body=p['bodies'].get(c) or p['bodies']['en']
        sections+=f'<section class="langsec" data-l="{c}" lang="{c}" {"hidden" if c!="en" else ""}>{body}</section>'
    related=[q for q in posts if q['slug']!=p['slug']][:3]
    rel='<h2>Related guides</h2><div class="cards">'+"".join(f'<article class="card"><a href="/blog/{q["slug"]}/"><img loading="lazy" src="{q["img"]}" alt="{e(q["title"])}"><div class="b"><p class="meta">{e(q["cat"])} · {q["date"]}</p><h3>{e(q["title"])}</h3></div></a></article>' for q in related)+'</div>'
    page=head(p['title']+" | Vaishno Devi Yatra Blog",p['desc'],url,p['img'],ld)+header()+f'''
<main class="article"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/blog/">Blog</a> › {e(p['cat'])}</nav>
<p class="meta">{e(p['cat'])} · Published {p['date']} · Updated 18 Dec 2026 · {max(2,len(re.sub('<[^>]+>','',p['bodies']['en']).split())//180)} min read · @vaishnodevibhakti</p><h1>{e(p['title'])}</h1><p class="lead">{e(p['desc'])}</p>
<img class="heroimg2" src="{p['img']}" alt="{e(p['title'])}" title="{e(p['title'])}" width="1200" height="630" fetchpriority="high">{share(url,p['title'])}{langbar}{sections}{share(url,p['title'])}
<div class="upd"><h3>🙏 About the author</h3><p>Vaishno Devi Bhakti (<a href="https://www.instagram.com/vaishnodevibhakti" target="_blank" rel="noopener">@vaishnodevibhakti</a>) shares daily Maa Vaishno Devi darshan, bhajans and yatra updates. Follow on Instagram, Threads and Facebook for daily darshan. Jai Mata Di!</p></div>
<p><a href="/blog/">← Back to all blog posts</a> · <a href="/updates/">Daily Katra updates</a></p>{rel}</main>
{FOOTER}{BOTTOM}
<script>document.querySelectorAll('.langbar button').forEach(function(b){{b.onclick=function(){{document.querySelectorAll('.langbar button').forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});document.querySelectorAll('.langsec').forEach(function(s){{s.hidden=s.dataset.l!==b.dataset.l}});document.documentElement.lang=b.dataset.l}}}});</script>
</body></html>'''
    d=ROOT/'blog'/p['slug']; d.mkdir(parents=True,exist_ok=True); (d/'index.html').write_text(page)

# blog index
cards="".join(f'<article class="card" data-s="{e((p["title"]+" "+p["desc"]+" "+p["cat"]).lower())}"><a href="/blog/{p["slug"]}/"><img loading="lazy" src="{p["img"]}" alt="{e(p["title"])}"><div class="b"><p class="meta">{e(p["cat"])} · {p["date"]}</p><h3>{e(p["title"])}</h3><p>{e(p["desc"])}</p><b>Read more →</b></div></a></article>' for p in posts)
ld={"@context":"https://schema.org","@type":"Blog","name":"Vaishno Devi Yatra Blog","url":BASE+"/blog/"}
page=head("Vaishno Devi Yatra Blog — All Guides | Darshan, Trains, Facilities, Planning","All Vaishno Devi yatra guides: darshan, trains to Katra, Shrine Board facilities and fares, long-leave planning, weather and yatra essentials — each with its own shareable link.",BASE+"/blog/","/images/canva-hero-banner.jpg",ld)+header()+f'''
<main class="wrap"><nav class="crumbs"><a href="/">Home</a> › Blog</nav><h1>Vaishno Devi Yatra Blog</h1>
<p class="lead">Every guide has its own link — share any post directly in your groups and community. 🙏</p>
<input class="searchbox" id="q" type="search" placeholder="🔍 Search guides — train, helicopter, rooms, weather…" aria-label="Search blog">
<div class="cards" id="cards">{cards}</div></main>{FOOTER}{BOTTOM}
<script>document.getElementById('q').addEventListener('input',function(){{var q=this.value.toLowerCase();document.querySelectorAll('#cards .card').forEach(function(c){{c.style.display=c.dataset.s.indexOf(q)>-1?'':'none'}})}});</script></body></html>'''
(ROOT/'blog').mkdir(exist_ok=True); (ROOT/'blog'/'index.html').write_text(page)

# updates
upd="".join(f'<article class="upd"><p class="meta">{u["date"]} · {e(u["tag"])}</p><h3>{e(u["title"])}</h3><p>{u["body"]}</p><p>Source: <a href="{u["src"]}" target="_blank" rel="noopener">{e(u["srcname"])}</a></p></article>' for u in UPDATES)
ld={"@context":"https://schema.org","@type":"WebPage","name":"Daily Katra & Vaishno Devi Updates","url":BASE+"/updates/"}
page=head("Daily Katra & Vaishno Devi Updates — Yatra Status, Weather, Trains, Crowd","Daily updates from Katra and Maa Vaishno Devi: yatra status, weather alerts, special trains, crowd and Shrine Board announcements, date-stamped with sources.",BASE+"/updates/","/images/canva-hero-banner.jpg",ld)+header()+f'''
<main class="article"><nav class="crumbs"><a href="/">Home</a> › Daily Updates</nav><h1>🪔 Daily Katra &amp; Vaishno Devi Updates</h1>
<p class="lead">Latest from Katra and the Bhawan — yatra status, weather, trains, crowd and official announcements. Updated daily; every update is date-stamped with its source. Unconfirmed reports are labelled.</p>
{upd}<p>For official status always check <a href="https://www.maavaishnodevi.org/" target="_blank" rel="noopener">maavaishnodevi.org</a> and IMD before travelling.</p></main>{FOOTER}{BOTTOM}</body></html>'''
(ROOT/'updates').mkdir(exist_ok=True); (ROOT/'updates'/'index.html').write_text(page)

# sitemap + robots
urls=[("/", "2026-12-18","daily","1.0"),("/blog/","2026-12-18","daily","0.9"),("/updates/","2026-12-18","daily","0.9")]+[(f"/blog/{p['slug']}/",p['date'],"weekly","0.8") for p in posts]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod><changefreq>{c}</changefreq><priority>{pr}</priority></url>\n" for u,d,c,pr in urls)+"</urlset>\n"
(ROOT/'sitemap.xml').write_text(sm)
(ROOT/'robots.txt').write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")

STATIC=[
 ("about","About Vaishno Devi Bhakti","About @vaishnodevibhakti and this free multilingual Vaishno Devi yatra guide.","<h2>About us</h2><p>Jai Mata Di. Vaishno Devi Bhakti (@vaishnodevibhakti) shares daily Maa Vaishno Devi darshan, bhajans and yatra updates on Instagram, Facebook and Threads. This free blog helps devotees plan darshan in English, Hindi, Punjabi, Gujarati and Bengali — trains, facilities, weather, long-leave planning and daily Katra updates. Official bookings only at maavaishnodevi.org.</p>"),
 ("contact","Contact","Contact Vaishno Devi Bhakti.","<h2>Contact</h2><p>Message us on <a href='https://www.instagram.com/vaishnodevibhakti'>Instagram @vaishnodevibhakti</a>, <a href='https://www.facebook.com/vaishnodevibhakti'>Facebook</a> or <a href='https://www.threads.net/@vaishnodevibhakti'>Threads</a>. For official yatra help: Shrine Board helpline 1800-180-7212, maavaishnodevi.org.</p>"),
 ("privacy-policy","Privacy Policy","Privacy policy of Vaishno Devi Yatra Blog.","<h2>Privacy Policy</h2><p>We do not collect personal data through forms. Analytics/search tools (Google Search Console/Analytics, if enabled) may collect anonymous usage data. External links (Shrine Board, IRCTC, Amazon) have their own policies. Contact us via Instagram for any privacy question.</p>"),
 ("disclaimer","Disclaimer","Disclaimer: verify fares, timings and status on official sources.","<h2>Disclaimer</h2><p>Information here is for devotee guidance and is date-stamped. Train timings, fares, helicopter/ropeway status, weather and crowd change — always verify on maavaishnodevi.org, IRCTC/NTES and IMD before travelling or paying. We are not the Shrine Board or Indian Railways.</p>"),
 ("affiliate-disclosure","Affiliate Disclosure","Amazon affiliate disclosure.","<h2>Affiliate Disclosure</h2><p>As an Amazon Associate, we earn from qualifying purchases made through Amazon links on this site, at no extra cost to you. Product prices and availability change; check Amazon.in for current details.</p>"),
 ("terms","Terms of Use","Terms of use.","<h2>Terms of Use</h2><p>Content is free for personal, devotional use with attribution and link. Do not republish as official Shrine Board/Railways information. Verify all bookings on official portals.</p>"),
]
for slug,title,desc,body in STATIC:
    url=f"{BASE}/{slug}/"; ld={"@context":"https://schema.org","@type":"WebPage","name":title,"url":url}
    page=head(title+" | Vaishno Devi Yatra Blog",desc,url,"/images/canva-hero-banner.jpg",ld)+header()+f'<main class="article"><nav class="crumbs"><a href="/">Home</a> › {e(title)}</nav><h1>{e(title)}</h1>{body}</main>'+FOOTER+BOTTOM+'</body></html>'
    d=ROOT/slug; d.mkdir(exist_ok=True); (d/'index.html').write_text(page)
# 404
ld={"@context":"https://schema.org","@type":"WebPage","name":"Page not found","url":BASE+"/404"}
page=head("Page Not Found | Vaishno Devi Yatra Blog","This page moved. Go to home, blog or daily updates.",BASE+"/404","/images/canva-hero-banner.jpg",ld)+header()+'<main class="article"><h1>🙏 Jai Mata Di — page not found</h1><p>The page you opened has moved. Try <a href="/">Home</a>, <a href="/blog/">Blog guides</a> or <a href="/updates/">Daily updates</a>.</p></main>'+FOOTER+BOTTOM+'</body></html>'
(ROOT/'404.html').write_text(page)
# image sitemap + extend main sitemap with static pages
imgs='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
for p in posts:
    imgs+=f"<url><loc>{BASE}/blog/{p['slug']}/</loc><image:image><image:loc>{BASE}{p['img']}</image:loc><image:title>{e(p['title'])}</image:title></image:image></url>\n"
imgs+="</urlset>\n"; (ROOT/'sitemap-images.xml').write_text(imgs)
sm=(ROOT/'sitemap.xml').read_text().replace('</urlset>','')
for slug,title,desc,body in STATIC:
    sm+=f"<url><loc>{BASE}/{slug}/</loc><lastmod>2026-12-18</lastmod><changefreq>monthly</changefreq><priority>0.5</priority></url>\n"
sm+="</urlset>\n"; (ROOT/'sitemap.xml').write_text(sm)
(ROOT/'robots.txt').write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\nSitemap: {BASE}/sitemap-images.xml\n")
print("static pages done")

print("posts",len(posts)); [print(p['date'],p['slug']) for p in posts]
