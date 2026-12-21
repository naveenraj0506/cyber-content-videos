# A song that crashes hard drives (acoustic resonance attack + CVE-2022-38392): v1 (for owner review)

## Mechanism summary (every scene must match this)
A spinning hard drive (HDD) stores data on platters that turn at 5,400 or
7,200 rpm, with a read/write head positioned very close to the platter. Data is
packed very densely (over 1.2 gigabits per square inch), so the head must be
placed precisely: even a small displacement makes the drive malfunction.
Every object has resonance frequencies at which even small forces cause large
vibrations. Princeton researchers (Shahrad et al., arXiv 2017) played a steady,
audible tone (2–20 kHz) from a speaker near a drive. At frequencies matching
the platters' resonance (each model has its own windows, some only a few hertz
wide), the platters vibrate, the drive's seek control can't compensate, and
the head can't stay on the right spot (seek errors). Reading and writing
halted completely on all 4 drive models tested; the data itself wasn't
corrupted. Farthest success: 71 cm (92.8 dBA). No ultrasound (>20 kHz) tone
worked. Through a CCTV recorder's case (8.5 kHz, 15 cm), "Disk lost!" appeared
after ~230 s, recordings were interrupted and that footage was permanently
lost. A desktop PC (tone at its airflow opening, 25 cm): file copies stopped
within 5 s; Windows 10 blue-screened after 5 min; Ubuntu became unresponsive
after 1.5 min (Fedora 2 min). Proposed defence: better seek control in the
drive. Separately, CVE-2022-38392 (published 2022) records that certain
5400 RPM drives for laptops and other PCs from approximately 2005 malfunction
and crash the system via a resonant-frequency attack using the audio of the
Rhythm Nation music video.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A song can crash certain laptops... and it has an official security bug number. | [2] "Certain 5400 RPM hard drives, for laptops and other PCs ... denial of service (device malfunction and system crash) via a resonant-frequency attack with the audio signal from the Rhythm Nation music video" (a CVE ID is the official number) |
| 2 | Rio | Wait. A song? Which song? | — |
| 3 | Mina | Hold that thought. Inside a spinning hard drive, disks turn thousands of times a minute, and a tiny head hovers just above them, reading the data. | [1] §II.B platters "spin at either 5,400 or 7,200 rotations per minute"; "read-write heads, which are positioned very close to platters" |
| 4 | Mina | The data is packed so tightly, the head must hit exactly the right spot. Nudge it, and it misses. | [1] §III.A "over 1.2 gigabits can be stored on an area of one square inch ... even a small displacement of the head leads to malfunctioning of the HDD" |
| 5 | Rio | So... just don't shake the computer? | — |
| 6 | Mina | You don't have to touch it. Everything has a resonance: a note that makes it shake the hardest. Like pushing a swing at just the right moment. | [1] §II.A "At resonance frequencies, even small forces ... can create large-amplitude oscillations"; §III.B "attackers can neither directly control nor touch the HDD" (swing analogy is mine) |
| 7 | Mina | Princeton researchers aimed a speaker playing one steady tone at hard drives. At each drive's own notes, the disks started to wobble. | [1] authors (Princeton; M. Chiang listed at Purdue); §IV.A speaker fed by a function generator; Table I per-model attack frequencies; §VI "sound waves close to natural eigenfrequencies of HDD platters to cause rotational vibrations" |
| 8 | Rio | And then? | — |
| 9 | Mina | Here's the twist. Reading and writing stopped completely, on all four drives they tested. From up to seventy centimetres away. | [1] §I "our attack can completely halt the read/write operations of all experimented models"; Table I (4 models); §IV.C "farthest successfully performed attack was at the distance of 71 cm (92.8 dBA)" |
| 10 | Mina | Next, a security camera recorder. After about four minutes: disk lost. The recording broke off, and that footage was gone for good. | [1] §V.A ZOSI DVR, 8.5 kHz; "After around 230 seconds ... 'Disk lost!' ... recordings had been interrupted ... the video footage was permanently lost"; 15 cm through the case |
| 11 | Mina | A desktop PC? Windows crashed to a blue screen. Linux froze. | [1] §V.B + Table II: Windows 10 blue screen (5 min); Ubuntu 16.04 unresponsive OS (1.5 min); 25 cm towards the airflow opening |
| 12 | Rio | Okay, now tell me. Which song? | — |
| 13 | Mina | In twenty twenty-two it got a bug number: certain laptop drives from around two thousand five could crash from one music video's audio... Janet Jackson's Rhythm Nation. | [2] CVE-2022-38392, datePublished 2022-08-17; description quoted above. The CVE names "the Rhythm Nation music video"; Janet Jackson is that song's artist (the only fact here not in the record's text) |
| 14 | Mina | The fix is inside the drive: steadier head control. And ultrasound didn't work, only sounds you can hear. | [1] §VI "the primary means of fortifying against this attack is to improve the seek control mechanisms of hard drives"; §IV.B "we were not able to find any ultrasound (>20KHz) attack frequencies" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **read head** = "the tip that reads data, just above the spinning disk"; **resonance** = "the note that makes an object shake the hardest". ("CVE" is explained on screen as "the public list of known security bugs", not used as a spoken term.)
On-screen numbers: 5,400 or 7,200 turns a minute; over 1.2 billion bits per square inch; Princeton, 2017; 4 of 4 drive models halted; farthest 71 cm (92.8 dBA); recorder: 15 cm, ~4 minutes, "Disk lost!"; PC: 25 cm, Windows 10 blue screen (5 min), Ubuntu froze (1.5 min); CVE-2022-38392, certain 5,400 rpm drives for laptops and PCs, ~2005, malfunction + system crash. Illustrations (not from the source): the drive, track, swing, resonance curve, camera, monitor and music-note drawings; the ":(" blue screen is a generic drawing.

