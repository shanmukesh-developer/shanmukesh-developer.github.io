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
CO = 'Rohan Malladi'
CO_LINKS = [('GitHub', 'https://github.com/Rohan-malladi'), ('LinkedIn', 'https://www.linkedin.com/in/rohan-malladi-b82439291'), ('LeetCode', 'https://leetcode.com/u/RXBB6c9waR/')]
CO_PHOTO = '@@img/rohan-malladi-co-founder-portrait-cutout-matched-2026-12-19.webp'
COFOUNDER = {'@type': 'Person', '@id': URL + 'kunjam-shanmukesh/#rohan-malladi', 'name': CO, 'jobTitle': 'Co-founder of ZenWe',
             'description': CO + ' is a co-founder of ZenWe.', 'url': URL + 'kunjam-shanmukesh/#co-founder', 'worksFor': {'@id': URL + '#company'},
             'image': URL + 'img/rohan-malladi-co-founder-original-2026-12-19.jpg', 'sameAs': [u for _, u in CO_LINKS]}
JAG = 'Jagadeesh Jangam'
JAG_LINKS = [('GitHub', 'https://github.com/Jagadeesh-1812'), ('LinkedIn', 'https://www.linkedin.com/in/jagadeesh-jangam-453a51384/')]
JAG_PHOTO = '@@img/jagadeesh-co-founder-portrait-cutout-matched-2026-12-19.webp'
JAGFOUNDER = {'@type': 'Person', '@id': URL + 'kunjam-shanmukesh/#jagadeesh', 'name': JAG, 'jobTitle': 'Co-founder of ZenWe',
              'description': JAG + ' is a co-founder of ZenWe.', 'url': URL + 'kunjam-shanmukesh/#co-founder-jagadeesh', 'worksFor': {'@id': URL + '#company'},
              'image': URL + 'img/jagadeesh-co-founder-original-2026-12-19.jpg', 'sameAs': [u for _, u in JAG_LINKS]}
