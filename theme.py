# Shared look and SEO helpers for the Japanese site (gen.py) and the English section (gen_en.py).
# Added 2026-12-11. Nothing here holds post content: it builds the page shell, the tags in <head>,
# structured data, the card lists and the related-post picks.
import html, json, re, hashlib

e = html.escape
SITE = "Kitten Paw Tutorials"
GA = "G-FDHPT87BGP"

CSS = """:root{--ink:#181716;--bg:#f4f0e9;--line:#d9d1c4;--soft:#faf6ee;--softline:#e8dfcf;--gold:#b88a48;--link:#855a1f;--mute:#6b6359;--faint:#857d70}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-padding-top:16px}
body{margin:0;font-family:"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Yu Gothic",Meiryo,sans-serif;background:var(--bg);color:var(--ink);line-height:1.85;font-size:16px}
html[lang=en] body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.7;font-size:17px}
a{color:var(--link)}img{max-width:100%}
.in,main{max-width:920px;margin:0 auto;padding:0 20px}main.narrow{max-width:800px}
main{padding-top:26px;padding-bottom:44px}
header.top{background:var(--ink);color:#fff}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 20px 12px}
a.logo{display:inline-flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800;font-size:20px;letter-spacing:.01em;white-space:nowrap;line-height:1.2}
a.logo b{color:var(--gold);font-weight:800}a.logo svg{flex:none}
.lang{color:#fff;text-decoration:none;font-size:13px;font-weight:700;border:1px solid #57514a;border-radius:999px;padding:5px 13px;white-space:nowrap;line-height:1.5}
.lang:hover{border-color:var(--gold);color:var(--gold)}
.rail{display:flex;gap:8px;overflow-x:auto;padding:0 20px 14px;scrollbar-width:none}.rail::-webkit-scrollbar{display:none}
.rail a{flex:none;color:#ece7df;text-decoration:none;font-size:13.5px;font-weight:700;background:#2b2927;border-radius:999px;padding:5px 14px;white-space:nowrap;line-height:1.6}
.rail a:hover,.rail a[aria-current]{background:var(--gold);color:var(--ink)}
.intro h1{font-size:26px;line-height:1.45;margin:0 0 8px}html[lang=en] .intro h1{font-size:30px;line-height:1.2;letter-spacing:-.01em}
.intro p{margin:0 0 10px;color:#3b3631}
.disc{font-size:12.5px;color:var(--faint);margin:0 0 14px}
.find{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:0 14px;margin:16px 0 6px}
.find svg{flex:none;color:var(--faint)}.find input{flex:1;min-width:0;border:0;outline:0;background:none;font:inherit;font-size:16px;padding:12px 0;color:var(--ink)}
.find:focus-within{border-color:var(--gold);box-shadow:0 0 0 3px rgba(184,138,72,.22)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 4px;padding:0;list-style:none}.chips li{margin:0}
.chips a{display:inline-flex;gap:6px;align-items:baseline;background:#fff;border:1px solid var(--line);border-radius:999px;padding:4px 13px;text-decoration:none;color:var(--ink);font-size:14px;font-weight:700}
.chips a span{font-weight:500;color:var(--faint);font-size:12.5px}.chips a:hover{border-color:var(--gold)}
h2.sec{font-size:19px;margin:28px 0 12px;display:flex;justify-content:space-between;align-items:baseline;gap:12px}h2.sec a{font-size:13.5px;font-weight:700;text-decoration:none;white-space:nowrap}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.card{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:16px;overflow:hidden;text-decoration:none;color:var(--ink);transition:border-color .15s,transform .15s}
.card:hover{border-color:var(--gold);transform:translateY(-2px)}.card[hidden]{display:none}
.thumb{display:block;width:100%;height:auto;aspect-ratio:1200/630;background:#e9e2d6}
.cb{padding:14px 16px 16px;min-width:0}
.card h2,.card h3{font-size:16.5px;line-height:1.5;margin:8px 0 6px;border:0;padding:0}
.card p{margin:0;color:var(--mute);font-size:13.5px;line-height:1.65;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.card.lead{grid-column:1/-1;flex-direction:row}.card.lead .thumb{width:52%;flex:none;align-self:center}
.card.lead .cb{padding:18px 22px;align-self:center}.card.lead h2{font-size:21px;line-height:1.4}.card.lead p{-webkit-line-clamp:3;font-size:14.5px}
.cat{display:inline-block;font-size:12px;font-weight:700;background:var(--ink);color:#fff;border-radius:20px;padding:2px 11px;line-height:1.6;text-decoration:none}
.date{font-size:12px;color:var(--faint);margin-left:8px}
.nores{background:#fff;border:1px dashed var(--line);border-radius:14px;padding:18px;color:var(--mute);font-size:14.5px}
.alist{list-style:none;padding:0;margin:0 0 8px;background:#fff;border:1px solid var(--line);border-radius:14px}
.alist li{margin:0;border-top:1px solid var(--softline)}.alist li:first-child{border-top:0}
.alist a{display:flex;justify-content:space-between;gap:14px;padding:11px 16px;text-decoration:none;color:var(--ink);font-weight:600;font-size:15px;line-height:1.5}.alist a:hover{color:var(--link)}
.alist time{flex:none;font-weight:400;font-size:12px;color:var(--faint);padding-top:3px}
article{background:#fff;border:1px solid var(--line);border-radius:18px;padding:28px 32px}
article h1{font-size:27px;line-height:1.45;margin:10px 0 8px}html[lang=en] article h1{font-size:30px;line-height:1.25;letter-spacing:-.01em}
article h2{font-size:21px;line-height:1.45;border-left:6px solid var(--gold);padding-left:12px;margin:38px 0 12px}
article p{margin:12px 0}
.crumb{font-size:12.5px;color:var(--faint);margin:0 0 10px}.crumb a{color:var(--faint)}
.byline{display:flex;align-items:center;gap:10px;font-size:13px;color:var(--mute);margin:6px 0 4px}.byline svg{flex:none}
.summary{background:var(--soft);border:1px solid var(--softline);border-left:6px solid var(--gold);border-radius:14px;padding:16px 18px;margin:16px 0}.summary b{color:var(--link)}
.vid{position:relative;aspect-ratio:16/9;margin:18px 0;border-radius:14px;overflow:hidden;background:#000}.vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vidcue{margin:14px 0 -8px;font-weight:800;color:var(--link);font-size:15px}.vidcue+.vid{margin-top:12px}
.top2{display:grid;grid-template-columns:minmax(0,1fr) 250px;gap:0 28px;align-items:start}.top2>*{grid-column:1}
.top2 .tv{grid-column:2;grid-row:1/span 4}.top2 .tv .vidcue{margin:16px 0 0;font-size:14px;line-height:1.5}.top2 .tv .vid{aspect-ratio:9/16;margin:10px 0 0}
.hero{display:block;width:100%;height:auto;border-radius:14px;margin:14px 0 6px;aspect-ratio:1200/630}
figure{margin:18px 0}figure img{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--softline)}figcaption{font-size:12px;color:var(--faint);margin-top:6px;text-align:center}
.toc{background:#fcfaf6;border:1px dashed var(--line);border-radius:12px;padding:12px 18px;margin:16px 0;font-size:14.5px}.toc b{font-size:13px;color:var(--faint)}
.tested{background:#eef6ee;border:1px solid #cfe3cf;border-radius:12px;padding:12px 16px;margin:16px 0;font-size:14px}
article ul{padding-left:1.3em}article li{margin:5px 0}
article ol{list-style:none;counter-reset:st;padding:0;margin:14px 0}
article ol>li{counter-increment:st;position:relative;padding:10px 14px 10px 52px;margin:8px 0;background:var(--soft);border:1px solid var(--softline);border-radius:12px}
article ol>li::before{content:counter(st);position:absolute;left:13px;top:11px;width:27px;height:27px;border-radius:50%;background:var(--ink);color:#fff;font-weight:800;font-size:14px;display:grid;place-items:center;line-height:1}
.toc ol{list-style:decimal;counter-reset:none;padding-left:1.4em;margin:6px 0 0}.toc ol>li{background:none;border:0;border-radius:0;padding:0;margin:4px 0}.toc ol>li::before{content:none}
h3.q{font-size:16.5px;line-height:1.55;margin:22px 0 4px;display:flex;gap:10px;align-items:flex-start}
h3.q span{flex:none;width:24px;height:24px;border-radius:7px;background:var(--gold);color:#fff;font-size:13px;display:grid;place-items:center;margin-top:1px;line-height:1}
p.a{margin:4px 0 0 34px;color:#3b3631}
.items{display:grid;gap:12px;margin:18px 0}.item{display:flex;justify-content:space-between;align-items:center;gap:12px;border:1px solid var(--line);border-radius:14px;padding:14px 16px;background:#fffdf9}
.item .n{font-weight:700}.item .s{font-size:13px;color:var(--faint)}.btn{flex-shrink:0;background:#ff9900;color:var(--ink);font-weight:800;text-decoration:none;border-radius:24px;padding:9px 18px;font-size:14px}
.yt{display:inline-block;margin-top:24px;background:#d93a34;color:#fff;text-decoration:none;font-weight:800;border-radius:24px;padding:10px 20px}
.alt{font-size:14px;margin:18px 0 0}
.author svg{flex-shrink:0}.author{display:flex;gap:16px;align-items:flex-start;background:var(--soft);border:1px solid var(--softline);border-radius:14px;padding:16px 18px;margin:28px 0 0}.author p{margin:4px 0 0;font-size:14px;color:#4a443d}
.related{margin-top:34px}.related>h2{font-size:18px;border:0;padding:0;margin:0 0 12px}
footer{background:var(--ink);color:#aaa49b;font-size:13px;padding:26px 0;margin-top:30px}footer a{color:#e3ded6}footer p{margin:6px 0}
@media(max-width:700px){
.bar{padding:12px 16px 10px}.rail{padding:0 16px 12px}a.logo{font-size:18px}.in,main{padding-left:16px;padding-right:16px}main{padding-top:20px}
.intro h1{font-size:23px}html[lang=en] .intro h1{font-size:25px}
.grid{grid-template-columns:1fr;gap:12px}
.card{flex-direction:row;align-items:flex-start}.card .thumb{width:128px;flex:none;border-radius:9px;margin:13px 0 13px 13px}
.card .cb{padding:11px 14px 12px 12px}.card h2,.card h3{font-size:15px;line-height:1.45;margin:5px 0 0}.card p{display:none}
.card.lead{flex-direction:column;align-items:stretch}.card.lead .thumb{width:100%;margin:0;border-radius:0}.card.lead .cb{padding:14px 16px 16px;align-self:stretch}
.card.lead h2{font-size:18px;margin:8px 0 6px}.card.lead p{display:-webkit-box;font-size:13.5px;-webkit-line-clamp:2}
article{padding:20px 18px;border-radius:16px}article h1{font-size:22px}html[lang=en] article h1{font-size:25px}article h2{font-size:19px;margin-top:32px}
.top2{display:block}.top2 .tv .vidcue{margin:14px 0 0;font-size:15px}.top2 .tv .vid{max-width:270px;margin:12px auto 18px}
.item{flex-direction:column;align-items:flex-start}.alist a{flex-direction:column;gap:0}
}
@media(max-width:360px){a.logo{font-size:16px;gap:8px}a.logo svg{width:26px;height:26px}.lang{padding:4px 10px;font-size:12px}.bar{gap:8px}}"""
CSSV = hashlib.md5(CSS.encode()).hexdigest()[:8]

