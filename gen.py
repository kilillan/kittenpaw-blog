import os, html, json, shutil, sys, glob, hashlib
from posts import POSTS
from videos import VIDEOS
import theme, seo
from theme import e, ld, avatar
SITE = theme.SITE
TAGLINE = "ゲーム・ガジェットのエラーと使い方を、わかりやすく解説"
BASE = os.environ.get("BASE", "https://kittenpawtutorials.com")
PREFIX = os.environ.get("PREFIX", "")
YT = "https://www.youtube.com/channel/UCmqBViCbHVO3VVQsvNC_8jw"
OUT = "site"
CATS = ["GTA6", "PS5", "Switch", "iPhone", "LINE", "Ray-Ban Meta", "Windows"]
CSLUG = {"GTA6": "gta6", "PS5": "ps5", "Switch": "switch", "iPhone": "iphone", "LINE": "line", "Ray-Ban Meta": "rayban-meta", "Windows": "windows"}
DISCLOSE = "※本記事には広告（アフィリエイトリンク）が含まれます"
AMZNOTE = "Amazonのアソシエイトとして、Kitten Paw Tutorialsは適格販売により収入を得ています。"
AUTHOR = "Kitten Paw"
AUTHOR_BIO = "Kitten Paw Tutorials 運営。東京在住16年以上、日本語と英語のバイリンガル（JLPT N1）。ゲーム機・PC・ガジェットのトラブルを、日本語と英語の両方の情報で調べて、わかりやすく解説しています。"
SUMLABEL = ["結論", "先に答え", "まずはここから"]
HOME_MAX = 60   # トップページに並べる記事数の上限。全記事は /all/ に載る。
ORG = {"@type": "Organization", "name": SITE, "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/apple-touch-icon.png", "width": 180, "height": 180}, "sameAs": [YT]}
FOOT = f'<p>{e(AMZNOTE)}</p><p><a href="{PREFIX}/about/">このサイトについて</a> ・ <a href="{PREFIX}/privacy/">プライバシーポリシー</a> ・ <a href="{PREFIX}/all/">すべての記事</a> ・ <a href="{YT}" rel="noopener">YouTubeチャンネル</a> ・ <a href="{PREFIX}/en/" lang="en" hreflang="en">English</a></p>'

def rail(cur=None):
    return [("新着", f"{PREFIX}/", cur == "home")] + [(c, f"{PREFIX}/category/{CSLUG[c]}/", cur == c) for c in CATS]

def page(title, desc, body, path, cur=None, **kw):
    return theme.page(lang="ja", base=BASE, prefix=PREFIX, title=title, desc=desc, body=body, path=path, rail=rail(cur), footer=FOOT, **kw)

def items_html(items):
    rows = "".join(f'<div class="item"><div><div class="n">{e(n)}</div><div class="s">{e(note)}</div></div><a class="btn" href="{e(u)}" rel="nofollow sponsored noopener" target="_blank">Amazonで見る</a></div>' for n, u, note in items)
    return f'<h2>おすすめアイテム</h2><div class="items">{rows}</div>'

def card(p, tag="h2", lead=False, eager=False):
    return theme.card(p, f'{PREFIX}/posts/{p["slug"]}/', f'{PREFIX}/img/{p["slug"]}{"" if lead else "-s"}.webp', tag, lead, eager)

def write(path, content):
    fp = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith((".xml", ".txt", ".css", ".html")) else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True); open(fp, "w").write(content)

def crumbs_ld(items):
    return ld({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items, 1)]})

def list_ld(name, path, ps):
    return ld({"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "url": BASE + path, "inLanguage": "ja", "mainEntity": {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": f'{BASE}/posts/{p["slug"]}/', "name": p["title"]} for i, p in enumerate(ps, 1)]}})

if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
posts = sorted(POSTS, key=lambda p: p["date"], reverse=True)
write("/style.css", theme.CSS); open(os.path.join(OUT, ".nojekyll"), "w").write("")
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "*")): shutil.copy(f, OUT)
import imgs
IMG = imgs.build(posts, OUT)
imgs.render(imgs.hero_svg({"slug": "home", "cat": "PS5", "title": SITE, "desc": TAGLINE, "body": ""}).replace(">PS5<", ">GAME &amp; TECH<"), os.path.join(OUT, "img", "og-default.jpg"), 85)
from posts_en import EN_POSTS
EN_SLUGS = {p["slug"] for p in EN_POSTS}; JA_SLUGS = {p["slug"] for p in posts}

