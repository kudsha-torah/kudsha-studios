#!/usr/bin/env python3
"""Builds the Kudsha Studios site (index.html + one page per brand) from content.py."""
import os, html, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
L = ('he', 'en', 'es')
E = html.escape

def t3(tr, cls='', tag='span'):
    """Three language spans; CSS shows the active one."""
    return ''.join(f'<{tag} lang="{l}" class="t {cls}">{E(tr[i])}</{tag}>' for i, l in enumerate(L))

ICON = {
 'bricks': '''<svg viewBox="0 0 120 120" aria-hidden="true" class="ico"><g fill="none" stroke="#E3BC6A" stroke-width="2.6" stroke-linejoin="round">
<path d="M20 78 60 98 100 78 100 58 60 78 20 58Z"/><path d="M20 58 60 38 100 58"/><path d="M60 78V98"/>
<path d="M34 52 74 32 88 39 48 59Z" opacity=".55"/>
<ellipse cx="44" cy="58" rx="7" ry="3.5"/><path d="M37 58v-5M51 58v-5"/><ellipse cx="44" cy="53" rx="7" ry="3.5"/>
<ellipse cx="60" cy="66" rx="7" ry="3.5"/><path d="M53 66v-5M67 66v-5"/><ellipse cx="60" cy="61" rx="7" ry="3.5"/>
<ellipse cx="76" cy="58" rx="7" ry="3.5"/><path d="M69 58v-5M83 58v-5"/><ellipse cx="76" cy="53" rx="7" ry="3.5"/>
<ellipse cx="60" cy="50" rx="7" ry="3.5"/><path d="M53 50v-5M67 50v-5"/><ellipse cx="60" cy="45" rx="7" ry="3.5"/></g></svg>''',
 'games': '''<svg viewBox="0 0 120 120" aria-hidden="true" class="ico"><g fill="none" stroke="#E3BC6A" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">
<rect x="14" y="30" width="92" height="58" rx="8"/><path d="M14 80h92"/><path d="M44 96h32M52 88v8M68 88v8"/>
<path d="M30 52h14M37 45v14"/><circle cx="80" cy="48" r="3.4"/><circle cx="90" cy="56" r="3.4"/><circle cx="70" cy="56" r="3.4"/><circle cx="80" cy="64" r="3.4"/></g></svg>''',
}

CSS = open(os.path.join(os.path.dirname(__file__), 'site.css'), encoding='utf-8').read()
JS = open(os.path.join(os.path.dirname(__file__), 'site.js'), encoding='utf-8').read()

def media(b, cls='m'):
    img = BRANDS[b][3]
    if img.endswith('.jpg'):
        return f'<span class="{cls}"><img src="/assets/{img}" alt="" loading="lazy"></span>'
    if img == 'heroes':
        return f'<span class="{cls} orn"><img src="/assets/emblem.webp" alt="" class="emb" loading="lazy"></span>'
    return f'<span class="{cls} orn">{ICON[img]}</span>'

def head(title, desc, path):
    return f'''<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<meta name="theme-color" content="#0C1626"><link rel="icon" type="image/png" href="/assets/icon.png"><link rel="apple-touch-icon" href="/assets/icon.png">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website"><meta property="og:site_name" content="Kudsha Studios"><meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{SITE}/assets/poster.jpg"><meta property="og:url" content="{SITE}{path}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/frank-ruhl-libre-hebrew-900-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style></head><body>'''

def header(active=''):
    nav = ''.join(f'<a href="/{i}/" class="nv{" on" if i == active else ""}">{t3((he, en, es))}</a>' for i, he, en, es in NAV)
    langs = ''.join(f'<button type="button" data-l="{l}">{l.upper()}</button>' for l in L)
    return f'''<header class="top"><div class="wrap hd">
<a href="/" class="brand" aria-label="Kudsha Studios"><img src="/assets/emblem.webp" alt=""><span><b>KUDSHA</b><i>STUDIOS</i></span></a>
<nav class="nav" aria-label="Kudsha">{nav}</nav><div class="lg" role="group" aria-label="Language">{langs}</div></div></header>'''

