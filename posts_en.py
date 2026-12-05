# English guides (Top5tech). One post per Top5tech Short, published at /en/<slug>/.
# Fields: slug, cat, date, title, desc, summary, body (## headings, "- " bullets, "1. " steps), items, yt (YouTube ID once published), updated (optional).
import urllib.parse
AMZ = "&tag=kittenpaw23-20"
def s(q): return "https://www.amazon.com/s?k=" + urllib.parse.quote_plus(q) + AMZ

EN_POSTS = [
dict(slug="iphone-battery-settings", cat="iPhone", date="2026-12-05", yt="vvO88Wu02wc",
 title="5 iPhone Battery Settings to Change Tonight (Exact Menu Paths)",
 desc="Five iPhone battery settings worth changing, with the exact menu path for each: Auto-Brightness, 5G Auto, Always On Display, Adaptive Power and an 80% Charge Limit.",
 summary="Keep Auto-Brightness on, switch cellular to 5G Auto, turn off Always On Display, turn on Adaptive Power, and set Charge Limit to 80% (Settings › Battery › Charging on iPhone 15 and later).",
 body="""## Start with the Battery screen
Open Settings › Battery before you change anything. The suggestions just above the Daily Usage chart point to what is draining your battery, and the chart shows which apps used the most.
## 5. Auto-Brightness: keep it on
Auto-Brightness lowers the screen brightness in dark places, and the display is one of the biggest power users. It is on by default, but it is worth checking that nobody turned it off.
1. Open Settings and tap Accessibility
2. Tap Display & Text Size
3. Scroll to Auto-Brightness and make sure it is on
## 4. 5G Auto: use 5G only when it helps
With 5G Auto, your iPhone switches to LTE when 5G would not give noticeably better performance, which saves battery. It is available on iPhone 12 and later.
1. Open Settings and tap Cellular
2. Tap Cellular Data Options, then Voice & Data
3. Choose 5G Auto
## 3. Always On Display: turn it off
On models that have it, the lock screen stays dimly lit even when the phone is locked. Turning it off gives you a fully dark screen when the phone is idle. It is on by default on iPhone 14 Pro and newer Pro models and on iPhone 17, and off by default on iPhone Air.
1. Open Settings and tap Display & Brightness
2. Scroll down to Always On Display and turn it off
## 2. Adaptive Power: turn it on
Adaptive Power learns how you usually use your phone and, on days when you use more battery than usual, makes small adjustments such as slightly lowering brightness or limiting background activity. It can also turn on Low Power Mode at 20%. It needs about 7 days to learn your habits. It is on by default on the iPhone 17 lineup and off by default on iPhone 16 models and iPhone 15 Pro.
1. Open Settings and tap Battery
2. Tap Power Mode
3. Turn on Adaptive Power
## 1. Charge Limit: set it to 80%
This is the one most people skip. On iPhone 15 and later you can stop charging at a limit you choose, from 80% to 100% in 5% steps. Spending less time at a full charge can help the battery age more slowly.
1. Open Settings and tap Battery
2. Tap Charging
3. Choose 80%
On iPhone 14 and earlier there is no charge limit. Use Optimized Battery Charging instead, in Settings › Battery › Battery Health & Charging.
## Frequently asked questions
Q. Does Charge Limit turn off Optimized Battery Charging?
A. Optimized Battery Charging is only available when Charge Limit is set to 100%. Pick one: a fixed 80% limit, or 100% with Optimized Battery Charging.
Q. Why don't I see Adaptive Power?
A. It needs iOS 26 or later and a supported model (iPhone 15 Pro and later). On other models, use Low Power Mode in Settings › Battery.
Q. Is Low Power Mode the same thing?
A. No. Low Power Mode cuts background activity like Mail fetch and some visual effects whenever it is on. Adaptive Power only steps in on heavy days, and can switch on Low Power Mode for you at 20%.""",
 items=[("USB-C fast charger for iPhone", s("usb c fast charger iphone"), "Quick top-ups so you can stay under 80%"),
        ("MagSafe power bank", s("magsafe power bank"), "Extra battery for long days"),
        ("Braided USB-C cable", s("braided usb c cable"), "A sturdy spare cable")]),
]
