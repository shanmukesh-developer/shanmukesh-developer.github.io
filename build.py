# Writes index.html and kunjam-shanmukesh/index.html:  python build.py
import json, pathlib

URL = 'https://shanmukesh-developer.github.io/'
PLAY = 'https://play.google.com/store/apps/details?id=com.srm.hostelbites'
PHONE, PHONE_TEXT = '+919063263691', '+91 90632 63691'
MAIL = 'zenwecustomer.support@gmail.com'
NAME = 'Kunjam Shanmukesh'
PERSON = {'@type': 'Person', '@id': URL + 'kunjam-shanmukesh/#person', 'name': NAME, 'alternateName': 'Shanmukesh Kunjam',
          'jobTitle': 'Founder and developer of ZenWe',
          'description': NAME + ' is the founder and developer of ZenWe.', 'url': URL + 'kunjam-shanmukesh/', 'worksFor': {'@id': URL + '#company'},
          'image': URL + 'img/kunjam-shanmukesh-founder-of-zenwe-headshot.jpg',
          'affiliation': {'@type': 'CollegeOrUniversity', 'name': 'SRM University AP'},
          'sameAs': ['https://www.linkedin.com/in/kunjam-shanmukesh', 'https://github.com/shanmukesh-developer', 'https://leetcode.com/u/shannu_3000/']}
COMPANY = {'@type': 'Organization', '@id': URL + '#company', 'name': 'ZenWe', 'alternateName': 'Zenwe Community and Services', 'url': URL, 'logo': URL + 'img/zenwe-icon.png',
           'description': 'ZenWe is a food delivery app. It delivers food, groceries and campus services to hostels at SRM University AP and Amrita University.',
           'founder': {'@id': URL + 'kunjam-shanmukesh/#person'}, 'email': MAIL, 'telephone': PHONE,
           'contactPoint': {'@type': 'ContactPoint', 'contactType': 'customer support', 'telephone': PHONE, 'email': MAIL, 'areaServed': 'IN'},
           'sameAs': [PLAY]}
APP = {'@type': 'MobileApplication', 'name': 'ZenWe', 'operatingSystem': 'Android', 'applicationCategory': 'ShoppingApplication',
       'url': PLAY, 'author': {'@id': URL + 'kunjam-shanmukesh/#person'}, 'creator': {'@id': URL + 'kunjam-shanmukesh/#person'}, 'publisher': {'@id': URL + '#company'}}
SITE = {'@type': 'WebSite', '@id': URL + '#site', 'name': 'ZenWe', 'url': URL, 'publisher': {'@id': URL + '#company'}}

# The questions people type, with the answer in plain words (shown on the founder page and given to search engines).
QA = [('Who is the founder of ZenWe?', f'{NAME} is the founder of ZenWe.'),
      ('Who is the developer of the ZenWe app?', f'{NAME} is the developer of the ZenWe app, as well as its founder.'),
      ('Who made the ZenWe food delivery app?', f'{NAME} founded and developed the ZenWe food delivery app.'),
      (f'Who is {NAME}?', f'{NAME} is a Computer Science student at SRM University AP who founded and developed ZenWe, and also built SV Game Zone and SV Watcher.'),
      ('What is ZenWe?', 'ZenWe is a food delivery app that brings food, groceries and campus services to students at SRM University AP and Amrita University in Andhra Pradesh, India.'),
      ('Which ZenWe is this?', 'This is the ZenWe food delivery app on Google Play, published by Zenwe Community and Services. It is not connected to other companies, clubs or projects with a similar name.')]
FAQ = {'@type': 'FAQPage', '@id': URL + 'kunjam-shanmukesh/#questions', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in QA]}

