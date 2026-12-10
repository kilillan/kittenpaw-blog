import os, html, json, shutil, sys
from posts import POSTS
SITE = "Kitten Paw Tutorials"
TAGLINE = "ゲーム・ガジェットのエラーと使い方を、わかりやすく解説"
BASE = os.environ.get("BASE", "https://kittenpawtutorials.com")
PREFIX = os.environ.get("PREFIX", "")
YT = "https://www.youtube.com/channel/UCmqBViCbHVO3VVQsvNC_8jw"
OUT = "site"
CATS = ["GTA6", "PS5", "Switch", "iPhone", "LINE", "Ray-Ban Meta", "Windows"]
CSLUG = {"GTA6": "gta6", "PS5": "ps5", "Switch": "switch", "iPhone": "iphone", "LINE": "line", "Ray-Ban Meta": "rayban-meta", "Windows": "windows"}
DISCLOSE = "※本記事には広告（アフィリエイトリンク）が含まれます"
AMZNOTE = "Amazonのアソシエイトとして、Kitten Paw Tutorialsは適格販売により収入を得ています。"
e = html.escape

CSS = """*{box-sizing:border-box}body{margin:0;font-family:"Hiragino Sans","Noto Sans JP","Yu Gothic",sans-serif;background:#f4f0e9;color:#181716;line-height:1.85}
a{color:#9a6b2f}header{background:#181716;color:#fff}header .in,main,footer .in{max-width:860px;margin:0 auto;padding:0 20px}
header .in{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px;padding:18px 20px}
header a.logo{color:#fff;text-decoration:none;font-weight:800;font-size:22px;letter-spacing:.02em}header a.logo span{color:#b88a48}
nav a{color:#ddd;text-decoration:none;margin-left:14px;font-size:14px}nav a:hover{color:#b88a48}
.tag{font-size:13px;color:#bbb;margin:0}main{padding-top:28px;padding-bottom:40px}
.card{display:block;background:#fff;border:1px solid #d6cec2;border-radius:16px;padding:20px 22px;margin:0 0 16px;text-decoration:none;color:#181716;transition:transform .15s}
.card:hover{transform:translateY(-2px);border-color:#b88a48}.card h2{font-size:19px;margin:6px 0 6px;line-height:1.5}.card p{margin:0;color:#6e665c;font-size:14px}
.cat{display:inline-block;font-size:12px;font-weight:700;background:#181716;color:#fff;border-radius:20px;padding:2px 12px}.date{font-size:12px;color:#8a8275;margin-left:8px}
article{background:#fff;border:1px solid #d6cec2;border-radius:18px;padding:28px 30px}article h1{font-size:26px;line-height:1.5;margin:10px 0 8px}
article h2{font-size:20px;border-left:6px solid #b88a48;padding-left:12px;margin:34px 0 10px}.disc{font-size:13px;color:#8a8275;margin:0 0 14px}
.summary{background:#faf6ee;border:1px solid #e6dccb;border-radius:14px;padding:16px 18px;margin:16px 0}.summary b{color:#9a6b2f}
.items{display:grid;gap:12px;margin:18px 0}.item{display:flex;justify-content:space-between;align-items:center;gap:12px;border:1px solid #d6cec2;border-radius:14px;padding:14px 16px;background:#fffdf9}
.item .n{font-weight:700}.item .s{font-size:13px;color:#8a8275}.btn{flex-shrink:0;background:#ff9900;color:#181716;font-weight:800;text-decoration:none;border-radius:24px;padding:9px 18px;font-size:14px}
.vid{position:relative;aspect-ratio:16/9;margin:18px 0;border-radius:14px;overflow:hidden;background:#000}.vid iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vidcue{margin:14px 0 -8px;font-weight:800;color:#9a6b2f;font-size:15px}.vidcue+.vid{margin-top:12px}
.yt{display:inline-block;margin-top:24px;background:#e2403a;color:#fff;text-decoration:none;font-weight:800;border-radius:24px;padding:10px 20px}
footer{background:#181716;color:#aaa;font-size:13px;padding:24px 0;margin-top:30px}footer a{color:#ddd}
.hero{display:block;width:100%;height:auto;border-radius:14px;margin:14px 0 6px;aspect-ratio:1200/630}
.thumb{display:block;width:100%;height:auto;border-radius:10px;margin:0 0 12px;aspect-ratio:1200/630}
figure{margin:18px 0}figure img{display:block;width:100%;height:auto;border-radius:12px;border:1px solid #e6dccb}figcaption{font-size:12px;color:#8a8275;margin-top:6px;text-align:center}
.crumb{font-size:12px;color:#8a8275;margin:0 0 10px}.crumb a{color:#8a8275}
.byline{display:flex;align-items:center;gap:10px;font-size:13px;color:#6e665c;margin:6px 0 4px}.byline svg{flex-shrink:0}
.toc{background:#fcfaf6;border:1px dashed #d6cec2;border-radius:12px;padding:12px 18px;margin:16px 0;font-size:14px}.toc b{font-size:13px;color:#8a8275}.toc ol{margin:6px 0 0}
.tested{background:#eef6ee;border:1px solid #cfe3cf;border-radius:12px;padding:12px 16px;margin:16px 0;font-size:14px}
.author svg{flex-shrink:0}.author{display:flex;gap:16px;align-items:flex-start;background:#faf6ee;border:1px solid #e6dccb;border-radius:14px;padding:16px 18px;margin:28px 0 0}.author p{margin:4px 0 0;font-size:14px;color:#4a443d}
.related{margin-top:30px}.related h2{font-size:18px}.related .card{padding:14px 16px}.related .card h2{font-size:16px;border:0;padding:0;margin:4px 0 0}
ol,ul{padding-left:1.4em}li{margin:4px 0}@media(max-width:600px){article{padding:20px 18px}article h1{font-size:22px}.item{flex-direction:column;align-items:flex-start}}"""