## What I left out, and why
- Exact attack frequencies per model and the speaker angle maps: not needed to understand it, and closer to a recipe.
- Fedora (2 min) and "Error 1962: No operating system found": cut for length (Ubuntu stands in for Linux).
- The "memory buffer overflow" explanation for the lost footage: one idea per scene; the outcome (footage gone) is what matters.
- How the song actually triggered it, and which laptops: the CVE's own references (a Microsoft developer blog post and Seagate's security page) were blocked from this session, so the video says only what the CVE record says. The Princeton paper predates the CVE and doesn't mention the song; the video presents them as two separate facts linked by the same physics ("resonant-frequency attack").
- Solid-state drives: the sources don't discuss them, so no claim is made.
- The 1.2 gigabits figure is described in the paper as state-of-the-art areal density, cited from a Seagate talk; shown as "over 1.2 billion bits on one square inch".

## Sources
1. Mohammad Shahrad, Arsalan Mosenia, Liwei Song, Mung Chiang, David Wentzlaff, Prateek Mittal (Princeton University; Purdue University), "Acoustic Denial of Service Attacks on HDDs", arXiv 1712.07816 (Dec 2017). Read in full: https://arxiv.org/abs/1712.07816 (the arXiv copy doesn't name a peer-reviewed venue)
2. CVE-2022-38392 (MITRE), CVE record, read in full: https://github.com/CVEProject/cvelistV5/blob/main/cves/2022/38xxx/CVE-2022-38392.json (NVD page: https://nvd.nist.gov/vuln/detail/CVE-2022-38392, blocked here)

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No part of the song is played; no logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("song") within 1.5 s, end tail 1.1 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 76.3 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, true peak −2.5 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a pre-render and of the final video, plus full-size spot frames. Fixed after the first contact sheet: the CVE number appeared twice on one screen (headline changed to "an official bug number"); "hovers, never touches" label overclaimed (now "sits just above the disk"); the music note touched the "trigger" line; Rio was mid-blink on the cover; first cut was 78.4 s (trimmed lines 3, 4, 7, 13, 14).
- Remaining minor points: question signs show for ~0.3 s while the diagram screen rises (e.g. 22–23 s), same as earlier videos; 67–76 s is signs over the rooftop scene; 76.3 s is just above the 60–75 s sweet spot.

## YouTube metadata
- **Title:** This Song Can Crash Certain Laptops. It Has a CVE. 🎵
- **Description:**
  A song that crashes laptops sounds like a myth. It's an official security bug: CVE-2022-38392. 🎵

  Spinning hard drives keep a tiny read head just above disks turning thousands of times a minute, and the data is packed so tightly that a small nudge makes it miss. Everything has a resonance: a note that makes it shake the hardest. In 2017, Princeton researchers played a single steady tone at hard drives and found that, at each drive's own notes, reading and writing stopped completely on all 4 models they tested, from up to 71 cm away. A security camera recorder showed "Disk lost!" after about 4 minutes and lost that footage; a desktop PC blue-screened on Windows and froze on Linux. Ultrasound didn't work, only audible sound. The fix they point to: better head control inside the drive.
  In 2022, CVE-2022-38392 recorded that certain 5,400 rpm laptop drives from around 2005 could crash from the audio of the Rhythm Nation music video.

  📄 Sources
  • Shahrad, Mosenia, Song, Chiang, Wentzlaff, Mittal, "Acoustic Denial of Service Attacks on HDDs" (arXiv 1712.07816)
  • CVE-2022-38392 (MITRE CVE record)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #hardware #harddrive #infosec #shorts
- **Tags:** cybersecurity, hard drive, resonance, CVE-2022-38392, rhythm nation, acoustic attack, hardware security, infosec, denial of service, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
