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
          'image': URL + 'img/kunjam-shanmukesh-founder-of-zenwe.jpg',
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
<meta name="theme-color" content="#FBE04B">
<link rel="preload" href="{root}fonts/bricolage-800.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{root}style.css?v=5">
<script type="application/ld+json">{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False)}</script>
</head>
<body>
<header class="bar"><a class="brand" href="{root or './'}">ZenWe</a><nav><a href="{root}kunjam-shanmukesh/">Founder</a><a href="{root or './'}#contact">Contact</a></nav></header>
{body.replace('@@', root)}
<footer><p>ZenWe, founded and developed by <a href="{root}kunjam-shanmukesh/">{NAME}</a></p><p><a href="https://api.34-180-17-40.sslip.io/legal">Terms and privacy</a></p></footer>
</body>
</html>
'''
    out = pathlib.Path(__file__).parent / path / 'index.html'
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding='utf-8', newline='\n')

CONTACT = f'''<section class="contact" id="contact"><div><h2>Talk to ZenWe</h2>
<p>Orders, shop partnerships or anything else.</p></div>
<p class="lines"><a href="tel:{PHONE}">{PHONE_TEXT}</a><a href="mailto:{MAIL}">{MAIL}</a></p></section>'''

PORTRAIT = f'<img src="@@img/kunjam-shanmukesh-founder-of-zenwe.webp" width="460" height="460" alt="{NAME}, founder and developer of ZenWe"'
def screen(name, alt): return f'<img loading="lazy" src="@@img/{name}.webp" width="560" height="1218" alt="{alt}">'

page('', f'ZenWe food delivery app for SRM AP and Amrita | Founder and developer {NAME}',
     f'ZenWe is a food delivery app that brings food, groceries and campus services to hostels at SRM University AP and Amrita. Founded and developed by {NAME}. Get the app on Google Play.',
     [SITE, COMPANY, PERSON, APP], f'''<main>
<section class="hero"><div class="say"><h1>Dinner, groceries and a fixed laptop. Brought to your hostel gate.</h1>
<p>ZenWe is the food delivery app for students at SRM University AP and Amrita University.</p>
<p><a class="btn" href="{PLAY}">Get ZenWe on Google Play</a></p></div>
<div class="table">
<img class="basket" src="@@img/cutout-vegetable-basket.webp" width="719" height="691" alt="Basket of fresh vegetables and fruit">
<img class="juices" src="@@img/cutout-juices.webp" width="638" height="588" alt="Three glasses of fresh juice">
<img class="biryani" src="@@img/cutout-biryani-roll-parcel.webp" width="791" height="374" alt="Chicken biryani in a copper handi, a roll and a packed parcel"></div></section>

<section class="order"><h2>What you can order</h2><div class="photos">
<figure class="tall"><img loading="lazy" src="@@img/photo-copper-handi-curry.webp" width="900" height="1407" alt="Curry served in a copper handi"><figcaption><b>Restaurant food</b>Menus from the places around campus.</figcaption></figure>
<figure><img loading="lazy" src="@@img/photo-fruit-stall.webp" width="1200" height="675" alt="Fruit stall with mangoes, oranges and watermelon"><figcaption><b>Local stalls</b>Small kitchens and stalls near campus.</figcaption></figure>
<figure class="tall"><img loading="lazy" src="@@img/photo-grocery-bag.webp" width="900" height="1200" alt="Tomatoes and greens in a mesh shopping bag"><figcaption><b>Groceries</b>Snacks, fruit, bakery and daily needs.</figcaption></figure>
<figure><img loading="lazy" src="@@img/photo-laptop-repair.webp" width="1050" height="510" alt="Hands repairing an open laptop"><figcaption><b>Services</b>Laptop and phone repairs, tailoring and laundry.</figcaption></figure>
</div></section>

<section class="app"><div class="apptext"><h2>One app for both campuses</h2><p>Restaurants, groceries, stalls and repairs each have their own place in ZenWe. Orders are tracked in the same app.</p><p><a class="btn light" href="{PLAY}">Open in Google Play</a></p></div>
<div class="screens">{screen('biryani', 'Biryani dishes from restaurants in the ZenWe app')}{screen('groceries', 'Groceries in the ZenWe app')}{screen('local-stalls', 'Local stalls in the ZenWe app')}{screen('tech-repairs', 'Repairs, tailoring and laundry in the ZenWe app')}</div></section>

