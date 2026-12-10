# English section (/en/) for the Top5tech guides. Called from gen.py after the Japanese site is built.
# Uses the shared style.css, its own English page chrome, and amazon.com links (tag kittenpaw23-20).
import os, json, hashlib, html
from posts_en import EN_POSTS
e = html.escape
SITE = "Kitten Paw Tutorials"
TAG = "Hidden phone and tech settings, explained step by step"
DISC = "This page contains affiliate links. As an Amazon Associate I earn from qualifying purchases."
FONT = "DejaVu Sans"

def page(base, prefix, title, desc, body, path, kind="website", extra="", image=None):
    url = base + path; img = image or base + "/img/og-default.jpg"
    return f"""<!DOCTYPE html><html lang="en"><head><script async src="https://www.googletagmanager.com/gtag/js?id=G-FDHPT87BGP"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-FDHPT87BGP');</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="{kind}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">
<link rel="icon" href="{prefix}/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="{prefix}/favicon.svg"><link rel="apple-touch-icon" href="{prefix}/apple-touch-icon.png"><link rel="stylesheet" href="{prefix}/style.css"><style>body{{font-family:-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}</style>{extra}</head><body>
<header><div class="in"><div><a class="logo" href="{prefix}/en/">Kitten Paw <span>Tutorials</span></a><p class="tag">{e(TAG)}</p></div><nav><a href="{prefix}/en/">English guides</a><a href="{prefix}/">日本語</a></nav></div></header>
<main>{body}</main>
<footer><div class="in"><p>{e(DISC)}</p><p><a href="{prefix}/privacy/">Privacy policy (Japanese)</a></p><p>© 2026 {e(SITE)}</p></div></footer></body></html>"""

def md(src):
    out = []; lst = None; n = 0
    def close():
        nonlocal lst
        if lst: out.append(f"</{lst}>"); lst = None
    for line in src.strip().split("\n"):
        line = line.rstrip()
        if line.startswith("## "): close(); n += 1; out.append(f'<h2 id="s{n}">{e(line[3:])}</h2>')
        elif line.startswith("- "):
            if lst != "ul": close(); out.append("<ul>"); lst = "ul"
            out.append(f"<li>{e(line[2:])}</li>")
        elif len(line) > 2 and line[0].isdigit() and line[1:3] == ". ":
            if lst != "ol": close(); out.append("<ol>"); lst = "ol"
            out.append(f"<li>{e(line[3:])}</li>")
        elif line: close(); out.append(f"<p>{e(line)}</p>")
    close(); return "\n".join(out)

