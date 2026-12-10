import os, sys, html, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import C, APP
OUT = sys.argv[1]
BASE = "https://scotch171.github.io/memory_midi_privacy_term/"
LANGS = ["en", "ja", "es", "ru"]
SLUGS = ["", "ableton/", "fl-studio/", "windows/", "keyboard/"]
KEYS = ["ableton", "fl", "windows", "keyboard"]
NG = len(KEYS)
DAWS = ["Ableton Live", "Logic Pro", "FL Studio", "Bitwig", "Reaper", "Cubase", "Studio One", "GarageBand"]
COL = {"amber": "var(--amber)", "cyan": "var(--cyan)", "violet": "var(--violet)"}
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Science+Gothic:wdth,wght@150,800&family=Martian+Mono:wght@400;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'
e = html.escape


def path(lang, slug):
    return ("" if lang == "en" else lang + "/") + slug


def rel(frm, to):
    depth = frm.count("/")
    return "../" * depth + to if to else ("../" * depth or "./")


def head(lang, slug, title, desc):
    p = path(lang, slug)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{path(l, slug)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{BASE}{slug}">'
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"SoftwareApplication","name":"Memory MIDI",'
          '"operatingSystem":"iOS 17+","applicationCategory":"MusicApplication","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"},'
          f'"downloadUrl":"{APP}"' + '}</script>') if slug == "" else ""
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{p}">
{alts}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{BASE}{p}"><meta property="og:image" content="{BASE}assets/pads.jpg">
<meta name="apple-itunes-app" content="app-id=6792041521">
<meta name="theme-color" content="#000000">
<meta name="google-site-verification" content="ARKXEhWXkUT_wIQAq7jeYWOYWiCTEMZiR6qcAMk3VFM">
{FONTS}
<link rel="stylesheet" href="{rel(p, 'assets/site.css')}">
{ld}
</head>
<body>'''


def header(lang, slug):
    t = C[lang]; p = path(lang, slug)
    links = [(path(lang, s), n) for s, n in zip(SLUGS[1:], t["nav"][:NG])]
    nav = "".join(f'<a href="{rel(p, h)}"{" aria-current=page" if h == p else ""}>{e(n)}</a>' for h, n in links)
    langs = "".join(f'<a href="{rel(p, path(l, slug))}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == lang else ""}>{e(C[l]["short"])}</a>' for l in LANGS)
    return f'''<header class="top"><a class="logo display" href="{rel(p, path(lang, ''))}">MEMORY MIDI</a>
<nav class="main" aria-label="Main">{nav}<span class="langs mono">{langs}</span></nav></header>'''


def footer(lang, slug):
    t = C[lang]; p = path(lang, slug)
    return f'''<footer class="bottom"><div class="wrap"><span>© 2026 Memory MIDI</span>
<span style="display:flex;gap:20px"><a href="{rel(p, 'privacy/')}">{e(t["nav"][NG])}</a><a href="{APP}">App Store</a></span></div></footer>
</body></html>
'''


def home(lang):
    t = C[lang]; p = path(lang, "")
    feats = "".join(f'<div class="card"><span class="tag mono" style="color:{COL[c]}">{e(tag)}</span><h3>{e(h)}</h3><p>{e(d)}</p></div>' for tag, c, h, d in t["feats"])
    steps = "".join(f'<div class="step"><span class="num display">{i}</span><h3>{e(h)}</h3><p>{e(d)}</p></div>' for i, (h, d) in enumerate(t["steps"], 1))
    chips = "".join(f'<a class="chip" href="{rel(p, path(lang, s))}">{e(g)}</a>' for s, g in zip(SLUGS[1:], t["guides"]))
    y, n = t["yes"], t["no"]
    rows = [("Memory MIDI", f'<span class="yes">{e(t["free"])}</span>', t["any"], y, y, True),
            ("TouchOSC", "$19.99", t["any"], y, n, False),
            ("Logic Remote", e(t["free"]), t["logic_only"], n, n, False),
            ("MidiWrist", "$14.99", t["any"], "—", y, False)]
    trs = "".join(f'<tr{" class=us" if us else ""}><td>{a}</td><td>{b}</td><td>{e(c)}</td><td>{e(d)}</td><td>{e(f)}</td></tr>' for a, b, c, d, f, us in rows)
    ths = "".join(f'<th class="mono">{e(c)}</th>' for c in t["cmp_cols"])
    faq = "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t["faq"])
    daws = "".join(f"<span>{d}</span>" for d in DAWS)
    img = rel(p, "assets/")
    return head(lang, "", t["home_title"], t["home_desc"]) + header(lang, "") + f'''