def footer():
    return f'''<footer class="ft"><div class="wrap">
<div class="orn-line"><i></i></div>
<img src="/assets/emblem.webp" alt="" class="femb">
<p class="fp">{t3(UI['tag'])}</p>
<p class="fl"><a href="{WA}" rel="noopener">{t3(UI['contact'])}</a> · <a href="{TORAH}">kudshatorah.com</a></p>
<p class="fc">© Kudsha Studios · {t3(UI['rights'])}</p></div></footer>
<script>{JS}</script></body></html>'''

def cta(b, big=False):
    c = BRANDS[b][4]
    if not c:
        return f'<span class="soon">{t3(UI["soon"])}</span>'
    return f'<a class="btn{" big" if big else ""}" href="{c[0]}">{t3(c[1:])}</a>'


def limg(path, cls=''):
    """One <img> per language; only the active one is shown (and loaded, being lazy)."""
    return ''.join(f'<img lang="{l}" class="t {cls}" src="{path.format(l=l)}" alt="" loading="lazy">' for l in L)

def bhead(b, dark):
    ttl, short, *_ = BRANDS[b]
    return f'<div class="shh"><h2 class="h2b">{t3(ttl)}</h2><p class="sub">{t3(short)}</p></div>'

def show(b, page=False):
    """A brand band with real samples, used on the home page and the brand page."""
    dark = b in ('torah', 'heroes', 'games')
    ttl, short, long, img, c = BRANDS[b]
    more = '' if page else f'<a class="lnk" href="/{b}/">{t3(UI["more"])}</a>'
    acts = f'<div class="acts sha">{cta(b)}{more}</div>'
    if b == 'torah':
        phones = ''.join(f'<figure class="ph"><a href="{TORAH}" class="scr">{limg("/assets/app/" + f + "-{l}.webp")}</a><figcaption>{t3(cap)}</figcaption></figure>' for f, cap in SCREENS)
        chips = ''.join(f'<li>{t3(c3)}</li>' for c3 in TORAH_CHIPS)
        body = f'<div class="phones">{phones}</div><ul class="chips">{chips}</ul>'
    elif b == 'films':
        tiles = ''.join(f'<a class="film" href="{TORAH}/?a=kd-tales">{limg("/assets/films/t" + str(i) + "-{l}.webp")}<span class="fn">{t3(SHOW_UI["tale"])} {i}</span></a>' for i in range(1, 14))
        soon = ''.join(f'<div class="ser"><span class="orn-line"><i></i></span><b>{t3(n)}</b><small>{t3(SHOW_UI["series_soon"])}</small></div>' for n in SERIES_SOON)
        body = f'<div class="films" tabindex="0">{tiles}</div><h3 class="h3s">{t3(SHOW_UI["series"])}</h3><div class="sers">{soon}</div>'
    elif b == 'games':
        tiles = ''.join(f'<div class="camp"><span class="mono">{E(a)}</span><b>{t3(n)}</b><small>{t3(r)}</small></div>' for a, n, r in CAMPAIGNS)
        body = f'<div class="camps">{tiles}</div><p class="note">{t3(SHOW_UI["midrash"])}</p>'
    else:
        tiles = ''.join(f'<div class="pil"><span class="pd"></span><b>{t3(h)}</b><p>{t3(x)}</p></div>' for h, x in PILLARS[b])
        body = f'<div class="pils{" solo" if page else ""}">' + ('' if page else f'<div class="pm">{media(b, "m pmed")}</div>') + f'<div class="pl">{tiles}</div></div>'
    lead = '' if page else f'<p class="slead">{t3(long)}</p>'
    return f'<section class="band {"dk" if dark else "lt"}" id="s-{b}"><div class="wrap">{"" if page else bhead(b, dark)}{lead}{body}{acts}</div></section>'

