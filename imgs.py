# 記事ごとのオリジナル画像（アイキャッチ＋手順図）を生成する。
# 使い方: gen.py から build(posts, outdir) を呼ぶ。rsvg-convert と ImageMagick(convert) が必要。
import os, re, hashlib, subprocess, html, tempfile

FONT = "Noto Sans CJK JP"
e = html.escape

# スラッグ → (大きい文字, サブ見出し)。未登録の記事はタイトルから自動生成。
LABELS = {
    "gta6-update-1003001": ("1.003.001", "12月8日アップデートの変更点"),
    "gta6-update-1003": ("Ver.1.003", "アップデートの変更点まとめ"),
    "gta6-ssd-osusume": ("2TB SSD", "PS5の容量不足を解決"),
    "gta6-code-expiry": ("170日", "パッケージ版コードの期限に注意"),
    "rayban-meta-first-steps": ("最初の8つ", "買ったらすぐやる初期設定"),
    "rayban-meta-photo-import": ("写真転送", "スマホに届かない時の5つの対処"),
    "rayban-meta-hey-meta": ("Hey Meta", "反応しない時の直し方"),
    "rayban-meta-pairing": ("ペアリング", "つながらない時の5ステップ"),
    "gta6-japanese-subtitles": ("日本語字幕", "英語のままの時の設定方法"),
    "gta6-30fps-stutter": ("30fps", "カクつきの正体と3つの対策"),
    "ps5-system-software-error": ("NP-102944-0", "システムソフトウェアのエラー"),
    "ps5-np-102942-8": ("NP-102942-8", "年齢制限エラーの直し方"),
    "ps5-ce-100028-1": ("CE-100028-1", "容量不足でゲームが入らない時に"),
    "ps5-ce-108255-1": ("CE-108255-1", "ゲームが落ちる時の4つの対処法"),
    "ps5-controller-not-connecting": ("コントローラー", "接続できない・反応しない時に"),
    "iphone-charge-not-working": ("充電できない", "80%で止まる原因と直し方"),
    "win11-wifi-not-connecting": ("Wi-Fi", "つながらない・表示されない時に"),
    "switch-tv-not-showing": ("テレビに映らない", "Switchのつなぐ順番と直し方"),
    "windows11-bluetooth-call-kb5135566": ("Bluetooth通話ができない", "KB5135566の不具合と修正版"),
    "line-notification-not-coming": ("通知が来ない", "LINEで確認する4つの設定"),
    "iphone-storage-full": ("ストレージ", "データを消さずに空きを作る"),
    "iphone-update-cannot-verify": ("検証できません", "iOSアップデートが進まない時"),
    "mhwilds-switch2-storage": ("40GB以上", "ワイルズが入らない時の空け方"),
    "dqm4-tsushin-dekinai": ("通信できない", "DQM4 オンラインの直し方"),
    "dune-awakening-ps5-3q2": ("3Q2", "Invalid selection の直し方"),
    "silver-palace-ps5-data-link": ("引き継ぎできない", "白銀の城 PS5 連携の順番"),
    "silver-palace-sumaho-ochiru": ("黒い画面・落ちる", "白銀の城 スマホ版の直し方"),
    "switch2-marugoto-tensou-error": ("2011-0301", "Switch 2 まるごと転送できない時"),
    "silver-palace-pc-fatal-error": ("Fatal error!", "白銀の城 PC版が落ちる時の直し方"),
    "umamusume-renkei-password-mukou": ("連携パスワード無効", "ウマ娘 再設定と引き継ぎの手順"),
    "ps5-ce-108262-9": ("CE-108262-9", "PS5 読み取りエラーの公式手順4つ"),
    "switch2-game-card-yomikomenai": ("読み込めません", "Switch 2 ゲームカードの直し方4つ"),
    "aot3-switch2-ochiru": ("突然終了する", "進撃の巨人3 Switch 2の直し方5つ"),
    "windows-update-download-machi": ("ダウンロード待ち", "Windows Updateが進まない時の直し方4つ"),
    "azur-promilia-pc-error-4551": ("エラー4551", "アズプロ PC版が起動しない時の直し方4つ"),
    "marvel-tokon-0xc0000142": ("0xc0000142", "MARVEL Tōkon PC版が起動しない時の直し方"),
    "umamusume-update-dekinai-android12": ("Android 12以上", "ウマ娘 アップデートできない時"),
    "aot3-steam-controller-not-working": ("反応しない", "進撃の巨人3 Steam コントローラー"),
    "palworld-hosting-failed": ("ホスティング失敗", "パルワールド PS5・PC マルチプレイ"),
    "ace-combat-8-st-3100001-steam": ("ST-3100001", "エースコンバット8 Steam版の直し方"),
    "layton-jouki-update-102": ("ver.1.0.2", "蒸気の新世界 Switch版の変更点"),
    "windows11-kb5135566-0x800f081f": ("0x800f081f", "12月の更新が99%で失敗する時"),
    "ps5-nw-102261-2": ("NW-102261-2", "サーバーに接続できない時の直し方"),
    "win11-update-error-0x800f0993": ("0x800f0993", "Windows 11 更新エラー"),
    "gta6-update-01-002-002": ("01.002.002", "アップデートの修正内容"),
    "gta6-ce-100096-6": ("CE-100096-6", "起動しない時の直し方"),
    "gta6-ce-109573-5": ("CE-109573-5", "起動時エラーの直し方"),
    "gta6-ce-107928-7": ("CE-107928-7", "ダウンロードが止まる時に"),
}

