#!/usr/bin/env python3
"""Makes every page of the Snug Harbor Games website. Change words here, then run: python3 tools/build.py
tools/facts.json holds the For grown-ups words copied from My Town (p: the Colorado standards) and the national standards (us), shown by the flag that is picked. When that page changes in the game, change it here too."""
import json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://snug-harbor-games.github.io'   # change here if the site gets its own address
CONTACT = 'bd47830c-03bd-4e17-aedd-676e8aa7f1d0'                                   # the Web3Forms access key (made to be public). It sends the contact form to Snug Harbor's Gmail; never put the email address on the site
UPDATED = 'December 29, 2026'
F = json.load(open(os.path.join(ROOT, 'tools/facts.json')))
e = html.escape
slug = lambda h: h.lower().replace(' ', '-')
CHECK = '<svg viewBox="0 0 20 20" aria-hidden="true"><path d="M4 11 L8.5 15.5 L16 5.5" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4 L20 12 L6 20 Z" fill="#fff" stroke="#fff" stroke-width="4" stroke-linejoin="round"/></svg>'
# The whole site is for grown-ups. What is true of every game (no ads, no blood, guided steps, read aloud) is said once, on Safety and privacy.
# A game has ONE page (/games/<name>/) with only what is special to it: look inside, places, what kids learn, good to know. A new game gets a card on Home (Mac, Dec 29, 2026).
NAV = [('/#games', 'Our games'), ('/privacy/', 'Safety and privacy'), ('/about/', 'About')] + ([('/contact/', 'Contact')] if CONTACT else [])   # no Contact page until there is a key

def page(path, title, desc, body, share='share.jpg', extra='', index=True):
    url = BASE + path
    nav = ''.join(f'<a href="{p}"{" aria-current=page" if p == path or (p == "/#games" and path.startswith("/games/")) else ""}>{n}</a>' for p, n in NAV)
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
<footer><p><b>Snug Harbor Games</b></p><p>Free learning games for kids. No ads.</p><p class="links"><a href="/#games">Our games</a><a href="/privacy/">Safety and privacy</a><a href="/about/">About</a>{'<a href="/contact/">Contact</a>' if CONTACT else ""}</p></footer>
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

PROMISES = ['No violence', 'No adult content', 'No ads', 'Nothing to buy', 'No sign-up', 'No chat or strangers', 'No links to other websites', 'No AI while kids play']
SAFELINE = f'''<section class="band sky"><div class="wrap promise"><p class="big">Our games have no ads, no chat, and nothing to buy.</p>{btn('/privacy/', 'Safety and privacy', 'yellow')}</div></section>'''

# ---- Home
page('/', 'Snug Harbor Games | Free learning games for kids', 'Free online games for kids from Snug Harbor Games, for homeschool, home, and the classroom. They practice math, reading, science, and more. No ads or sign-up.', f'''
<section class="hero"><div class="wrap two">
  <img class="logo" src="/img/logo.webp" width="480" height="481" alt="Snug Harbor: a black dog on the dock of a small harbor house">
  <div><h1>Snug Harbor Games</h1><p class="big">We make free learning games for kids.</p><p>Designed by educators for home, homeschool, the classroom, and after school.</p></div>
</div></section>
<section class="wrap" id="games"><h2>Our games</h2>
<article class="card game"><a href="/games/my-town/" tabindex="-1" aria-hidden="true">{pic('my-town-title', '', 1200, 750, False).replace('.webp', '.webp?v=4')}</a>
  <div><h3>My Town</h3><p class="ages">Ages 5 to 11</p><p>Explore a town, try real jobs, and help people. Care for pets, bake a cake, drive a robot, paint a picture, and more.</p>
  <p class="btns">{btn('/my-town/', 'Play', 'green', PLAY)}{btn('/games/my-town/', 'See inside', 'blue')}</p></div></article>
<div class="card soon">{pic('dog-blocks', 'A black dog resting on toy blocks', 440, 466)}<h3>More games coming soon</h3></div>
</section>
{SAFELINE}
''', extra=ld({'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Snug Harbor Games', 'alternateName': ['Snug Harbor', 'snug-harbor-games.github.io'], 'url': BASE + '/'})
 + ld({'@context': 'https://schema.org', '@type': 'Organization', 'name': 'Snug Harbor Games', 'url': BASE + '/', 'logo': BASE + '/icon-192.png'}))

