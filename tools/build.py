#!/usr/bin/env python3
"""Makes every page of the Snug Harbor Games website. Change words here, then run: python3 tools/build.py
tools/facts.json holds the For grown-ups words copied from My Town. When that page changes in the game, change it here too."""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://snug-harbor-games.github.io'   # change here if the site gets its own address
CONTACT = ''                                   # the public email address; never a personal one
UPDATED = 'December 29, 2026'
F = json.load(open(os.path.join(ROOT, 'tools/facts.json')))
e = html.escape
slug = lambda h: h.lower().replace(' ', '-')
CHECK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 11 L8.5 15.5 L16 5.5" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4 L20 12 L6 20 Z" fill="#fff" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></svg>'
NAV = [('/', 'Home'), ('/games/my-town/', 'My Town'), ('/grown-ups/', 'For grown-ups'), ('/about/', 'About')] + ([('/contact/', 'Contact')] if CONTACT else [])   # no Contact page until there is an address

def page(path, title, desc, body, share='share.jpg', extra='', index=True):
    url = BASE + path
    nav = ''.join(f'<a href="{p}"{" aria-current=page" if p == path else ""}>{n}</a>' for p, n in NAV)
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'}
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:site_name" content="Snug Harbor Games">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/{share}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#bfe6ff">
<link rel="stylesheet" href="/style.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to the page</a>
<header><div class="bar"><a class="brand" href="/"><img src="/img/logo-small.webp" width="56" height="56" alt=""><span>Snug Harbor Games</span></a><nav aria-label="Pages">{nav}</nav></div></header>
<main id="main">
{body}
</main>
<footer><p><b>Snug Harbor Games</b></p><p>Free learning games for kids. No ads.</p><p class="links"><a href="/grown-ups/">For grown-ups</a><a href="/privacy/">Privacy</a>{'<a href="/contact/">Contact</a>' if CONTACT else ""}</p></footer>
</body>
</html>
'''
    f = ROOT + (path + 'index.html' if path.endswith('/') else path)
    os.makedirs(os.path.dirname(f), exist_ok=True)
    open(f, 'w', encoding='utf8').write(out)

ld = lambda o: '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False) + '</script>\n'
yes = lambda items: '<ul class="yes">' + ''.join(f'<li>{CHECK}{i}</li>' for i in items) + '</ul>'
btn = lambda href, words, c='green', icon='': f'<a class="btn {c}" href="{href}">{icon}{words}</a>'
pic = lambda n, alt, w=900, h=578, lazy=True: f'<img src="/img/{n}.webp" width="{w}" height="{h}" alt="{e(alt)}"{" loading=lazy" if lazy else ""}>'

# ---- Home
page('/', 'Snug Harbor Games | Free learning games for kids', 'Snug Harbor Games makes free learning games for kids ages 5 to 10. Play on a computer, iPad or phone. No ads and no sign-up.', f'''
<section class="hero"><div class="wrap two">
  <img class="logo" src="/img/logo.webp" width="480" height="481" alt="Snug Harbor: a black dog on the dock of a small harbor house">
  <div><h1>Snug Harbor Games</h1><p class="big">We make free learning games for kids ages 5 to 10.</p>{btn('/my-town/', 'Play My Town', 'green large', PLAY)}<p class="small">Play on a computer, iPad or phone</p></div>
</div></section>
<section class="wrap"><h2>Our games</h2>
<article class="card game"><a href="/my-town/" tabindex="-1" aria-hidden="true">{pic('town-map', '', 1200, 750, False)}</a>
  <div><h3>My Town</h3><p>Explore a town, try real jobs and help people. Care for pets, bake a cake, drive a robot, paint a picture and more.</p>
  {yes(['Ages 5 to 10', 'Free', 'No ads', 'No sign-up'])}
  <p class="btns">{btn('/my-town/', 'Play', 'green', PLAY)}{btn('/games/my-town/', 'See inside', 'blue')}</p></div></article>
