# A song on a CD that took over a car (automotive attack surfaces): v1 (for owner review)

## Mechanism summary (every scene must match this)
The researchers studied a moderately priced, late-model sedan (100,000–200,000
built that model year; never named). It is run by under 30 ECUs, small
computers for the drivetrain, door locks, entertainment and more, connected by
CAN buses; the media player is on CAN too. The media player decodes WMA files
from CDs. One of its file-read functions made strong assumptions about input
length, and a path through the WMA parser let a file request reads of any
length; together they gave a buffer overflow. The team built a WMA file that
"plays perfectly on a PC but sends arbitrary CAN packets of our choosing when
played by our car's media player". They also compromised the car remotely
through its telematics unit's cellular connection, and showed that dialling the
car from an office phone and playing an encoded audio "song" into the call
"achieve[s] the same results and compromise[s] the car". With these footholds
they could unlock the doors, start the engine, disengage the shift lock and
bypass the immobilizer so an accomplice could enter and drive the car (in the
test only forwards and backwards), track its GPS location and record cabin
audio. They disclosed the results to industry and government stakeholders;
many of the specific vulnerabilities "have or will soon be addressed", and no
attacks in the wild were known. Recommendations include input validation,
letting ECUs be reflashed only from the bus with the smallest external attack
surface, and secure software updates.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A song on a CD took over a car. On a computer, it played perfectly. In the car, it sent hidden commands. | [1] §4.2 "We modified a WMA audio file such that, when burned onto a CD, plays perfectly on a PC but sends arbitrary CAN packets of our choosing when played by our car's media player" |
| 2 | Rio | A CD player is just a CD player. | — |
| 3 | Mina | Not in a modern car. Lots of little computers run it: engine, brakes, door locks, music. They talk over shared wires, the CAN bus: the car's internal network. | [1] §2 ECUs "oversee a broad range of functionality, including the drivetrain, brakes, lighting, and entertainment ... interconnected by common wired networks, usually a variant of the Controller Area Network (CAN)"; §4.1 "less than 30 ECUs ... door locks and entertainment functions ... interconnected via multiple CAN buses" |
| 4 | Rio | So the music player is on that network too? | [1] §3.1 "many such systems are now CAN bus interconnected" |
| 5 | Mina | Yes. Here's the twist. The player unpacks each song, and it trusted the file about its own size. Send too much, and data spills out of its box into nearby memory: a buffer overflow. | [1] §4.2 "one of the file read functions makes strong assumptions about input length and moreover ... there is a path through the WMA parser ... that allows arbitrary length reads to be specified; together these allow a buffer overflow" |
| 6 | Mina | That spill takes over the player, and their song sent its own messages onto the car's network. | [1] §4.2 "a file that, if played, gives us the ability to execute arbitrary code"; "sends arbitrary CAN packets of our choosing" |
| 7 | Rio | Who would play a stranger's CD? | [1] §3.1 delivery needs "social engineering to convince the user to play it" |
| 8 | Mina | Maybe nobody. So they phoned the car's built-in cell connection and played a special sound down the line. Took over again. No CD. No touching. | [1] §4.4 telematics unit with cellular connectivity; "By manually dialing our car on an office phone and then playing this 'song' into the phone's microphone, we are able to achieve the same results and compromise the car"; Abstract "remote exploitation is feasible via ... cellular radio" |
| 9 | Rio | Took over how much? | — |
| 10 | Mina | They unlocked the doors, started the engine and fooled the anti-theft system, so a helper could drive. They could also track the car and listen through its cabin microphone. | [1] §6 Theft "unlock the doors, start the engine, disengage the shift lock solenoid ... bypassing the existing immobilizer anti-theft measures ... allowing a unskilled accomplice to enter the car and drive it away. We have implemented this attack on our car"; Surveillance "record data from the in-cabin microphone ... capture the location of the car at all times" |
| 11 | Rio | Which car was it? | — |
| 12 | Mina | A popular mid-priced sedan, never named. Teams from UC San Diego and the University of Washington published it in twenty eleven, warned carmakers and the government, and many holes were fixed. No attacks were known in the wild. | [1] §4.1 "moderately priced late model sedan ... Between 100,000 and 200,000 of this model were produced"; author affiliations; USENIX Security 2011; §8 "We disclosed our results to relevant industry and government stakeholders ... many of the specific vulnerabilities identified in this paper have or will soon be addressed"; §6 "in the absence of any known attacks in the wild" |
| 13 | Rio | So what's the lesson? | — |
| 14 | Mina | Install your car's software updates. And builders: check every input's size, and never let the music player reprogram the rest of the car. | [1] §7.1 "secure (authenticated and reliable) software updates must also be considered"; "diligent input validation"; "ECUs ... should only be allowed to be reflashed from the bus with the smallest external attack surface". "Install your car's updates" is general advice following from the fixes being shipped as updates, not a quote. |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **CAN bus** = "the car's internal network"; **Buffer overflow** = "data spilling past its box into nearby memory".
Illustrations (not from the source): the 4-node bus diagram (the real car has under 30 ECUs on multiple buses), the CD and music note, the 8-cell memory row, and the red message arrows.

