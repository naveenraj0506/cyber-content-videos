# GhostTouch (fake touches without touching the screen): v1 (for owner review)

## Mechanism summary (every scene must match this)
A capacitive touchscreen is a grid of transparent transmitting (TX) and
receiving (RX) electrodes. The touch controller excites the TX lines one at a
time (the scan driving method) and measures the charge on the RX lines; a
finger absorbs part of the electric field at a TX/RX crossing, and that drop in
capacitance is reported as a touch. Electromagnetic interference (EMI) is
already known to cause self-tapping touchscreens (reports involving fluorescent
lights and faulty chargers). GhostTouch emits short EMI bursts from an antenna
millimetres to 40 mm from the screen; the burst couples into the RX electrodes
and induces a false signal. Timing the burst to the moment a chosen TX line is
scanned, and repeating it every scan period, puts a fake tap at that crossing;
making the period slightly longer or shorter than the scan period moves the
point, which gives swipes. Threat model: a phone face down on a table with the
equipment hidden under it (e.g. a café, library or meeting room). Results: 9 of
11 phone models vulnerable (6 with precise placement), up to 40 mm; a fake
swipe answered a phone call in 10 of 10 tests; pressing a button,
swipe-to-unlock and entering a PIN the attacker already knew were also
demonstrated, plus a malicious Bluetooth connection on an iPhone SE (2020). The
iPhone 12 and Huawei Mate 40 Pro were not affected. Countermeasures: shielding
and stronger excitation signals, detecting touches whose press-to-lift time is
too short for a human, and identity verification (fingerprint, face, PIN)
before high-risk actions such as connecting a Bluetooth device.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Nobody touched this phone... but it just answered a call. | [1] Abstract "inject fake touch points into a touchscreen without the need to physically touch it"; "answering an eavesdropping phone call" |
| 2 | Rio | A ghost? Phones don't tap themselves. | — |
| 3 | Mina | Sometimes they do. Faulty chargers and fluorescent lights have made touchscreens tap on their own. | [1] §1 "there are numerous reports about unresponsive, self-tapping and malfunctioning touchscreens caused by EMI emitted through fluorescent lights [6] and faulty chargers [28, 41, 43]" |
| 4 | Mina | Your touchscreen is a grid of invisible wires. It checks one row at a time, super fast. Where your finger touches, it soaks up a little electric charge, and that dip is a tap. | [1] §2 "The touch sensor consists of a grid of transmitting (TX) and receiving (RX) electrodes made of transparent conductive materials"; "exciting all TX electrodes in turn"; "When a finger touches the screen, it absorbs a part of the electric field and changes the mutual capacitance ... a touch point at the intersection of RX and TX is detected"; "the charge stored in the screen gets drawn to the finger" |
| 5 | Rio | So how do you fake a finger? | — |
| 6 | Mina | Here's the twist. A burst of electromagnetic interference, invisible energy from an antenna, can cause the same dip. Fire it just as the phone checks one row... and a fake tap appears right there. | [1] §1 "The core idea is to interfere with the capacitance measurement of touchscreens using electromagnetic signals, which are injected into the receiving electrodes"; §3 Fig. 5 capacitance "decreases dramatically" under EMI; §5.2.1 "synchronize our interference signal with the TX scanning ... a fake touch point will appear at the intersection of the interfered RX electrode and the 2nd TX electrode" |
| 7 | Mina | Shift the timing a little each round, and the tap slides into a swipe. | [1] §5.2.2 "We can easily achieve touch movement along both directions of the RX electrodes by setting the transmitting period T higher or lower than the scanning period Tp" |
| 8 | Rio | Can someone really pull that off? | — |
| 9 | Mina | It's called GhostTouch. Picture an antenna hidden under a café table, and your phone lying face down on top. It worked on nine of eleven phone models tested, from up to four centimeters. In tests, fake swipes answered a phone call ten times out of ten. | [1] title; §1 "In places like a cafe, library, meeting room ... people might place their smartphone face-down on the table. An attacker may embed the attack equipment under the table"; §6.5 Table 2 "Nine phones are vulnerable to the attack"; "We were capable to achieve a distance of up to 40mm"; §6.4 "we answer the phone call successfully in all the 10 tests" |
| 10 | Mina | It even typed in a PIN the attacker already knew. | [1] §6.4 "Entering a password: Once the attacker acquires the information of the password either by shoulder surfing or social engineering ... We were able to enter the PIN codes successfully" |
| 11 | Rio | So how do you stop a ghost? | — |
| 12 | Mina | Better shielding inside the screen. Some phones, like the iPhone 12, already resisted. Phones can also reject taps too brief to be human, and ask for your fingerprint before risky actions. | [1] §7 "adding electromagnetic shielding is effective to block EMI"; Table 2 iPhone 12 "×"; §7 "certain smartphones are less vulnerable ... which could be due to better electromagnetic shielding or effective validation"; "the GhostTouch attack can be detected utilizing the touch interval between pressing and lifting the finger"; "identity verification needs to be conducted when executing high-risk actions ... verify his fingerprint, face or provide his PIN" |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions: **Electromagnetic interference** = "invisible energy that disturbs electronics" (the only technical term). Electrodes are called "invisible wires" and capacitance "electric charge"; TX/RX and scan driving are described as "checks one row at a time".
Illustrations (not from the source): the phone grid, the highlighted row ("row 3"), the finger, the antenna and burst arcs, the swipe trail, the lamp and charger icons, the café-table picture. The table scene is labelled "picture a café table" because it is the paper's threat model; the lab tests held the antenna a few mm over the screen. On-screen numbers (9 of 11 models, 4 cm, 10 of 10 tests, iPhone 12, USENIX Security 2022) are from the paper.

