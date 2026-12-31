# This gas pump could be copying your card: v1 (for owner review)

## Mechanism summary (every scene must match this)
Thieves open a gas pump, which is often protected by just a simple lock with no alarm, and tap the wires
between the card reader and the rest of the pump. This internal skimmer sees the card data and any PIN,
runs on the pump's power, shows nothing on the outside, and can stay for up to six months (Scaife, Peeters
and Traynor, USENIX Security 2018, using New York police data). Many have Bluetooth, so the thief can
collect the data from a car. That same radio lets officials look for skimmers without opening the pump:
scans at 1,185 stations in six states found 64, all recovered by law enforcement (Bhaskar, Bland,
Levchenko and Schulman, USENIX Security 2019).

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | This gas pump could be copying your card... and it looks completely normal. | [1] §3.1.2 ("no outward appearance of tampering") |
| 2 | Rio | Come on. I'd spot the fake part! | — |
| 3 | Mina | You can't. It's inside. Thieves open the pump, and hook a small gadget onto the wires behind the card slot. | [1] §3.1.2, §3.2; [2] Abstract |
| 4 | Mina | It's called a skimmer. Think of someone listening in on a phone line. Your card number goes by, and it takes a copy. Your PIN too, if you type it. | [1] §3.1.2 (card data and any entered PIN); analogy |
| 5 | Mina | It even runs on the pump's own power. New York police say one can sit there for up to six months. | [1] §3.1.2, §3.2 |
| 6 | Rio | But how does the thief get the numbers out? | — |
| 7 | Mina | Without opening the pump again. Many of these have Bluetooth, like your earbuds. So the thief just parks nearby, and downloads your card from the car. | [2] Abstract; [1] §3.1.2 |
| 8 | Mina | But here's the twist. Bluetooth can work like a game of Marco Polo. Call out, and it answers. So the thief's shortcut gives away the hiding place. | Analogy for Bluetooth scanning, [2] Abstract |
| 9 | Mina | Researchers in San Diego and Illinois tried it. They listened at over a thousand gas stations, in six states. They found sixty-four hidden skimmers. And police recovered every one. | [2] Abstract (1,185 stations; 64 skimmers in four states; all recovered) |
| 10 | Rio | So my phone can find them! | — |
| 11 | Mina | Not so fast. Harmless gadgets answer too, so you'd have to know which is which. And skimmers on cash machines? The ones New York police found had no wireless at all. | [2] Abstract (legitimate devices also show up); [1] §3.3 |
| 12 | Mina | So the easy move? Pay inside, and check your card statement. | [2] title advice; general advice |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (1 term): **skimmer** = "it secretly copies payment cards". Bluetooth is explained as "short-range radio, like your earbuds".

## What I left out, and why
- **How to open a pump, wire a skimmer or tell its radio apart:** no build or evasion details.
- **Chip cards and tap to pay:** the papers date from 2018 and 2019, and pumps have changed since. The description says so.
- **The full 2019 paper:** its PDF was blocked here, so only facts from its official USENIX abstract are used.
- **Paying inside isn't perfect:** police also found skimmers on shop terminals ([1] Table 1). The advice still avoids this hidden pump type, and the description adds the caveat.

## Sources
1. Nolen Scaife, Christian Peeters, Patrick Traynor (University of Florida), "Fear the Reaper: Characterization and Fast Detection of Card Skimmers", USENIX Security 2018. https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-scaife.pdf (read)
2. Nishant Bhaskar, Maxwell Bland, Kirill Levchenko, Aaron Schulman (UC San Diego, University of Illinois at Urbana-Champaign), "Please Pay Inside: Evaluating Bluetooth-based Detection of Gas Pump Skimmers", USENIX Security 2019. https://www.usenix.org/conference/usenixsecurity19/presentation/bhaskar (abstract read)

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 68.9 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −1.1 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed preview frames of each scene and one frame per second of the final video. Fixed after the preview: a sign and the hook text ran close to the edges, and the pump crowded a note.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** This Gas Pump Could Be Copying Your Card ⛽
- **Description:**
  You can't spot this card skimmer, because it's hidden inside the pump. But the thief's own shortcut gives it away. ⛽

  Many of these skimmers use Bluetooth so the thief can collect card numbers from a parked car. Researchers from UC San Diego and the University of Illinois turned that around: they scanned for Bluetooth at 1,185 gas stations in six US states and found 64 skimmers, all recovered by law enforcement. Phone scans aren't a reliable check, because harmless gadgets answer too and many skimmers have no wireless. Paying inside avoids this hidden type, though no card reader is perfect, so check your statement as well. The studies are from 2018 and 2019, and pumps have changed since.

  📄 Sources
  • Bhaskar et al., "Please Pay Inside" (USENIX Security 2019): https://www.usenix.org/conference/usenixsecurity19/presentation/bhaskar
  • Scaife et al., "Fear the Reaper" (USENIX Security 2018): https://www.usenix.org/conference/usenixsecurity18/presentation/scaife

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #gaspump #creditcard #scamalert #shorts
- **Tags:** cybersecurity, gas pump skimmer, card skimmer, credit card, Bluetooth, gas station, fraud, bluetooth skimmer, card safety, scam alert, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