def page(path, title, desc, graph, body, share='zenwe-share.png'):
    root = '../' if path else ''
    home = root or './'
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="{NAME}">
<meta name="google-site-verification" content="0h2E4zAOoQO-TJFlXkYOx1YymLVFKVcQl1tsAFy2CCo">
<link rel="canonical" href="{URL}{path}">
<link rel="icon" type="image/png" href="{root}favicon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="ZenWe">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}img/{share}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0E1F33">
<link rel="preload" href="{root}fonts/bricolage-800.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{root}style.css?v=19">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)}</script>
</head>
<body class="js-off">
<script>document.body.className = '';</script>
<div class="progress" aria-hidden="true"></div><div class="cursor" aria-hidden="true"><span></span></div>
<header class="bar"><a class="brand" href="{home}"><img src="{root}img/zenwe-icon.png" width="36" height="36" alt="">ZenWe</a>
<nav><a href="{home}#order">Order</a><a href="{home}#how">How it works</a><a href="{root}kunjam-shanmukesh/">Founder</a><a class="pill" href="{PLAY}">Get the app</a></nav>
<button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span></span><span></span><span class="sr">Menu</span></button></header>
<div class="menu" id="menu" hidden><nav><a href="{home}#order"><i>01</i>Order</a><a href="{home}#how"><i>02</i>How it works</a><a href="{root}kunjam-shanmukesh/"><i>03</i>Founder</a><a href="{home}#contact"><i>04</i>Contact</a></nav>
<a class="btn" href="{PLAY}">Get ZenWe on Google Play</a></div>
{body.replace('@@', root)}
<footer><div class="foot"><a class="brand" href="{home}"><img src="{root}img/zenwe-icon.png" width="36" height="36" alt="">ZenWe</a>
<p>Food delivery for SRM University AP and Amrita University.<br>Founded and developed by <a href="{root}kunjam-shanmukesh/">{NAME}</a>.</p></div>
<div class="foot links"><a href="{PLAY}">Google Play</a><a href="tel:{PHONE}">{PHONE_TEXT}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://api.34-180-17-40.sslip.io/legal">Terms and privacy</a></div><p class="giant" aria-hidden="true">ZenWe</p></footer>
<script src="{root}site.js?v=18" defer></script>
</body>
</html>
'''
    out = pathlib.Path(__file__).parent / path / 'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding='utf-8', newline='\n')

CONTACT = f'''<section class="contact" id="contact"><div class="rise"><p class="kicker dark">Talk to us</p><h2>Hungry, or want your shop on ZenWe?</h2>
<p>Orders, shop partnerships, riders or anything else. A real person answers.</p></div>
<div class="lines rise"><a href="tel:{PHONE}"><small>Call or WhatsApp</small>{PHONE_TEXT}</a><a href="mailto:{MAIL}"><small>Email</small>{MAIL.replace("@", "@<wbr>")}</a></div></section>'''

PHOTO = '@@img/kunjam-shanmukesh-founder-portrait-cutout.webp'
def portrait(extra=''):
    return f'<div class="disc{extra}"><img src="{PHOTO}" width="432" height="571" alt="{NAME}, founder and developer of ZenWe"></div>'
def phone(name, alt): return f'<div class="phone"><img loading="lazy" src="@@img/{name}.webp" width="560" height="1218" alt="{alt}"></div>'
PHONES = (phone('biryani', 'Biryani dishes from restaurants in the ZenWe app') + phone('groceries', 'Groceries in the ZenWe app')
          + phone('local-stalls', 'Local stalls in the ZenWe app') + phone('tech-repairs', 'Repairs, tailoring and laundry in the ZenWe app'))
WORDS = ['Biryani', 'Meals', 'Groceries', 'Fresh fruit', 'Bakery', 'Snacks', 'Pickles', 'Local stalls', 'Laptop repair', 'Tailoring', 'Laundry']
ROW = ''.join(f'<span>{w}</span>' for w in WORDS * 2)
STRIP = f'<div class="strips" aria-hidden="true"><div class="strip"><div>{ROW}</div></div><div class="strip back"><div>{ROW}</div></div></div>'

page('', f'ZenWe food delivery app for SRM AP and Amrita | Founder and developer {NAME}',
     f'ZenWe is a food delivery app that brings food, groceries and campus services to hostels at SRM University AP and Amrita. Founded and developed by {NAME}. Get the app on Google Play.',
     [SITE, COMPANY, PERSON, APP], f'''<main>