## What I left out, and why
- How the overflow was made to run code (BSS buffer, function pointers, serial-port debugger), the CD's hidden reflash file, the aqLink modem protocol and the authentication bug (~1 in 256 challenges, ~128 calls): advertiser-friendly rule (no how-to) and too detailed.
- The phone attack's first step needed that authentication bypass; the voice keeps it to "phoned the car ... played a special sound down the line", which is what the paper says the demo did.
- Bluetooth, the mechanics' diagnostic tool (PassThru) and tyre-pressure/FM-radio triggers: other attack paths in the paper, cut for length.
- The 1,000-miles-apart two-car demo: great detail, cut for length.
- In the theft test the helper only drove forwards and backwards (they didn't break the steering-column lock); the voice says "so a helper could drive", not "drove it away".
- No car brand or model: the paper doesn't name it.
- No real-world incident: the paper says none were known. The payoff is the disclosure and fixes.

## Sources
1. Stephen Checkoway, Damon McCoy, Brian Kantor, Danny Anderson, Hovav Shacham, Stefan Savage, Karl Koscher, Alexei Czeskis, Franziska Roesner, Tadayoshi Kohno, "Comprehensive Experimental Analyses of Automotive Attack Surfaces", 20th USENIX Security Symposium, 2011. Read in full from usenix.org: https://www.usenix.org/legacy/event/sec11/tech/full_papers/Checkoway.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "song" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 82.1 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 3.0 LU, true peak −2.2 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second, plus full-size spot frames. The renderer caught an 89.3 s first cut (trimmed to 82.1 s), 5 over-wide signs and one over-wide caption before rendering. No overlaps or clipping found after that.
- Remaining minor points: 82 s is above the 60–75 s sweet spot (within the 60–90 s limit); 40–82 s is signs over the rooftop scene (no diagram).

## YouTube metadata
- **Title:** This Song Hacked a Car 🎵🚗
- **Description:**
  A song on a CD played perfectly on a computer, and took over a car. 🎵🚗

  In 2011, researchers from UC San Diego and the University of Washington showed that a modern car's music player sits on the same internal network (the CAN bus) as its other computers. A specially built music file overflowed the player's memory (a buffer overflow) and then sent the car its own commands. They also took over the car just by phoning its built-in cell connection and playing a special sound down the line. From there they could unlock the doors, start the engine, fool the anti-theft system, track the car and listen through its cabin microphone. They reported everything to carmakers and the government, many holes were fixed, and no attacks were known in the wild. Lesson: install your car's software updates.

  📄 Source
  • Checkoway et al., "Comprehensive Experimental Analyses of Automotive Attack Surfaces", USENIX Security 2011

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #carhacking #infosec #hacking #shorts
- **Tags:** cybersecurity, car hacking, CAN bus, buffer overflow, automotive security, connected car, USENIX, hacking explained, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
