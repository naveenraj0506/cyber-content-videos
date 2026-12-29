# Covering your PIN may not be enough: v1 (for owner review)

## Mechanism summary (every scene must match this)
A camera above a cash machine's key pad films someone who hides the typing hand with the other
hand. The pad beeps the same way for every key, so the sound gives the moment of each press. A
neural network, trained on videos from the same or a similar pad, then works out each digit from
the position and movement of the hand. Cardaioli et al. (USENIX Security 2022) tested this with 58
volunteers on a simulated ATM. Within three tries it got 30% of 5-digit and 41% of 4-digit PINs;
78 people shown a sample of the videos got 7.92%. How the hand covers matters: resting on its side, 53%;
raised over the pad, 7%. A thief also needs the card. Real hidden cameras, used with card skimmers,
were documented with the NYPD (Scaife et al., USENIX Security 2018).

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Covering your PIN at the cash machine may not be enough. | [1] Abstract, §5 |
| 2 | Rio | But nobody can see my fingers! | — |
| 3 | Mina | They don't need to. Think of a puppet. You never see the fingers inside. But you can tell when they move. | Analogy for [1] §2.1 |
| 4 | Mina | Your hand gives clues too. It shifts a little for every key. And each key beeps, so a hidden camera knows exactly when you press. | [1] §2.1 (hand position and movement; timing from the feedback sound) |
| 5 | Rio | But who could read that? | — |
| 6 | Mina | Not people. Software. Researchers in Italy and the Netherlands filmed fifty eight volunteers, hiding their codes at a test machine. Then they trained a neural network, a program that learns from examples. | [1] §4.1, §4.2, §4.5 |
| 7 | Mina | They allowed three guesses. People watching the videos got about eight percent of the codes. The software got thirty. And with four digit codes, forty one. | [1] Abstract, §5 (29.7% and 41.1%, Mixed scenario), §7.2 (7.92%) |
| 8 | Rio | So covering is pointless? | — |
| 9 | Mina | No! Here's the twist. It matters how you cover. With a hand resting on its side, the software got about half. With a hand raised over the whole pad? Just seven percent. | [1] Appendix C, Table 3 (Mixed: Side 0.53, Over 0.07) |
| 10 | Mina | And a thief would still need your card. But that part is real. New York police have found skimmers, gadgets that copy cards, working with tiny cameras hidden behind the lights. | [1] §2.1; [2] §3 (cameras behind ATM light fixtures, 1 mm pinhole, NYPD cases July 2016 to November 2017) |
| 11 | Mina | So lift your hand, and roof over every key. | [1] Appendix C ("Side ... should be avoided"), §6 (full coverage works best) |
| 12 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **neural network** = "a program that learns from examples"; **skimmer** = "a hidden gadget that copies your card".
The hands, the puppet and the machine are drawings.

## What I left out, and why
- **The other set-ups:** 53% and 7% come from the best-scoring one (trained on two pads). With one pad they were 30% and 12%, and with a pad the software had never seen, 12% and 10%. The direction is the same, the size isn't. The screen says "attack trained on two pads, small test group".
- **16 volunteers who covered badly** were left out of the test videos, so the test is about careful people.
- **Shields:** covering 75% of the pad with a shield barely helped; covering 100% cut success to 1%. Too much for one Short.
- **How to build it:** no camera, model or set-up details beyond the idea.
- **No claim that criminals use this software.** I found none, so the video says only that the cameras and skimmers are real.

## Sources
1. Matteo Cardaioli, Stefano Cecconello, Mauro Conti, Simone Milani, Stjepan Picek, Eugen Saraci (University of Padua, TU Delft), "Hand Me Your PIN! Inferring ATM PINs of Users Typing with a Covered Hand", USENIX Security 2022. https://www.usenix.org/system/files/sec22-cardaioli.pdf
2. Nolen Scaife, Christian Peeters, Patrick Traynor (University of Florida), "Fear the Reaper: Characterization and Fast Detection of Card Skimmers", USENIX Security 2018. https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-scaife.pdf (abstract and §3 read)

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("PIN") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 63.7 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −3.0 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed preview frames of each scene and one frame per second of the final video. Fixed after the preview: the covering hand looked like a fist and hid the pad, so it was redrawn and the hook and cover now show a cash machine; "gaps give it away" became "the weakest way to cover", because the paper doesn't give a reason.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** You Cover Your PIN. Is It Enough? 🏧
- **Description:**
  Your hand can give away your PIN, even when it hides the keys. How you cover makes a big difference. 🏧

  Researchers from the University of Padua and TU Delft filmed 58 volunteers typing covered PINs on a simulated cash machine. Software trained on the hand movements guessed 30% of 5-digit and 41% of 4-digit PINs within three tries. A hand resting on its side did worst (53% guessed), and a hand raised over the whole pad did much better (7%), in their best-scoring test. This was a lab study with a small test group, and a thief would also need your card. Hidden cameras and card skimmers are real, though: a 2018 study documented ones found by the New York police.

  📄 Sources
  • Cardaioli et al., "Hand Me Your PIN!" (USENIX Security 2022): https://www.usenix.org/conference/usenixsecurity22/presentation/cardaioli
  • Scaife et al., "Fear the Reaper" (USENIX Security 2018): https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-scaife.pdf

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #atm #pin #moneysafety #shorts
- **Tags:** cybersecurity, ATM, PIN code, card skimmer, ATM safety, hidden camera, neural network, AI, bank card, money safety, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
