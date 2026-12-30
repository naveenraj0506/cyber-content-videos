# A stranger could shift your bike's gears: v1 (for owner review)

## Mechanism summary (every scene must match this)
On Shimano Di2 bikes, a button sends a radio command to the gears. The command is encrypted, so an
outsider can't forge one. But it carried no timestamp or one-time check, so a recorded command worked
again when it was played back: a replay attack. Motallebighomi, Fernandes and Ranganathan
(Northeastern University and UC San Diego, USENIX WOOT 2024) did this from up to 10 metres, and a
recording still worked two months later. One recorded up-shift and one down-shift are enough to
control the gears. Rolling codes, where each code works once, are one suggested fix. Shimano
acknowledged the problem and was working on fixes when the paper was written.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | This bike could change gear... because a stranger told it to. | [1] Abstract |
| 2 | Rio | You can hack a bike now?! | — |
| 3 | Mina | Some fancy ones. Old gears are pulled by a cable. These have no cable. You press a button, and it sends a radio message to the gears. | [1] §1, §2, §3.1 |
| 4 | Rio | So just scramble the message! | — |
| 5 | Mina | They did! Nobody outside could read it, or fake one. But here's the twist. You don't need to. | [1] §3.4 (encryption hinders creating packets), §4.1 |
| 6 | Mina | Think of a parrot. It hears you say, open the door. It has no idea what that means. It just says it again. And the door opens. | Analogy for [1] §4.1, §4.2 |
| 7 | Mina | That's a replay attack. Record the message, play it back. Researchers in Boston and San Diego did it to Shimano gears, from ten meters away. Two months later, the old recording still worked. | [1] §4.2 (no failures to 9 m; 10 of 11 shifts at 10 m; two months) |
| 8 | Rio | But why would anyone bother? | — |
| 9 | Mina | Picture a race. Record one shift up, and one shift down. Now you control the gears. On a steep climb, the wrong gear could stop a rider, or even snap the chain. | [1] §4.2, §6 "Effects of the Attacks" |
| 10 | Mina | The cure is an old one. Many car keys use a rolling code. Every press sends a new code, and each one works only once. So the parrot gets ignored. | [1] §6 "Countermeasures" |
| 11 | Mina | Shimano confirmed the problem, and got to work on a fix. | [1] §1 "Responsible Disclosure" |
| 12 | Mina | So if your bike has an app, install its updates. | General advice; [1] §2.1 (updates come through the maker's app) |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **replay attack** = "record a real message, send it again"; **rolling code** = "a new code for every press".

## What I left out, and why
- **Jamming, and reading the bike's display data:** separate attacks. One idea per Short.
- **Radio equipment, frequencies and settings:** no build details.
- **The released fix:** press reports say Shimano shipped new firmware to pro teams first and to other riders from late August 2024. Shimano's site was blocked here, so the video says only what the paper supports.
- **Doping comparisons:** the paper makes them, but the story doesn't need them.
- **No claim of real races being hacked.** I found none. The screen says "a lab test, not a real race" and "a risk the paper describes, not a real case".

## Sources
1. Maryam Motallebighomi, Earlence Fernandes, Aanjhan Ranganathan (Northeastern University, UC San Diego), "MakeShift: Security Analysis of Shimano Di2 Wireless Gear Shifting in Bicycles", USENIX WOOT 2024. https://www.usenix.org/system/files/woot24-motallebighomi.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 63.6 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −2.4 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed preview frames of each scene and one frame per second of the final video. Fixed after the preview: the rider's helmet covered the cover title, and a label and a speech bubble touched other elements. Fixed after the first full render: the steep-climb scene appeared about 3 s too early, so the video was rendered again and reviewed again.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** A Stranger Could Shift Your Bike's Gears 🚴
- **Description:**
  Some high-end bikes change gear by radio, and the message was encrypted. Researchers took over the gears anyway, without breaking the code. 🚴

  The trick is a replay attack: record a real message, then play it back. A team from Northeastern University and UC San Diego did it on Shimano's wireless gears from up to 10 metres away, and a recording still worked two months later. These were lab tests, and we know of no real race where it happened. Shimano confirmed the problem and was working on fixes when the paper came out in 2024, so keep your bike's software up to date.

  📄 Source
  • Motallebighomi et al., "MakeShift" (USENIX WOOT 2024): https://www.usenix.org/conference/woot24/presentation/motallebighomi

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #cycling #bike #hacking #shorts
- **Tags:** cybersecurity, cycling, bike hacking, Shimano Di2, wireless shifting, replay attack, rolling code, car keys, encryption, road bike, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
