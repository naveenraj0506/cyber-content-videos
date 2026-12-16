# Smudge attacks (finger-oil trails give away a phone's unlock pattern): v1 (for owner review)

## Mechanism summary (every scene must match this)
Fingers leave oily residue (smudges) on touch screens. The Android unlock
pattern joins at least 4 of the 9 dots on a 3×3 grid, each dot once, so there
are 389,112 valid patterns, and after 20 failed tries the phone asks for the
user's Google username and password. A clean screen is mostly reflective (like
a mirror) while a smudge is mostly diffuse (it scatters light), so almost any
directional light that isn't at the exact mirror angle to the camera makes the
smudge show up in a photo, with at most a small contrast tweak. The researchers
photographed an HTC G1 and a Nexus One under 188 lighting and camera setups.
When the pattern was entered after the screen touched a face (as after a phone
call), it was at least partly visible in ~96% of setups and fully in 68%; with
light touches, partly in over 30% and fully in 14%. At every change of
direction the new stroke overwrites part of the old one, so the stroke order,
and therefore the exact pattern, can often be read. After the phone was wiped
and pocketed, the pattern was still rated fully readable in every case, but the
direction was often lost, leaving two candidates (forwards or backwards). One
phone kept a smudge for over a month. The authors say smudge attacks may also
apply to touch-screen ATMs, voting machines and store PIN pads, and conclude
that the Android pattern should be strengthened.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your phone's lock pattern is written right on the screen... in finger grease. | [1] Abstract "Oily residues, or smudges, on the touch screen surface, are one side effect of touches from which frequently used patterns such as a graphical password might be inferred" |
| 2 | Rio | I can't see anything on mine. | — |
| 3 | Mina | Tilt it under a lamp. Clean glass acts like a mirror, but the oily trail your finger leaves scatters light. So from the right angle, it shows up. | [1] §5.4 "a clean touchscreen surface is primarily, but not entirely, reflective, while a smudge is primarily, but not entirely, diffuse ... virtually any directional lighting source that is not positioned exactly at a complementary angle to the camera will render a recoverable image of the smudge"; §4.1 "Reflective surfaces (such as mirrors)... Diffuse surfaces ... disperse light in all directions" |
| 4 | Rio | There are thousands of possible patterns, though. | — |
| 5 | Mina | Three hundred eighty-nine thousand. And after twenty wrong tries, the phone asks for your Google account. But one photo of the smudge can shrink that to two... or just one. That's a smudge attack: reading a secret from finger oil. | [1] §3 "the password space of the Android password pattern contains 389,112 possible patterns"; fn 5 "Android smartphones require the user to enter a Google user-name and password to authenticate after 20 failed pattern entry attempts"; §6 "perfect pattern retrieval with directionality is possible, reducing the possibilities to 1"; §5.3 "reduced the likely pattern space to 2"; Abstract "such smudge attacks" |
| 6 | Rio | A smudge can't show which way I drew it. | — |
| 7 | Mina | Here's the twist: often it can. At every turn, the new stroke smears over the end of the old one. Follow the overlaps, and you get the order. | [1] §5.1 "in many of the setups, the directionality of the smudges can be easily discerned. That is, the order of the strokes can be learned ... At each direction change, a part of the previous stroke is overwritten by the current one" |
| 8 | Rio | Then I'll wipe it on my jeans. | — |
| 9 | Mina | They tested that. Wiped, pocketed, sat on... the pattern still showed in every test. Only the direction got lost: two guesses, forwards or backwards. | [1] §5.3 scenarios: "the user first intentionally wipes the phone, places it in her pocket, and removes it ... places the phone in her pocket, sits down, stands up"; "Surprisingly, in all cases the smudge was classified as perfectly retrievable ... The directionality of the smudge often could no longer be determine[d] ... the pattern in the forward and reverse direction" |
| 10 | Rio | Who found this? | — |
| 11 | Mina | Researchers at the University of Pennsylvania, in twenty ten. After a phone call, when your cheek smears the screen first, they read the whole pattern in two-thirds of their photo setups. One phone kept a smudge for over a month. | [1] author affiliation; USENIX WOOT 2010; §5.1 Phone C "pattern entered after the phone has been held in contact with a face, as would happen after a phone call ... in 68% of the setups, the complete pattern was retrieved"; fn 1 "One smartphone in our study retained a smudge for longer than a month" |
| 12 | Rio | Is it just phones? | — |
| 13 | Mina | They warn it could work on touchscreen ATMs, voting machines and store PIN pads too. | [1] §1 "smudge attacks may apply to a significantly larger set of devices, ranging from touch screen ATMs and DRE voting machines to touch screen PIN entry systems in convenience stores" |
| 14 | Rio | So how do I stay safe? | — |
| 15 | Mina | Wipe the screen properly after you unlock, not just a quick rub. And the researchers' verdict: the pattern lock needs strengthening. | [1] §5.3 "Clearly, a user can forcefully wipe down her phone until the smudge is no longer present" (vs. incidental wiping, which left it readable); §8 "The Android password pattern, in particular, should be strengthened" |
| 16 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (1 term): **Smudge attack** = "reading a secret from finger oil". "Reflective"/"diffuse" are said as "acts like a mirror" / "scatters light".
On-screen numbers (389,112; 20 tries; 389,112 → 2 → 1; 2/3 of setups; over a month; USENIX WOOT 2010) are from the paper. Illustrations (not from the source): the mirror-vs-scatter diagram, the phone with a "Z" pattern (the paper used a different test pattern), the lamp, camera, jeans pocket, the stroke-overlap close-up and the 1–7 order badges.