def steps_fig(p):
    st = IMG[p["slug"]]["steps"]
    if not st: return ""
    head, steps, _ = st
    alt = "図解：" + (head or "手順") + "：" + " → ".join(steps)
    return f'<figure><img src="{PREFIX}/img/{p["slug"]}-steps.webp" alt="{e(alt)}" width="1200" loading="lazy" decoding="async"><figcaption>図解：{e(head or "手順")}</figcaption></figure>'
def related(p):
    rs = theme.pick_related(p, posts, 4)
    if not rs: return ""
    return '<div class="related"><h2>あわせて読みたい</h2><div class="grid">' + "".join(card(q, "h3") for q in rs) + "</div></div>"
def video_html(p):
    v = VIDEOS.get(p["slug"])
    if not v: return ""
    return f'<div class="vid"><iframe src="https://www.youtube.com/embed/{v}" title="{e(p["title"])}" loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div>'

for p in posts:
    path = f"/posts/{p['slug']}/"; cpath = f'/category/{CSLUG[p["cat"]]}/'
    v = VIDEOS.get(p["slug"]); ylink = f"https://www.youtube.com/watch?v={v}" if v else YT
    upd = p.get("updated", p["date"]); himg = f'{BASE}/img/{p["slug"]}.jpg'
    art = ld({"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "image": [himg], "datePublished": p["date"] + "T00:00:00+09:00", "dateModified": upd + "T00:00:00+09:00",
              "description": p["desc"], "inLanguage": "ja", "mainEntityOfPage": BASE + path, "articleSection": p["cat"],
              "author": {"@type": "Person", "name": AUTHOR, "url": BASE + "/about/", "description": AUTHOR_BIO}, "publisher": ORG})
    vld = ""
    if v:
        vld = ld({"@context": "https://schema.org", "@type": "VideoObject", "name": p["title"], "description": p["desc"],
                  "thumbnailUrl": [f"https://i.ytimg.com/vi/{v}/hqdefault.jpg"], "uploadDate": p["date"] + "T00:00:00+09:00",
                  "embedUrl": f"https://www.youtube.com/embed/{v}", "contentUrl": ylink})
    sl = SUMLABEL[int(hashlib.md5(p["slug"].encode()).hexdigest(), 16) % 3]
    updline = f' ・ 更新：<time datetime="{upd}">{upd}</time>' if upd != p["date"] else ""
    tested = f'<div class="tested"><b>✔ 実際に試しました：</b>{e(p["tested"])}</div>' if p.get("tested") else ""
    pair = p["slug"] in EN_SLUGS
    alts = [("ja", BASE + path), ("en", f'{BASE}/en/{p["slug"]}/')] if pair else None
    altline = f'<p class="alt">🌐 <a href="{PREFIX}/en/{p["slug"]}/" lang="en" hreflang="en">Read this guide in English</a></p>' if pair else ""
    body = f"""<article><p class="crumb"><a href="{PREFIX}/">ホーム</a> › <a href="{PREFIX}{cpath}">{e(p["cat"])}</a></p>
<a class="cat" href="{PREFIX}{cpath}">{e(p["cat"])}</a><h1>{e(p["title"])}</h1>
<div class="byline">{avatar(28)}<span>書いた人：<a href="{PREFIX}/about/">{AUTHOR}</a> ・ 公開：<time datetime="{p["date"]}">{p["date"]}</time>{updline}</span></div>
{('<p class="vidcue">▶ 動画なら1分以内で解決できます</p>' + video_html(p)) if v else f'<img class="hero" src="{PREFIX}/img/{p["slug"]}.webp" alt="{e(p["title"])}" width="1200" height="630" fetchpriority="high">'}
<p class="disc">{e(DISCLOSE)}</p><div class="summary"><b>{sl}：</b>{e(p["summary"])}</div>
{tested}
{theme.toc(p["body"], "この記事の内容")}
{steps_fig(p) if (IMG[p["slug"]]["steps"] or (0, 0, 0))[2] == -1 else ""}
{theme.md(p["body"], steps_fig(p), (IMG[p["slug"]]["steps"] or (0, 0, 0))[2])}
{items_html(p["items"])}
<p>直らない場合や、どの方法で直ったかは、YouTubeのコメント欄で教えてください。</p>
<a class="yt" href="{ylink}" rel="noopener" target="_blank">▶ YouTubeで見る・コメントする</a>
{altline}
<div class="author">{avatar(56)}<div><b>この記事を書いた人：{AUTHOR}</b><p>{e(AUTHOR_BIO)}</p></div></div>
{related(p)}</article>"""
    head = art + crumbs_ld([("ホーム", "/"), (p["cat"], cpath), (p["title"], path)]) + vld + theme.faq_ld(p["body"])
    write(path, page(theme.title_tag(p, "ja"), theme.trim(p["desc"], 120, "ja"), body, path, p["cat"], kind="article", extra=head, image=himg,
                     alts=alts, pub=p["date"], mod=upd, video=bool(v), narrow=True))