# ---- About: its own page, so the word About always opens something (on Home it only jumped to words already on the screen; Mac, Dec 29, 2026)
page('/about/', 'About | Snug Harbor Games', 'Snug Harbor Games makes free educational games for children, designed by educators. No ads, no purchases, and no collecting information about your child.', f'''
<section class="hero"><div class="wrap center"><h1>About Snug Harbor</h1><p class="big">Learning games designed by educators.</p></div></section>
<section class="wrap"><div class="card about">{pic('moon', 'A black dog asleep on a crescent moon by a lighthouse', 440, 473, False)}<div>
<p>Snug Harbor makes free learning games for children to play at home, at school, and after school.</p>
<p>Children learn best by doing. In our games, they solve problems, make their own choices, and practice real skills at their own pace.</p>
<p class="btns">{btn('/#games', 'Our games', 'green')}</p></div></div>
<h2>In every game</h2>{yes(PROMISES)}
<p class="btns">{btn('/privacy/', 'Safety and privacy', 'yellow')}</p></section>
''')

# What kids learn and what they will see, from the game's For grown-ups page
names = ['Kindergarten', '1st grade', '2nd grade', '3rd grade']
icon = lambda h: f'<img src="/img/a-{slug(h)}.webp" alt="" loading="lazy">'
areas = ''.join(f'<li class="card">{icon(a["h"])}<div><h3>{e(a["h"])}</h3><ul>{"".join(f"<li>{e(l)}</li>" for l in a["li"])}</ul></div></li>' for a in F['areas'])
grade = lambda g: ''.join(f'<li class="card">{icon(a["h"])}<div><h3>{e(a["h"])}</h3><p>{a["p"][0]}</p><div class="us"><p class="std"><b>{a["us"][0]}, {a["us"][1]}</b><br>{a["us"][2]}</p></div><div class="co"><p class="std">{a["p"][1]}</p><p class="std">{a["p"][2]}</p></div></div></li>' for a in g)
more = lambda h, inside: f'<details><summary>{h}</summary><div class="inside">{inside}</div></details>'

# ---- My Town. Each part has its own color, so inside pictures and outside pictures never run together. In What kids learn only the picked grade shows, and the standards stay hidden until asked for
picks = [(n, grade(g)) for n, g in zip(names, F['grades'])] + [('All grades', areas)]
# real jobs and helping people first, in pictures a parent understands at a glance (Mac, Dec 29, 2026)
newpic = lambda p, a: pic(p, a, 900, 560).replace('.webp', '.webp?v=3')   # raise the number when the pictures are taken again
shots = [('play-vet', 'Care for pets', 'The Vet Clinic, with cats and dogs waiting for care'), ('play-doctor', 'Examine a patient', 'A patient in the exam room, with a chart, a stethoscope, and a thermometer'), ('play-food-box', 'Box food for families in need', 'A Food Share list, shelves of food, and an open box'),
 ('play-engineer', 'Follow the engineering design process', 'The steps Ask, Plan, Create, and Test, with a bulldozer digging a hole'), ('play-science', 'Test materials like a scientist', 'A watering can pouring water on a plastic umbrella in the science lab'), ('play-map', 'Use a map to take a lost pet home', 'A town map with a lost pet and directions to follow')]
places = [('vet-clinic', 'Vet Clinic', 'Feed, weigh, brush, and bathe cats and dogs.'), ('hospital', 'Hospital', 'Help with checkups, scans, and surgery.'), ('school', 'School', 'Drive a robot, read a clock, test materials, play music, and paint.'),
 ('restaurant', 'Restaurant', 'Cook as the chef or order a meal.'), ('community-cafe', 'Community Cafe', 'Follow a recipe, bake, and pack food for families.'), ('waste', 'Waste and Recycling Center', 'Sort recycling, make compost, and see where trash goes.'),
 ('police', 'Police Station', 'Find lost things, help people cross the street, and take lost pets home.'), ('garden-center', 'Garden Center', 'Grow food from seeds, fill flower orders, and help bees.'), ('hair-salon', 'Hair Salon', 'Wash your hair, then pick a new style and color.'), ('department-store', 'Department Store', 'Spend play money on clothes, games, and more.'), ('play-center', 'Arcade', 'Play math, spelling, clock, and driving games.'), ('rec-center', 'Rec Center', 'Play soccer, basketball, tennis, and more.')]