## What I left out, and why
- Frequencies, pulse settings, antenna types, the ChipSHOUTER and the phone locator: advertiser-friendly rule (no step-by-step attacks).
- Implanting malware via a link and malicious Wi-Fi/Bluetooth connections: second ideas and too attack-oriented for this format (the iPhone SE Bluetooth demo is only mentioned here).
- The "thousand-dollar hotel room" anecdote (footnote 1): the paper cites a news report, not its own result, so it's left out.
- "Six of eleven precisely": the voice says "worked on nine of eleven", which matches Table 2's "Nine phones are vulnerable".
- Vendor disclosure or patches: the paper has no disclosure section, so the video makes no claim about vendors' responses or today's phones. No claim of attacks in the wild.
- The coil buzz (38 to 44 dB): a detail; not needed for the story.

## Sources
1. Kai Wang, Richard Mitev, Chen Yan, Xiaoyu Ji, Ahmad-Reza Sadeghi, Wenyuan Xu, "GhostTouch: Targeted Attacks on Touchscreens without Physical Touch", 31st USENIX Security Symposium, 2022, pp. 1543–1559. Read in full from usenix.org: https://www.usenix.org/conference/usenixsecurity22/presentation/wang-kai (PDF https://www.usenix.org/system/files/sec22-wang-kai.pdf).

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No company or product logos; iPhone is named only as text, as in the paper.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "touched" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 70.6 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.6 LU, peak −1.9 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 5 renders. Fixed: "fire as row 3 is checked" touched the panel edge (now "timed to row 3"), ~3 s of empty right half on the grid screen (now "rows + columns", which then collided with the scan arrow and now disappears when the scan starts), and the café-table picture's "hidden antenna" label overlapped the antenna and a table leg (twice; table widened).
- Remaining minor points: the "a ghost?" sign shows on the empty diagram screen for ~0.25 s as it rises (same as earlier videos); the right half of the EMI screen shows only the antenna for ~4 s before the burst appears.

## YouTube metadata
- **Title:** Nobody Touched This Phone. It Answered a Call Anyway 👻
- **Description:**
  Nobody touched this phone, but it answered a call. 👻

  GhostTouch (USENIX Security 2022): your touchscreen is a grid of invisible wires that checks one row at a time, and a finger shows up as a tiny dip in electric charge. A burst of electromagnetic interference from an antenna can cause the same dip. Fire it just as the phone checks one row and a fake tap appears there; shift the timing a little each round and the tap becomes a swipe. With a phone lying face down on a table and the antenna hidden underneath, it worked on 9 of 11 phone models from up to 4 cm, answered a phone call in 10 of 10 tests, and typed in a PIN the attacker already knew. Defences: better shielding (the iPhone 12 already resisted), rejecting taps too brief to be human, and asking for your fingerprint before risky actions.

  Part of our "things your devices sense that you can't" series. See also: Light Commands and DolphinAttack.

  📄 Source
  • Wang, Mitev, Yan, Ji, Sadeghi, Xu, "GhostTouch: Targeted Attacks on Touchscreens without Physical Touch", USENIX Security 2022

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #smartphone #infosec #touchscreen #shorts
- **Tags:** cybersecurity, GhostTouch, touchscreen, electromagnetic interference, EMI, smartphone security, ghost touch, phone hacking explained, mobile security, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
- **Note:** only keep the "See also" line if Light Commands and DolphinAttack are published first.