def page(title, desc, body, path, canonical_type="website", extra_head="", image=None):
    url = BASE + path
    img = image or BASE + "/img/og-default.jpg"
    nav = "".join(f'<a href="{PREFIX}/category/{CSLUG[c]}/">{e(c)}</a>' for c in CATS)
    return f"""<!DOCTYPE html><html lang="ja"><head><script async src="https://www.googletagmanager.com/gtag/js?id=G-FDHPT87BGP"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-FDHPT87BGP');</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="{canonical_type}"><meta property="og:url" content="{url}"><meta property="og:image" content="{img}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">
<link rel="icon" href="{PREFIX}/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="{PREFIX}/favicon.svg"><link rel="apple-touch-icon" href="{PREFIX}/apple-touch-icon.png"><link rel="stylesheet" href="{PREFIX}/style.css">{extra_head}</head><body>
<header><div class="in"><div><a class="logo" href="{PREFIX}/">Kitten Paw <span>Tutorials</span></a><p class="tag">{e(TAGLINE)}</p></div><nav>{nav}</nav></div></header>
<main>{body}</main>
<footer><div class="in"><p>{e(AMZNOTE)}</p><p><a href="{PREFIX}/about/">このサイトについて</a> ・ <a href="{PREFIX}/privacy/">プライバシーポリシー</a> ・ <a href="{YT}" rel="noopener">YouTubeチャンネル</a> ・ <a href="{PREFIX}/en/">English</a></p><p>© 2026 {e(SITE)}</p></div></footer></body></html>"""

def md(src, fig="", at=0):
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
                close()
                k += 1
                if fig and k == at: out.append(fig)
                out.append("<ol>"); lst = "ol"
            out.append(f"<li>{e(line[3:])}</li>")
        elif line: close(); out.append(f"<p>{e(line)}</p>")
    close(); return "\n".join(out)

def items_html(items):
    rows = "".join(f'<div class="item"><div><div class="n">{e(n)}</div><div class="s">{e(note)}</div></div><a class="btn" href="{e(u)}" rel="nofollow sponsored noopener" target="_blank">Amazonで見る</a></div>' for n, u, note in items)
    return f'<h2>おすすめアイテム</h2><div class="items">{rows}</div>'

def card(p, thumb=True):
    t = f'<img class="thumb" src="{PREFIX}/img/{p["slug"]}.webp" alt="" width="1200" height="630" loading="lazy">' if thumb else ""
    return f'<a class="card" href="{PREFIX}/posts/{p["slug"]}/">{t}<span class="cat">{e(p["cat"])}</span><span class="date">{p["date"]}</span><h2>{e(p["title"])}</h2><p>{e(p["desc"])}</p></a>'

