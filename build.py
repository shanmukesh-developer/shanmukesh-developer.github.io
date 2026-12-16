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
          'sameAs': ['https://github.com/shanmukesh-developer']}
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
      ('What is ZenWe?', 'ZenWe is a food delivery app that brings food, groceries and campus services to students at SRM University AP and Amrita University in Andhra Pradesh, India.'),
      ('Which ZenWe is this?', 'This is the ZenWe food delivery app on Google Play, published by Zenwe Community and Services. It is not connected to other companies, clubs or projects with a similar name.')]
FAQ = {'@type': 'FAQPage', '@id': URL + 'kunjam-shanmukesh/#questions', 'mainEntity': [
    {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in QA]}

def page(path, title, desc, graph, body):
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
<meta property="og:image" content="{URL}img/zenwe-share.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FBE04B">
<link rel="stylesheet" href="{root}style.css">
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

CONTACT = f'''<section class="contact" id="contact"><h2>Talk to ZenWe</h2>
<p>Orders, shop partnerships or anything else.</p>
<p class="lines"><a href="tel:{PHONE}">{PHONE_TEXT}</a><a href="mailto:{MAIL}">{MAIL}</a></p></section>'''

page('', f'ZenWe food delivery app for SRM AP and Amrita | Founder and developer {NAME}',
     f'ZenWe is a food delivery app that brings food, groceries and campus services to hostels at SRM University AP and Amrita. Founded and developed by {NAME}. Get the app on Google Play.',
     [SITE, COMPANY, PERSON, APP], f'''<main>
<section class="hero"><div><h1>Dinner, groceries and a fixed laptop. Brought to your hostel gate.</h1>
<p>ZenWe is the food delivery app for students at SRM University AP and Amrita University.</p>
<p><a class="btn" href="{PLAY}">Get ZenWe on Google Play</a></p>
<p class="by">Founded and developed by <a href="@@kunjam-shanmukesh/">{NAME}</a></p></div>
<img src="@@img/zenwe-logo.webp" width="540" height="740" alt="ZenWe logo: a rider on a red scooter carrying a parcel"></section>
<section class="shots"><h2>What you can order</h2><div class="row">
<figure><img loading="lazy" src="@@img/biryani.webp" width="560" height="1218" alt="Biryani dishes from restaurants in the ZenWe app"><figcaption><b>Restaurant food</b>Menus from the places around campus.</figcaption></figure>
<figure><img loading="lazy" src="@@img/groceries.webp" width="560" height="1218" alt="Groceries in the ZenWe app"><figcaption><b>Groceries</b>Snacks, fruit, bakery and daily needs.</figcaption></figure>
<figure><img loading="lazy" src="@@img/local-stalls.webp" width="560" height="1218" alt="Local stalls in the ZenWe app"><figcaption><b>Local stalls</b>Small kitchens and stalls near campus.</figcaption></figure>
<figure><img loading="lazy" src="@@img/tech-repairs.webp" width="560" height="1218" alt="Repairs, tailoring and laundry in the ZenWe app"><figcaption><b>Services</b>Phone repairs, tailoring and laundry.</figcaption></figure>
</div></section>
{CONTACT}</main>''')

page('kunjam-shanmukesh/', f'{NAME}, founder and developer of ZenWe',
     f'{NAME} is the founder and developer of ZenWe, the food delivery, grocery and campus services app for SRM University AP and Amrita University.',
     [{'@type': 'ProfilePage', 'url': URL + 'kunjam-shanmukesh/', 'mainEntity': {'@id': URL + 'kunjam-shanmukesh/#person'}}, PERSON, COMPANY, APP, FAQ], f'''<main class="founder">
<h1>{NAME}</h1><p class="role">Founder and developer of ZenWe</p>
<p>{NAME} (also written Shanmukesh Kunjam) founded and developed the ZenWe food delivery app, which brings food, groceries and campus services to students at SRM University AP and Amrita University in Andhra Pradesh.</p>
<p>Shanmukesh also builds SV Game Zone, a hub of multiplayer games, and SV Watcher, a Windows app for watching films with friends in other places.</p>
<ul class="links"><li><a href="{PLAY}">ZenWe on Google Play</a></li><li><a href="https://shanmukesh-developer.github.io/sv-watcher/">SV Watcher</a></li><li><a href="https://github.com/shanmukesh-developer">GitHub</a></li></ul>
<section class="qa"><h2>About ZenWe</h2>
{''.join(f"<h3>{q}</h3><p>{a}</p>" for q, a in QA)}</section>
{CONTACT}</main>''')

root = pathlib.Path(__file__).parent
(root / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n', newline='\n')
(root / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{URL}{p}</loc><lastmod>2026-12-16</lastmod></url>\n' for p in ['', 'kunjam-shanmukesh/', 'sv-watcher/']) + '</urlset>\n', newline='\n')
# IndexNow key: lets us tell Bing and other search engines that a page changed. Public by design.
INDEXNOW = '40f74783ce31357083c0780e7f999d36'
(root / f'{INDEXNOW}.txt').write_text(INDEXNOW, newline='\n')

# Google Search Console ownership file (kunjamshanmukesh's account). Never remove it.
GOOGLE = 'google22885a6b17c45b33.html'
(root / GOOGLE).write_text(f'google-site-verification: {GOOGLE}', newline='\n')
