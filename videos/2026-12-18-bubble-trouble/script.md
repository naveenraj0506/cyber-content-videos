# Bubble Trouble (how you fill in bubbles can identify you): v1 (for owner review)

## Mechanism summary (every scene must match this)
Filling in a bubble on a test, survey or ballot looks like the same act for
everyone, but people still vary in how hard they press, the drawing motion
they use, and how completely they darken the circle. Princeton researchers
(Calandrino, Clarkson, Felten, USENIX Security 2011) took 92 high-school
surveys whose name page had been removed before they got them, scanned them at
1200 DPI, and described each pencil-filled bubble with 804 features (PCA plus
shape and shading measured in 24 slices of the circle). A machine-learning
model trained on 12 bubbles per person was then shown 8 other bubbles per
person: its first guess named the right person 51.1% of the time (random
guessing: about 1 in 92), the right person was in its top 3 guesses 75% of
the time and in its top 10 92.4%. It still worked on lower-resolution scans
(45.1% at 150 DPI, 36.4% at 48 DPI). Good uses: spotting when someone else
filled in a test, or ballot-box stuffing. Bad uses: bubble marks are a
behavioural biometric that can undermine the secret ballot and anonymous
surveys. Some jurisdictions publish ballot scans (Humboldt County, California,
at 300 DPI, where results were nearly as good as at 1200 DPI), and anyone with
bubbles known to come from a person (e.g. an employment application) could
narrow down that person's ballot to one or a few candidates. Mitigations:
don't retain or release scans, cover marks with solid circles before
release, and use marking methods with less room for variation (ink stampers,
line-drawing ballots).

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | The way you fill in a bubble on a test... can give away who you are. No name needed. | [1] Abstract "fill-in-the-bubble forms could convey a respondent's identity even in the absence of explicit identifying information"; standardized tests named in §1 |
| 2 | Rio | Come on. Every filled bubble looks the same. | [1] §1 "common perception suggests that bubble completion does not result in distinctive marks" |
| 3 | Mina | Think of handwriting. Even when you color in a circle, your hand has habits: how hard you press, which way you swirl, the little gaps you leave. | [1] §6 "bubble completion patterns are similar to handwriting"; §2 "opportunities for variation include the pressure applied to the drawing instrument, the drawing motions employed, and the care demonstrated in uniformly darkening the entire bubble"; Fig. 12 (flourish stroke), Fig. 15 (unmarked space) |
| 4 | Mina | That makes it a biometric: a trait of your body or behavior that points to you, like a fingerprint. | [1] §1 "enabling use of these markings as a biometric"; §6 "Behavioral biometrics ... Bubble completion patterns are a form of behavioral biometric"; fingerprints listed as a physical biometric |
| 5 | Rio | From one tiny circle? No way. | — |
| 6 | Mina | Here's the twist. In twenty eleven, Princeton researchers scanned ninety-two student surveys with the names removed. A computer studied each bubble's shape and shading, learning from twelve marks per person. | [1] Princeton, USENIX Security 2011; §3 "the first page contained direct identifying information and was removed prior to our access", 92 surveys scanned at 1200 DPI; §2.1 PCA + shape descriptors + colour distribution, 804 features; §3.1 "trained our model using twelve sample bubbles per respondent" |
| 7 | Mina | Then, shown eight new marks, its first guess named the right person about half the time. Random guessing gets about one percent. | [1] §3.1 "a total of eight test bubbles"; "our algorithm's first guess identified the correct respondent with 51.1% accuracy ... in the top ten guesses 92.4%"; §3.3 random guessing "approximately 1%" |
| 8 | Rio | So it catches cheaters? | — |
| 9 | Mina | It could, like spotting when someone else filled in your exam. But flip it. One California county posted its ballot scans online, sharp enough for this. Anyone holding a form you filled in, say a job application, could narrow down which ballot was yours. | [1] §4.1 "a surrogate could perform the entire test"; §4.2 "Some jurisdictions now release scanned images of ballots ... (e.g., Humboldt County, California [14], which releases ballot scans at 300 DPI)"; §3.3 / Fig. 7 "the 1200, 600, 300, and 150 DPI lines almost entirely overlap"; §4.2 "Given the ability to obtain bubble markings known to be from you (for example, on an employment application), that party can ... isolate one or a small subset of potential corresponding ballots" |
| 10 | Rio | Can we stop it? | — |
| 11 | Mina | Don't keep or publish the scans. Cover the marks with solid dots before release. Or use ink stamps and draw-a-line ballots, which leave less of you behind. | [1] §5.2 "a scanner need not retain image data for any longer than required"; §5.3 "cover the respondent's recorded choices with solid black circles"; §5.1 ink-marking devices that "stamp a circle of ink" and line-drawing (arrow) ballots "may provide less identifying information" |
| 12 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (1 term): **Biometric** = "a body or behavior trait that points to you".
On-screen numbers: Princeton 2011, 92 surveys, 804 measurements per bubble, 12 marks per person, 51% first guess from 8 marks, random 1 in 92 (~1%), top 10 guesses 92%, Humboldt County, California, 300 dpi. Illustrations (not from the source): the drawn bubbles (stylised, not the paper's scans), the three "habit" bubbles, the fingerprint icon, the survey forms with a crossed-out name strip, and the 24-slice overlay (it mirrors the paper's 24 sectors, Fig. 3).