<section class="maker">{PORTRAIT} loading="lazy"><div><h2>Made by {NAME}</h2><p>{NAME} is the founder and developer of ZenWe.</p><p><a class="more" href="@@kunjam-shanmukesh/">Meet the founder</a></p></div></section>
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
    tag, end = (f'a class="tile" href="{GIT}{repo}"', 'a') if repo else ('div class="tile"', 'div')
    return f'<{tag}><img loading="lazy" src="@@img/project-{pic}.webp" width="760" height="760" alt=""><span><b>{name}</b>{what}</span></{end}>\n'

page('kunjam-shanmukesh/', f'{NAME}, founder and developer of ZenWe',
     f'{NAME} is the founder and developer of ZenWe, the food delivery, grocery and campus services app for SRM University AP and Amrita University.',
     [{'@type': 'ProfilePage', 'url': URL + 'kunjam-shanmukesh/', 'mainEntity': {'@id': URL + 'kunjam-shanmukesh/#person'}}, PERSON, COMPANY, APP, FAQ], f'''<main>
<section class="founder"><div class="say"><h1>Kunjam <span>Shanmukesh</span></h1><p class="role">Founder and developer of ZenWe</p>
<p>{NAME} (also written Shanmukesh Kunjam) founded and developed the ZenWe food delivery app, which brings food, groceries and campus services to students at SRM University AP and Amrita University in Andhra Pradesh.</p>
<p class="go"><a class="btn" href="{PLAY}">ZenWe on Google Play</a><a class="more" href="https://www.linkedin.com/in/kunjam-shanmukesh">LinkedIn</a><a class="more" href="https://github.com/shanmukesh-developer">GitHub</a></p></div>
{PORTRAIT} fetchpriority="high" class="portrait">
<img class="rider" src="@@img/zenwe-rider.webp" width="372" height="443" alt="ZenWe rider on a red scooter carrying a parcel"></section>

<section class="app built"><div class="apptext"><h2>ZenWe</h2><p>A food delivery app that also handles groceries, local stalls, repairs, tailoring and laundry. Live on Google Play.</p><p><a class="btn light" href="{PLAY}">Open in Google Play</a></p></div>
<div class="screens">{screen('biryani', 'Biryani dishes from restaurants in the ZenWe app')}{screen('groceries', 'Groceries in the ZenWe app')}{screen('local-stalls', 'Local stalls in the ZenWe app')}{screen('tech-repairs', 'Repairs, tailoring and laundry in the ZenWe app')}</div></section>

<section class="games"><div class="apptext"><h2>SV Game Zone</h2><p>35 free games, from Tambola, Ludo and Rummy to arcade. Play with friends online and talk on voice chat, in the browser or on Android.</p><p class="go"><a class="btn" href="https://sv-game-zone.onrender.com/">Play in the browser</a><a class="more" href="{GIT}houseee-game">Code on GitHub</a></p></div>
<div class="cards"><img class="big" loading="lazy" src="@@img/sv-game-zone-rummy.webp" width="1100" height="755" alt="Rummy in SV Game Zone"><img loading="lazy" src="@@img/sv-game-zone-tambola.webp" width="266" height="355" alt="Tambola in SV Game Zone"><img loading="lazy" src="@@img/sv-game-zone-ludo.webp" width="267" height="355" alt="Ludo in SV Game Zone"><img loading="lazy" src="@@img/sv-game-zone-snakes-ladders.webp" width="266" height="355" alt="Snakes and Ladders in SV Game Zone"></div></section>

<section class="also"><h2>More projects</h2><div class="tiles">
<a class="tile watcher" href="{URL}sv-watcher/"><img loading="lazy" src="@@img/sv-watcher-icon.webp" width="320" height="320" alt="SV Watcher icon"><span><b>SV Watcher</b>Watch films in sync with friends, with voice and chat. Free for Windows.</span></a>
{''.join(tile(*t) for t in PROJECTS)}</div></section>

<section class="qa"><h2>About ZenWe</h2><div>
{''.join(f"<h3>{q}</h3><p>{a}</p>" for q, a in QA)}</div></section>
{CONTACT}</main>''', share='kunjam-shanmukesh-share.jpg')

root = pathlib.Path(__file__).parent
(root / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n', newline='\n')
(root / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{URL}{p}</loc><lastmod>2026-12-16</lastmod></url>\n' for p in ['', 'kunjam-shanmukesh/', 'sv-watcher/']) + '</urlset>\n', newline='\n')
# IndexNow key: lets us tell Bing and other search engines that a page changed. Public by design.
INDEXNOW = '40f74783ce31357083c0780e7f999d36'
(root / f'{INDEXNOW}.txt').write_text(INDEXNOW, newline='\n')

# Google Search Console ownership file (kunjamshanmukesh's account). Never remove it.
GOOGLE = 'google22885a6b17c45b33.html'
(root / GOOGLE).write_text(f'google-site-verification: {GOOGLE}', newline='\n')