page('/games/my-town/', 'My Town: free learning game for kindergarten to 3rd grade | Snug Harbor Games', 'My Town is a free online game from Snug Harbor Games for ages 5 to 11. Kids try real jobs and practice math, reading, and science at home, homeschool, or school.', f'''
<section class="hero"><div class="wrap center"><h1>My Town</h1><p class="big">Learn, play, and help out around town.</p><p class="ages">Ages 5 to 11</p><p class="btns">{btn('/my-town/', 'Play', 'green large', PLAY)}</p><p class="small">Play on a computer, iPad, or phone. There is nothing to download.</p></div></section>
<section class="band" id="inside"><div class="wrap"><h2>Look inside</h2><p>Kids try real jobs and help people around town.</p>
<div class="inside-pics">{''.join(f'<figure>{newpic(p, a)}<figcaption>{t}</figcaption></figure>' for p, t, a in shots)}</div></div></section>
<section class="band green" id="places"><div class="wrap"><h2>Places to visit</h2><p>Kids choose where to go. Each building has different things to do.</p>
<ul class="town">{''.join(f'<li><img src="/img/b-{i}.webp?v=2" alt="" loading="lazy"><div><h3>{t}</h3><p>{w}</p></div></li>' for i, t, w in places)}</ul></div></section>
<section class="band" id="learn"><div class="wrap"><h2>What kids learn</h2><p>My Town is for kindergarten, 1st, 2nd, and 3rd grade. In the arcade games, math and spelling get harder or easier to fit your child.</p>
<fieldset class="who grades"><legend>Pick a grade to see what kids practice</legend><div>{''.join(f'<label><input type="radio" name="grade" id="g{i}" autocomplete="off"><span>{n}</span></label>' for i, (n, _) in enumerate(picks))}</div></fieldset>
<ul class="subjects">{''.join(f'<li>{icon(a["h"])}{e(a["h"])}</li>' for a in F['areas'])}</ul>
<div class="showstd"><label class="switch"><input type="checkbox" id="std" autocomplete="off"><span>Show learning standards</span></label>
<fieldset class="flags"><legend>Which standards do you want to see?</legend><div>
<label><input type="radio" name="standards" value="us" checked autocomplete="off"><span><img src="/img/flag-us.svg?v=2" width="60" height="40" alt="">National</span></label>
<label><input type="radio" name="standards" value="co" autocomplete="off"><span><img src="/img/flag-co.svg" width="60" height="40" alt="">Colorado</span></label></div></fieldset></div>
{''.join(f'<div class="pick g{i}"><h3 class="gname">{n}</h3><ul class="grid learn">{li}</ul></div>' for i, (n, li) in enumerate(picks))}
<p class="small us">{e(F['noteUS'])}</p><p class="small co">{e(F['note'])}</p></div></section>
<section class="band lilac" id="homeschool"><div class="wrap"><h2>For homeschool and the classroom</h2><p>My Town is free extra practice. It does not replace a full curriculum.</p>
{more('Homeschool', '<ul><li>Pick a subject, such as math, spelling, science, or coding. Then visit a building that goes with it.</li><li>Brothers and sisters can take turns on one device. Up to 4 children can each have their own saved game.</li></ul>')}
{more('Classroom', '<ul><li>There are no accounts to make and nothing to download.</li><li>Students can play on their own while you work with a small group.</li><li>Games are saved on each device, so students should use the same one each time.</li></ul>')}
{more('Questions to ask after playing', '<ul><li>What job did you try?</li><li>Who did you help?</li><li>What did you do first? What came next?</li></ul>')}
</div></section>
<section class="band" id="know"><div class="wrap"><h2>Good to know</h2>
<div class="card space">{pic('play-space', 'The space game: an addition problem, three rocks with numbers, and a small spaceship shooting lasers', 960, 666).replace('.webp', '.webp?v=2')}<div><h3>One arcade game has lasers</h3><p>In this math game, a small spaceship shoots lasers at the rock with the right answer. It also shoots at flying saucers and other ships, and some shoot back.</p><p>There are no people in this game.</p></div></div></div></section>
{SAFELINE}
''', share='share-my-town.jpg', extra=ld({'@context': 'https://schema.org', '@type': 'VideoGame', 'name': 'My Town', 'url': BASE + '/my-town/', 'image': BASE + '/share-my-town.jpg', 'description': 'A free learning game where kids explore a town, try real jobs, and help people.', 'gamePlatform': 'Web browser', 'applicationCategory': 'Game', 'operatingSystem': 'Any', 'audience': {'@type': 'PeopleAudience', 'suggestedMinAge': 5, 'suggestedMaxAge': 11}, 'offers': {'@type': 'Offer', 'price': 0, 'priceCurrency': 'USD'}, 'publisher': {'@type': 'Organization', 'name': 'Snug Harbor Games'}}))

