# English guides (Top5tech). One post per Top5tech Short, published at /en/<slug>/.
# Fields: slug, cat, date, title, desc, summary, body (## headings, "- " bullets, "1. " steps), items, yt (YouTube ID once published), updated (optional).
import urllib.parse
AMZ = "&tag=kittenpaw23-20"
def s(q): return "https://www.amazon.com/s?k=" + urllib.parse.quote_plus(q) + AMZ

EN_POSTS = [
dict(slug="airpods-hidden-tricks", cat="AirPods", date="2026-12-05", yt="Nr3mp8QJ0Pw",
 title="5 Hidden AirPods Tricks That Feel Like Magic (With Exact Steps)",
 desc="Five lesser-used AirPods features with exact steps: noise cancelling with one AirPod, Share Audio, Live Listen, Head Gestures and Live Translation, plus which models support each.",
 summary="Turn on Noise Cancellation with One AirPod in Settings › Accessibility › AirPods, share a movie with Share Audio, add Live Listen to Control Center, nod or shake your head to answer calls, and try Live Translation (beta) by holding both stems.",
 body="""## Before you try these
Not every trick works on every pair, so each section lists the supported models. Keep your iPhone and AirPods up to date, and put the AirPods in your ears before you open their settings.
## Silence the room with just one AirPod
Why it matters: you can keep one ear in for a call or a podcast and still get noise cancellation. Works on AirPods Pro, AirPods 4 with Active Noise Cancellation and AirPods 5.
1. Open Settings and tap Accessibility
2. Under Accessories, tap AirPods
3. Turn on Noise Cancellation with One AirPod
## Share one iPhone between two sets of headphones
Why it matters: two people can watch the same video without a splitter or a speaker. You need AirPods or compatible Beats.
1. Start playing something with your own AirPods connected
2. Open Control Center and tap the AirPods icon on the Now Playing control
3. Tap Share Audio
4. Bring your friend's headphones close (they may need to be in pairing mode), then follow the prompts
To stop, tap the Share Audio button again and tap the name of your friend's headphones.
## Use your iPhone as a remote microphone
Why it matters: Live Listen sends what the iPhone microphone picks up to your AirPods, which helps when someone is speaking across a noisy table. Needs iOS 14.3 or later.
1. Open Control Center and tap the Add Controls button
2. Tap Add a Control
3. Under Hearing Accessibility, tap Live Listen
4. With your AirPods connected, open Control Center, tap Live Listen, and place the iPhone near the person speaking
Let people around you know when you are using it.
## Answer calls by moving your head
Why it matters: you can respond when your hands are full. Works on AirPods 4 and later, AirPods Pro 2 and later, and AirPods Max 2.
1. Wear your AirPods and open Settings
2. Tap the name of your AirPods
3. Tap Head Gestures (or Controls & Gestures) and turn on Head Gestures
- Nod up and down to accept a call or reply to a notification
- Shake side to side to decline a call or dismiss a notification
- Announce Calls and Announce Notifications need to be on. The notification switch is in Settings › Notifications › Announce Notifications
## Understand another language with Live Translation
Why it matters: you can follow an in-person conversation without passing a phone back and forth. It is a beta feature, needs iOS 26 or later, an iPhone 15 Pro or later with Apple Intelligence turned on, the Translate app, up-to-date AirPods firmware, and AirPods 4 (ANC), AirPods 5, AirPods Pro 2, AirPods Pro 3 or AirPods Max 2.
1. Wear your AirPods, open Settings and tap the name of your AirPods
2. Tap Live Translation (Beta) and download the languages you need
3. To start, press and hold the stem on both AirPods at the same time (on AirPods Max 2, hold the listening mode button)
You can also open the Translate app, tap Live, choose the languages and tap Start Translation. Some features are not available in every region or language.
## Frequently asked questions
Q. I cannot find Live Translation in my AirPods settings. Why?
A. Check the requirements above: a supported AirPods model, an iPhone 15 Pro or later with Apple Intelligence on, current software and firmware, and availability in your region and language.
Q. My head gestures do nothing. What should I check?
A. Make sure Head Gestures is on, and that Announce Calls and Announce Notifications are turned on too.
Q. Does Share Audio work with Beats?
A. Yes, with compatible Beats headphones. Both sets of headphones are used with the same supported iPhone or iPad.""",
 items=[("AirPods replacement ear tips", s("airpods pro replacement ear tips"), "A good seal helps noise cancellation"),
        ("AirPods case cover with clip", s("airpods case cover with clip"), "Harder to lose, easier to grab"),
        ("AirPods cleaning kit", s("airpods cleaning kit"), "Keeps mics and speaker mesh clear")]),
dict(slug="iphone-keyboard-tricks", cat="iPhone", date="2026-12-05", yt="Ibzu6sDwcfs",
 title="5 iPhone Keyboard Tricks That Make Typing Faster",
 desc="Five built-in iPhone keyboard tricks with exact steps: keyboard haptics, the one-handed keyboard, three-finger undo, Text Replacement and the Space bar trackpad.",
 summary="Hold the Space bar to turn the keyboard into a trackpad, swipe left with three fingers to undo, set up Text Replacement in Settings › General › Keyboard, and turn on Haptic in Settings › Sounds & Haptics › Keyboard Feedback.",
 body="""## Why bother
Most people use the iPhone keyboard exactly as it came out of the box. These five tricks are already built in, cost nothing, and take less than a minute each to learn.
## Trick 1: Feel every key press
Keyboard haptics give a tiny tap under your thumb for each key, which makes typos easier to notice without looking.
1. Open Settings and tap Sounds & Haptics
2. Tap Keyboard Feedback
3. Turn on Haptic
Not feeling anything? Check that Vibration is on in Settings › Accessibility › Touch.
## Trick 2: Shrink the keyboard toward your thumb
The one-handed keyboard moves the keys to the left or right edge so your thumb can reach every letter.
1. Touch and hold the Emoji key or the Switch Keyboard key
2. Tap the left or right keyboard layout
3. To go back, touch and hold the same key and pick the centered layout
Availability can vary by model and how the phone is being held.
## Trick 3: Undo with three fingers
Deleted a sentence by mistake? A three-finger swipe brings it back.
- Undo: swipe left with three fingers, then tap Undo
- Redo: swipe right with three fingers, then tap Redo
## Trick 4: Let shortcuts type for you
Text Replacement expands a short code into a full phrase, like your email address or a reply you send every day.
1. Open Settings and tap General
2. Tap Keyboard, then Text Replacement
3. Tap the Add button, type the full phrase and the shortcut, then save
You can also get there while typing: touch and hold the Emoji or Switch Keyboard key and tap Keyboard Settings.
## Trick 5: Turn the keyboard into a trackpad
Tapping exactly between two letters is hard. The Space bar trackpad lets you slide the cursor precisely.
1. Touch and hold the Space bar until the keyboard turns light gray
2. Without lifting your finger, slide to move the cursor
3. Let go when it is where you want it
## Frequently asked questions
Q. I turned on Haptic but feel nothing. Why?
A. Keyboard haptics need Vibration. Go to Settings › Accessibility › Touch and turn on Vibration.
Q. Can I add a Text Replacement without leaving the app I am typing in?
A. Yes. Touch and hold the Emoji or Switch Keyboard key, tap Keyboard Settings, then Text Replacement.
Q. The Space bar does not turn gray. What now?
A. Keep your finger still on the Space bar until the letters disappear, then slide. Sliding too early just types a space.""",
 items=[("Bluetooth keyboard for iPhone", s("bluetooth keyboard for iphone"), "For long messages and notes"),
        ("Phone grip ring", s("phone grip ring magsafe"), "Steadier one-handed typing"),
        ("Matte iPhone screen protector", s("matte iphone screen protector"), "Smoother glide for the trackpad trick")]),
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