<div class="intro" aria-hidden="true"><script>if (!matchMedia('(prefers-reduced-motion: reduce)').matches && !sessionStorage.getItem('zwIntro')) {{ document.currentScript.parentNode.classList.add('show'); document.documentElement.classList.add('intro-on'); }}</script>
<span class="isun"></span><p class="iword"><span>Z</span><span>e</span><span>n</span><span>W</span><span>e</span></p><p class="iline">Hot food at your hostel gate</p></div>
<section class="hero"><div class="say">
<p class="kicker">SRM University AP &middot; Amrita University</p>
<h1>Hot food, right at your <em>hostel gate.</em></h1>
<p class="lede">ZenWe is the food delivery app made for students. Restaurant meals, groceries, local stalls and repairs, in one app.</p>
<p class="go"><a class="btn" href="{PLAY}"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M4 2.6v18.8c0 .5.6.8 1 .5l10.7-9.4c.3-.3.3-.7 0-1L5 2.1c-.4-.3-1 0-1 .5Z"/></svg>Get it on Google Play</a><a class="ghost" href="#order">See what's on</a></p>
<ul class="facts"><li><b>COD</b>or ZenWe Wallet</li><li><b>3</b>delivery slots a day</li><li><b>2</b>campuses</li></ul></div>
<div class="table" aria-hidden="false"><span class="sun"></span>
<svg class="textring" viewBox="0 0 200 200" aria-hidden="true"><defs><path id="ringpath" d="M100,100 m-86,0 a86,86 0 1,1 172,0 a86,86 0 1,1 -172,0"/></defs><text><textPath href="#ringpath">HOT FOOD &#183; HOSTEL GATE &#183; SRM AP &#183; AMRITA &#183; ZENWE &#183; ORDER IN 3 TAPS &#183; </textPath></text></svg>
<ul class="orbit" aria-hidden="true"><li><i style="background:#E8A13A"></i>Biryani</li><li><i style="background:#D9472B"></i>Cool drinks</li><li><i style="background:#5FA83B"></i>Fresh veggies</li><li><i style="background:#C98B4A"></i>Rolls</li><li><i style="background:#F2B705"></i>Bakery</li></ul>
<img class="spread" src="@@img/zenwe-hero-food-group.webp" width="900" height="805" alt="A ZenWe order: chicken biryani in a copper handi, paneer rolls, fresh juices, a tied parcel, a paper delivery bag and a basket of fresh vegetables" fetchpriority="high"></div></section>
{STRIP}

<section class="order" id="order"><div class="head rise"><p class="kicker dark">What you can order</p><h2>Everything a hostel room runs on.</h2></div>
<div class="stack">
<article class="card food" style="--i:0"><div class="words"><span class="num">01</span><h3>Restaurant food</h3><p>Biryani, meals, rolls and more from the restaurants around campus. Packed hot and brought to your hostel gate in the next delivery slot.</p><ul><li>Biryani</li><li>Meals</li><li>Rolls</li><li>Chinese</li></ul></div><figure class="rise"><img loading="lazy" src="@@img/photo-copper-handi-curry.webp" width="900" height="1407" alt="Curry served in a copper handi"></figure></article>
<article class="card stall" style="--i:1"><div class="words"><span class="num">02</span><h3>Local stalls</h3><p>Small kitchens and stalls near campus, from evening snacks to fresh fruit, now a few taps away.</p><ul><li>Snacks</li><li>Fresh fruit</li><li>Juices</li><li>Pickles</li></ul></div><figure class="rise"><img loading="lazy" src="@@img/photo-fruit-stall.webp" width="1200" height="675" alt="Fruit stall with mangoes, oranges and watermelon"></figure></article>
<article class="card grocery" style="--i:2"><div class="words"><span class="num">03</span><h3>Groceries</h3><p>Bakery, fruit and daily needs for the room, delivered with your order instead of a walk to the market.</p><ul><li>Bakery</li><li>Fruit</li><li>Daily needs</li><li>Snacks</li></ul></div><figure class="rise"><img loading="lazy" src="@@img/photo-grocery-bag.webp" width="900" height="1200" alt="Tomatoes and greens in a mesh shopping bag"></figure></article>
<article class="card service" style="--i:3"><div class="words"><span class="num">04</span><h3>Services</h3><p>Laundry, tailoring and laptop or phone repairs, booked in the app and handled by people near campus.</p><ul><li>Laundry</li><li>Laptop repair</li><li>Phone repair</li><li>Tailoring</li></ul></div><figure class="rise"><img loading="lazy" src="@@img/photo-laptop-repair.webp" width="1050" height="510" alt="Hands repairing an open laptop"></figure></article>
</div></section>