## What I left out, and why
- Camera model, lens angles, lighting gear and photo-editing details: advertiser-friendly rule (no how-to), and too detailed for 80 s.
- The "92% partial / 68% full" figure in the abstract vs "~96%" in §5.1: I only use the full-pattern number (68%, "two-thirds"), which both agree on.
- Worst case (light touches: full pattern in 14% of setups): not voiced; the voice says "often" and "two-thirds of their photo setups" for the best case after a call.
- Usage-noise results (dots/streaks from other apps) beyond the cheek case, and the human-factors guessing analysis (158,410 "likely" patterns): too much for one Short.
- The finding that one long, twisty pattern contrasted *better* against app smudges: interesting but from a single test, so left out.
- No claim about today's phones: the study used 2010 phones (HTC G1, Nexus One); the voice says "in twenty ten".
- No real-world incident is reported in the paper; the closing payoff is the authors' own warning about ATMs, voting machines and PIN pads.

## Sources
1. Adam J. Aviv, Katherine Gibson, Evan Mossop, Matt Blaze, Jonathan M. Smith, "Smudge Attacks on Smartphone Touch Screens", 4th USENIX Workshop on Offensive Technologies (WOOT '10), 2010. Read in full from usenix.org: https://www.usenix.org/legacy/event/woot10/tech/full_papers/Aviv.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "lock" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 77.9 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.7 LU, true peak −2.7 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders. Fixed after the first: hook headline nearly edge to edge (smaller font), "2nd, on top" label touching the vertical stroke (moved left).
- Remaining minor points: the "thousands of patterns" sign shows on the empty diagram screen for ~0.25 s as it rises (same as earlier videos); 46–78 s is signs over the rooftop scene (no diagram).

## YouTube metadata
- **Title:** Your Unlock Pattern Is Written in Finger Grease 👆
- **Description:**
  Your phone's unlock pattern can be read off the screen from the oily trail your finger leaves. 👆

  Smudge attacks (USENIX WOOT 2010): clean glass reflects light like a mirror, but finger oil scatters it, so with light from the side the trail shows up in a photo. There are 389,112 possible Android unlock patterns, but a photo of the smudge can shrink that to two, or even one, because every turn leaves an overlap that gives away the order. Wiping the phone on your jeans didn't erase it, and after a phone call the researchers read the whole pattern in two-thirds of their photo setups. One phone kept its smudge for over a month. Defences: wipe the screen properly, and the researchers' verdict: the pattern lock needs strengthening.

  📄 Source
  • Aviv, Gibson, Mossop, Blaze, Smith, "Smudge Attacks on Smartphone Touch Screens", USENIX WOOT 2010

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #android #privacy #infosec #shorts
- **Tags:** cybersecurity, smudge attack, android pattern lock, unlock pattern, touch screen, phone security, side channel, privacy, USENIX, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
