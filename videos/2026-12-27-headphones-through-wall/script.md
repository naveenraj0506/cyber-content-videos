# Someone next door could hear your headphones (InjectEave): v1 (for owner review)

## Mechanism summary (every scene must match this)
Sound signals inside headphones are too low in frequency to leak far as radio. Yan et al.
(HKUST Guangzhou and The Hong Kong Polytechnic University, USENIX Security 2026) beam a
steady radio wave at the device. The amplifier isn't perfectly linear, so it mixes the sound
onto that wave, which radiates back out and can be picked up and decoded. It was shown on
six headphones (three wired, three wireless), through a 30 cm concrete wall with one wireless
model, and up to 30 m away with an added power amplifier. On one desk phone the team also
sent a cloned voice into a call. Louder playback leaks more.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Someone next door could hear your headphones... through a wall. | [1] §5.1: adjacent room, 30 cm concrete wall |
| 2 | Rio | But they're on my ears! | — |
| 3 | Mina | Headphones need an amplifier. It makes a tiny signal strong enough to hear. But that signal is too weak to leak very far. | [1] §2.1, §3.3.1, §4.2.1 (for wired headphones the amplifier is in the phone or laptop) |
| 4 | Rio | So there's nothing to catch. | — |
| 5 | Mina | Not on its own. So the attacker sends a truck. An invisible radio wave, beamed at your headphones. | [1] §3.1, §3.2; the truck is my analogy for the paper's "piggyback" |
| 6 | Mina | Inside the amplifier, your sound hops on. Then the wave comes back out, carrying your call. That's a side channel. A secret that leaks by accident. | [1] §3.2 |
| 7 | Rio | Wouldn't I hear something odd? | — |
| 8 | Mina | The team found no noticeable difference. Even with the antenna right next to the headphones. | [1] §5.1 "Evaluation of Injection Perceptibility" (one model) |
| 9 | Mina | They tried it through thirty centimeters of concrete, on a test call. And out came this. Let's meet at the entrance of 221B Baker Street, at 6 PM tomorrow. | [1] §5.1 and Fig. 13 (test speech made with a computer voice) |
| 10 | Rio | That's Sherlock's address! | General knowledge |
| 11 | Mina | Now the twist. On a desk phone, they could also talk back. They cloned the boss's voice, and slipped fake words into the call. | [1] §5.2 (50 cm away, 20 cm wall) |
| 12 | Mina | Their kit fits in a suitcase. With extra power, it picked up headphones thirty meters away. | [1] §5.2, Fig. 17; §5.3 (separate test, $415 amplifier) |
| 13 | Mina | And spies used a cousin of this trick, decades ago. A bug called The Thing had no battery. It ran on radio, beamed in from outside. | [2] §1: "electromagnetic energy taken from an outside source", used for intelligence "in the mid-twentieth century"; [3] background: no power rail |
| 14 | Mina | Don't panic. It takes special gear, and someone nearby. But for a secret call, turn the volume down. Quieter sound leaks less. | [1] §3.4; §5.1 Fig. 14 (leak grows with volume); advice is mine |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **amplifier** = "makes a tiny signal strong enough to hear"; **side channel** = "a secret that leaks out by accident".
The "sounds the same" waves and the bug are simplified drawings and say so.

## What I left out, and why
- Radio frequencies, power settings and tuning steps: the authors withhold the frequencies on purpose, and this isn't a how-to.
- Smart fans and lamps leaking their settings: a separate story.
- "Turning it down makes you safe": the paper shows it still works at 65 dB, so the line only says quieter sound leaks less.
- Who gave The Thing to whom, and when: the NSA and CIA pages were blocked in this session, so only what two readable papers say is used.
- Any claim of use by criminals: the paper reports lab tests in controlled rooms.

## Sources
1. Haoran Yan, Ziyu Shao, Shuhao Zhang, Qinhong Jiang, Yan Long, "Injected and Leaked: Actively Inducing Side-Channel Leakage Using Electromagnetic Injection and Hardware Nonlinearity", USENIX Security 2026. Read from https://www.usenix.org/system/files/usenixsecurity26-yan-haoran.pdf
2. Wakabayashi et al., "A Feasibility Study of Radio-frequency Retroreflector Attack", USENIX WOOT 2018. Relevant passage read: https://www.usenix.org/system/files/conference/woot18/woot18-paper-wakabayashi.pdf
3. "Reflecthernet" (arXiv 2605.02702), background section on the Great Seal Bug. Relevant passage read: https://arxiv.org/abs/2605.02702

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people, voices or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("hear") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 71.2 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −1.8 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed after the preview: hook title too close to the left edge when the camera moves; truck touching the headphones; the "30 cm" label touching the panel edge; "An old idea" card that never showed.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Someone Next Door Could Hear Your Headphones 🎧
- **Description:**
  Your headphones are on your ears. The sound can still get out. 🎧

  Researchers from HKUST (Guangzhou) and The Hong Kong Polytechnic University beamed a radio wave at headphones. The sound inside hitched a ride on it, and they picked it up again: through a 30 cm concrete wall in one test, and from up to 30 metres in another with extra power. These were lab tests with special equipment. The team says it told the manufacturers and had not heard back when the paper was published. Quieter sound leaks less.

  📄 Sources
  • Yan et al., "Injected and Leaked" (USENIX Security 2026): https://www.usenix.org/conference/usenixsecurity26/presentation/yan-haoran
  • Wakabayashi et al. (USENIX WOOT 2018), on "The Thing": https://www.usenix.org/conference/woot18/presentation/wakabayashi

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #headphones #privacy #spy #shorts
- **Tags:** cybersecurity, headphones, eavesdropping, side channel, InjectEave, privacy, radio, spy gadgets, The Thing bug, USENIX Security, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