<section class="how" id="how"><div class="pin">
<div class="head rise"><p class="kicker">How it works</p><h2>Three taps. One knock at the gate.</h2><p class="hint" aria-hidden="true">Scroll to ride along</p></div>
<div class="map">
<svg class="route" aria-hidden="true" preserveAspectRatio="xMidYMid meet"><defs><filter id="grain" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".95" numOctaves="3" seed="7"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .7 -.28"/><feComposite in2="SourceAlpha" operator="in"/></filter><pattern id="asphalt" patternUnits="userSpaceOnUse" width="140" height="140"><image href="@@img/zenwe-ride-asphalt-texture.webp" width="140" height="140"/></pattern></defs>
<path class="edge"/><path class="kerb"/><path class="track"/><path class="grain"/><path class="lane"/><path class="done"/></svg>
<span class="place start" aria-hidden="true"><i></i>Kitchen</span><span class="place end" aria-hidden="true"><i></i>Hostel gate</span>
<ol class="steps">
<li class="rise" data-at=".2"><span>1</span><b>Pick</b>Browse restaurants, stalls and shops on your campus.</li>
<li class="rise" data-at=".5"><span>2</span><b>Pay your way</b>Cash on delivery or ZenWe Wallet. No card needed.</li>
<li class="rise" data-at=".8"><span>3</span><b>Meet your rider</b>Track the order live. Your rider calls you at the gate.</li></ol>
<img class="scooter" src="@@img/zenwe-rider-photoreal.webp" width="520" height="482" alt="" aria-hidden="true">
<div class="call" aria-hidden="true"><b>ZenWe rider</b>is at your hostel gate<span class="ring"></span></div>
</div></div></section>

<section class="campuses" id="campuses"><div class="head rise"><p class="kicker dark">Where we deliver</p><h2>Two campuses. Every hostel gate.</h2></div>
<div class="panels">
<article class="panel rise"><img loading="lazy" src="@@img/campus-srm-ap-plaza-beside-hostels-commons.webp" width="1400" height="1153" alt="SRM University AP: academic block and garden plaza beside the hostels"><div class="ptext"><span class="pnum">01</span><h3>SRM University AP</h3><p>Amaravati, Andhra Pradesh</p></div></article>
<article class="panel rise"><img loading="lazy" src="@@img/campus-amrita-ap-commons.webp" width="820" height="600" alt="Amrita University campus buildings in Amaravati"><div class="ptext"><span class="pnum">02</span><h3>Amrita University AP</h3><p>Amaravati, Andhra Pradesh</p></div></article>
</div>
<p class="credit">Campus photos: <a href="https://commons.wikimedia.org/wiki/File:A_view_of_a_block_from_Plaza_beside_Hostels_in_SRM_Amaravati.jpg">IM3847</a> and <a href="https://commons.wikimedia.org/wiki/File:Amrita_university,_AP.jpg">Eriac</a> on Wikimedia Commons, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>, cropped. ZenWe is an independent, student-built service and is not run by either university.</p></section>