# トップページ
find, nores = theme.finder("エラーコード・キーワードで探す", "この言葉に合う記事は見つかりませんでした。別の言葉か、上のカテゴリから探してみてください。")
chips = '<ul class="chips">' + "".join(f'<li><a href="{PREFIX}/category/{CSLUG[c]}/">{e(c)} <span>{sum(1 for p in posts if p["cat"] == c)}</span></a></li>' for c in CATS if any(p["cat"] == c for p in posts)) + "</ul>"
shown = posts[:HOME_MAX]
home = f"""<div class="intro"><h1>ゲーム・ガジェットのエラー解決ガイド</h1><p>{"、".join(CATS[:-1])}、{CATS[-1]}のエラーコードや不具合を、手順つきで解説しています。各記事はYouTube動画とあわせて確認できます。</p>
<p class="disc">{e(DISCLOSE)}</p></div>{find}{chips}
<h2 class="sec">新着記事<a href="{PREFIX}/all/">すべての記事（{len(posts)}件） ›</a></h2><div class="grid">{"".join(card(p, "h2", i == 0, i == 0) for i, p in enumerate(shown))}</div>{nores}"""
home_ld = ld({"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "url": BASE + "/", "inLanguage": "ja", "description": TAGLINE, "publisher": ORG}) + ld(dict({"@context": "https://schema.org"}, **ORG))
write("/", page(f"{SITE} | {TAGLINE}", f'{TAGLINE}。{"、".join(CATS)}のトラブル解決ガイド。', home, "/", "home", extra=home_ld,
                alts=[("ja", BASE + "/"), ("en", BASE + "/en/"), ("x-default", BASE + "/")]))

# カテゴリページ
for c in CATS:
    ps = [p for p in posts if p["cat"] == c]; cpath = f"/category/{CSLUG[c]}/"; t, intro = seo.cat_meta(c)
    full = f"{t} | {SITE}"
    body = f'<div class="intro"><p class="crumb"><a href="{PREFIX}/">ホーム</a> › {e(c)}</p><h1>{e(t)}</h1><p>{e(intro)}（{len(ps)}件）</p></div><div class="grid">{"".join(card(p, "h2", False, i < 2) for i, p in enumerate(ps))}</div>'
    write(cpath, page(full if len(full) <= 40 else t, intro, body, cpath, c, extra=crumbs_ld([("ホーム", "/"), (c, cpath)]) + list_ld(t, cpath, ps)))

# すべての記事（カテゴリ別の一覧）
allb = f'<div class="intro"><p class="crumb"><a href="{PREFIX}/">ホーム</a> › すべての記事</p><h1>すべての記事</h1><p>これまでに公開した{len(posts)}件の記事を、カテゴリごとに新しい順で並べています。</p></div>'
for c in CATS:
    ps = [p for p in posts if p["cat"] == c]
    if ps: allb += f'<h2 class="sec">{e(c)}<a href="{PREFIX}/category/{CSLUG[c]}/">{e(c)}の一覧 ›</a></h2><ul class="alist">' + "".join(f'<li><a href="{PREFIX}/posts/{p["slug"]}/"><span>{e(p["title"])}</span><time datetime="{p["date"]}">{p["date"]}</time></a></li>' for p in ps) + "</ul>"
write("/all/", page(f"すべての記事 | {SITE}", f"{SITE}の全記事の一覧。{'、'.join(CATS)}のエラーや不具合の直し方をカテゴリ別に探せます。", allb, "/all/", extra=crumbs_ld([("ホーム", "/"), ("すべての記事", "/all/")])))

about = f"""<article><h1>このサイトについて</h1><p>Kitten Paw Tutorialsは、ゲーム機・PC・ガジェットのエラーや使い方を、わかりやすく解説するサイトです。YouTubeチャンネル「Kitten Paw Tutorials」と連動して、動画の内容を記事でも確認できるようにしています。</p>
<h2>運営者</h2><div class="author" style="margin-top:0">{avatar(64)}<div><b>{AUTHOR}</b><p>{e(AUTHOR_BIO)}</p></div></div>
<h2>記事の作り方</h2><p>記事の内容は、各メーカーの公式サポート情報などをもとに作成していますが、最新の状況と異なる場合があります。お使いの機器の公式サポートもあわせてご確認ください。</p><p>{e(AMZNOTE)}</p>
<h2>姉妹サイト</h2><p><a href="https://englishjobsjapan.com/">English Jobs Japan</a>：日本で英語を使って働ける求人（英語講師以外）を集めた無料の求人サイトです。求人ごとに必要な日本語レベルがわかります。</p></article>"""
write("/about/", page(f"このサイトについて | {SITE}", "Kitten Paw Tutorialsの運営者と、記事の作り方について。", about, "/about/", narrow=True,
                      extra=ld({"@context": "https://schema.org", "@type": "AboutPage", "url": BASE + "/about/", "inLanguage": "ja", "mainEntity": ORG}),
                      alts=[("ja", BASE + "/about/"), ("en", BASE + "/en/about/")]))
privacy = f"""<article><h1>プライバシーポリシー</h1><h2>広告について</h2><p>当サイトは、Amazonアソシエイト・プログラムなどのアフィリエイトプログラムに参加しています。また、今後Google AdSenseなどの第三者配信の広告サービスを利用する場合があります。広告配信事業者は、ユーザーの興味に応じた広告を表示するためにCookieを使用することがあります。</p>
<p>{e(AMZNOTE)}</p><h2>アクセス解析について</h2><p>当サイトでは、サイトの改善のためにアクセス解析ツールを利用する場合があります。これらのツールはCookieを使用してデータを収集しますが、個人を特定する情報は含まれません。</p>
<h2>免責事項</h2><p>当サイトの情報はできるかぎり正確に提供するよう努めていますが、内容の正確性や安全性を保証するものではありません。当サイトの情報を利用したことによる損害について、一切の責任を負いかねます。</p>
<h2>お問い合わせ</h2><p>お問い合わせは、<a href="{YT}">YouTubeチャンネル</a>のコメント欄からお願いします。</p><p>制定日：2026年11月26日</p></article>"""
write("/privacy/", page(f"プライバシーポリシー | {SITE}", "Kitten Paw Tutorialsのプライバシーポリシー", privacy, "/privacy/", narrow=True, alts=[("ja", BASE + "/privacy/"), ("en", BASE + "/en/privacy/")]))

# 404（GitHub Pages が自動で使う）
nf = f"""<div class="intro"><h1>ページが見つかりません / Page not found</h1><p>お探しのページは、移動または削除された可能性があります。下の新着記事か、上のカテゴリから探してみてください。</p><p lang="en">That page is not here. Try the <a href="/en/">English guides</a> or the latest posts below.</p></div>
<div class="grid">{"".join(card(p) for p in posts[:6])}</div>"""
write("/404.html", page(f"ページが見つかりません | {SITE}", "お探しのページは見つかりませんでした。", nf, "/404.html", noindex=True))
write("/feed.xml", theme.atom(BASE, "/feed.xml", SITE, [(f'{BASE}/posts/{p["slug"]}/', p["title"], p["desc"], p.get("updated", p["date"])) for p in posts[:30]], "ja"))

latest = max(p.get("updated", p["date"]) for p in posts)
lm = {"/": latest, "/all/": latest, "/about/": "2026-12-11", "/privacy/": "2026-11-26"}
for c in CATS: lm[f"/category/{CSLUG[c]}/"] = max([p.get("updated", p["date"]) for p in posts if p["cat"] == c] or [latest])
for p in posts: lm[f"/posts/{p['slug']}/"] = p.get("updated", p["date"])
import gen_en
lm.update(gen_en.build(OUT, BASE, PREFIX, write, imgs, AUTHOR, JA_SLUGS, ORG))
urls = list(lm)
write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{lm[u]}</lastmod></url>" for u in urls) + "</urlset>")
write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print("pages", len(urls))