CAT = '''<svg width="{s}" height="{s}" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="32" fill="#181716"/><path d="M14 22 L18 8 L28 18 Z M50 22 L46 8 L36 18 Z" fill="#fff"/><ellipse cx="32" cy="36" rx="20" ry="17" fill="#fff"/><circle cx="25" cy="34" r="2.6" fill="#181716"/><circle cx="39" cy="34" r="2.6" fill="#181716"/><path d="M29 41 Q32 44 35 41" stroke="#181716" stroke-width="1.8" fill="none"/><path d="M30.5 38 h3 l-1.5 1.6z" fill="#b88a48"/></svg>'''
def avatar(s): return CAT.replace("{s}", str(s))

SEARCH_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
# Filters the cards on a list page as you type. Cards carry their searchable text in data-s.
SEARCH_JS = """<script>(function(){var q=document.getElementById("q");if(!q)return;var cs=[].slice.call(document.querySelectorAll("[data-s]")),n0=document.getElementById("nores");q.addEventListener("input",function(){var v=q.value.trim().toLowerCase(),n=0;cs.forEach(function(c){var ok=!v||c.getAttribute("data-s").indexOf(v)>=0;c.hidden=!ok;if(ok)n++});if(n0)n0.hidden=n>0})})()</script>"""

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"