def write(path, content):
    fp = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith((".xml", ".txt", ".css")) else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True); open(fp, "w").write(content)

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
posts = sorted(POSTS, key=lambda p: p["date"], reverse=True)
write("/style.css", CSS); open(os.path.join(OUT, ".nojekyll"), "w").write("")
import shutil, glob
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "*")): shutil.copy(f, OUT)
import imgs, hashlib
IMG = imgs.build(posts, OUT)
imgs.render(imgs.hero_svg({"slug": "home", "cat": "PS5", "title": SITE, "desc": TAGLINE, "body": ""}).replace(">PS5<", ">GAME &amp; TECH<"), os.path.join(OUT, "img", "og-default.jpg"), 85)
AUTHOR = "Kitten Paw"
AUTHOR_BIO = "Kitten Paw Tutorials 運営。東京在住16年以上、日本語と英語のバイリンガル（JLPT N1）。ゲーム機・PC・ガジェットのトラブルを、日本語と英語の両方の情報で調べて、わかりやすく解説しています。"
CAT = '''<svg width="{s}" height="{s}" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="32" fill="#181716"/><path d="M14 22 L18 8 L28 18 Z M50 22 L46 8 L36 18 Z" fill="#fff"/><ellipse cx="32" cy="36" rx="20" ry="17" fill="#fff"/><circle cx="25" cy="34" r="2.6" fill="#181716"/><circle cx="39" cy="34" r="2.6" fill="#181716"/><path d="M29 41 Q32 44 35 41" stroke="#181716" stroke-width="1.8" fill="none"/><path d="M30.5 38 h3 l-1.5 1.6z" fill="#b88a48"/></svg>'''
def avatar(s): return CAT.replace("{s}", str(s))
SUMLABEL = ["結論", "先に答え", "まずはここから"]
def toc(body):
    hs = [l[3:] for l in body.strip().split("\n") if l.startswith("## ")]
    if len(hs) < 4: return ""
    return '<nav class="toc"><b>この記事の内容</b><ol>' + "".join(f'<li><a href="#s{i}">{e(h)}</a></li>' for i, h in enumerate(hs, 1)) + "</ol></nav>"
def steps_fig(p):
    st = IMG[p["slug"]]["steps"]
    if not st: return ""
    head, steps, _ = st
    alt = "図解：" + (head or "手順") + "：" + " → ".join(steps)
    return f'<figure><img src="{PREFIX}/img/{p["slug"]}-steps.webp" alt="{e(alt)}" width="1200" loading="lazy"><figcaption>図解：{e(head or "手順")}</figcaption></figure>'
def related(p):
    rs = [q for q in posts if q["cat"] == p["cat"] and q["slug"] != p["slug"]]
    rs = (rs + [q for q in posts if q["cat"] != p["cat"]])[:3]
    if not rs: return ""
    return '<div class="related"><h2>あわせて読みたい</h2>' + "".join(card(q, False) for q in rs) + "</div>"
from videos import VIDEOS
def video_html(p):
    v = VIDEOS.get(p["slug"])
    if not v: return ""
    return f'<div class="vid"><iframe src="https://www.youtube.com/embed/{v}" title="{e(p["title"])}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'
for p in posts:
    path = f"/posts/{p['slug']}/"
    v = VIDEOS.get(p["slug"]); ylink = f"https://www.youtube.com/watch?v={v}" if v else YT
    upd = p.get("updated", p["date"]); himg = f'{BASE}/img/{p["slug"]}.jpg'
    ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "image": [himg], "datePublished": p["date"], "dateModified": upd, "description": p["desc"],
                     "author": {"@type": "Person", "name": AUTHOR, "url": BASE + "/about/", "description": AUTHOR_BIO},
                     "publisher": {"@type": "Organization", "name": SITE, "url": BASE + "/"}}, ensure_ascii=False)
    crumbs = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "ホーム", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": p["cat"], "item": f'{BASE}/category/{CSLUG[p["cat"]]}/'},
        {"@type": "ListItem", "position": 3, "name": p["title"], "item": BASE + path}]}, ensure_ascii=False)
    vld = ""
    if v:
        vld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "VideoObject", "name": p["title"], "description": p["desc"],
            "thumbnailUrl": [f"https://i.ytimg.com/vi/{v}/hqdefault.jpg"], "uploadDate": p["date"] + "T00:00:00+09:00",
            "embedUrl": f"https://www.youtube.com/embed/{v}", "contentUrl": ylink}, ensure_ascii=False) + "</script>"
    sl = SUMLABEL[int(hashlib.md5(p["slug"].encode()).hexdigest(), 16) % 3]
    updline = f' ・ 更新：{upd}' if upd != p["date"] else ""
    tested = f'<div class="tested"><b>✔ 実際に試しました：</b>{e(p["tested"])}</div>' if p.get("tested") else ""
    body = f"""<article><p class="crumb"><a href="{PREFIX}/">ホーム</a> › <a href="{PREFIX}/category/{CSLUG[p["cat"]]}/">{e(p["cat"])}</a></p>
<span class="cat">{e(p["cat"])}</span><h1>{e(p["title"])}</h1>
<div class="byline">{avatar(28)}<span>書いた人：<a href="{PREFIX}/about/">{AUTHOR}</a> ・ 公開：{p["date"]}{updline}</span></div>
{('<p class="vidcue">▶ 動画なら1分以内で解決できます</p>' + video_html(p)) if v else f'<img class="hero" src="{PREFIX}/img/{p["slug"]}.webp" alt="{e(p["title"])}" width="1200" height="630">'}
<p class="disc">{e(DISCLOSE)}</p><div class="summary"><b>{sl}：</b>{e(p["summary"])}</div>
{tested}
{toc(p["body"])}
{steps_fig(p) if (IMG[p["slug"]]["steps"] or (0, 0, 0))[2] == -1 else ""}
{md(p["body"], steps_fig(p), (IMG[p["slug"]]["steps"] or (0, 0, 0))[2])}
{items_html(p["items"])}
<p>直らない場合や、どの方法で直ったかは、YouTubeのコメント欄で教えてください。</p>
<a class="yt" href="{ylink}" rel="noopener" target="_blank">▶ YouTubeで見る・コメントする</a>
<div class="author">{avatar(56)}<div><b>この記事を書いた人：{AUTHOR}</b><p>{e(AUTHOR_BIO)}</p></div></div>
{related(p)}</article>"""
    write(path, page(f'{p["title"]} | {SITE}', p["desc"], body, path, "article", f'<script type="application/ld+json">{ld}</script><script type="application/ld+json">{crumbs}</script>{vld}', himg))
