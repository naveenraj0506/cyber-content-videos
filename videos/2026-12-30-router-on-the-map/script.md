# Your Wi-Fi router may be on a world map: v1 (for owner review)

## Mechanism summary (every scene must match this)
Phones that know where they are report the ID (BSSID) of the Wi-Fi routers around them to a location
service. Other phones then use those routers as landmarks. Rye and Levin (University of Maryland)
found that Apple's service answered anyone: no key, no login, no Apple device, no proof of being near
the router. They guessed IDs from the published maker prefixes. About 0.25% of guesses hit, and each
hit also returned up to 400 nearby routers. Over a year they collected over 2 billion IDs with
places. A router that moves shows up in its new place. The owner needs no Apple device; a
neighbour's iPhone is enough. Apple then let owners opt out with "_nomap" at the end of the Wi-Fi name.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your router may be on a world map... that anyone could search. | [1] Abstract, §2.2 |
| 2 | Rio | Who put it there?! | — |
| 3 | Mina | Phones did. Think of a lighthouse. Sailors spot it, and know where they are. Phones use Wi-Fi routers the same way. | [1] §1, §2.2 (access points as landmarks); lighthouse is an analogy |
| 4 | Mina | Every router calls out its own ID number, the BSSID. Passing phones note the number and the place, and send both to one giant list. | [1] §2.1, §2.2 |
| 5 | Rio | So? It's just a list. | — |
| 6 | Mina | But give Apple's list a number, and it told you where that router was, within meters. And it never checked who was asking. | [1] §2.2 (no API key, authentication or Apple device), §5 (precision "on the order of meters") |
| 7 | Mina | So two researchers in Maryland simply guessed numbers. Most were wrong. But every hit also gave them up to four hundred neighbors. In a year, they had two billion on the map. | [1] §4.2, §7.1 (0.25% hits; up to 400 nearby), §6.2 (over 2 billion, Nov 2022 to Nov 2023) |
| 8 | Rio | I don't even own an iPhone! | — |
| 9 | Mina | Here's the twist. That doesn't matter. A neighbor's iPhone is enough. And if you move, and take your router along? The map can show where you went. | [1] §5, §10 (neighbour's iPhone), §7.2, §11 (movement) |
| 10 | Mina | After they reported it, Apple added a way out. Put _nomap at the end of your Wi-Fi name. Google's list respects it too. | [1] §10 |
| 11 | Mina | And Starlink told them its routers had already started shuffling their numbers. | [1] §10 (SpaceX: rollout began in early 2023) |
| 12 | Mina | So if you move house, ask for a new router. | [1] §9 "User Remediations" |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definition (1 term): **BSSID** = "a Wi-Fi router's own ID number". The sample ID is the paper's own example; other IDs are made up and labelled.

## What I left out, and why
- **The war-zone and wildfire case studies:** not advertiser-friendly, and too sensitive for a light Short.
- **Tracking one person on purpose:** the paper discusses it. The video says only that a moved router shows up in its new place, "if someone knows your router's ID".
- **How to query the service:** no tools, addresses or request details.
- **Whether Apple has since closed the open access:** the paper says more changes were planned, and I couldn't confirm them. The video uses the past tense for "it never checked".

## Sources
1. Erik Rye, Dave Levin (University of Maryland), "Surveilling the Masses with Wi-Fi-Based Positioning Systems". https://arxiv.org/abs/2405.14975 (read: abstract, §1 to §7, §9 to §11). The arXiv copy names no venue; search results list it as IEEE S&P 2024, with an NSF record at https://par.nsf.gov/biblio/10540853, but that page was blocked here, so the video names only the university and year.
2. Apple's page on the opt-out, https://support.apple.com/en-us/102515, was blocked here. A search summary of it matches the paper and adds that the opt-out doesn't work for hidden networks. Used only in the notes for the owner.

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images. The map is invented.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 61.1 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −0.8 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed preview frames of each scene and one frame per second of the final video. Fixed after the preview: two labels overlapped on the "who could ask?" screen, two notes ran to the panel edge, and "handy indoors" was removed because the paper doesn't say it.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Your Wi-Fi Router May Be on a World Map 🗺️
- **Description:**
  Your Wi-Fi router may be on a world map, even if you own no Apple devices. Here's who put it there, and how to ask to be left off. 🗺️

  Phones use nearby Wi-Fi routers as landmarks. Two University of Maryland researchers found that Apple's location service would tell anyone where a router was. By guessing router ID numbers, they collected over 2 billion of them, with places, in a year. After they reported it, Apple let owners opt out: add _nomap to the very end of your Wi-Fi name, then reconnect your devices. The research was published in 2024, and access rules may have changed since.

  📄 Source
  • Rye and Levin, "Surveilling the Masses with Wi-Fi-Based Positioning Systems": https://arxiv.org/abs/2405.14975

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #wifi #privacy #iphone #shorts
- **Tags:** cybersecurity, wifi, wifi router, privacy, location tracking, nomap, BSSID, iPhone, Apple, home network, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