def trim(text, n, lang):
    """Meta description: cut at a sentence end when the text is longer than search results show."""
    text = " ".join(text.split())
    if len(text) <= n: return text
    cut = text[:n]
    if lang == "ja":
        i = cut.rfind("。")
        return cut[:i + 1] if i >= n * 0.5 else cut[:n - 1].rstrip("、・ ") + "…"
    i = max(cut.rfind(". "), cut.rfind("? "), cut.rfind("! "))
    if i >= n * 0.5: return cut[:i + 1]
    return cut[:cut.rfind(" ")].rstrip(",;:") + "…"

def title_tag(p, lang, table=None):
    """<title>: a short search title when one is set (post field seo_title, or the table in seo.py),
    with the site name added only when it still fits in what Google shows."""
    t = p.get("seo_title") or (table or {}).get(p["slug"]) or p["title"]
    if lang == "en" and len(t) > 62 and ": " in t and len(t.split(": ")[0]) >= 22: t = t.split(": ")[0]
    full = f"{t} | {SITE}"
    return full if len(full) <= (60 if lang == "en" else 34) else t

def faq_pairs(body):
    """[(question, answer)] from the 'Q. ... / A. ...' lines that posts use in their FAQ section."""
    out, q, a = [], None, []
    for line in body.strip().split("\n"):
        line = line.rstrip()
        if line.startswith("Q. "):
            if q and a: out.append((q, " ".join(a)))
            q, a = line[3:].strip(), []
        elif q is not None and line.startswith("A. "): a.append(line[3:].strip())
        elif q is not None and a and line and not line.startswith(("## ", "- ")) and not (line[0].isdigit() and line[1:3] == ". "): a.append(line.strip())
        elif line.startswith("## "):
            if q and a: out.append((q, " ".join(a)))
            q, a = None, []
    if q and a: out.append((q, " ".join(a)))
    return out

