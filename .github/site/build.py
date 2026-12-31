#!/usr/bin/env python3
"""Builds the Kudsha Studios site (index.html + one page per brand) from content.py.
PREVIEW=<dir> writes a copy with relative paths into <dir> instead of the site root."""
import os, html, sys, shutil
sys.path.insert(0, os.path.dirname(__file__)); sys.dont_write_bytecode = True
from content import *
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
PREVIEW = os.environ.get('PREVIEW')
L = ('he', 'en', 'es'); E = html.escape
RANGE = {'hebrew': 'U+0307-0308,U+0590-05FF,U+200C-2010,U+20AA,U+25CC,U+FB1D-FB4F', 'latin': 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+2000-200B,U+2011-206F,U+20AC,U+2122'}
def ff(fam, f, w, sub):
    rg = RANGE[sub].replace('U+0000-00FF', 'U+0000-002F,U+003A-00FF') if f == 'bona' else RANGE[sub]  # numbers come from Frank Ruhl Libre: Bona Nova has only old-style figures
    return f'@font-face{{font-family:"{fam}";font-weight:{w};font-display:swap;src:url(/assets/fonts/{f}-{sub}-{w}.woff2) format("woff2");unicode-range:{rg}}}'
FACES = '\n'.join([ff('Frank Ruhl Libre', 'frl', w, s) for w in (400, 500, 700) for s in RANGE] + [ff('Bona Nova', 'bona', 700, s) for s in RANGE] + [ff('Cinzel', 'cinzel', w, 'latin') for w in (600, 700)])
CSS = open(os.path.join(HERE, 'site.css'), encoding='utf-8').read().replace('FONTFACES', FACES)
JS = open(os.path.join(HERE, 'site.js'), encoding='utf-8').read()

def t3(tr, cls=''):
    """Three language spans; CSS shows the active one."""
    return ''.join(f'<span lang="{l}" class="t {cls}">{E(tr[i])}</span>' for i, l in enumerate(L))
def pic(name, w, h, alt=''): return f'<img src="/assets/photo/{name}.webp" width="{w}" height="{h}" alt="{E(alt)}" loading="lazy" decoding="async">'
def limg(path, w, h): return ''.join(f'<img lang="{l}" class="t k" src="{path.format(l=l)}" width="{w}" height="{h}" alt="" loading="lazy" decoding="async">' for l in L)

def head(title, desc, path, cls=''):
    return f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0B1438"><link rel="icon" type="image/png" href="/assets/icon.png"><link rel="apple-touch-icon" href="/assets/icon.png">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Kudsha Studios"><meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{SITE}/assets/og.jpg"><meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/bona-hebrew-700.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/frl-hebrew-400.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/frl-hebrew-500.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style></head><body{cls}><a class="skip" href="#main">{t3(SKIP)}</a>'''

def header(active=''):
    nav = ''.join(f'<a href="/{i}/" class="nv{" on" if i == active else ""}"{" aria-current=page" if i == active else ""}>{t3((he, en, es))}</a>' for i, he, en, es in NAV)
    langs = ''.join(f'<button type="button" data-l="{l}" aria-label="{n}">{s}</button>' for l, s, n in (('he', 'עב', 'עברית'), ('en', 'EN', 'English'), ('es', 'ES', 'Español')))
    return f'<header class="top"><div class="wrap hd"><a href="/" class="brand" aria-label="Kudsha Studios"><img src="/assets/emblem.webp" width="42" height="42" alt=""><b>KUDSHA<i>STUDIOS</i></b></a><nav class="nav" aria-label="Kudsha">{nav}</nav><div class="lg" role="group" aria-label="Language">{langs}</div></div></header>'

def closing():
    return f'''<section class="close"><div class="wrap"><h2>{t3(CLOSE)}</h2><p>{t3(CLOSE_P)}</p>
<div class="acts"><a class="btn" href="{TORAH}">{t3(OPEN)}</a><a class="lnk" href="{WA}" rel="noopener">{t3(UI['contact'])}</a></div></div></section>'''
def footer():
    nav = ''.join(f'<a href="/{i}/">{t3((he, en, es))}</a>' for i, he, en, es in NAV)
    return f'<footer class="ft"><div class="wrap"><img class="fe" src="/assets/emblem.webp" width="64" height="64" alt=""><b class="fb">KUDSHA<i>STUDIOS</i></b><span class="or" aria-hidden="true"></span><nav>{nav}</nav><span class="cr">© Kudsha Studios</span></div></footer><script>{JS}</script></body></html>'

def weave():
    vs = ''.join(f'<span lang="{l}" class="t k">' + ' '.join(f'<span class="{k}">{E(x)}</span>' for k, x in WEAVE[l]) + '</span>' for l in L)
    return f'''<section class="weave" id="weave"><div class="wrap"><h2>{t3(WEAVE['h'])}</h2><div class="vs">{vs}</div>
<div class="wb"><div class="sw" role="group"><button type="button" data-w="1" aria-pressed="true">{t3(WEAVE['on'])}</button><button type="button" data-w="0" aria-pressed="false">{t3(WEAVE['off'])}</button></div><span class="src">{t3(WEAVE['src'])}</span></div></div></section>'''
def today():
    it = ''.join(f'<div class="ti{" on" if n == 0 else ""}"><button type="button" aria-expanded="{"true" if n == 0 else "false"}"><span class="mo">{t3(mo)}</span><span class="wh">{t3(wh)}</span><span class="tx">{t3(tx)}</span></button><div class="sc"><div class="phone">{limg("/assets/screens/" + s + "-{l}.webp", 780, 1420)}</div></div></div>' for n, (s, mo, wh, tx) in enumerate(TODAY))
    return f'<section class="today"><div class="wrap">{ttl('h-today', TODAY_H)}<div class="tw">{it}</div><p class="also">{t3(ALSO)}</p><div class="acts"><a class="btn" href="{TORAH}">{t3(OPEN)}</a></div></div></section>'
def who():
    return f'<section class="who"><div class="wrap">{ttl('h-who', WHO_H)}<div class="wg">' + ''.join(f'<figure>{pic(p, 1100, 619)}<figcaption>{t3(c)}</figcaption></figure>' for p, c in WHO) + '</div></div></section>'
def film():
    return f'''<section class="film"><div class="wrap">{ttl('h-film', FILM_H)}<div class="fv"><video id="tv" preload="none" playsinline poster="/assets/photo/shabbat.webp"><source src="/video/app-film-he.mp4" type="video/mp4"></video><button type="button" id="play" class="btn">{t3(PLAY)}</button></div></div></section>'''
def tales(h=True):
    tl = ''.join(f'<a href="{TORAH}/?a=kd-tales">{limg("/assets/films/t" + str(i) + "-{l}.webp", 640, 360)}{t3(SHOW_UI["tale"])} {i}</a>' for i in range(1, 14))
    return f'<section class="tales"><div class="wrap"><h2>{t3(TALES_H)}</h2><p>{t3(BRANDS["films"][2])}</p></div><div class="rail" tabindex="0" role="region" aria-label="Sippurei Maasiyot">{tl}</div></section>'
def srow(b, img):
    ttl, short, *_ = BRANDS[b]
    return f'<div class="sr"><div class="im">{pic(img, 1400, 788)}</div><div><h3>{t3(ttl)}</h3><p>{t3(short)}</p><p class="soon">{t3(UI["soon"])}</p><a class="lnk" href="/{b}/">{t3(UI["more"])}</a></div></div>'

def index():
    h1 = ''.join(f'<span lang="{l}" class="t k">{E(HERO["h"][i][0])} <em>{E(HERO["h"][i][1])}</em></span>' for i, l in enumerate(L))
    return head('קודשא · כל מילה מהתורה, וההסבר בדיוק במקום', 'אפליקציית קודשא: סידור מבואר, חוק לישראל, פרשת השבוע וגמרא, בעברית, באנגלית ובספרדית. The Kudsha app: Torah learning with the explanation right in place, in Hebrew, English and Spanish.', '/') + header() + f'''<main id="main">
<section class="hero"><picture><source media="(max-width:900px)" srcset="/assets/photo/boy-m.webp"><img src="/assets/photo/boy.webp" width="1920" height="1080" alt="" fetchpriority="high"></picture>
<div class="wrap"><h1>{h1}</h1><p>{t3(HERO['sub'])}</p><div class="acts"><a class="btn" href="{TORAH}">{t3(OPEN)}</a><a class="lnk" href="#weave">{t3(HERO['see'])}</a></div></div></section>
{weave()}{today()}{who()}{film()}{tales()}
<section class="studio"><div class="wrap"><h2>{t3(STUDIO_H)}</h2>{srow('heroes', 'game')}{srow('games', 'pc')}</div></section>
{closing()}</main>''' + footer()

from PIL import Image as _I
def ttl(k, tr, tag='h2', cls='rv'):
    im = ''
    for i, l in enumerate(L):
        w, h = _I.open(os.path.join(ROOT, 'assets', 'titles', f'{k}-{l}.webp')).size
        im += f'<img lang="{l}" class="t k tt" style="--w:{w}" src="/assets/titles/{k}-{l}.webp" width="{w}" height="{h}" alt="{E(tr[i] if isinstance(tr[i], str) else " ".join(tr[i]))}">'
    return f'<{tag} class="{cls}">{im}</{tag}>'
def vid(n, eager=False): return f'<video class="vd" muted loop playsinline {"autoplay preload=auto" if eager else "preload=none"} poster="/video/scene/{n}.jpg" aria-hidden="true" tabindex="-1"><source src="/video/scene/{n}.mp4" type="video/mp4"></video>'
def gapp():
    ph = ''.join(f'<div class="phone">{limg("/assets/screens/g-" + s + "-{l}.webp", 780, 1420)}</div>' for s in ('miriam', 'ruth', 'noah'))
    return f'<section class="scn ap ga">{vid("gapp")}<div class="wrap"><div>{ttl("game", CINE["game"])}<p class="big">{t3(CINE["game_p"])}</p><p class="soon">{t3(UI["soon"])}</p><a class="lnk" href="/heroes/">{t3(UI["more"])}</a></div><div class="trio">{ph}</div></div></section>'
def side(b, k, more=True):
    return f'<section class="scn s{" pr" if k in GALLERY else ""}">{vid(k)}<div class="wrap">{ttl(k, CINE[k])}<p class="big">{t3(CINE[k + "_p"])}</p><p class="soon">{t3(UI["soon"])}</p><a class="lnk" href="/{b}/">{t3(UI["more"])}</a></div></section>'
def end():
    return f'''<section class="close"><div class="wrap">{ttl('close', CLOSE)}<p>{t3(CLOSE_P)}</p>
<div class="acts"><a class="btn" href="{TORAH}">{t3(OPEN)}</a><a class="lnk" href="{WA}" rel="noopener">{t3(UI['contact'])}</a></div></div></section>'''
def verse():
    vs = ''.join(f'<span lang="{l}" class="t k">' + ' '.join(f'<span class="{k}">{E(x)}</span>' for k, x in WEAVE[l]) + '</span>' for l in L)
    return f'<section class="scn sin">{vid("sinai")}<div class="wrap"><div class="weave"><div class="vs">{vs}</div><div class="wb"><div class="sw" role="group"><button type="button" data-w="1" aria-pressed="true">{t3(WEAVE["on"])}</button><button type="button" data-w="0" aria-pressed="false">{t3(WEAVE["off"])}</button></div><span class="src">{t3(WEAVE["src"])}</span></div></div></div></section>'
def trio(btn=True):
    ph = ''.join(f'<div class="phone">{limg("/assets/screens/" + s + "-{l}.webp", 780, 1420)}</div>' for s in ('home', 'parasha', 'bavli'))
    gates = ''.join(f'<li>{t3(wh)}</li>' for _, _, wh, _ in TODAY[:4])
    return f'<section class="scn ap">{vid("family")}<div class="wrap"><div>{ttl("app", CINE["app"])}<p class="big">{t3(HERO["sub"])}</p><ul class="gates">{gates}</ul><a class="btn" href="{TORAH}">{t3(OPEN)}</a></div><div class="trio">{ph}</div></div></section>'
def rail():
    return '<div class="rail" tabindex="0" role="region" aria-label="Sippurei Maasiyot">' + ''.join(f'<a href="{TORAH}/?a=kd-tales">{limg("/assets/films/t" + str(i) + "-{l}.webp", 640, 360)}{t3(SHOW_UI["tale"])} {i}</a>' for i in range(1, 14)) + '</div>'
def rooms(n):
    """Picture doors into the app's sections, the same pictures the app uses."""
    li = ''.join(f'<li><a class="tile" href="{TORAH}/?a={k}"><img src="/assets/rooms/{p}.webp" width="640" height="560" alt="" loading="lazy" decoding="async"><b>{t3(nm)}</b><small>{t3(ln)}</small></a></li>' for p, k, nm, ln in ROOMS[:n])
    more = f'<a class="lnk" href="/torah/">{t3(UI["more"])}</a>' if n < len(ROOMS) else ''
    return f'<section class="rooms"><div class="wrap">{ttl("rooms", CINE["rooms"])}<p class="big">{t3(CINE["rooms_p"])}</p><ul class="tiles">{li}</ul>{more}</div></section>'
def daynight():
    ph = ''.join(f'<div class="phone">{limg("/assets/screens/" + s + "-{l}.webp", 780, 1420)}</div>' for s in ('home', 'home-night'))
    return f'<section class="scn dn"><div class="bgs" aria-hidden="true"><img src="/assets/photo/hills-day.webp" width="1600" height="1200" alt="" loading="lazy"><img src="/assets/photo/hills-night.webp" width="1600" height="1200" alt="" loading="lazy"></div><div class="wrap">{ttl("day", CINE["day"])}<p class="big">{t3(CINE["day_p"])}</p><div class="duo">{ph}</div></div></section>'
def series():
    li = ''.join(f'<li><img src="/assets/series/{p}.webp" width="960" height="540" alt="" loading="lazy" decoding="async"><h3>{t3(nm)}</h3><p>{t3(src)}</p><p class="soon">{t3(UI["soon"])}</p></li>' for (p, src), nm in zip(SERIES, SERIES_SOON))
    return f'<section class="series"><div class="wrap">{ttl("series", CINE["series"])}<p class="big">{t3(CINE["series_p"])}</p><ul>{li}</ul></div></section>'
def cinema():
    return head('Kudsha Studios · זו התורה שלנו. בידיים שלכם.', 'סטודיו קודשא: אפליקציה, סרטים, משחקים, קלפים ולבני בנייה מן המקורות של תורת ישראל. Kudsha Studios: an app, films, games, cards and bricks from the sources of the Torah.', '/', ' class="cine"') + header() + f'''<main id="main">
<section class="scn op">{vid('hero', True)}<div class="wrap"><img class="emb" src="/assets/studios.webp" width="560" height="900" alt="Kudsha Studios">{ttl('h1', CINE['h'], 'h1', '')}<p class="big">{t3(CINE['sub'])}</p><a class="btn" href="{TORAH}">{t3(OPEN)}</a></div></section>
{trio()}{verse()}{rooms(8)}
<section class="scn tl">{vid('tales')}<div><div class="wrap">{ttl('tales', CINE['tales'])}<p class="big" style="margin-bottom:0">{t3(CINE['tales_p'])}</p></div>{rail()}</div></section>
{series()}{gapp()}{side('games', 'pc')}{side('cards', 'cards')}{side('box', 'box')}{side('bricks', 'bricks')}{end()}</main>''' + footer()

SCENE = {'torah': 'family', 'films': 'tales', 'heroes': 'gapp', 'games': 'pc-page', 'cards': 'cards', 'box': 'box', 'bricks': 'bricks'}
def points(rows, note=''):
    return '<section class="pts"><div class="wrap"><dl>' + ''.join(f'<div><dt>{t3(h)}</dt><dd>{t3(x)}</dd></div>' for h, x in rows) + f'</dl>{note}</div></section>'
def gallery(b): return '<section class="gal"><div class="wrap">' + ''.join(f'<img src="/assets/product/{g}.webp" width="1400" height="887" alt="" loading="lazy" decoding="async">' for g in GALLERY[b]) + '</div></section>'
def page(b):
    name, short, long, _, c = BRANDS[b]
    act = f'<a class="btn" href="{c[0]}">{t3(c[1:])}</a>' if c else f'<span class="soon">{t3(UI["soon"])}</span>'
    if b == 'torah': body = trio() + verse() + today() + rooms(12) + daynight() + who() + film()
    elif b == 'films': body = series()
    elif b == 'games': body = points([(n, r) for a, n, r in CAMPAIGNS], f'<p class="nt">{t3(SHOW_UI["midrash"])}</p>')
    elif b == 'heroes': body = gapp().replace('<h2', '<h2') + points(PILLARS[b])
    else: body = points(PILLARS[b]) + (gallery(b) if b in GALLERY else '')
    if b == 'films':
        first = f'<section class="scn tl">{vid("tales", True)}<div><div class="wrap">{ttl("tales", CINE["tales"], "h1", "")}<p class="big" style="margin-bottom:0">{t3(long)}</p></div>{rail()}</div></section>'
    else:
        first = f'<section class="scn s pg{" pr" if b in GALLERY or b == "torah" else ""} b-{b}">{vid(SCENE[b], True)}<div class="wrap">{ttl("p-" + b, name, "h1", "")}<p class="sub">{t3(short)}</p><p class="big">{t3(long)}</p><div class="acts">{act}</div></div></section>'
    return head(f'{name[0]} · {name[1]} · Kudsha Studios', long[1], f'/{b}/', ' class="cine"') + header(b) + f'<main id="main">{first}{body}{end()}</main>' + footer()

def put(path, s):
    if PREVIEW:
        up = '../' * path.count('/')
        for a in ('href="/', 'src="/', 'srcset="/', 'poster="/'): s = s.replace(a, a[:-1] + (up or './'))
        s = s.replace('url(/', 'url(' + (up or './'))
        for i in list(BRANDS): s = s.replace(f'{up or "./"}{i}/"', f'{up or "./"}{i}/index.html"')
        s = s.replace('class="brand"', 'class="brand"').replace(f'href="{up or "./"}"', f'href="{up or "./"}index.html"').replace('name="description"', 'name="robots" content="noindex"><meta name="description"')
    base = PREVIEW or ROOT; f = os.path.join(base, path); os.makedirs(os.path.dirname(f) or '.', exist_ok=True); open(f, 'w', encoding='utf-8').write(s)
put('index.html', cinema())
for b in BRANDS: put(f'{b}/index.html', page(b))
if not PREVIEW:
    w = lambda n, s: open(os.path.join(ROOT, n), 'w', encoding='utf-8').write(s)
    w('CNAME', 'kudshastudios.com\n'); w('.nojekyll', ''); w('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    w('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}/{p}</loc></url>\n' for p in [''] + [b + '/' for b in BRANDS]) + '</urlset>\n')
    w('404.html', '<!doctype html><meta charset="utf-8"><title>Kudsha Studios</title><meta http-equiv="refresh" content="0;url=/"><a href="/">Kudsha Studios</a>\n')
print('built')
