# English section (/en/) for the Top5tech guides and the English fix guides. Called from gen.py after the Japanese site is built.
# Uses the shared style.css and page shell (theme.py), English chrome, and amazon.com links (tag kittenpaw23-20).
# Topic pages live at /en/topics/<slug>/ (see HUBS in seo.py).
import os, hashlib, re
from posts_en import EN_POSTS
import theme, seo
from theme import e, ld, avatar
SITE = theme.SITE
TAG = "Tech fixes and hidden phone settings, explained step by step"
DISC = "This page contains affiliate links. As an Amazon Associate I earn from qualifying purchases."
FONT = "DejaVu Sans"
YT = "https://www.youtube.com/channel/UCmqBViCbHVO3VVQsvNC_8jw"
BIO = "Runs Kitten Paw Tutorials and the Top5tech channel. Bilingual in English and Japanese, based in Tokyo for 16+ years. Every menu path here is checked against the official support pages before publishing."
NOTE = {
    "iphone": "Menus can differ slightly between iPhone models and iOS versions. If a setting is missing, check Apple Support for your model.",
    "apple-gear": "Menus can differ slightly between models and software versions. If a setting is missing, check Apple Support for your model.",
    "android": "Menu names differ between Android versions and phone makers. If a setting is missing, search for its name in the Settings app.",
    "windows-pc": "Menu names can change slightly with Windows and app updates. If an option is missing, search for its name in Settings or check the official support page.",
    "pc-gaming": "Menu names can change slightly with Windows, launcher and game updates. If an option is missing, check the official support page for the game or launcher.",
    "more": "Menu names can change with software updates. If an option is missing, check the official support page.",
}
PAL = [("#0b1a14", "#aaff3c"), ("#101a33", "#5ad1ff"), ("#1f1030", "#ff7ad9"), ("#2a160a", "#ffb547"), ("#0c2230", "#46f0c8")]

def wrap(text, width):
    lines, cur = [], ""
    for w in text.split():
        if cur and len(cur) + len(w) + 1 > width: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: lines.append(cur)
    return lines

def hero_svg(p):
    """Header / social image. The headline is the part of the title before the colon (or the question),
    sized so it is never cut mid-phrase; the rest of the title goes underneath in small type."""
    s = int(hashlib.md5(p["slug"].encode()).hexdigest(), 16); bg, acc = PAL[s % len(PAL)]
    t = p["title"]; main, sub = t, ""
    if ": " in t and len(t.split(": ")[0]) >= 12: main, sub = t.split(": ", 1)
    elif "? " in t: main, sub = t.split("? ", 1); main += "?"
    size, step, lines = 70, 86, wrap(main, 20)
    if len(lines) > 3: size, step, lines = 56, 70, wrap(main, 26)
    if len(lines) > 4: lines = lines[:4]; lines[3] = lines[3].rstrip(",;:") + "…"
    y0 = 232 if len(lines) <= 3 else 222
    txt = "".join(f'<text x="80" y="{y0 + i * step}" font-family="{FONT}" font-weight="bold" font-size="{size}" fill="#ffffff">{e(l)}</text>' for i, l in enumerate(lines))
    by = y0 + (len(lines) - 1) * step + 44
    subl = wrap(sub, 52); cap = 1 if len(lines) >= 4 else 2
    if len(subl) > cap: subl = subl[:cap]; subl[-1] = subl[-1].rstrip(",;:") + "…"
    subt = "".join(f'<text x="80" y="{by + 58 + i * 40}" font-family="{FONT}" font-size="29" fill="#ffffff" opacity=".82">{e(l)}</text>' for i, l in enumerate(subl))
    rings = "".join(f'<circle cx="{1010 - (s >> i) % 60}" cy="{120 + (s >> (i + 3)) % 50}" r="{70 + i * 48}" fill="none" stroke="{acc}" stroke-opacity="{.32 - i * .06:.2f}" stroke-width="3"/>' for i in range(5))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630"><rect width="1200" height="630" fill="{bg}"/>{rings}