def label(p):
    if p["slug"] in LABELS: return LABELS[p["slug"]]
    m = re.search(r"[A-Z]{2}-\d{5,6}-\d|0x[0-9a-fA-F]{8}", p["title"])
    big = m.group(0) if m else re.sub(r"【.*?】", "", p["title"]).split("｜")[0][:10]
    return big, p["desc"][:18]

def seed(slug): return int(hashlib.md5(slug.encode()).hexdigest(), 16)

# ---- カテゴリ別テーマ（ゲームや製品の公式ロゴ・キャラクターは使わないオリジナル図柄） ----
def theme(cat, s):
    v = s % 3
    if cat == "GTA6":  # 夕焼けの海岸とヤシの木
        skies = [("#2b1055", "#d53a9d", "#ff8a3d"), ("#1a1036", "#7b2ff7", "#ff5e7e"), ("#0f2a4a", "#e2468f", "#ffb347")]
        a, b, c = skies[v]
        sunx = [860, 980, 760][v]
        palms = "".join(palm(x, 630, sc) for x, sc in [(1000 + v * 40, 1.0), (1120 - v * 30, 0.75), (1180, 0.9)][: 2 + v % 2])
        stripes = "".join(f'<rect x="{sunx-150}" y="{330+i*22}" width="300" height="{6+i*2}" fill="{b}" opacity=".9"/>' for i in range(5))
        bg = f'''<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".6" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<rect width="1200" height="630" fill="url(#g)"/><circle cx="{sunx}" cy="380" r="150" fill="#ffd36b"/>{stripes}
<rect y="470" width="1200" height="160" fill="{a}" opacity=".85"/>''' + "".join(f'<rect x="{(i*137+s)%1100}" y="{490+i*14}" width="{60+i*12}" height="3" fill="#ffd36b" opacity=".5"/>' for i in range(8)) + palms
        return bg, "#ffffff", "#ffd36b"
    if cat == "PS5":  # 青い光の曲線
        bases = ["#0b1f4d", "#062a5e", "#10163a"]
        lines = "".join(f'<path d="M-50 {200+i*45+v*20} C 300 {80+i*50}, 700 {520-i*30}, 1250 {260+i*40}" stroke="#5aa9ff" stroke-width="{2+i%3}" fill="none" opacity="{.15+i*.06:.2f}"/>' for i in range(9))
        dots = "".join(f'<circle cx="{(s>>i)%1200}" cy="{(s>>(i+7))%630}" r="{1+(i%3)}" fill="#cfe6ff" opacity=".6"/>' for i in range(40))
        return f'<rect width="1200" height="630" fill="{bases[v]}"/>{lines}{dots}', "#ffffff", "#7cc4ff"
    if cat == "Ray-Ban Meta":  # シンプルなメガネの線画
        bgs = ["#f3ece2", "#ece6dc", "#f6efe6"]
        gx = [780, 720, 820][v]
        glasses = f'''<g transform="translate({gx},40) scale(.62)" fill="none" stroke="#1d1b19" stroke-width="10" stroke-linejoin="round">
<path d="M0 20 Q0 0 20 0 H150 Q170 0 168 22 L160 100 Q156 125 130 125 H40 Q14 125 8 100 Z"/>
<path d="M200 20 Q200 0 220 0 H350 Q370 0 368 22 L360 100 Q356 125 330 125 H240 Q214 125 208 100 Z"/>
<path d="M168 30 Q184 18 200 30"/><circle cx="345" cy="22" r="6" fill="#1d1b19"/></g>'''
        rings = "".join(f'<circle cx="{gx+115}" cy="80" r="{230+i*40}" fill="none" stroke="#b88a48" opacity="{.25-i*.05:.2f}" stroke-width="2"/>' for i in range(4))
        return f'<rect width="1200" height="630" fill="{bgs[v]}"/>{rings}{glasses}', "#1d1b19", "#9a6b2f"
    # Windows など PC系：歯車とウィンドウ枠
    bases = ["#0c3b6e", "#0a2f5c", "#11406f"]
    wins = "".join(f'<rect x="{700+i*60}" y="{130+i*55}" width="380" height="250" rx="14" fill="#ffffff" opacity="{.06+i*.04:.2f}" stroke="#9cd0ff" stroke-opacity=".4"/>' for i in range(4))
    return f'<rect width="1200" height="630" fill="{bases[v]}"/>{wins}{gear(1010, 470, 60)}', "#ffffff", "#9cd0ff"

