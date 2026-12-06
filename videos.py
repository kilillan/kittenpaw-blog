# 記事スラッグ → YouTube動画ID（公開済み）
VIDEOS = {
    "rayban-meta-hey-meta": "JJ1YDX9le0Q",
    "gta6-japanese-subtitles": "X8OrPH-q1Ts",
    "rayban-meta-pairing": "6EuUp_gxr-c",
    "gta6-30fps-stutter": "7biUyjsw4D8",
    "win11-update-error-0x800f0993": "74pv9qW3Pio",
    "ps5-np-102942-8": "CqNFGpSbVaM",
    "ps5-system-software-error": "DGqL1w29yvc",
    "rayban-meta-photo-import": "TglbZxuiFos",
    "rayban-meta-first-steps": "2AmH-a9ujYc",
    "gta6-code-expiry": "sV8fHDFSFwA",
    "gta6-update-01-002-002": "LZ6zOExxyn8",
    "gta6-update-1003": "FSBJkaMxkaA",
    "gta6-ce-109573-5": "_KH3tqnYi-o",
    "gta6-ce-107928-7": "0HyZ4eB6d80",
    "gta6-ce-100096-6": "CMlK8h6cr1w",
}

# 記事スラッグ → Metricool投稿のuuid（公開待ち）。公開後に動画IDを VIDEOS に移す。
PENDING = {
    "gta6-ssd-osusume": "-6346835893294772768",
    "ps5-nw-102261-2": "4077206858076341468",
    "ps5-ce-100028-1": "5920114379092282051",
    "ps5-ce-108255-1": "416705612825900",
    "ps5-controller-not-connecting": "3037671662497713879",
    "iphone-charge-not-working": "7662191134379232345",
    "win11-wifi-not-connecting": "-5138457499938044903",
    "switch-tv-not-showing": "-6026738311611137352",
    "line-notification-not-coming": "-3992710946157081421",
    "iphone-storage-full": "-3842582552845595142",
}

# English guide slug → Metricool post uuid of its English long-form (waiting to publish). A daily job moves these to the yt field in posts_en.py.
PENDING_EN = {
    "bf6-javelin-anticheat-error": "6544986125125370075",
    "one-airpod-not-working": "-4169979434370708835",
    "steam-disk-write-error": "6940291834625933939",
    "iphone-stuck-on-apple-logo": "-5213141611081873232",
    "discord-update-failed-loop": "1372049319619608648",
    "windows-11-mic-not-working": "5679081035077927805",
    "0xc000007b-unable-to-start-correctly": "5164439178562258263",
    "xbox-controller-not-connecting-pc": "8134801805573310566",
    "directx-12-not-supported": "-7884022160045620121",
    "face-id-not-working": "-4616656447886638614",
    "valorant-van-1067": "-5443252933643058592",
    "chrome-aw-snap-status-access-violation": "-5307489214758305140",
    "roblox-error-code-279": "-1735769572545902762",
    "iphone-hotspot-not-working": "5907523090124721641",
}