# ---- Privacy
WRITE = more('If you write to us', '''<p>The contact form sends us your message, whether you are a parent, educator, or other, and your email address if you give it. We use them only to read your message and answer you.</p><p>A company called <a href="https://web3forms.com/">Web3Forms</a> delivers the message to our Gmail inbox. Please do not send a child's name, photo, or other details.</p>''') if CONTACT else ''
OTHER = more('Other companies: GitHub and the read aloud voice', '''<ul><li>GitHub hosts this website and our games. It logs visitors' internet (IP) addresses for security. Read <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a>.</li><li>The read aloud voice comes from your browser. Some browsers send the game's words to their own online voice service.</li></ul>''')
card = lambda h, w: f'<div class="card"><h3>{h}</h3><p>{w}</p></div>'
page('/privacy/', 'Safety and privacy | Snug Harbor Games', 'Snug Harbor games are safe for kids: no ads, no real money, no chat, no violence, no adult content, no AI while they play, no accounts, and no tracking.', f'''
<section class="hero"><div class="wrap center"><h1>Safety and privacy</h1><p class="big">This is true for every game we make.</p></div></section>
<section class="band" id="safe"><div class="wrap"><h2>What kids will see</h2><div class="grid safe">
{card('No violence or blood', 'People never fight or hurt each other. When kids play as a doctor or vet, the care is gentle. In one My Town math game, a small spaceship shoots lasers at rocks and other ships.')}
{card('No adult content', 'There is no romance or adult humor. Our games are about learning, doing jobs, and helping others.')}
{card('No ads and no real money', 'Our games never show ads or ask for real money. Kids earn play money in the game and choose how to spend it.')}
{card('No strangers', 'There is no chat, and kids never play with people online. If a game needs another player, it is the computer.')}
{card('No links to other websites', 'Our games never send kids to other websites or videos.')}
{card('No AI while kids play', 'There is no chatbot. We make everything in the game ahead of time, so you can play first and see what your child will see.')}
</div></div></section>
<section class="band green" id="help"><div class="wrap"><h2>Help while they play</h2><div class="grid safe">
{card('Activities are guided', 'Each activity has small steps. If your child gets stuck, a moving hand often shows what to do.')}
{card('Words can be read aloud', 'Tap the yellow speaker next to the words to hear them.')}
{card('It is easy to stop', 'The game saves by itself. There are no daily rewards, streaks, or reminders to come back. There is no built-in timer, so you decide when play time is over.')}
</div></div></section>
<section class="band" id="privacy"><div class="wrap"><h2>Your child's privacy</h2><p>We do not collect information about your child. Our games never ask for a name, age, gender, email, or photo, and never use the camera, microphone, or location.</p>
{more('Accounts and tracking', '<p>There are no accounts, cookies, or tracking. We have no information about players, so there is nothing to sell or share.</p>')}
{more('Where games are saved', '<p>Games are saved in the web browser on your own device. We never see them.</p><p>To move a My Town game to another device, open Settings and tap Save. This makes a small file on your device. It is not sent to us.</p>')}
{more('How to erase a saved game', "<ul><li>In My Town, open Settings and tap Start over.</li><li>To remove one player, tap For grown-ups on the title screen, then How it works.</li><li>To erase every saved game on a device, clear the browser's data for this website.</li></ul>")}
{OTHER}
{WRITE}
<p class="small above">This page covers our website and games. Last updated {UPDATED}. If something changes, we will update this page.{' Questions? <a href="/contact/">Contact us</a>.' if CONTACT else ''}</p></div></section>
''')

