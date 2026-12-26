# Your tires can broadcast an ID (TPMS tracking and spoofing): v1 (for owner review)

## Mechanism summary (every scene must match this)
Many cars have a battery-powered sensor in each wheel that radios the tire's pressure
to the car about once a minute. Neighbouring cars do the same, so each message carries
a fixed 28 or 32-bit sensor ID. Rouf et al. (University of South Carolina and Rutgers,
USENIX Security 2010) found no encryption, read messages from up to 40 m with a basic
amplifier, and calculated that the IDs are distinctive enough to recognise a car. The
car they tested did not check who sent a message: from a second car on a highway they
lit its low-pressure warning. After two days of tests its tire control unit crashed and
a dealer had to replace it. At one message a minute, a fast car is hard to catch.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your tires can broadcast an ID number... and strangers can listen in. | [1] Abstract, §4 |
| 2 | Rio | My tires can talk? | — |
| 3 | Mina | Many can. There's a tiny sensor inside the wheel. It checks the air, then radios your dashboard. That's how the warning light knows. | [1] §1, §2 |
| 4 | Rio | Okay, that's actually useful. | — |
| 5 | Mina | It is. But the cars around you are doing it too. So each sensor adds its own number. Think of a name tag that never changes. | [1] §2 (ID filters out other cars), §3.2 (IDs don't change) |
| 6 | Mina | And the message wasn't encrypted. It's like a postcard. Anyone with the right radio could read it, from up to forty meters away. | [1] §3.2, §4.2 (10.7 m, or 40 m with an amplifier) |
| 7 | Rio | So what? It's just tire pressure. | — |
| 8 | Mina | Four wheels, four name tags. Together, they point to one car. So a listener could know you came back, without seeing your plate. | [1] §3.2 (false match very unlikely), §4.4 |
| 9 | Mina | Now the twist. The car believed what it heard. The team drove beside their own car, on a highway, and sent a fake message. The warning light came on. But the tire was fine. | [1] §5.1: no authentication; highway I-26, 55 and 110 km/h |
| 10 | Rio | That could make someone pull over! | [1] §1.1 raises this risk |
| 11 | Mina | That's the worry. And after two days of tests, the tire computer crashed. Restarting didn't fix it. Unplugging the battery didn't either. A dealer had to replace it. | [1] §5.2.3 |
| 12 | Mina | Now, a reality check. Each sensor speaks about once a minute, so a fast car is easy to miss. And this study is from 2010. Newer cars may differ. | [1] §4.3, §4.4; last sentence is my caution |
| 13 | Mina | So if that light comes on, don't ignore it. Slow down, pull in somewhere safe and busy, then check the tire. | General road-safety advice (mine) |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **encrypted** = "scrambled so only your car can read it"; **spoofing** = "sending a fake message that looks real".
"About 130 feet" converts 40 m. All ID numbers and the "Mon/Tue" log are invented examples, labelled as such.

## What I left out, and why
- How to decode, trigger or send the messages, and the equipment used: not needed, and it would read as instructions.
- Draining sensor batteries: a third idea in one Short.
- The 2026 follow-up: "Can't Hide Your Stride" (IEEE WONS 2026) reportedly logged over 20,000 cars in ten weeks. Its paper and official pages were blocked in this session, so it isn't used.
- Any claim of real-world attacks: the paper describes the researchers' own cars only.

## Sources
1. Ishtiaq Rouf, Rob Miller, Hossen Mustafa, Travis Taylor, Sangho Oh, Wenyuan Xu, Marco Gruteser, Wade Trappe, Ivan Seskar, "Security and Privacy Vulnerabilities of In-Car Wireless Networks: A Tire Pressure Monitoring System Case Study", USENIX Security 2010. Read from https://www.usenix.org/legacy/event/sec10/tech/full_papers/Rouf.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("tires") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 72.8 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, peak −3.0 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed after the preview: four scenes that switched too early because of a wrong trigger word; an arrow overlapping text; labels touching the panel edge; "0 pressure" changed to "low tire" to match the highway test; an unsourced "most of the time it's a real low tire" removed; the US rule reworded to match the paper.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Your Tires Can Broadcast an ID, and Strangers Can Listen 🛞
- **Description:**
  Your car's tires may be sending out a number that never changes. 🛞

  Many cars have a small radio sensor in each wheel that reports tire pressure. Researchers at the University of South Carolina and Rutgers found that each one also sent a fixed ID with no encryption, readable from up to 40 meters away. They even turned on a warning light in their own car from the next lane. The study is from 2010, and newer cars may differ. If your tire light comes on, don't ignore it: slow down, stop somewhere safe and busy, and check the tire.

  📄 Source
  • Rouf et al., "Security and Privacy Vulnerabilities of In-Car Wireless Networks: A Tire Pressure Monitoring System Case Study" (USENIX Security 2010): https://www.usenix.org/legacy/event/sec10/tech/full_papers/Rouf.pdf

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #cars #privacy #carsecurity #shorts
- **Tags:** cybersecurity, tire pressure sensor, TPMS, car tracking, car security, car hacking, privacy, spoofing, USENIX Security, tyre pressure, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
