# Search settings kept apart from the post text (added 2026-12-11).
# - SEO_TITLES: short <title> for search results (aim for 60 characters or less, main keyword first).
#   The H1 on the page stays the full post title. A post can also set its own with seo_title="...".
# - HUBS / hub_of: English topic pages at /en/topics/<slug>/ and which topic each English category belongs to.
# - CAT_META: search title and intro for each Japanese category page.

SEO_TITLES = {
    "airpods-hidden-tricks": "5 Hidden AirPods Tricks and How to Turn Them On",
    "iphone-keyboard-tricks": "5 iPhone Keyboard Tricks That Make Typing Faster",
    "iphone-battery-settings": "5 iPhone Battery Settings to Change (Exact Menu Paths)",
    "iphone-safari-tricks": "5 iPhone Safari Tricks: Pin Tabs, Tab Groups, Close All",
    "bf6-javelin-anticheat-error": "Fix \"EA Javelin Anticheat Encountered an Error\" in BF6",
    "one-airpod-not-working": "One AirPod Not Working? Fix No Sound in Left or Right",
    "steam-disk-write-error": "Steam Disk Write Error When Updating or Installing: 4 Fixes",
    "iphone-stuck-on-apple-logo": "iPhone Stuck on Apple Logo? Fix It Without Losing Data",
    "galaxy-secret-settings": "5 Secret Samsung Galaxy Settings (Exact Menu Paths)",
    "discord-update-failed-loop": "Discord Update Failed Loop on Windows: 4 Fixes",
    "windows-11-mic-not-working": "Microphone Not Working on Windows 11? 4 Settings to Check",
    "0xc000007b-unable-to-start-correctly": "0xc000007b: Application Was Unable to Start Correctly Fix",
    "xbox-controller-not-connecting-pc": "Xbox Controller Not Connecting to PC? 4 Fixes (Windows 11)",
    "directx-12-not-supported": "DirectX 12 Is Not Supported on Your System: How to Fix",
    "face-id-not-working": "Face ID Not Working on iPhone? 4 Fixes Before a Repair",
    "valorant-van-1067": "VALORANT VAN 1067 Fix: Turn On TPM 2.0 and Secure Boot",
    "chrome-aw-snap-status-access-violation": "Chrome Aw, Snap! STATUS_ACCESS_VIOLATION: 4 Fixes",
    "roblox-error-code-279": "Roblox Error Code 279 (Failed to Connect): 4 Fixes",
    "iphone-hotspot-not-working": "iPhone Hotspot Not Working? 4 Fixes for Personal Hotspot",
    "pixel-hidden-features": "5 Hidden Google Pixel Features: Quick Tap, Live Caption",
    "iphone-photos-tricks": "5 iPhone Photos Tricks: Merge Duplicates, Copy Edits",
    "iphone-messages-tricks": "5 iPhone Messages Tricks: Send Later, Undo Send, Edit",
    "iphone-call-features": "5 iPhone Call Features: Hold Assist, Call Screening",
    "apple-watch-hidden-tricks": "5 Apple Watch Tricks: Double Tap, Wrist Flick, Ping iPhone",
    "iphone-notes-tricks": "5 iPhone Notes Tricks: Transcripts, Locked Notes, Scans",
    "iphone-storage-full": "iPhone Storage Almost Full? 5 Settings That Free Up Space",
    "iphone-control-center-tricks": "5 iPhone Control Center Tricks: Dimmable Flashlight + More",
}

# (slug, short label, page heading, intro)
HUBS = [
    ("iphone", "iPhone", "iPhone tips, hidden settings and fixes", "Hidden iPhone settings worth turning on, and fixes for common iPhone problems. Every guide gives the exact menu path."),
    ("windows-pc", "Windows & PC", "Windows 11 and PC app fixes", "Fixes for Windows errors and everyday PC apps, listed in the order worth trying, with the exact menu path for each step."),
    ("pc-gaming", "PC gaming", "PC game and launcher error fixes", "Fixes for games and launchers that will not start, update or connect on PC, with the exact error message each guide covers."),
    ("apple-gear", "AirPods & Watch", "AirPods and Apple Watch tips and fixes", "Hidden features and fixes for AirPods and Apple Watch, with the exact steps on the iPhone or the watch."),
    ("android", "Android", "Android tips for Pixel and Galaxy phones", "Settings most Android owners never open, with the exact menu path on Pixel and Samsung Galaxy phones."),
    ("more", "More", "More guides", "Guides that do not fit the other topics yet."),
]
HUB = {h[0]: h for h in HUBS}
_RULES = [
    ("iphone", ("iphone", "ios", "ipad")),
    ("apple-gear", ("airpods", "apple watch", "mac", "homepod", "apple tv")),
    ("android", ("android", "pixel", "samsung", "galaxy")),
    ("pc-gaming", ("steam", "battlefield", "valorant", "roblox", "xbox", "playstation", "ps5", "fortnite", "minecraft", "epic games", "nvidia", "game", "gta", "call of duty", "apex", "league of legends", "switch", "rainbow six", "warframe", "attack on titan", "silver palace", "path of exile", "ace combat", "conan exiles", "cyberpunk", "dawn of war", "aion", "marvel", "helldivers", "rust", "bannerlord")),
    ("windows-pc", ("windows", "chrome", "discord", "edge", "office", "outlook", "zoom", "teams", "pc", "wi-fi", "printer")),
]
def hub_of(cat):
    c = cat.lower()
    for slug, keys in _RULES:
        if any(k in c for k in keys): return slug
    return "more"

# Japanese category pages: (search title, intro). Categories not listed here get a plain default.
CAT_META = {
    "GTA6": ("GTA6のエラー・不具合の直し方とアップデート情報", "GTA6（グランド・セフト・オートVI）で出るPS5のエラーコード、カクつき、日本語字幕、アップデートの変更点などを、手順つきで解説しています。"),
    "PS5": ("PS5のエラーコード・不具合の直し方", "PS5のエラーコード（CE・NP・NWで始まるコード）や、コントローラーがつながらない時の直し方を、手順つきで解説しています。"),
    "Switch": ("Nintendo Switchの不具合の直し方", "Nintendo Switchがテレビに映らない時など、よくあるトラブルの直し方を手順つきで解説しています。"),
    "iPhone": ("iPhoneの不具合・エラーの直し方", "iPhoneが充電できない、ストレージがいっぱい、アップデートできない時などの直し方を、設定の場所とあわせて解説しています。"),
    "LINE": ("LINEの不具合の直し方", "LINEの通知が来ない時など、よくあるトラブルの直し方を、iPhoneとAndroidの両方で解説しています。"),
    "Ray-Ban Meta": ("Ray-Ban Metaの使い方・不具合の直し方", "Ray-Ban Meta（スマートグラス）の初期設定、ペアリング、写真の転送、「Hey Meta」が反応しない時の直し方を解説しています。"),
    "Windows": ("Windows 11のエラー・不具合の直し方", "Windows 11の更新エラーや、Wi-Fiにつながらない時の直し方を、手順つきで解説しています。"),
}
def cat_meta(c):
    return CAT_META.get(c, (f"{c}のエラー・不具合の直し方", f"{c}のエラーや使い方の解説記事一覧です。"))