<main>
<section class="hero wrap"><div class="copy">
<span class="kicker mono">{e(t["kicker"])}</span>
<h1 class="display">{e(t["h1"])}</h1>
<p class="lead">{e(t["lead"])}</p>
<div class="ctas"><a class="btn" href="{APP}">{e(t["get"])}</a><a class="btn ghost" href="#how">{e(t["setup"])}</a></div>
<span class="small">{e(t["platforms"])}</span></div>
<div class="shots"><img src="{img}pads.jpg" width="560" height="1218" alt="Memory MIDI drum pads"><img src="{img}keys.jpg" width="560" height="1218" alt="Memory MIDI keys" loading="lazy"></div>
</section>
<section class="strip mono" aria-label="DAW"><div class="wrap"><span class="lbl">{e(t["works"])}</span>{daws}</div></section>
<section class="block"><div class="wrap"><h2 class="display">{e(t["feat_h"])}</h2><div class="grid">{feats}</div></div></section>
<section class="block dark" id="how"><div class="wrap"><h2 class="display">{e(t["how_h"])}</h2>
<div class="grid">{steps}</div><div class="chips">{chips}</div></div></section>
<section class="block"><div class="wrap"><h2 class="display">{e(t["cmp_h"])}</h2>
<div class="tbl"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div><span class="small">{e(t["cmp_note"])}</span></div></section>
<section class="block" style="padding-top:0"><div class="wrap" style="gap:16px"><h2 class="display">{e(t["faq_h"])}</h2>{faq}</div></section>
</main>''' + footer(lang, "")


def guide(lang, key, slug):
    t = C[lang]; g = t["pages"][key]; p = path(lang, slug)
    a = rel(p, "assets/")
    secs = "".join(f'<section><h2 class="display">{e(h)}</h2>{body.replace("{A}", a)}</section>' for h, body in g["sections"])
    tag, nh, nb = g["note"]
    others = "".join(f'<a href="{rel(p, path(lang, s))}">{e(n)}</a>' for s, n in zip(SLUGS[1:], t["nav"][:NG]) if s != slug)
    return head(lang, slug, g["title"], g["desc"]) + header(lang, slug) + f'''
<main class="guide wrap"><article>
<span class="crumbs mono">{e(t["guides_crumb"])} / {e(t["nav"][SLUGS.index(slug) - 1]).upper()}</span>
<h1 class="display">{e(g["h1"])}</h1>
<p class="lead">{e(g["lead"])}</p>
{secs}
<div class="note"><span class="tag mono">{e(tag)}</span><h3>{e(nh)}</h3><p>{e(nb)}</p></div>
<div class="ctas"><a class="btn" href="{APP}">{e(t["get_short"])}</a><a href="{rel(p, path(lang, ''))}" style="color:var(--t2)">{e(t["all_feat"])}</a></div>
</article>
<aside><div class="side"><span class="tag mono" style="color:var(--t3)">{e(t["other"])}</span>{others}</div>
<img src="{rel(p, 'assets/pads.jpg')}" width="560" height="1218" alt="Memory MIDI" loading="lazy"></aside>
</main>''' + footer(lang, slug)


urls = []
for lang in LANGS:
    pages = [("", home(lang))] + [(s, guide(lang, k, s)) for s, k in zip(SLUGS[1:], KEYS)]
    for slug, doc in pages:
        p = path(lang, slug)
        d = os.path.join(OUT, p); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(doc)
        urls.append(p)
today = datetime.date.today().isoformat()
sm = "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls + ["privacy/"])
open(os.path.join(OUT, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
print(len(urls), "pages")