def faq_ld(body):
    qa = faq_pairs(body)
    if len(qa) < 2: return ""
    return ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})

def md(src, fig="", at=0):
    """Post body to HTML. Supports ## headings, - lists, 1. steps, plain paragraphs and Q./A. pairs.
    fig is placed just before the numbered list number `at` (used for the step diagram)."""
    out = []; lst = None; n = 0; k = -1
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
            if lst != "ol":
                close(); k += 1
                if fig and k == at: out.append(fig)
                out.append("<ol>"); lst = "ol"
            out.append(f"<li>{e(line[3:])}</li>")
        elif line.startswith("Q. "): close(); out.append(f'<h3 class="q"><span aria-hidden="true">Q</span>{e(line[3:])}</h3>')
        elif line.startswith("A. "): close(); out.append(f'<p class="a">{e(line[3:])}</p>')
        elif line: close(); out.append(f"<p>{e(line)}</p>")
    close(); return "\n".join(out)

def toc(body, label):
    hs = [l[3:] for l in body.strip().split("\n") if l.startswith("## ")]
    if len(hs) < 4: return ""
    return f'<nav class="toc" aria-label="{e(label)}"><b>{e(label)}</b><ol>' + "".join(f'<li><a href="#s{i}">{e(h)}</a></li>' for i, h in enumerate(hs, 1)) + "</ol></nav>"