write("/", page(f"{SITE} | {TAGLINE}", TAGLINE + "。GTA6、PS5、Ray-Ban Meta、Windowsのトラブル解決ガイド。", f'<h1 style="font-size:24px;margin:0 0 6px">ゲーム・ガジェットのエラー解決ガイド</h1><p>PS5やGTA6のエラーコード、Windowsの更新エラー、Ray-Ban Metaの不具合などを、手順つきで解説しています。各記事はYouTube動画とあわせて確認できます。</p><p class="disc">{e(DISCLOSE)}</p>' + "".join(card(p) for p in posts), "/"))
for c in CATS:
    ps = [p for p in posts if p["cat"] == c]
    write(f"/category/{CSLUG[c]}/", page(f"{c}の記事一覧 | {SITE}", f"{c}のエラーや使い方の解説記事一覧。", f"<h1>{e(c)}</h1><p>{e(c)}のエラーや使い方の解説記事一覧です（{len(ps)}件）。</p>" + "".join(card(p) for p in ps), f"/category/{CSLUG[c]}/"))
about = f"""<article><h1>このサイトについて</h1><p>Kitten Paw Tutorialsは、ゲーム機・PC・ガジェットのエラーや使い方を、わかりやすく解説するサイトです。YouTubeチャンネル「Kitten Paw Tutorials」と連動して、動画の内容を記事でも確認できるようにしています。</p>
<h2>運営者</h2><div class="author">{avatar(64)}<div><b>{AUTHOR}</b><p>{e(AUTHOR_BIO)}</p></div></div>
<h2>記事の作り方</h2><p>記事の内容は、各メーカーの公式サポート情報などをもとに作成していますが、最新の状況と異なる場合があります。お使いの機器の公式サポートもあわせてご確認ください。</p><p>{e(AMZNOTE)}</p></article>"""
write("/about/", page(f"このサイトについて | {SITE}", "Kitten Paw Tutorialsについて", about, "/about/"))
privacy = f"""<article><h1>プライバシーポリシー</h1><h2>広告について</h2><p>当サイトは、Amazonアソシエイト・プログラムなどのアフィリエイトプログラムに参加しています。また、今後Google AdSenseなどの第三者配信の広告サービスを利用する場合があります。広告配信事業者は、ユーザーの興味に応じた広告を表示するためにCookieを使用することがあります。</p>
<p>{e(AMZNOTE)}</p><h2>アクセス解析について</h2><p>当サイトでは、サイトの改善のためにアクセス解析ツールを利用する場合があります。これらのツールはCookieを使用してデータを収集しますが、個人を特定する情報は含まれません。</p>
<h2>免責事項</h2><p>当サイトの情報はできるかぎり正確に提供するよう努めていますが、内容の正確性や安全性を保証するものではありません。当サイトの情報を利用したことによる損害について、一切の責任を負いかねます。</p>
<h2>お問い合わせ</h2><p>お問い合わせは、<a href="{YT}">YouTubeチャンネル</a>のコメント欄からお願いします。</p><p>制定日：2026年11月26日</p></article>"""
write("/privacy/", page(f"プライバシーポリシー | {SITE}", "Kitten Paw Tutorialsのプライバシーポリシー", privacy, "/privacy/"))
latest = max(p.get("updated", p["date"]) for p in posts)
lm = {"/": latest, "/about/": latest, "/privacy/": "2026-11-26"}
for c in CATS: lm[f"/category/{CSLUG[c]}/"] = max([p.get("updated", p["date"]) for p in posts if p["cat"] == c] or [latest])
for p in posts: lm[f"/posts/{p['slug']}/"] = p.get("updated", p["date"])
import gen_en
lm.update(gen_en.build(OUT, BASE, PREFIX, write, imgs.render, avatar, AUTHOR))
urls = list(lm)
write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{lm[u]}</lastmod></url>" for u in urls) + "</urlset>")
write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print("pages", len(urls))
