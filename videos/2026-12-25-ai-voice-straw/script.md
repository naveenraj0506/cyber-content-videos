# Some AI voices have a straw throat (deepfake detection by vocal tract): v1 (for owner review)

## Mechanism summary (every scene must match this)
Human speech is shaped by the vocal tract (tongue, jaw, lips), so only some airway
shapes are physically possible. Blue et al. (University of Florida, USENIX Security
2022) model the airway as a row of joined pipes and work backwards from a recording
to the shape that would have made it. AI-cloned voices have no body behind them, and
their estimated airways were often impossible: for the sound "doh", about the size
and shape of a drinking straw. Tuned on one voice-cloning tool, the detector caught
99.5% of fakes (99.9% precision, 2.5% false positives). The same settings failed on
nine samples from another company's tool, whose mistakes were different. After
retuning on that tool, all nine were caught.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Some AI voices have a throat problem... it's shaped like a drinking straw. | [1] §8.3, Figure 10: "approximately the size and shape of a drinking straw" ("some": one tool tested at scale) |
| 2 | Rio | AI doesn't have a throat! | — |
| 3 | Mina | Exactly. But you do. Air leaves your lungs, and your tongue, jaw and lips shape it into words. Like a trumpet, where a different pipe makes a different sound. | [1] §3.2 and its trumpet footnote |
| 4 | Mina | Try it. Say: who. Now say: has. Feel your mouth change shape? | [1] §6.1 "Reader Participation", same two words |
| 5 | Mina | That whole airway is your vocal tract. And it leaves clues in the sound. So a computer can work backwards, from a voice, to the shape that made it. | [1] §6.2 vocal tract estimator |
| 6 | Rio | And if the voice was cloned? | — |
| 7 | Mina | Then it's a deepfake. The AI copies the sound, but there's no body behind it. So a University of Florida team asked: what throat would make this? | [1] §3.3, §4 (synthetic audio "is not restricted by any physical structures") |
| 8 | Mina | Real voices gave a wide, uneven pipe. The fake gave a thin tube, about the size of a drinking straw. People just aren't built like that. | [1] §8.3, Figure 10: "no longer represents a regular human vocal tract" |
| 9 | Rio | So we can always catch them? | — |
| 10 | Mina | In their test, it caught over ninety-nine percent of the fakes. But here's the twist. On another company's AI, the same settings failed. | [1] §8.1: 99.5% recall; §8.4: "unable to successfully detect the Lyrebird audio" |
| 11 | Mina | That AI made different mistakes. Once they retuned it, they caught all nine samples. So detectors have to keep up. | [1] §8.4: nine samples, all detected with new features. Last sentence is my conclusion |
| 12 | Mina | And it matters. In twenty nineteen, a company reportedly sent money to a scammer, because of a fake copy of its CEO's voice. | [1] §1, citing Wall Street Journal, 2019 ("reportedly" kept) |
| 13 | Rio | Wait. Are our voices real? | — |
| 14 | Mina | Nope. We're AI too. So don't trust your ears. If a call asks for money, hang up, and call back on a number you already know. | True of this channel (Kokoro TTS); general advice (mine) |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **vocal tract** = "the airway from your voice box to your lips"; **deepfake** = "an AI-made fake copy of a real person".
"About 15 cm long" rounds the paper's 15.5 cm average. The pipe and mouth shapes are simplified drawings, labelled as such. The trumpet pipe notes are basic physics (mine).

## What I left out, and why
- Any claim about today's voice AIs: the study is from 2022 and tested older tools.
- Any claim that this detector would catch our own voices: it wasn't tested on them.
- The company's name (Lyrebird) and the politicians whose voices were used: not needed.
- The test on an attacker who adapts (about 130 days of training): too much for one Short.
- The amount stolen in 2019: the paper doesn't give it.

## Sources
1. Logan Blue, Kevin Warren, Hadi Abdullah, Cassidy Gibson, Luis Vargas, Jessica O'Dell, Kevin Butler, Patrick Traynor, "Who Are You (I Really Wanna Know)? Detecting Audio DeepFakes Through Vocal Tract Reconstruction", USENIX Security 2022. Read from https://www.usenix.org/system/files/sec22-blue.pdf
2. The 2019 CEO case is used only as [1] describes it, citing C. Stupp, "Fraudsters Used AI to Mimic CEO's Voice in Unusual Crime", Wall Street Journal, 2019. That article was not read.

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices), the video says so out loud, and the visuals are generated in code. No real person's voice is cloned or shown. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload, especially as the video is about AI voices. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("throat") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 77.2 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −3.0 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed: two scenes changing on the word "sound" instead of "so"; hook and cover text too close to the sides; "Fake AI voices" changed to "Some AI voices"; "no detector works forever" removed as an overclaim.
- Remaining minor points: signs or a blank panel show for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos. The length is slightly over the 60 to 75 s sweet spot.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Some AI Voices Have a Throat Like a Straw 🥤
- **Description:**
  Fake AI voices can sound human, but the throat behind them may be impossible. 🥤

  Your tongue, jaw and lips shape every word you say. University of Florida researchers worked backwards from recordings to the airway that would have made them. Real voices gave human shapes. One cloned voice gave a tube about the size of a drinking straw. Their detector caught 99.5% of fakes from the tool it was tuned on, with 2.5% false alarms, but it missed another company's AI until it was retuned. The study is from 2022, and voice AI has moved on since. If a call asks for money, hang up and call back on a number you already know. And yes, the voices in this video are AI.

  📄 Source
  • Blue et al., "Who Are You (I Really Wanna Know)? Detecting Audio DeepFakes Through Vocal Tract Reconstruction" (USENIX Security 2022): https://www.usenix.org/conference/usenixsecurity22/presentation/blue

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #deepfake #aivoice #scamalert #shorts
- **Tags:** cybersecurity, deepfake, AI voice, voice cloning, vocal tract, scam calls, CEO fraud, USENIX Security, University of Florida, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