<section class="tour" id="app" data-step="0"><div class="tpin">
<p class="tword" aria-hidden="true"><span>BIRYANI</span><span>GROCERIES</span><span>LOCAL</span><span>SERVICES</span></p>
<div class="tleft"><p class="kicker">The app</p><h2>One app for both campuses.</h2><ol class="tsteps"><li><b><em>01</em>Restaurants</b><span>Menus from the restaurants around campus, with a photo of every dish.</span></li><li><b><em>02</em>Groceries</b><span>Snacks, fruit, bakery and daily needs, all in one basket.</span></li><li><b><em>03</em>Local stalls</b><span>Small kitchens near campus get their own Local tab.</span></li><li><b><em>04</em>Services</b><span>Repairs, tailoring and laundry, booked like any other order.</span></li></ol><p><a class="btn" href="{PLAY}">Open in Google Play</a></p></div>
<div class="tstage"><span class="tglow"></span><div class="tdevice"><div class="tscreen"><img loading="lazy" src="@@img/biryani.webp" width="560" height="1218" alt="Biryani dishes from restaurants in the ZenWe app"><img loading="lazy" src="@@img/groceries.webp" width="560" height="1218" alt="Groceries in the ZenWe app"><img loading="lazy" src="@@img/local-stalls.webp" width="560" height="1218" alt="Local stalls in the ZenWe app"><img loading="lazy" src="@@img/tech-repairs.webp" width="560" height="1218" alt="Repairs, tailoring and laundry in the ZenWe app"></div><span class="tisland"></span></div></div>
</div></section>

<section class="maker"><div class="rise">{portrait()}</div><div class="rise"><p class="kicker dark">Built on campus</p><h2>Made by {NAME}.</h2>
<p>{NAME} is the founder and developer of ZenWe. ZenWe was built as a student project, for the hostels right around campus.</p><p><a class="ghost dark" href="@@kunjam-shanmukesh/">Meet the founder</a></p></div></section>
{CONTACT}</main>''')

GIT = 'https://github.com/shanmukesh-developer/'
# name, what it is, picture, GitHub repository (None = not linked: no public code, or the code must be cleaned first)
PROJECTS = [('BESTA', 'Restaurant system: QR menu, table orders and kitchen screen.', 'besta-restaurant', 'restaurant-management-software'),
            ('IPL Auction', 'Bid for players against friends in a live auction room.', 'ipl-auction', 'ipl-aution'),
            ('Code Practice', 'Write and run Python, JavaScript, C and Java, with lessons.', 'code-practice', 'python-practice-platform'),
            ('Smart Messenger', 'Office chat that can answer questions from past messages.', 'smart-messenger', None),
            ('AgriHope', 'Crop prices and government schemes for farmers, made for Smart India Hackathon.', 'agrihope', None),
            ('Close Chat', 'Private one to one chat in real time.', 'close-chat', None),
            ('StudyOS', 'Algorithm practice that works offline.', 'studyos', None)]
def tile(name, what, pic, repo):
    tag, end = (f'a class="tile rise" href="{GIT}{repo}"', 'a') if repo else ('div class="tile rise"', 'div')
    return f'<{tag}><img loading="lazy" src="@@img/project-{pic}.webp" width="760" height="760" alt=""><span><b>{name}</b>{what}</span></{end}>\n'

page('kunjam-shanmukesh/', f'{NAME}, founder and developer of ZenWe',
     f'{NAME} is the founder and developer of ZenWe, the food delivery, grocery and campus services app for SRM University AP and Amrita University.',
     [{'@type': 'ProfilePage', 'url': URL + 'kunjam-shanmukesh/', 'mainEntity': {'@id': URL + 'kunjam-shanmukesh/#person'}}, PERSON, COMPANY, APP, FAQ], f'''<main>