STOP = set("the a an and or to of in on for with your you that this when how fix fixes not is are it its from into before after most them they what why will can more than then tricks trick settings setting hidden exact steps guide working".split())
def tokens(p):
    t = (p["title"] + " " + p.get("cat", "")).lower()
    ws = set(w for w in re.findall(r"[a-z0-9][a-z0-9\-]{2,}", t) if w not in STOP)
    ws |= set(re.findall(r"[ァ-ヺー]{3,}", p["title"]))     # katakana words
    ws |= set(re.findall(r"[一-鿿]{2,}", p["title"]))           # kanji runs
    return ws

def pick_related(p, posts, n=4, group=lambda q: q["cat"]):
    """Related posts by topic: same category first, then shared words in the title, newest as the tie-break."""
    tp = tokens(p); gp = group(p); scored = []
    for q in posts:
        if q["slug"] == p["slug"]: continue
        s = (3 if q["cat"] == p["cat"] else 0) + (2 if group(q) == gp else 0) + len(tp & tokens(q))
        scored.append((s, q["date"], q))
    scored.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [q for _, _, q in scored[:n]]

def card(p, href, img, tag="h2", lead=False, eager=False):
    s = e((p["title"] + " " + p["cat"] + " " + p["desc"]).lower())
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<a class="card{" lead" if lead else ""}" href="{href}" data-s="{s}"><img class="thumb" src="{img}" alt="" width="{1200 if lead else 480}" height="{630 if lead else 252}" {load}>'
            f'<div class="cb"><span class="cat">{e(p["cat"])}</span><time class="date" datetime="{p["date"]}">{p["date"]}</time><{tag}>{e(p["title"])}</{tag}><p>{e(p["desc"])}</p></div></a>')

def finder(placeholder, none_text):
    return (f'<label class="find">{SEARCH_ICON}<input id="q" type="search" placeholder="{e(placeholder)}" aria-label="{e(placeholder)}" autocomplete="off"></label>',
            f'<p class="nores" id="nores" hidden>{e(none_text)}</p>' + SEARCH_JS)

def atom(base, path, title, entries, lang):
    """Atom feed. entries: [(url, title, summary, YYYY-MM-DD)]"""
    upd = max(d for *_, d in entries) if entries else "2026-12-01"
    items = "".join(f'<entry><title>{e(t)}</title><link href="{u}"/><id>{u}</id><updated>{d}T00:00:00+09:00</updated><summary>{e(s)}</summary></entry>' for u, t, s, d in entries)
    return (f'<?xml version="1.0" encoding="UTF-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{lang}"><title>{e(title)}</title><link href="{base}{path}" rel="self"/>'
            f'<link href="{base}{"/en/" if lang == "en" else "/"}"/><id>{base}{path}</id><updated>{upd}T00:00:00+09:00</updated><author><name>Kitten Paw</name></author>{items}</feed>')

