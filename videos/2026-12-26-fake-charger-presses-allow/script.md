# A fake charger can press "Allow" on your phone (ChoiceJacking): v1 (for owner review)

## Mechanism summary (every scene must match this)
A phone's port carries power and data. About ten years ago a rigged charger could
quietly read files (juice jacking), so phones began asking the user before a data
connection. Draschbacher et al. (Graz University of Technology, USENIX Security 2025)
found that phones still trusted input devices such as keyboards on that port without
asking. A malicious charger can open a data connection and also act as an input device
that accepts the prompt itself. It worked on all 11 devices tested (8 vendors), in as
little as 133 ms. Most devices had to be unlocked. Measuring charging current also
showed when one phone was on a call. All but one vendor confirmed the findings.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A fake charger can press allow on your phone... all by itself. | [1] Abstract: "autonomously spoof user input to enable its own data connection" |
| 2 | Rio | But I never tap allow! | — |
| 3 | Mina | You don't have to. One cable does two jobs, power and data. Years ago, a rigged charger could just take your files. That's juice jacking. | [1] §1 |
| 4 | Mina | So phones began to ask first. Like a locked door. Nobody comes in, until you say yes. | [1] §1 (user consent); the door is my analogy |
| 5 | Rio | Sounds safe to me. | — |
| 6 | Mina | Here's the hole. Phones also trusted keyboards, plugged into that same port. No questions asked. | [1] §1, §3.2: input devices trusted "by default" |
| 7 | Rio | Wait. A charger can pretend to be a keyboard? | — |
| 8 | Mina | Exactly. First, it knocks, and asks for your files. Then, as the keyboard, it presses yes. It's a burglar who answers your door. That's choice jacking. | [1] §3.3, §4; the burglar is my analogy |
| 9 | Rio | I'd notice that, right? | — |
| 10 | Mina | Maybe not. On one Samsung, it took 133 milliseconds. That's less than half a blink. | [1] §6.9: Galaxy S20 FE, 133 ms, "less than half the duration of a human blink" |
| 11 | Mina | Now the twist. A charger can measure how much power your phone draws. In one test, that showed when someone was on a call, with the screen dark. The perfect moment. | [1] §7: Xiaomi 12, 92.78% accuracy on 180 traces; screen-off found by a simple threshold |
| 12 | Mina | The team, from Graz University of Technology, tested eleven devices, from eight brands. Every one fell for it. But most had to be unlocked. | [1] Table 1, §6.9; Oppo and Honor also gave files while locked |
| 13 | Mina | They warned the makers. All but one confirmed it, and started on fixes. Google and Samsung gave it official bug numbers. | [1] Abstract, §1 "Disclosure"; [2][3] |
| 14 | Mina | So update your phone. Bring your own charger. And don't unlock your phone while it's on a strange one. | Advice (mine), based on [1] threat model and the unlock requirement |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **juice jacking** = "a rigged charger that copies files off your phone"; **choicejacking** = "a charger that makes your choice for you".
The power graph is a simplified drawing and says so.

## What I left out, and why
- How the three techniques work step by step: not needed, and it would read as instructions.
- Code execution on phones in developer mode: too technical for one Short.
- iOS and Android version numbers for fixes: Apple's and Google's bulletins were blocked in this session. The CVE-2025-24193 record (fixed in iOS 18.4) describes a matching USB photo-access bug, but I couldn't confirm the credit from a primary source.
- Any claim of real-world attacks: the paper reports a lab demonstration, and I found no primary source for one in the wild.
- USB data blockers: the paper says they can slow charging, so they aren't recommended here.

## Sources
1. Florian Draschbacher, Lukas Maar, Mathias Oberhuber, Stefan Mangard, "ChoiceJacking: Compromising Mobile Devices through Malicious Chargers like a Decade ago", USENIX Security 2025. Read from https://www.usenix.org/system/files/usenixsecurity25-draschbacher.pdf
2. CVE-2024-43085 (Google, Android). CVE record read: https://github.com/CVEProject/cvelistV5/blob/main/cves/2024/43xxx/CVE-2024-43085.json
3. CVE-2024-20900 (Samsung, fixed in the July 2024 release). CVE record read: https://github.com/CVEProject/cvelistV5/blob/main/cves/2024/20xxx/CVE-2024-20900.json

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("charger") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 74.7 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, peak −2.3 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed after the preview: a small gap between cable and phone in the hook; labels touching the panel edge; a phone drawing touching the panel's top edge; "Keyboards are trusted" changed to "were trusted", since fixes were under way.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** A Fake Charger Can Press "Allow" on Your Phone 🔌
- **Description:**
  Your phone asks before sharing files. A fake charger can answer for you. 🔌

  Phones ask permission before a charger or computer can read your files. Researchers at Graz University of Technology built a charger that also acts as a keyboard and presses "yes" itself. It worked on all 11 devices they tested, from 8 brands, in as little as 0.133 seconds. Most had to be unlocked. This was a lab demonstration. All but one of the makers confirmed it and were working on fixes when the paper was published, so keep your phone updated, use your own charger, and keep your phone locked on chargers you don't trust.

  📄 Sources
  • Draschbacher et al., "ChoiceJacking" (USENIX Security 2025): https://www.usenix.org/conference/usenixsecurity25/presentation/draschbacher
  • CVE-2024-43085 (Android), CVE-2024-20900 (Samsung)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #juicejacking #phonesecurity #travel #shorts
- **Tags:** cybersecurity, choicejacking, juice jacking, fake charger, public charging, phone security, android security, iphone security, USB, USENIX Security, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