PAL = [("#0b1a14", "#aaff3c"), ("#101a33", "#5ad1ff"), ("#1f1030", "#ff7ad9"), ("#2a160a", "#ffb547"), ("#0c2230", "#46f0c8")]
def hero_svg(p):
    s = int(hashlib.md5(p["slug"].encode()).hexdigest(), 16); bg, acc = PAL[s % len(PAL)]
    words = p["title"].split(" (")[0].split(); lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 > 20: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur); lines = lines[:3]
    rings = "".join(f'<circle cx="{980 - (s >> i) % 80}" cy="{300 + (s >> (i + 3)) % 60}" r="{120 + i * 55}" fill="none" stroke="{acc}" stroke-opacity="{.35 - i * .07:.2f}" stroke-width="3"/>' for i in range(5))
    txt = "".join(f'<text x="80" y="{230 + i * 86}" font-family="{FONT}" font-weight="bold" font-size="70" fill="#ffffff">{e(l)}</text>' for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="{bg}"/>{rings}
<text x="80" y="130" font-family="{FONT}" font-weight="bold" font-size="34" fill="{acc}">{e(p["cat"].upper())} GUIDE</text>{txt}
<rect x="80" y="520" width="320" height="8" rx="4" fill="{acc}"/><text x="1120" y="590" text-anchor="end" font-family="{FONT}" font-weight="bold" font-size="26" fill="#ffffff" opacity=".8">Kitten Paw Tutorials</text></svg>'''

def build(OUT, BASE, PREFIX, write, render, avatar, AUTHOR):
    posts = sorted(EN_POSTS, key=lambda p: p["date"], reverse=True)
    bio = "Runs Kitten Paw Tutorials and the Top5tech channel. Bilingual in English and Japanese, based in Tokyo for 16+ years. Every menu path here is checked against the official support pages before publishing."
    d = os.path.join(OUT, "img", "en"); os.makedirs(d, exist_ok=True)
    def card(p):
        return f'<a class="card" href="{PREFIX}/en/{p["slug"]}/"><img class="thumb" src="{PREFIX}/img/en/{p["slug"]}.webp" alt="" width="1200" height="630" loading="lazy"><span class="cat">{e(p["cat"])}</span><span class="date">{p["date"]}</span><h2>{e(p["title"])}</h2><p>{e(p["desc"])}</p></a>'
    lm = {}
    for p in posts:
        sv = hero_svg(p); render(sv, os.path.join(d, p["slug"] + ".webp")); render(sv, os.path.join(d, p["slug"] + ".jpg"), 85)
        path = f"/en/{p['slug']}/"; upd = p.get("updated", p["date"]); himg = f"{BASE}/img/en/{p['slug']}.jpg"; v = p.get("yt"); long = bool(p.get("long"))
        ylink = (f"https://www.youtube.com/watch?v={v}" if long else f"https://www.youtube.com/shorts/{v}") if v else ""
        ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "inLanguage": "en", "headline": p["title"], "image": [himg], "datePublished": p["date"], "dateModified": upd,
                         "description": p["desc"], "author": {"@type": "Person", "name": AUTHOR, "description": bio}, "publisher": {"@type": "Organization", "name": SITE, "url": BASE + "/en/"}})
        vid = vld = ""
        if v:
            vid = ('<p class="vidcue">▶ Prefer to watch? ' + ("The fix takes under a minute." if long else "See all 5 in under a minute.") + '</p>') + f'<div class="vid"{"" if long else " style=" + chr(34) + "aspect-ratio:9/16;max-width:270px;margin:12px auto 18px" + chr(34)}><iframe src="https://www.youtube.com/embed/{v}" title="{e(p["title"])}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
            vld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "VideoObject", "name": p["title"], "description": p["desc"], "thumbnailUrl": [f"https://i.ytimg.com/vi/{v}/hqdefault.jpg"],
                  "uploadDate": p["date"] + "T00:00:00+09:00", "embedUrl": f"https://www.youtube.com/embed/{v}", "contentUrl": ylink}) + "</script>"
        hs = [l[3:] for l in p["body"].strip().split("\n") if l.startswith("## ")]
        toc = '<nav class="toc"><b>In this guide</b><ol>' + "".join(f'<li><a href="#s{i}">{e(h)}</a></li>' for i, h in enumerate(hs, 1)) + "</ol></nav>" if len(hs) >= 4 else ""
        items = "".join(f'<div class="item"><div><div class="n">{e(n)}</div><div class="s">{e(note)}</div></div><a class="btn" href="{e(u)}" rel="nofollow sponsored noopener" target="_blank">View on Amazon</a></div>' for n, u, note in p["items"])
        rel = [q for q in posts if q["slug"] != p["slug"]][:3]
        relh = ('<div class="related"><h2>More guides</h2>' + "".join(f'<a class="card" href="{PREFIX}/en/{q["slug"]}/"><span class="cat">{e(q["cat"])}</span><h2>{e(q["title"])}</h2></a>' for q in rel) + "</div>") if rel else ""
        updl = f" ・ Updated {upd}" if upd != p["date"] else ""
        body = f"""<article><p class="crumb"><a href="{PREFIX}/en/">English guides</a> › {e(p["cat"])}</p>
<span class="cat">{e(p["cat"])}</span><h1>{e(p["title"])}</h1>
<div class="byline">{avatar(28)}<span>By {AUTHOR} ・ Published {p["date"]}{updl}</span></div>
{vid or f'<img class="hero" src="{PREFIX}/img/en/{p["slug"]}.webp" alt="{e(p["title"])}" width="1200" height="630">'}
<p class="disc">{e(DISC)}</p><div class="summary"><b>Quick answer: </b>{e(p["summary"])}</div>
{toc}
{md(p["body"])}
<p>Menus can differ slightly between iPhone models and iOS versions. If a setting is missing, check Apple Support for your model.</p>
<h2>Gear that helps</h2><div class="items">{items}</div>
{('<a class="yt" href="' + ylink + '" rel="noopener" target="_blank">▶ ' + ("Watch on YouTube and comment" if long else "Watch the Short and comment") + '</a>') if ylink else ""}
<div class="author">{avatar(56)}<div><b>Written by {AUTHOR}</b><p>{e(bio)}</p></div></div>
{relh}</article>"""
        write(path, page(BASE, PREFIX, f'{p["title"]} | {SITE}', p["desc"], body, path, "article", f'<script type="application/ld+json">{ld}</script>{vld}', himg))
        lm[path] = upd
    intro = f'<h1 style="font-size:24px;margin:0 0 6px">English guides</h1><p>Step-by-step guides to the hidden settings shown in our Top5tech Shorts, with the exact menu path for every tip.</p><p class="disc">{e(DISC)}</p>'
    write("/en/", page(BASE, PREFIX, f"English guides | {SITE}", TAG, intro + "".join(card(p) for p in posts), "/en/"))
    lm["/en/"] = max(lm.values()) if lm else "2026-12-05"
    return lm