def page(*, lang, base, prefix, title, desc, body, path, rail, kind="website", image=None, extra="", alts=None,
         pub=None, mod=None, video=False, noindex=False, narrow=False, footer=""):
    """Full HTML page. rail: [(label, href, is_current)] shown as the scrolling row under the logo."""
    url = base + path; img = image or base + "/img/og-default.jpg"; en = lang == "en"
    home = f"{prefix}/en/" if en else f"{prefix}/"
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in (alts or []))
    art = (f'<meta property="article:published_time" content="{pub}T00:00:00+09:00">' if pub else "") + (f'<meta property="article:modified_time" content="{mod}T00:00:00+09:00">' if mod else "")
    pre = '<link rel="preconnect" href="https://www.youtube.com"><link rel="preconnect" href="https://i.ytimg.com">' if video else ""
    feed = f'<link rel="alternate" type="application/atom+xml" title="{SITE}{" (English)" if en else ""}" href="{prefix}{"/en" if en else ""}/feed.xml">'
    nav = "".join(f'<a href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if cur else ""}>{e(l)}</a>' for l, h, cur in rail)
    other = f'<a class="lang" href="{prefix}/" lang="ja" hreflang="ja">日本語</a>' if en else f'<a class="lang" href="{prefix}/en/" lang="en" hreflang="en">English</a>'
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta name="robots" content="{robots}">{alt}
<meta property="og:site_name" content="{SITE}"><meta property="og:locale" content="{"en_US" if en else "ja_JP"}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="{kind}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}">{art}<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">
<meta name="theme-color" content="#181716"><link rel="icon" href="{prefix}/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="{prefix}/favicon.svg"><link rel="apple-touch-icon" href="{prefix}/apple-touch-icon.png">{feed}{pre}<link rel="stylesheet" href="{prefix}/style.css?v={CSSV}">{extra}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA}');</script><script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "a7c87b2556b1414b90cc079fb9795fc8"}}'></script></head><body>
<header class="top"><div class="in" style="padding:0"><div class="bar"><a class="logo" href="{home}">{avatar(30)}<span>Kitten Paw <b>Tutorials</b></span></a>{other}</div><nav class="rail" aria-label="{"Topics" if en else "カテゴリ"}">{nav}</nav></div></header>
<main{' class="narrow"' if narrow else ""}>{body}</main>
<footer><div class="in">{footer}<p>© 2026 {SITE}</p></div></footer><script>/* Anonymous visit counter (no cookies, nothing personal): one note per visit with the landing page and where the visitor came from, plus clicks on outside links such as YouTube. */(function(){{var U="https://englishjobsjapan.com/api/click";function send(o){{o.site="kp";var b=JSON.stringify(o);try{{if(navigator.sendBeacon&&navigator.sendBeacon(U,new Blob([b],{{type:"text/plain"}})))return}}catch(x){{}}try{{fetch(U,{{method:"POST",mode:"no-cors",body:b,keepalive:true}})}}catch(x){{}}}}try{{if(sessionStorage.getItem("kp-src")===null){{var q=new URLSearchParams(location.search),tag=(q.get("ref")||q.get("utm_source")||"").toLowerCase().replace(/[^a-z0-9_-]/g,"").slice(0,30),rh="";try{{if(document.referrer){{var r=new URL(document.referrer);if(r.hostname!==location.hostname)rh=r.hostname.replace(/^www\\./,"")}}}}catch(x){{}}var src=tag?"tag:"+tag:rh?"site:"+rh:"direct";sessionStorage.setItem("kp-src",src);var first=null;try{{first=localStorage.getItem("kp-first");if(!first)localStorage.setItem("kp-first",new Date().toISOString().slice(0,10))}}catch(x){{}}send({{visit:1,src:src,page:location.pathname,ret:first?1:0}})}}}}catch(x){{}}document.addEventListener("click",function(e){{var a=e.target.closest&&e.target.closest("a[href^='http']");if(!a)return;try{{var h=new URL(a.href).hostname.replace(/^www\\./,"");if(h&&h!==location.hostname)send({{host:h,page:location.pathname,src:sessionStorage.getItem("kp-src")||""}})}}catch(x){{}}}},true)}})();</script></body></html>"""