## What I left out, and why
- The unauthorized-respondent test (~9% false positive / false negative): a second experiment, too much for one Short. The "catch a stand-in" line stays at the paper's "could" level.
- Exact ML details (PCA, SVM/SMO, Weka): not needed for a beginner; summarised as "a computer studied each bubble's shape and shading".
- Single-bubble results (5.3%) and gray-background results (42.3%): extra detail.
- Pattern voting and cut-apart ballots (§4.2): interesting but a second idea.
- No real case of anyone de-anonymizing a ballot this way is reported in the paper. The "incident" line is the real practice it cites: Humboldt County publishing ballot scans at 300 DPI. The video says "could narrow down", not that it has happened.
- This is a 2011 study on 92 people with pencil on round numbered bubbles. The paper itself says longitudinal and larger tests are needed. The voice says "In twenty eleven" and "about half the time"; it doesn't claim it works on everyone or on today's ballots.

## Sources
1. Joseph A. Calandrino, William Clarkson, Edward W. Felten (Princeton University), "Bubble Trouble: Off-Line De-Anonymization of Bubble Forms", 20th USENIX Security Symposium, 2011. Read in full: https://www.usenix.org/legacy/event/sec11/tech/full_papers/Calandrino.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "bubble" within 1.5 s, end tail 1.4 s, under 90 s. The renderer caught 2 over-wide signs on the first try (shortened).
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 68.5 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.8 LU, true peak −3.4 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second over 2 renders, plus full-size spot frames. Fixed after the first review: the "THE TWIST" card showed for under a second (now held until "Princeton"), the "RIGHT PERSON ~HALF THE TIME" headline touched its box (now "RIGHT ~HALF THE TIME"), the percent labels sat on the bar track, and the "presses hard" label touched the panel edge.
- Remaining minor points: 39–68 s is signs over the rooftop scene (no diagram), same as earlier videos.

## YouTube metadata
- **Title:** The Way You Fill In Bubbles Can Identify You ✏️
- **Description:**
  No name on the page? Your pencil marks can still point to you. ✏️

  Bubble Trouble (Princeton, USENIX Security 2011): filling in a bubble feels the same for everyone, but your hand has habits, like how hard you press, which way you swirl and the gaps you leave. Researchers scanned 92 student surveys with the names removed, measured each bubble's shape and shading, and trained a computer on 12 marks per person. Shown 8 new marks, its first guess named the right person about half the time (random guessing: about 1%). That could catch someone taking a test for you, but it could also weaken the secret ballot when ballot scans are published. Fixes: don't keep or publish scans, cover the marks before release, and use ink stamps or draw-a-line ballots.

  📄 Source
  • Calandrino, Clarkson, Felten, "Bubble Trouble: Off-Line De-Anonymization of Bubble Forms", USENIX Security 2011

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #privacy #elections #infosec #shorts
- **Tags:** cybersecurity, privacy, bubble forms, secret ballot, biometrics, de-anonymization, standardized tests, machine learning, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