<article class="card soon">{pic('dog-blocks', 'A black dog resting on toy blocks', 440, 466)}<div><h3>More games later</h3><p>My Town is our first game. New games will show up on this page.</p></div></article>
</section>
<section class="tint"><div class="wrap center"><h2>Parents and teachers</h2><p>See how the game keeps kids safe and what they learn in each grade.</p><p class="btns">{btn('/grown-ups/', 'For grown-ups', 'yellow')}</p></div></section>
''', extra=ld({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Snug Harbor Games', 'alternateName': ['Snug Harbor', 'snug-harbor-games.github.io'], 'url': BASE + '/'})
 + ld({'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Snug Harbor Games', 'url': BASE + '/', 'logo': BASE + '/icon-192.png'}))

# ---- My Town
shots = [('play-vet', 'Vet Clinic', 'Feed, weigh, brush and bathe cats and dogs.', 'The Vet Clinic, with cats and dogs waiting for care'),
 ('play-cafe', 'Community Cafe', 'Follow a recipe: measure, mix and bake.', 'A chocolate cake recipe with flour, sugar, eggs and a mixing bowl'),
 ('play-robots', 'Robots at the School', 'Drive a robot to the flag, then write its code.', 'A robot course with orange cones and a red flag'),
 ('play-clock', 'Homeroom at the School', 'Learn to read a clock.', 'A chalkboard with a clock and the words Telling time'),
 ('play-waste', 'Waste and Recycling Center', 'Sort recycling and see what it turns into.', 'Bins for plastic, cans and paper, with recycling to sort'),
 ('play-art', 'Art at the School', 'Mix colors and paint a picture.', 'Three pictures to paint: a hot air balloon, flowers and a sailboat')]
places = [('vet-clinic', 'Vet Clinic', 'Care for cats and dogs.'), ('hospital', 'Hospital', 'Help with checkups, scans and surgery.'), ('school', 'School', 'Try science, engineering, coding, music and art.'),
 ('restaurant', 'Restaurant', 'Cook as the chef or order a meal.'), ('community-cafe', 'Community Cafe', 'Bake, and pack food for families.'), ('waste', 'Waste and Recycling Center', 'Recycle, make compost and see where trash goes.'),
 ('hair-salon', 'Hair Salon', 'Pick a new hairstyle.'), ('department-store', 'Department Store', 'Spend play money on clothes, games and more.'), ('play-center', 'Arcade', 'Play math, spelling and driving games.'), ('rec-center', 'Rec Center', 'Play soccer, basketball, tennis and more.')]
page('/games/my-town/', 'My Town: a free learning game for kids | Snug Harbor Games', 'See inside My Town from Snug Harbor Games: a free game where kids ages 5 to 10 explore a town, try real jobs and practice math, reading and science.', f'''
<section class="hero"><div class="wrap center"><h1>My Town</h1><p class="big">Learn, play and help out around town.</p><p class="btns">{btn('/my-town/', 'Play', 'green large', PLAY)}</p><p class="small">Ages 5 to 10. Free, with no ads.</p>
<div class="shot">{pic('town-map', 'The town map: buildings to visit around a ring road, with cars, a fountain and the toolbar', 1200, 750, False)}</div></div></section>
<section class="wrap"><h2>What kids do</h2><div class="grid shots">{''.join(f'<figure class="card">{pic(p, a)}<figcaption><h3>{t}</h3><p>{w}</p></figcaption></figure>' for p, t, w, a in shots)}</div></section>
<section class="tint"><div class="wrap"><h2>Places to visit</h2><ul class="grid places">{''.join(f'<li class="card"><img src="/img/b-{i}.webp" alt="" loading="lazy"><h3>{t}</h3><p>{w}</p></li>' for i, t, w in places)}</ul></div></section>
<section class="wrap"><h2>What kids learn</h2><ul class="subjects">{''.join(f'<li><img src="/img/a-{slug(a["h"])}.webp" alt="" loading="lazy">{e(a["h"])}</li>' for a in F['areas'])}</ul><p class="btns">{btn('/grown-ups/#learn', 'See it by grade', 'yellow')}</p></section>
<section class="tint"><div class="wrap"><h2>Where to play</h2><p>My Town works on a computer, iPad or phone. It opens in the web browser, so there is nothing to download.</p><p>Each device keeps its own saved game. Up to 4 children can each have their own game on one device.</p><p class="btns">{btn('/my-town/', 'Play My Town', 'green', PLAY)}</p></div></section>
''', share='share-my-town.jpg', extra=ld({'@context': 'https://schema.org', '@type': 'VideoGame', 'name': 'My Town', 'url': BASE + '/my-town/', 'image': BASE + '/share-my-town.jpg', 'description': 'A free learning game where kids explore a town, try real jobs and help people.', 'gamePlatform': 'Web browser', 'applicationCategory': 'Game', 'operatingSystem': 'Any', 'audience': {'@type': 'PeopleAudience', 'suggestedMinAge': 5, 'suggestedMaxAge': 10}, 'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'USD'}, 'publisher': {'@type': 'Organization', 'name': 'Snug Harbor Games'}}))

# ---- For grown-ups
names = ['Kindergarten', '1st grade', '2nd grade', '3rd grade']
icon = lambda h: f'<img src="/img/a-{slug(h)}.webp" alt="" loading="lazy">'
areas = ''.join(f'<li class="card">{icon(a["h"])}<div><h3>{e(a["h"])}</h3><ul>{"".join(f"<li>{e(l)}</li>" for l in a["li"])}</ul></div></li>' for a in F['areas'])
grade = lambda g: ''.join(f'<li class="card">{icon(a["h"])}<div><h3>{e(a["h"])}</h3><p>{a["p"][0]}</p><p class="std">{a["p"][1]}</p><p class="std">{a["p"][2]}</p></div></li>' for a in g)
safe = ''.join(f'<div class="card"><h3>{e(h)}</h3><ul>{"".join(f"<li>{e(l)}</li>" for l in li)}</ul></div>' for h, li in F['safe'])
page('/grown-ups/', 'For parents and teachers | Snug Harbor Games', 'How Snug Harbor Games keeps kids safe, and what they learn in My Town from kindergarten to 3rd grade, with the Colorado Academic Standards.', f'''
<section class="hero"><div class="wrap center"><h1>For grown-ups and teachers</h1><p class="big">Is it safe? What will they learn?</p><p class="btns">{btn('#safe', 'Safety', 'green')}{btn('#learn', 'What kids learn', 'blue')}{btn('#class', 'How it works', 'yellow')}</p></div></section>
<section class="wrap" id="safe"><h2>Safety in My Town</h2>{yes(['No ads', 'No sign-up', 'No personal questions', 'No chat or other players', 'No real money', 'No AI chatbot'])}<div class="grid safe">{safe}</div></section>
<section class="tint" id="learn"><div class="wrap"><h2>What kids learn</h2><p>Tap a grade to see what kids do and the standard it goes with.</p>
<details open><summary>All grades</summary><ul class="grid learn">{areas}</ul></details>
{''.join(f'<details><summary>{n}</summary><ul class="grid learn">{grade(g)}</ul></details>' for n, g in zip(names, F['grades']))}
<p class="small">{e(F['note']).replace('The blue names are', 'The names in bold are')}</p></div></section>
<section class="wrap" id="class"><h2>How it works</h2><div class="grid safe">
<div class="card"><h3>Kids choose where to go</h3><p>Every building has something different to do, and kids can visit them in any order.</p></div>
<div class="card"><h3>One step at a time</h3><p>Each job is split into small steps. If a child gets stuck, a hand animation often shows what to do.</p></div>
<div class="card"><h3>Help with reading</h3><p>Tap the yellow speaker beside the words to hear them read aloud.</p></div>
<div class="card"><h3>Sharing a computer</h3><p>Up to 4 children can each have their own game on one device. Each device keeps its own saved games.</p></div>
<div class="card"><h3>Talk about it after</h3><ul><li>What job did you try in the game today?</li><li>Who did it help?</li><li>What was the first step? What came next?</li></ul></div>
<div class="card"><h3>Questions?</h3><p>Read our <a href="/privacy/">privacy page</a>{' or <a href="/contact/">contact us</a>' if CONTACT else ''}.</p></div>
</div></section>
''')

# ---- About
page('/about/', 'About us | Snug Harbor Games', 'Snug Harbor Games makes free educational games for children, designed by educators for home, school and after school.', f'''
<section class="hero"><div class="wrap center"><h1>About Snug Harbor Games</h1></div></section>
<section class="wrap"><div class="card about">{pic('dog-blocks', 'A black dog resting on toy blocks beside a paper boat', 440, 466, False)}<div>
<p>Snug Harbor makes free educational games for children. Our games are designed by educators, for learning at home, at school and after school.</p>
<p>Children learn best by doing. In every Snug Harbor game, they solve problems, make their own choices and practice real skills at their own pace.</p>
<p>All of our games follow the same standards: no ads, no purchases and no collecting information about your child.</p></div></div>
<h2>What comes next</h2><p>My Town is our first game, and we plan to make more. Our games play in a web browser. An app may come later.</p><p class="btns">{btn('/games/my-town/', 'See My Town', 'blue')}</p></section>
''')

# ---- Privacy
WRITE = '''<h2>If you write to us</h2><p>We see your email address and what you write. We use them only to answer you. Please do not send a child's name, photo or other details.</p>''' if CONTACT else ''
page('/privacy/', 'Privacy | Snug Harbor Games', 'The Snug Harbor Games privacy page: no accounts, no ads and no tracking. Saved games stay on your own device.', f'''
<section class="hero"><div class="wrap center"><h1>Privacy</h1><p class="big">We do not collect information about your child.</p></div></section>
<section class="wrap read"><p class="small">This covers this website and My Town. Last updated {UPDATED}.</p>
<h2>What we do not do</h2><ul><li>We do not ask for a name, age, gender, email or photo.</li><li>We have no accounts, ads, cookies or tracking.</li><li>We do not use the camera, microphone or location.</li><li>We do not sell or share information about players. We do not have any.</li></ul>
<h2>Where games are saved</h2><p>My Town saves the game in the web browser on your own device: the doll, play money, things and progress. We never see it.</p><p>The Save button in Settings makes a small file on your device. You can use it to move a game to another device. It is not sent to us.</p>
<h2>How to erase a saved game</h2><ul><li>In the game, open Settings and tap Start over.</li><li>If more than one child plays, tap For grown-ups on the title screen, then How it works, to remove a player.</li><li>Clearing the browser's data for this website erases every saved game on that device.</li></ul>
<h2>Other companies</h2><ul><li>GitHub hosts this website and our games. It logs visitors' internet (IP) addresses for security. Read <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a>.</li><li>The read aloud voice comes from your browser. Some browsers use their own online voice service to read the game's words.</li></ul>
{WRITE}
<h2>Changes</h2><p>If this changes, we will update this page and the date at the top.</p>{'<p>Questions? <a href="/contact/">Contact us</a>.</p>' if CONTACT else ''}</section>
''')