# ---- Contact
if CONTACT:
    page('/contact/', 'Contact | Snug Harbor Games', 'Send Snug Harbor Games a question, an idea, or a problem in one of our games.', f'''
<section class="hero"><div class="wrap center"><h1>Contact us</h1><p class="big">Questions, ideas, and problems are all welcome.</p></div></section>
<section class="wrap read"><form class="card contact" id="contact" action="https://api.web3forms.com/submit" method="post">
<input type="hidden" name="access_key" value="{CONTACT}"><input type="hidden" name="subject" value="Message from the Snug Harbor Games website"><input type="hidden" name="from_name" value="Snug Harbor Games website"><input type="checkbox" name="botcheck" class="trap" tabindex="-1" aria-hidden="true">
<fieldset><legend>I am a</legend><div class="who">{''.join(f'<label><input type="radio" name="I am" value="{w}" required><span>{w}</span></label>' for w in ('Parent or guardian', 'Educator', 'Other'))}</div></fieldset>
<label class="field" for="msg">Your message</label><textarea id="msg" name="message" rows="7" maxlength="4000" required aria-describedby="hint"></textarea>
<p class="small" id="hint">If something is not working, tell us which game you were in and if you were on a computer, iPad, or phone. Please do not send a child's name, photo, or other details.</p>
<label class="field" for="mail">Your email, if you want a reply</label><input id="mail" type="email" name="email" autocomplete="email" maxlength="200">
<p class="btns"><button class="btn green" type="submit">Send</button></p><p id="said" role="status"></p>
</form></section>
<script>
(function () {{
  var f = document.getElementById('contact'), said = document.getElementById('said'), b = f.querySelector('button');
  f.addEventListener('submit', function (ev) {{
    ev.preventDefault(); if (b.disabled) return; b.disabled = true; said.className = ''; said.textContent = 'Sending your message.';
    var d = Object.fromEntries(new FormData(f)); if (!d.email) delete d.email;
    fetch(f.action, {{ method: 'POST', headers: {{ 'Content-Type': 'application/json', Accept: 'application/json' }}, body: JSON.stringify(d) }})
      .then(function (r) {{ return r.json(); }}).then(function (r) {{ if (!r.success) throw 0; f.classList.add('sent'); f.innerHTML = '<h2 tabindex="-1">Thank you. Your message was sent.</h2><p>If you gave your email, we will write back when we can.</p>'; f.firstChild.focus(); }})
      .catch(function () {{ b.disabled = false; said.className = 'oops'; said.textContent = 'Your message did not send. It is still here, so please try again in a few minutes.'; }});
  }});
}})();
</script>
''')

# ---- Page not found
page('/404.html', 'Page not found | Snug Harbor Games', 'This page is not here.', f'''
<section class="wrap"><div class="card about">{pic('moon', 'A black dog asleep on a crescent moon by a lighthouse', 440, 473, False)}<div><h1>This page is not here.</h1><p class="btns">{btn('/', 'Home', 'pink')}</p></div></div></section>
''', index=False)

# ---- Old addresses go to the new places
for old, new in (('/grown-ups/', '/games/my-town/#learn'), ('/games/my-town/learn/', '/games/my-town/#learn')):
    os.makedirs(ROOT + old, exist_ok=True)
    open(ROOT + old + 'index.html', 'w').write(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>Snug Harbor Games</title><meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{BASE}{new.split("#")[0]}"><p><a href="{new}">This page moved.</a></p></html>\n')

urls = ['/', '/my-town/', '/games/my-town/', '/about/', '/privacy/'] + (['/contact/'] if CONTACT else [])
open(ROOT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{BASE}{u}</loc></url>\n' for u in urls) + '</urlset>\n')
open(ROOT + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
open(ROOT + '/.nojekyll', 'w').close()
print('built', len(urls) - 1, 'pages and 404;', 'contact', 'on' if CONTACT else 'left out, no key yet')