def demo():
    body = ''
    for l in L:
        seg = ''.join(f'<b>{E(x)}</b> ' if i % 2 == 0 else f'<span class="gl">{E(x)} </span>' for i, x in enumerate(DEMO[l]))
        body += f'<p lang="{l}" class="t dm">{seg}</p>'
    return f'''<section class="demo"><div class="wrap dgrid"><div class="dtx"><h2 class="h2b">{t3(UI['demo_h'])}</h2><p class="slead">{t3(UI['demo_p'])}</p>
<div class="seg" role="group"><button type="button" data-d="1" aria-pressed="true">{t3(UI['demo_on'])}</button><button type="button" data-d="0" aria-pressed="false">{t3(UI['demo_off'])}</button></div></div>
<figure class="leaf" id="leaf">{body}<figcaption>{t3(UI['demo_src'])}</figcaption></figure></div></section>'''

def making():
    c = ''
    for b in ('heroes', 'bricks', 'games'):
        ttl, short, *_ = BRANDS[b]
        c += f'<a class="mk" href="/{b}/">{media(b)}<b>{t3(ttl)}</b><span>{t3(short)}</span></a>'
    return f'<section class="band lt" id="making"><div class="wrap"><div class="shh"><h2 class="h2b">{t3(UI["making"])}</h2><p class="sub">{t3(UI["making_p"])}</p></div><div class="mks">{c}</div></div></section>'

def index():
    return head('Kudsha Studios · קודשא', 'Kudsha Studios: stories, learning and play from the sources of the Torah. Kudsha Torah app, films, Kudsha Heroes, Kudsha Bricks and PC games, in Hebrew, English and Spanish.', '/') + header() + f'''
<main>
<section class="hero"><div class="vbox">
<video id="tv" autoplay muted loop playsinline preload="auto" poster="/assets/poster.jpg"><source src="/video/trailer-he.mp4" type="video/mp4"></video>
<div class="vshade"></div>
<div class="vcap wrap"><div class="cap"><h1><img src="/assets/logo.webp" alt="Kudsha Studios · קודשא" class="hlogo"></h1>
<p class="tag">{t3(UI['lead'])}</p>
<div class="hac"><a class="btn" href="{TORAH}">{t3(BRANDS['torah'][4][1:])}</a><button type="button" id="snd" class="btn ghost">{t3(UI['sound'])}</button></div></div></div></div></section>
{demo()}
{show('torah')}
{show('films')}
{making()}
<section class="wrap sec pr"><div class="prin"><h2 class="h2s">{t3(UI['principle_h'])}</h2><p>{t3(UI['principle'])}</p><p class="lgs">{t3(UI['langs'])}</p></div></section>
</main>''' + footer()

def page(b):
    ttl, short, long, img, c = BRANDS[b]
    return head(f'{ttl[1]} · Kudsha Studios', long[1], f'/{b}/') + header(b) + f'''
<main><section class="wrap bp">
<div class="bm">{media(b, 'm bigm')}</div>
<div class="bt"><p class="eyb">Kudsha Studios</p><h1 class="h1">{t3(ttl)}</h1><p class="sub">{t3(short)}</p>
<div class="orn-line"><i></i></div><p class="lead">{t3(long)}</p>
<div class="acts">{cta(b, True)}<a class="lnk" href="/">{t3(UI['back'])}</a></div></div></section>
{show(b, True)}
<section class="wrap sec pr"><div class="prin"><h2 class="h2s">{t3(UI['principle_h'])}</h2><p>{t3(UI['principle'])}</p></div></section>
</main>''' + footer()

open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(index())
for b in BRANDS:
    os.makedirs(os.path.join(ROOT, b), exist_ok=True)
    open(os.path.join(ROOT, b, 'index.html'), 'w', encoding='utf-8').write(page(b))
open(os.path.join(ROOT, 'CNAME'), 'w').write('kudshastudios.com\n')
open(os.path.join(ROOT, '.nojekyll'), 'w').write('')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}/{p}</loc></url>\n' for p in [''] + [b + '/' for b in BRANDS]) + '</urlset>\n')
open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(f'<!doctype html><meta charset="utf-8"><title>Kudsha Studios</title><meta http-equiv="refresh" content="0;url=/"><a href="/">Kudsha Studios</a>\n')
print('built')