def palm(x, base, sc):
    h = 260 * sc
    trunk = f'<path d="M{x} {base} Q{x+18*sc} {base-h/2} {x+8*sc} {base-h}" stroke="#1a0b24" stroke-width="{12*sc}" fill="none"/>'
    tx, ty = x + 8 * sc, base - h
    leaves = "".join(f'<path d="M{tx} {ty} Q{tx+dx*sc*0.6} {ty-40*sc} {tx+dx*sc} {ty+dy*sc}" stroke="#1a0b24" stroke-width="{9*sc}" fill="none" stroke-linecap="round"/>' for dx, dy in [(-110, 40), (-80, 70), (110, 40), (80, 75), (-40, -20), (50, -15)])
    return trunk + leaves

def gear(cx, cy, r):
    teeth = "".join(f'<rect x="{cx-9}" y="{cy-r-18}" width="18" height="26" rx="4" fill="#9cd0ff" opacity=".35" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 45))
    return teeth + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#9cd0ff" stroke-width="16" opacity=".35"/>'

def paw(x, y, col):
    return f'<g fill="{col}" opacity=".9"><ellipse cx="{x}" cy="{y+12}" rx="16" ry="13"/><circle cx="{x-17}" cy="{y-6}" r="7"/><circle cx="{x-6}" cy="{y-15}" r="7"/><circle cx="{x+6}" cy="{y-15}" r="7"/><circle cx="{x+17}" cy="{y-6}" r="7"/></g>'

def hero_svg(p):
    s = seed(p["slug"]); big, sub = label(p)
    bg, fg, acc = theme(p["cat"], s)
    units = sum(1.0 if ord(c) > 255 else 0.6 for c in big)
    size = min(150, int(640 / units))
    panel = "#00000055" if fg == "#ffffff" else "#ffffffaa"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630">{bg}
<rect x="50" y="150" width="{max(560, min(1100, 90 + units * size)):.0f}" height="330" rx="26" fill="{panel}"/>
<text x="90" y="215" font-family="{FONT}" font-weight="700" font-size="34" fill="{acc}">{e(p["cat"])}</text>
<text x="86" y="{300 + size*0.25:.0f}" font-family="{FONT}" font-weight="900" font-size="{size}" fill="{fg}">{e(big)}</text>
<text x="90" y="440" font-family="{FONT}" font-weight="700" font-size="40" fill="{fg}">{e(sub)}</text>
{paw(1120, 70, acc)}<text x="1080" y="600" text-anchor="end" font-family="{FONT}" font-weight="700" font-size="26" fill="{fg}" opacity=".85">Kitten Paw Tutorials</text></svg>'''

KEYS = ("手順", "方法", "直し", "取り付け", "引き換え", "入れ方", "対処", "設定", "アップデート", "テスト")

def lists(body):
    """本文の番号付きリストを [(見出し, [手順...]), ...] で返す"""
    out, cur, steps = [], None, []
    for line in body.strip().split("\n"):
        if len(line) > 2 and line[0].isdigit() and line[1:3] == ". ":
            steps.append(line[3:]); continue
        if steps: out.append((cur, steps)); steps = []
        if line.startswith("## "): cur = re.sub(r"^\d+[.．]\s*", "", line[3:])
    if steps: out.append((cur, steps))
    return out

def first_steps(body):
    """図にする番号付きリストを選ぶ: 手順っぽい見出しのものを優先。戻り値 (見出し, 手順, 何番目のリストか)"""
    ls = lists(body)
    for i, (h, st) in enumerate(ls):
        if h and any(k in h for k in KEYS) and len(st) >= 2: return h, st, i
    for i, (h, st) in enumerate(ls):
        if len(st) >= 2: return h, st, i
    return None, [], -1

def pick(p):
    """図の中身: 手順リスト。なければ見出しを「この記事のポイント」として使う（位置 -1 = 本文の先頭）"""
    h, st, i = first_steps(p["body"])
    if len(st) >= 2: return h, st, i
    hs = [re.sub(r"^\d+[.．]\s*", "", l[3:]) for l in p["body"].strip().split("\n") if l.startswith("## ") and "よくある質問" not in l]
    return ("この記事のポイント", hs, -1) if len(hs) >= 3 else (None, [], -1)

def wrap(t, n):
    out, line = [], ""
    for ch in t:
        line += ch
        w = sum(2 if ord(c) > 255 else 1 for c in line)
        if w >= n * 2: out.append(line); line = ""
    if line: out.append(line)
    return out

def steps_svg(p):
    head, steps, _ = pick(p)
    if len(steps) < 2: return None
    s = seed(p["slug"]); _, fg, acc = theme(p["cat"], s)
    dark = {"GTA6": "#2b1055", "PS5": "#0b1f4d", "Ray-Ban Meta": "#1d1b19"}.get(p["cat"], "#0c3b6e")
    rows, y = [], 150
    for i, st in enumerate(steps, 1):
        lines = wrap(st, 24); h = 40 + 44 * len(lines)
        rows.append(f'<rect x="60" y="{y}" width="1080" height="{h}" rx="20" fill="#ffffff" stroke="{dark}" stroke-opacity=".15"/>'
                    f'<circle cx="125" cy="{y+h/2}" r="34" fill="{dark}"/><text x="125" y="{y+h/2+14}" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="38" fill="#fff">{i}</text>'
                    + "".join(f'<text x="190" y="{y+52+k*44}" font-family="{FONT}" font-weight="500" font-size="32" fill="#1d1b19">{e(l)}</text>' for k, l in enumerate(lines)))
        if i < len(steps): rows.append(f'<path d="M125 {y+h+4} l0 18 m-10 -10 l10 10 l10 -10" stroke="{dark}" stroke-width="4" fill="none" opacity=".4"/>')
        y += h + 30
    H = y + 40
    title = e(head or "手順")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{H}" viewBox="0 0 1200 {H}"><rect width="1200" height="{H}" fill="#f7f3ec"/>
<rect width="1200" height="110" fill="{dark}"/><text x="60" y="72" font-family="{FONT}" font-weight="900" font-size="40" fill="#fff">{title}</text>
<text x="1140" y="72" text-anchor="end" font-family="{FONT}" font-weight="700" font-size="24" fill="#fff" opacity=".7">図解｜Kitten Paw Tutorials</text>{"".join(rows)}</svg>'''

def render(svg, out, quality=82):
    with tempfile.NamedTemporaryFile("w", suffix=".svg", delete=False) as f: f.write(svg); src = f.name
    png = src[:-4] + ".png"
    subprocess.run(["rsvg-convert", "-o", png, src], check=True)
    subprocess.run(["convert", png, "-quality", str(quality), out], check=True)
    os.remove(src); os.remove(png)

def small(src, out, width=480):
    """一覧ページ用の小さい画像（<slug>-s.webp）。大きい画像をそのまま一覧に並べると重いので。"""
    subprocess.run(["convert", src, "-resize", f"{width}x", "-quality", "78", out], check=True)

def build(posts, outdir):
    """outdir/img/ に <slug>.webp（アイキャッチ）、<slug>.jpg（SNS用）、<slug>-steps.webp（手順図）を作る。
    戻り値: {slug: {"hero": bool, "steps": [見出し, 手順数] or None}}"""
    d = os.path.join(outdir, "img"); os.makedirs(d, exist_ok=True); info = {}
    for p in posts:
        hs = hero_svg(p)
        render(hs, os.path.join(d, p["slug"] + ".webp")); render(hs, os.path.join(d, p["slug"] + ".jpg"), 85)
        small(os.path.join(d, p["slug"] + ".webp"), os.path.join(d, p["slug"] + "-s.webp"))
        ss = steps_svg(p)
        if ss: render(ss, os.path.join(d, p["slug"] + "-steps.webp"))
        info[p["slug"]] = {"steps": pick(p) if ss else None}
    return info