<text x="80" y="130" font-family="{FONT}" font-weight="bold" font-size="34" fill="{acc}">{e(p["cat"].upper())} GUIDE</text>{txt}
<rect x="80" y="{by}" width="320" height="8" rx="4" fill="{acc}"/>{subt}<text x="1120" y="596" text-anchor="end" font-family="{FONT}" font-weight="bold" font-size="26" fill="#ffffff" opacity=".8">Kitten Paw Tutorials</text></svg>'''

def build(OUT, BASE, PREFIX, write, imgs, AUTHOR, JA_SLUGS, ORG):
    posts = sorted(EN_POSTS, key=lambda p: p["date"], reverse=True)
    hub = lambda p: seo.hub_of(p["cat"])
    hubs = [h for h in seo.HUBS if any(hub(p) == h[0] for p in posts)]
    d = os.path.join(OUT, "img", "en"); os.makedirs(d, exist_ok=True)
    foot = f'<p>{e(DISC)}</p><p><a href="{PREFIX}/en/about/">About</a> ・ <a href="{PREFIX}/en/privacy/">Privacy policy</a> ・ <a href="{PREFIX}/en/all/">All guides</a> ・ <a href="{YT}" rel="noopener">YouTube channel</a> ・ <a href="{PREFIX}/" lang="ja" hreflang="ja">日本語</a></p>'
    def rail(cur=None):
        return [("Latest", f"{PREFIX}/en/", cur == "home")] + [(h[1], f"{PREFIX}/en/topics/{h[0]}/", cur == h[0]) for h in hubs]
    def page(title, desc, body, path, cur=None, **kw):
        return theme.page(lang="en", base=BASE, prefix=PREFIX, title=title, desc=desc, body=body, path=path, rail=rail(cur), footer=foot, **kw)
    def card(p, tag="h2", lead=False, eager=False):
        return theme.card(p, f'{PREFIX}/en/{p["slug"]}/', f'{PREFIX}/img/en/{p["slug"]}{"" if lead else "-s"}.webp', tag, lead, eager)
    def crumbs_ld(items):
        return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items, 1)]})
    def brand(t): return f"{t} | {SITE}" if len(t) + len(SITE) + 3 <= 60 else t
    lm = {}
    for p in posts:
        sv = hero_svg(p); big = os.path.join(d, p["slug"] + ".webp")
        imgs.render(sv, big); imgs.render(sv, os.path.join(d, p["slug"] + ".jpg"), 85); imgs.small(big, os.path.join(d, p["slug"] + "-s.webp"))
        path = f"/en/{p['slug']}/"; upd = p.get("updated", p["date"]); himg = f"{BASE}/img/en/{p['slug']}.jpg"; v = p.get("yt"); long = bool(p.get("long"))
        h = seo.HUB[hub(p)]; hpath = f"/en/topics/{h[0]}/"
        ylink = (f"https://www.youtube.com/watch?v={v}" if long else f"https://www.youtube.com/shorts/{v}") if v else ""
        art = ld({"@context": "https://schema.org", "@type": "BlogPosting", "inLanguage": "en", "headline": p["title"], "image": [himg], "datePublished": p["date"] + "T00:00:00+09:00", "dateModified": upd + "T00:00:00+09:00",
                  "description": p["desc"], "mainEntityOfPage": BASE + path, "articleSection": p["cat"],
                  "author": {"@type": "Person", "name": AUTHOR, "url": BASE + "/en/about/", "description": BIO}, "publisher": ORG})
        vid = vld = ""
        if v:
            m = re.match(r"(\d+) ", p["title"])
            cue = "The fix takes under a minute." if long else (f"See all {m.group(1)} in under a minute." if m else "See them all in under a minute." if re.search(r"trick|feature|setting", p["title"], re.I) else "Watch the fix in under a minute.")
            vid = f'<p class="vidcue">▶ Prefer to watch? {cue}</p><div class="vid"><iframe src="https://www.youtube.com/embed/{v}" title="{e(p["title"])}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
            vld = ld({"@context": "https://schema.org", "@type": "VideoObject", "name": p["title"], "description": p["desc"], "thumbnailUrl": [f"https://i.ytimg.com/vi/{v}/hqdefault.jpg"],
                      "uploadDate": p["date"] + "T00:00:00+09:00", "embedUrl": f"https://www.youtube.com/embed/{v}", "contentUrl": ylink})
        items = "".join(f'<div class="item"><div><div class="n">{e(n)}</div><div class="s">{e(note)}</div></div><a class="btn" href="{e(u)}" rel="nofollow sponsored noopener" target="_blank">View on Amazon</a></div>' for n, u, note in p["items"])
        rel = theme.pick_related(p, posts, 4, hub)
        relh = ('<div class="related"><h2>More guides like this</h2><div class="grid">' + "".join(card(q, "h3") for q in rel) + "</div></div>") if rel else ""
        updl = f' ・ Updated <time datetime="{upd}">{upd}</time>' if upd != p["date"] else ""
        pair = p["slug"] in JA_SLUGS
        alts = [("en", BASE + path), ("ja", f'{BASE}/posts/{p["slug"]}/')] if pair else None
        altline = f'<p class="alt">🌐 <a href="{PREFIX}/posts/{p["slug"]}/" lang="ja" hreflang="ja">この記事を日本語で読む</a></p>' if pair else ""
        summary = f'<p class="disc">{e(DISC)}</p><div class="summary">{"" if p["summary"].lower().startswith("quick") else "<b>Quick answer: </b>"}{e(p["summary"])}</div>'
        toc = theme.toc(p["body"], "In this guide")
        if v and not long: top = f'<div class="top2"><div class="tv">{vid}</div>{summary}{toc}</div>'      # vertical Short: beside the answer on wide screens, first on phones
        elif v: top = vid + summary + toc
        else: top = f'<img class="hero" src="{PREFIX}/img/en/{p["slug"]}.webp" alt="{e(p["title"])}" width="1200" height="630" fetchpriority="high">' + summary + toc
        body = f"""<article><p class="crumb"><a href="{PREFIX}/en/">English guides</a> › <a href="{PREFIX}{hpath}">{e(h[1])}</a></p>
<a class="cat" href="{PREFIX}{hpath}">{e(p["cat"])}</a><h1>{e(p["title"])}</h1>
<div class="byline">{avatar(28)}<span>By <a href="{PREFIX}/en/about/">{AUTHOR}</a> ・ Published <time datetime="{p["date"]}">{p["date"]}</time>{updl}</span></div>
{top}
{theme.md(p["body"])}
<p>{e(NOTE[h[0]])}</p>
<h2>Gear that helps</h2><div class="items">{items}</div>
{('<a class="yt" href="' + ylink + '" rel="noopener" target="_blank">▶ ' + ("Watch on YouTube and comment" if long else "Watch the Short and comment") + '</a>') if ylink else ""}
{altline}
<div class="author">{avatar(56)}<div><b>Written by {AUTHOR}</b><p>{e(BIO)}</p></div></div>
{relh}</article>"""
        head = art + crumbs_ld([("English guides", "/en/"), (h[1], hpath), (p["title"], path)]) + vld + theme.faq_ld(p["body"])
        write(path, page(theme.title_tag(p, "en", seo.SEO_TITLES), theme.trim(p["desc"], 158, "en"), body, path, h[0], kind="article", extra=head, image=himg,
                         alts=alts, pub=p["date"], mod=upd, video=bool(v), narrow=True))
        lm[path] = upd
    latest = max(lm.values()) if lm else "2026-12-05"

    # /en/ index
    find, nores = theme.finder("Search guides, e.g. AirPod or Steam", "No guide matches that yet. Try another word, or pick a topic above.")
    chips = '<ul class="chips">' + "".join(f'<li><a href="{PREFIX}/en/topics/{h[0]}/">{e(h[1])} <span>{sum(1 for p in posts if hub(p) == h[0])}</span></a></li>' for h in hubs) + "</ul>"
    intro = f"""<div class="intro"><h1>Tech fixes and hidden settings, step by step</h1><p>Fixes for common phone, PC and game errors, plus the hidden settings shown in our Top5tech Shorts. Every guide gives the exact menu path, so you can follow along without pausing a video.</p>
<p class="disc">{e(DISC)}</p></div>{find}{chips}
<h2 class="sec">Latest guides<a href="{PREFIX}/en/all/">All {len(posts)} guides ›</a></h2><div class="grid">{"".join(card(p, "h2", i == 0, i == 0) for i, p in enumerate(posts[:60]))}</div>{nores}"""
    home_ld = ld({"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE + "/en/", "inLanguage": "en", "description": TAG, "publisher": ORG})
    write("/en/", page(f"{SITE}: Tech Fixes and Hidden Phone Settings", "Step-by-step fixes for phone, PC and game errors, and the hidden settings most people never open. Every guide gives the exact menu path.", intro, "/en/", "home",
                       extra=home_ld, alts=[("en", BASE + "/en/"), ("ja", BASE + "/"), ("x-default", BASE + "/")]))
    lm["/en/"] = latest

    # topic pages
    for h in hubs:
        ps = [p for p in posts if hub(p) == h[0]]; hpath = f"/en/topics/{h[0]}/"
        cats = sorted({p["cat"] for p in ps}); covers = f" Covers: {', '.join(cats)}." if len(cats) > 1 else ""
        body = f'<div class="intro"><p class="crumb"><a href="{PREFIX}/en/">English guides</a> › {e(h[1])}</p><h1>{e(h[2])}</h1><p>{e(h[3])}{e(covers)} ({len(ps)} guide{"" if len(ps) == 1 else "s"})</p></div><div class="grid">{"".join(card(p, "h2", False, i < 2) for i, p in enumerate(ps))}</div>'
        lst = ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": h[2], "url": BASE + hpath, "inLanguage": "en", "mainEntity": {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i, "url": f'{BASE}/en/{p["slug"]}/', "name": p["title"]} for i, p in enumerate(ps, 1)]}})
        write(hpath, page(brand(h[2]), h[3], body, hpath, h[0], extra=crumbs_ld([("English guides", "/en/"), (h[1], hpath)]) + lst))
        lm[hpath] = max(p.get("updated", p["date"]) for p in ps)

    # all guides, by topic
    allb = f'<div class="intro"><p class="crumb"><a href="{PREFIX}/en/">English guides</a> › All guides</p><h1>All guides</h1><p>Every English guide on the site ({len(posts)}), grouped by topic, newest first.</p></div>'
    for h in hubs:
        ps = [p for p in posts if hub(p) == h[0]]
        allb += f'<h2 class="sec">{e(h[1])}<a href="{PREFIX}/en/topics/{h[0]}/">Open topic ›</a></h2><ul class="alist">' + "".join(f'<li><a href="{PREFIX}/en/{p["slug"]}/"><span>{e(p["title"])}</span><time datetime="{p["date"]}">{p["date"]}</time></a></li>' for p in ps) + "</ul>"
    write("/en/all/", page(brand("All guides"), "Every English guide on Kitten Paw Tutorials, grouped by topic: " + ", ".join(h[1] for h in hubs) + ".", allb, "/en/all/",
                           extra=crumbs_ld([("English guides", "/en/"), ("All guides", "/en/all/")])))
    lm["/en/all/"] = latest

    about = f"""<article><h1>About Kitten Paw Tutorials</h1><p>Kitten Paw Tutorials explains how to fix common errors on phones, PCs and game consoles, and how to use the hidden settings most people never open. The guides go with our YouTube videos, the Top5tech Shorts and the Kitten Paw Tutorials fix videos, so you can read the steps instead of pausing a video.</p>
<h2>Who writes it</h2><div class="author" style="margin-top:0">{avatar(64)}<div><b>{AUTHOR}</b><p>{e(BIO)}</p></div></div>
<h2>How the guides are made</h2><p>Guides are written from the makers' official support information, and every menu path is checked against the official support page before publishing. Software changes, so a menu can move after a guide goes up. If something looks different on your device, check the official support page for your model.</p>
<h2>Affiliate links</h2><p>{e(DISC)} Product links appear after the guide, never before the answer.</p>
<h2>Our other project</h2><p>We also run <a href="https://englishjobsjapan.com/">English Jobs Japan</a>, a free board of non-teaching jobs in Japan you can do in English, with the Japanese level each job needs.</p>
<h2>Contact</h2><p>For questions or corrections, leave a comment on the <a href="{YT}" rel="noopener">YouTube channel</a>.</p></article>"""
    write("/en/about/", page(brand("About"), "Who runs Kitten Paw Tutorials and how the guides are written and checked.", about, "/en/about/", narrow=True,
                             extra=ld({"@context": "https://schema.org", "@type": "AboutPage", "url": BASE + "/en/about/", "inLanguage": "en", "mainEntity": ORG}),
                             alts=[("en", BASE + "/en/about/"), ("ja", BASE + "/about/")]))
    privacy = f"""<article><h1>Privacy policy</h1><h2>Advertising</h2><p>This site takes part in affiliate programs, including the Amazon Associates Program. It may also use third-party advertising services such as Google AdSense in the future. Advertising providers may use cookies to show ads based on your interests.</p>
<p>As an Amazon Associate I earn from qualifying purchases.</p><h2>Analytics</h2><p>This site uses Google Analytics to see which pages are useful and to improve the site. It collects data with cookies and does not include information that identifies you personally.</p>
<h2>Disclaimer</h2><p>We work to keep the information on this site accurate, but we cannot guarantee that it is correct or safe in every case. We are not responsible for any loss or damage caused by using the information on this site.</p>
<h2>Contact</h2><p>For questions, leave a comment on the <a href="{YT}" rel="noopener">YouTube channel</a>.</p><p>Established 26 November 2026. English version added 11 December 2026.</p></article>"""
    write("/en/privacy/", page(brand("Privacy policy"), "Privacy policy for Kitten Paw Tutorials: advertising, analytics and contact.", privacy, "/en/privacy/", narrow=True,
                               alts=[("en", BASE + "/en/privacy/"), ("ja", BASE + "/privacy/")]))
    lm["/en/about/"] = "2026-12-11"; lm["/en/privacy/"] = "2026-12-11"
    write("/en/feed.xml", theme.atom(BASE, "/en/feed.xml", SITE + " (English)", [(f'{BASE}/en/{p["slug"]}/', p["title"], p["desc"], p.get("updated", p["date"])) for p in posts[:30]], "en"))
    return lm