COMPANY = {'@type': 'Organization', '@id': URL + '#company', 'name': 'ZenWe', 'alternateName': 'Zenwe Community and Services', 'url': URL, 'logo': URL + 'img/zenwe-icon.png',
           'description': 'ZenWe is a food delivery app. It delivers food, groceries and campus services to hostels at SRM University AP and Amrita University.',
           'founder': [{'@id': URL + 'kunjam-shanmukesh/#person'}, {'@id': URL + 'kunjam-shanmukesh/#rohan-malladi'}], 'email': MAIL, 'telephone': PHONE,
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
<link rel="stylesheet" href="{root}style.css?v=30">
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
<script src="{root}site.js?v=28" defer></script>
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
TEAM = [
    (PHOTO, NAME, 'Founder &amp; developer', 'Designs and builds the ZenWe apps, website and server.', [('GitHub', 'https://github.com/shanmukesh-developer'), ('LinkedIn', 'https://www.linkedin.com/in/kunjam-shanmukesh')], ' lead'),
    (CO_PHOTO, CO, 'Co-founder', 'Builds the app and server with Kunjam, from login codes to rider tools.', CO_LINKS[:2], ''),
    (JAG_PHOTO, JAG, 'Co-founder', 'Helps build ZenWe and grow it across campus.', JAG_LINKS, ''),
]
def chips(links, cls):
    return ''.join(f'<a class="{cls}" href="{u}" rel="noopener" target="_blank">{t}</a>' for t, u in links)
def tcard(photo, name, role, line, links, extra):
    alt = role.replace('&amp;', 'and').lower()
    return (f'<article class="tcard{extra}"><div class="halo"><div class="disc"><img loading="lazy" src="{photo}" width="432" height="571" alt="{name}, {alt} of ZenWe"></div><svg class="ring" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48.5"/></svg><span class="orbit" aria-hidden="true"><i></i></span></div>'
            f'<div class="tbody"><span class="trole">{role}</span><h3>{name}</h3><p>{line}</p><div class="tlinks">{chips(links, "")}</div></div></article>')
def cocard(i, photo, name, text, links):
    return (f'<article class="co-card p2-r" id="{i}"><div class="halo"><div class="disc"><img loading="lazy" src="{photo}" width="432" height="571" alt="{name}, co-founder of ZenWe"></div><svg class="ring" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="48.5"/></svg><span class="orbit" aria-hidden="true"><i></i></span></div>'
            f'<h3 class="co-name">{name}.</h3><p class="co-text">{text}</p><p class="p2-btns">{chips(links, "p2-pill ghost")}</p></article>')
def phone(name, alt): return f'<div class="phone"><img loading="lazy" src="@@img/{name}.webp" width="560" height="1218" alt="{alt}"></div>'
PHONES = (phone('biryani', 'Biryani dishes from restaurants in the ZenWe app') + phone('groceries', 'Groceries in the ZenWe app')
          + phone('local-stalls', 'Local stalls in the ZenWe app') + phone('tech-repairs', 'Repairs, tailoring and laundry in the ZenWe app'))
WORDS = ['Biryani', 'Meals', 'Groceries', 'Fresh fruit', 'Bakery', 'Snacks', 'Pickles', 'Local stalls', 'Laptop repair', 'Tailoring', 'Laundry']
ROW = ''.join(f'<span>{w}</span>' for w in WORDS * 2)
STRIP = f'<div class="strips" aria-hidden="true"><div class="strip"><div>{ROW}</div></div><div class="strip back"><div>{ROW}</div></div></div>'

page('', f'ZenWe food delivery app for SRM AP and Amrita | Founder and developer {NAME}',
     f'ZenWe is a food delivery app that brings food, groceries and campus services to hostels at SRM University AP and Amrita. Founded and developed by {NAME}. Get the app on Google Play.',
     [SITE, COMPANY, PERSON, COFOUNDER, JAGFOUNDER, APP], f'''<main>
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

<section class="team" id="founders"><div class="team-head rise"><div><p class="kicker dark">Built on campus</p><h2>Three students.<br>One app for campus.</h2></div>
<div><p>{NAME} is the founder and developer of ZenWe, with co-founders {CO} and {JAG}. ZenWe was built as a student project, for the hostels right around campus.</p><p><a class="ghost dark" href="@@kunjam-shanmukesh/">Meet the founders</a></p></div></div>
<div class="team-grid">{''.join(tcard(*t) for t in TEAM)}</div></section>
{CONTACT}</main>''')

GIT = 'https://github.com/shanmukesh-developer/'
FWORDS = ['ZenWe', 'SV Game Zone', 'SV Watcher', 'BESTA', 'IPL Auction', 'Code Practice', 'Smart Messenger', 'AgriHope', 'Close Chat', 'StudyOS']
FROW = ''.join(f'<span>{w}</span>' for w in FWORDS * 2)
FSTRIP = f'<div class="strips" aria-hidden="true"><div class="strip"><div>{FROW}</div></div><div class="strip back"><div>{FROW}</div></div></div>'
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


# The ride: one stop per project. (board name, line label, colour, kicker, headline, body, tags, buttons, art, art size, callouts)
def _btn(href, label, gold=False): return f'<a class="jx{" gold" if gold else ""}" href="{href}">{label}</a>'
STOPS = [
  ('HOSTEL GATE', 'Gate', '#F2C230', 'Hostel gate &#183; Departure', None, None, [], [_btn(PLAY, 'ZenWe on Google Play &#8599;', True), _btn('https://www.linkedin.com/in/kunjam-shanmukesh', 'LinkedIn'), _btn('https://github.com/shanmukesh-developer', 'GitHub')], ('@@img/kunjam-shanmukesh-founder-portrait-cutout-clean-2026-12-19.webp', 432, 571, ' me'), [(30,18,70,200,'Kunjam Shanmukesh'),(70,62,60,-20,'SRM University AP')], 'THE FOUNDER'),
  ('ZENWE', 'ZenWe', '#E0533D', 'ZenWe &#183; Food delivery', 'Food at the gate.', 'Restaurants, local stalls, groceries, repairs, tailoring and laundry, for two campuses. App, server, rider app and admin tools, all built by him.', ['Android app','Backend','Rider app','Admin'], [_btn(PLAY, 'Open on Google Play &#8599;', True)], ('@@img/zenwe-art-parcel.webp', 900, 900, ''), [(28,58,70,200,'Dum biryani, copper handi'),(70,30,60,-20,'Sealed kraft bag'),(78,70,50,-10,'Cold juice')], 'ZENWE &#183; THE ORDER'),
  ('SV GAME ZONE', 'Games', '#9B7BFF', 'SV Game Zone &#183; Play', '35 games, one room.', 'Tambola, Ludo, Rummy and arcade games. Play with friends online and talk on voice chat, in the browser or on Android.', ['Realtime','Multiplayer','Voice chat'], [_btn('https://sv-game-zone.onrender.com/', 'Play now &#8599;', True), _btn(GIT + 'houseee-game', 'Code')], ('@@img/zenwe-art-games.webp', 900, 900, ''), [(30,35,70,200,'35 games'),(72,66,60,-15,'Voice chat built in')], 'SV GAME ZONE'),
  ('SV WATCHER', 'Watcher', '#58A6FF', 'SV Watcher &#183; Watch', 'Films, in sync.', 'Watch together with friends from anywhere, with voice and chat. A free app for Windows.', ['Electron','Sync','Voice'], [_btn(URL + 'sv-watcher/', 'Get SV Watcher &#8599;', True)], ('@@img/zenwe-art-cinema.webp', 900, 900, ''), [(28,40,70,200,'Synced playback'),(72,70,60,-15,'Watch together')], 'SV WATCHER'),
]
_P = {p[0]: p for p in PROJECTS}
for name, board, label, colour, head, extra, tags, notes in [
  ('BESTA', 'BESTA', 'BESTA', '#E8A23A', 'Orders, straight to the kitchen.', 'Guests scan a QR menu, orders land on the kitchen screen, tables stay in sync.', ['QR menu','Kitchen screen','Tables'], [(30,30,70,200,'Kitchen screen'),(72,70,60,-15,'Table orders')]),
  ('IPL Auction', 'IPL AUCTION', 'IPL', '#4FA3FF', 'Bid like it is live.', 'A live auction room: friends join, the clock runs, the highest bid wins the player.', ['Realtime','Rooms','Bidding'], [(28,40,70,200,'Live bids'),(72,66,60,-15,'Friends in one room')]),
  ('Code Practice', 'CODE PRACTICE', 'Code', '#4CC38A', 'Write it. Run it.', 'Python, JavaScript, C and Java in the browser, with lessons that run your code.', ['4 languages','Lessons','Runner'], [(30,32,70,200,'Runs your code'),(72,68,60,-15,'Step by step lessons')]),
  ('Smart Messenger', 'MESSENGER', 'Chat', '#B98CFF', 'Chat that remembers.', 'Office chat that can answer questions from your team\u2019s past messages.', ['Team chat','Search','Answers'], [(28,36,70,200,'Answers from history'),(72,70,60,-15,'Team chat')]),
  ('AgriHope', 'AGRIHOPE', 'Agri', '#7FD36B', 'Prices for farmers.', 'Crop prices and government schemes in one place. Built for Smart India Hackathon.', ['SIH','Crop prices','Schemes'], [(30,36,70,200,'Crop prices'),(72,66,60,-15,'Government schemes')]),
  ('Close Chat', 'CLOSE CHAT', 'Close', '#FF7A8A', 'Just the two of you.', 'A private one to one chat that updates in real time.', ['Private','Realtime','1 to 1'], [(30,30,70,200,'Private by design'),(56,74,60,-15,'Real time')]),
  ('StudyOS', 'STUDYOS', 'Study', '#FFC857', 'Practice, even offline.', 'Algorithm practice that keeps working with no internet.', ['Offline','Algorithms','Practice'], [(28,40,70,200,'Works offline'),(72,70,60,-15,'Algorithm drills')]),
]:
    _, what, pic, repo = _P[name]
    btns = [_btn(GIT + repo, 'Code on GitHub &#8599;', True)] if repo else []
    ART = {'BESTA': 'besta', 'IPL Auction': 'ipl', 'Code Practice': 'code', 'Smart Messenger': 'messenger', 'AgriHope': 'agri', 'Close Chat': 'closechat', 'StudyOS': 'study'}
    KIND = {'BESTA': 'Restaurant system', 'IPL Auction': 'Live auction', 'Code Practice': 'Learn to code', 'Smart Messenger': 'Office chat', 'AgriHope': 'For farmers', 'Close Chat': 'Private chat', 'StudyOS': 'Offline practice'}
    STOPS.append((board, label, colour, f'{name} &#183; {KIND[name]}', head, extra, tags, btns, (f'@@img/zenwe-art-{ART[name]}.webp', 900, 900, ''), notes, name.upper()))
STOPS.append(('SRM AP', 'Campus', '#F2C230', 'SRM University AP &#183; Arrival', 'Built on campus.', 'Computer Science student at SRM University AP, Amaravati. Everything here started from a hostel room.', [], [_btn('mailto:' + MAIL, 'Say hello &#8599;', True), _btn('#gallery', 'Walk the gallery &#8595;')], ('@@img/campus-srm-ap-plaza-beside-hostels-commons.webp', 1400, 1153, ' photo'), [(28,30,70,200,'Amaravati'),(72,72,60,-15,'Hostels beside the plaza')], 'SRM UNIVERSITY AP'))

def _art(k, a, notes, cap):
    src, w, h, cls = a
    n = ''.join(f'<span class="note" style="--x:{x}%;--y:{y}%;--l:{l}px;--a:{d}deg"><i></i>{t}</span>' for x, y, l, d, t in notes)
    return f'<figure class="jart{cls}{" on" if k == 0 else ""}" data-k="{k}"><img src="{src}" width="{w}" height="{h}" alt="" loading="{"eager" if k < 2 else "lazy"}"><figcaption>FIG. {k + 1:02d} &#183; {cap}</figcaption>{n}</figure>'
def _chap(k, st):
    board, label, colour, kick, head, body, tags, btns, art, notes, cap = st
    num = f'{k + 1:02d} &#183; '
    if k == 0:
        h = f'<h1 class="jh">Kunjam Shanmukesh.<span>Founder &amp; developer of ZenWe.</span></h1><p class="jb">{NAME} (also written Shanmukesh Kunjam) founded and developed the ZenWe food delivery app, which brings food, groceries and campus services to students at SRM University AP and Amrita University in Andhra Pradesh.</p>'
    else:
        h = f'<h2 class="jh">{head}</h2><p class="jb">{body}</p>'
    t = f'<ul class="jt">{"".join(f"<li>{x}</li>" for x in tags)}</ul>' if tags else ''
    b = f'<p class="jbtn">{"".join(btns)}</p>' if btns else ''
    return f'<div class="jc{" on" if k == 0 else ""}" data-k="{k}" style="--c:{colour}"><p class="je">{num}{kick}</p>{h}{t}{b}</div>'
RIDE = ('<div class="jstage" aria-hidden="true">' + ''.join(_art(k, st[8], st[9], st[10]) for k, st in enumerate(STOPS)) + '</div>\n'
        + '\n'.join(_chap(k, st) for k, st in enumerate(STOPS)) + '\n'
        + '<ol class="jr-line" aria-hidden="true">' + ''.join(f'<li style="--c:{st[2]}" data-name="{st[0]}"><i></i><span>{k + 1:02d} {st[1]}</span></li>' for k, st in enumerate(STOPS)) + '<span class="jr-prog"></span></ol>')

page('kunjam-shanmukesh/', f'{NAME}, founder and developer of ZenWe',
     f'{NAME} is the founder and developer of ZenWe, the food delivery, grocery and campus services app for SRM University AP and Amrita University.',
     [{'@type': 'ProfilePage', 'url': URL + 'kunjam-shanmukesh/', 'mainEntity': {'@id': URL + 'kunjam-shanmukesh/#person'}}, PERSON, COFOUNDER, JAGFOUNDER, COMPANY, APP], f'''<main class="pf2"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=Inter+Tight:wght@200;300;500&family=JetBrains+Mono:wght@500;700&display=swap">
<section class="jr" id="ride" aria-label="The ride"><div class="jr-pin">
<canvas class="jr-gl" aria-hidden="true"></canvas><div class="jr-fade" aria-hidden="true"></div>
<div class="jr-board" aria-hidden="true"><div class="jb-top"><span>ZENWE LINE</span><span class="jb-pl">GATE 1</span><b class="jb-clock">00:00:00</b></div>
<div class="jb-row"><span>DEPART</span><span>RIDE</span><span>TO</span><span class="r">STOP</span></div>
<div class="jb-row big"><b class="jb-dep">00:00</b><i>ZW 01</i><b class="jb-to">HOSTEL GATE</b><b class="r jb-no">01</b></div>
<div class="jb-tick"><span>ZENWE &#183; SV GAME ZONE &#183; SV WATCHER &#183; BESTA &#183; IPL AUCTION &#183; CODE PRACTICE &#183; AGRIHOPE &#183; STUDYOS &#183; ZENWE &#183; SV GAME ZONE &#183; SV WATCHER &#183; BESTA &#183; IPL AUCTION &#183; CODE PRACTICE &#183; AGRIHOPE &#183; STUDYOS &#183; </span></div>
<div class="jb-foot"><span class="dot"></span>ON TIME<span class="r">SCROLL TO RIDE</span></div></div>
<div class="jr-hud" aria-hidden="true"><i class="c tl"></i><i class="c tr"></i><i class="c bl"></i><i class="c br"></i><span class="jr-geo">16.4632&#176; N &#183; 80.5064&#176; E</span><span class="jr-alt">ALT 4.2 M &#183; HDG 000&#176;</span></div>
<div class="jr-stat" aria-hidden="true"><span><i class="dot"></i>ZW 01 &#183; GATE &#8594; CAMPUS</span><span class="jr-km">0.00 KM</span><span class="jr-kmh">0 KM/H</span></div>

{RIDE}
</div></section>
<script type="importmap">{{"imports":{{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}}}</script>
<script type="module" src="@@img/../journey.js?v=5"></script>

<section class="p2-room" id="gallery" aria-label="Projects gallery"><div class="room-pin">
<div class="room-wall"></div><div class="room-floor"></div>
<div class="room-sign"><p class="p2-label">Now showing</p><p class="room-title">The work of<br>{NAME}</p><p class="room-sub">Apps, games and tools, 2024 to now</p></div>
<div class="room-track">
<a class="art wide" href="{PLAY}" data-t="ZenWe"><span class="lamp"></span><span class="frame gold"><img loading="lazy" src="@@img/zenwe-hero-food-group.webp" width="900" height="805" alt="ZenWe: biryani, rolls and juices"></span><span class="plaque"><b>ZenWe</b>Food delivery app, live on Google Play</span></a>
<a class="art tall" href="{PLAY}" data-t="ZenWe app"><span class="lamp"></span><span class="frame black"><img loading="lazy" src="@@img/biryani.webp" width="560" height="1218" alt="Biryani dishes in the ZenWe app"></span><span class="plaque"><b>ZenWe app</b>Restaurant menus, three taps to order</span></a>
<a class="art wide" href="https://sv-game-zone.onrender.com/" data-t="SV Game Zone"><span class="lamp"></span><span class="frame white"><img loading="lazy" src="@@img/sv-game-zone-rummy.webp" width="1100" height="755" alt="Rummy in SV Game Zone"></span><span class="plaque"><b>SV Game Zone</b>35 free games with voice chat</span></a>
<a class="art square" href="{URL}sv-watcher/" data-t="SV Watcher"><span class="lamp"></span><span class="frame black"><img loading="lazy" src="@@img/sv-watcher-icon.webp" width="320" height="320" alt="SV Watcher icon"></span><span class="plaque"><b>SV Watcher</b>Watch films in sync with friends</span></a>
{''.join(f'<{"a href=" + chr(34) + GIT + repo + chr(34) if repo else "div"} class="art square" data-t="{name}"><span class="lamp"></span><span class="frame {["gold","white","black"][k % 3]}"><img loading="lazy" src="@@img/project-{pic}.webp" width="760" height="760" alt="{name}"></span><span class="plaque"><b>{name}</b>{what}</span></{"a" if repo else "div"}>' for k, (name, what, pic, repo) in enumerate(PROJECTS))}
</div>
<div class="room-nav"><button class="rn prev" type="button" aria-label="Previous work">&#8592;</button><div class="rn-mid"><p><b class="rn-k">01</b> / <span class="rn-n">11</span><span class="rn-t">ZenWe</span></p><span class="rn-bar"><i></i></span></div><button class="rn next" type="button" aria-label="Next work">&#8594;</button></div>
<p class="room-hint" aria-hidden="true">Scroll to walk the room</p>
</div></section>

<section class="p2-list-wrap"><p class="p2-label">How I build</p>
<ol class="p2-list">
<li><div data-img="@@img/zenwe-rider-photoreal.webp" data-t="The whole thing" data-d="App, server, rider app and admin tools, all built in house."><span class="n">001</span><span class="s">/</span><span class="t">Build the whole thing.</span></div></li>
<li><div data-img="@@img/biryani.webp" data-t="Three taps" data-d="Pick, pay your way, meet your rider at the gate."><span class="n">002</span><span class="s">/</span><span class="t">Three taps or it is too many.</span></div></li>
<li><div data-img="@@img/campus-srm-ap-plaza-beside-hostels-commons.webp" data-t="Campus first" data-d="Made around real hostel gates and real meal times."><span class="n">003</span><span class="s">/</span><span class="t">If students do not use it, it does not count.</span></div></li>
<li><div data-img="@@img/zenwe-hero-food-group.webp" data-t="Real food" data-d="Real dishes, real prices, no fake discounts."><span class="n">004</span><span class="s">/</span><span class="t">Real food, real prices.</span></div></li>
<li><div data-img="@@img/groceries.webp" data-t="Tested on phones" data-d="Every build is tried on a real phone before it ships."><span class="n">005</span><span class="s">/</span><span class="t">Test it on a real phone.</span></div></li>
<li><div data-img="@@img/tech-repairs.webp" data-t="Fix it at the root" data-d="Find the real cause, not a quick patch."><span class="n">006</span><span class="s">/</span><span class="t">Fix the cause, not the symptom.</span></div></li>
<li><div data-img="@@img/local-stalls.webp" data-t="Free first" data-d="Start on free tools, pay only when there is no other way."><span class="n">007</span><span class="s">/</span><span class="t">Free first. Pay only when you must.</span></div></li>
<li><div data-img="@@img/sv-game-zone-ludo.webp" data-t="Keep shipping" data-d="Small changes, every day, live by dinner time."><span class="n">008</span><span class="s">/</span><span class="t">Ship today. Improve tomorrow.</span></div></li>
</ol><div class="p2-card" aria-hidden="true"><img alt=""><p><b></b><span></span></p></div></section>

<section class="p2-craft"><p class="p2-label">What I build</p>
<p class="p2-big2 p2-r">Mobile apps<br>Servers &amp; data<br><span class="g">Realtime games</span><br>Admin tools</p>
<div class="p2-cols p2-r"><div><p class="p2-label">Areas</p><ul><li>Food delivery</li><li>Groceries</li><li>Campus services</li><li>Games</li><li>Video</li><li>Learning</li><li>Farming</li></ul></div>
<div><p class="p2-label">Made with</p><ul><li>React Native</li><li>Node.js</li><li>PostgreSQL</li><li>Electron</li><li>Google Cloud</li><li>Firebase</li></ul></div></div></section>

<section class="p2-co" id="co-founders"><div class="p2-r co-head"><p class="p2-label">Co-founders</p><h2 class="co-title">Built together.</h2></div><div class="co-grid">{cocard('co-founder', CO_PHOTO, CO, CO + ' is a co-founder of ZenWe, building the ZenWe app and server together with ' + NAME + ', from the login codes to the rider tools.', CO_LINKS)}{cocard('co-founder-jagadeesh', JAG_PHOTO, JAG, JAG + ' is a co-founder of ZenWe, building and growing it together with ' + NAME + ' and ' + CO + '.', JAG_LINKS)}</div></section>

<section class="p2-letter-wrap"><div class="p2-letter p2-r"><p>ZenWe started with a simple problem: food on campus was hard to get to the hostel gate, on time, at a fair price.</p>
<p>So I built the app, the server, the rider app and the admin tools, and kept going until students could order in three taps.</p>
<p>I like building the whole thing, from the first screen people touch to the system that keeps it running at dinner time.</p>
<p>If you are building something for students, or want your shop on ZenWe, I would like to hear from you.</p>
<div class="p2-sign"><img src="{PHOTO}" width="432" height="571" alt="{NAME}"><p><b>{NAME}</b>Founder and developer, ZenWe</p></div></div></section>

<section class="p2-end"><div class="p2-r"><p class="p2-small">ZenWe</p><p class="p2-big3">Let&#8217;s build<br>something.</p>
<p class="p2-btns"><a class="p2-pill" href="mailto:{MAIL}">Contact me &#8594;</a><a class="p2-pill ghost" href="https://www.linkedin.com/in/kunjam-shanmukesh">LinkedIn</a><a class="p2-pill ghost" href="https://github.com/shanmukesh-developer">GitHub</a></p></div>
<img class="p2-portrait" loading="lazy" src="{PHOTO}" width="432" height="571" alt=""></section>
</main>''', share='kunjam-shanmukesh-founder-share-2026-12-18.jpg')

root = pathlib.Path(__file__).parent
(root / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n', newline='\n')
(root / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{URL}{p}</loc><lastmod>2026-12-16</lastmod></url>\n' for p in ['', 'kunjam-shanmukesh/', 'sv-watcher/']) + '</urlset>\n', newline='\n')
# IndexNow key: lets us tell Bing and other search engines that a page changed. Public by design.
INDEXNOW = '40f74783ce31357083c0780e7f999d36'
(root / f'{INDEXNOW}.txt').write_text(INDEXNOW, newline='\n')

# Google Search Console ownership file (kunjamshanmukesh's account). Never remove it.
GOOGLE = 'google22885a6b17c45b33.html'
(root / GOOGLE).write_text(f'google-site-verification: {GOOGLE}', newline='\n')