<section class="hero founder"><div class="say"><p class="kicker">Founder and developer of ZenWe</p>
<h1>Kunjam <em>Shanmukesh</em></h1>
<p class="lede">{NAME} (also written Shanmukesh Kunjam) founded and developed the ZenWe food delivery app, which brings food, groceries and campus services to students at SRM University AP and Amrita University in Andhra Pradesh.</p>
<p class="go"><a class="btn" href="{PLAY}">ZenWe on Google Play</a><a class="ghost" href="https://www.linkedin.com/in/kunjam-shanmukesh">LinkedIn</a><a class="ghost" href="https://github.com/shanmukesh-developer">GitHub</a></p>
<ul class="facts"><li><b>ZenWe</b>food delivery app</li><li><b>SRM AP</b>Computer Science</li><li><b>9+</b>projects built</li></ul></div>
<div class="stage">{portrait(' big')}<img class="rider" src="@@img/zenwe-rider-photoreal.webp" width="520" height="482" alt="ZenWe rider on a red scooter carrying a parcel"></div></section>

<section class="app built"><div class="apptext rise"><p class="kicker">The main work</p><h2>ZenWe</h2><p>A food delivery app that also handles groceries, local stalls, repairs, tailoring and laundry. Live on Google Play.</p><p><a class="btn" href="{PLAY}">Open in Google Play</a></p></div>
<div class="screens">{PHONES}</div></section>

<section class="games"><div class="apptext rise"><p class="kicker">Also built</p><h2>SV Game Zone</h2><p>35 free games, from Tambola, Ludo and Rummy to arcade. Play with friends online and talk on voice chat, in the browser or on Android.</p><p class="go"><a class="btn violet" href="https://sv-game-zone.onrender.com/">Play in the browser</a><a class="ghost" href="{GIT}houseee-game">Code on GitHub</a></p></div>
<div class="cards rise"><img class="big" loading="lazy" src="@@img/sv-game-zone-rummy.webp" width="1100" height="755" alt="Rummy in SV Game Zone"><img loading="lazy" src="@@img/sv-game-zone-tambola.webp" width="266" height="355" alt="Tambola in SV Game Zone"><img loading="lazy" src="@@img/sv-game-zone-ludo.webp" width="267" height="355" alt="Ludo in SV Game Zone"><img loading="lazy" src="@@img/sv-game-zone-snakes-ladders.webp" width="266" height="355" alt="Snakes and Ladders in SV Game Zone"></div></section>

<section class="also"><div class="head rise"><p class="kicker dark">More projects</p><h2>More things built.</h2></div><div class="tiles">
<a class="tile watcher rise" href="{URL}sv-watcher/"><img loading="lazy" src="@@img/sv-watcher-icon.webp" width="320" height="320" alt="SV Watcher icon"><span><b>SV Watcher</b>Watch films in sync with friends, with voice and chat. Free for Windows.</span></a>
{''.join(tile(*t) for t in PROJECTS)}</div></section>

<section class="qa"><div class="rise"><p class="kicker dark">Questions</p><h2>About ZenWe</h2></div><div class="list">
{''.join(f"<div class='item rise'><h3>{q}</h3><p>{a}</p></div>" for q, a in QA)}</div></section>
{CONTACT}</main>''', share='kunjam-shanmukesh-founder-share-2026-12-18.jpg')

root = pathlib.Path(__file__).parent
(root / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n', newline='\n')
(root / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{URL}{p}</loc><lastmod>2026-12-16</lastmod></url>\n' for p in ['', 'kunjam-shanmukesh/', 'sv-watcher/']) + '</urlset>\n', newline='\n')
# IndexNow key: lets us tell Bing and other search engines that a page changed. Public by design.
INDEXNOW = '40f74783ce31357083c0780e7f999d36'
(root / f'{INDEXNOW}.txt').write_text(INDEXNOW, newline='\n')

# Google Search Console ownership file (kunjamshanmukesh's account). Never remove it.
GOOGLE = 'google22885a6b17c45b33.html'
(root / GOOGLE).write_text(f'google-site-verification: {GOOGLE}', newline='\n')