# ---- Contact
if CONTACT:
    how = (f'<p>Email us at</p><p class="big"><a href="mailto:{CONTACT}">{CONTACT}</a></p>')
    page('/contact/', 'Contact | Snug Harbor Games', 'How to contact Snug Harbor Games with a question, an idea or a problem in one of our games.', f'''
<section class="hero"><div class="wrap center"><h1>Contact us</h1><p class="big">Questions, ideas and problems are all welcome.</p></div></section>
<section class="wrap"><div class="card about">{pic('moon', 'A black dog asleep on a crescent moon by a lighthouse', 440, 473, False)}<div>{how}
<h3>If something is not working</h3><p>Tell us which building or game you were in, what happened, and if you were on a computer, iPad or phone.</p>
<p>This page is for grown-ups. Please do not send a child's name, photo or other details.</p></div></div></section>
''')

# ---- Page not found
page('/404.html', 'Page not found | Snug Harbor Games', 'This page is not here.', f'''
<section class="wrap"><div class="card about">{pic('moon', 'A black dog asleep on a crescent moon by a lighthouse', 440, 473, False)}<div><h1>This page is not here.</h1><p class="btns">{btn('/', 'Home', 'pink')}{btn('/my-town/', 'Play My Town', 'green', PLAY)}</p></div></div></section>
''', index=False)

urls = ['/', '/my-town/', '/games/my-town/', '/grown-ups/', '/about/', '/privacy/'] + (['/contact/'] if CONTACT else [])
open(ROOT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{BASE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(ROOT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
open(ROOT + '/.nojekyll', 'w').close()
print('built', len(urls) - 1, 'pages and 404;', 'contact', CONTACT or 'left out, no address yet')
