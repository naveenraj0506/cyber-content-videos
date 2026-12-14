# Synesthesia (screen content leaking through sound): v1 (for owner review)

## Mechanism summary (every scene must match this)
An LCD screen re-renders its image row by row, top to bottom, typically about
60 times a second, even when nothing on it changes. The authors found a faint,
high-pitched sound whose pattern depends on what is displayed, localised it to
the monitor's power supply board, and conjecture that the power drawn by the
screen's digital circuits varies with the content being rendered, changing the
load on power-supply components that vibrate and emit sound. People can barely
hear it ("well-nigh inaudible"), but ordinary microphones pick it up: webcam
microphones, a phone next to the screen, smart speakers (the sound is in Google
Home and Amazon Echo recordings archived in the cloud), screens' built-in
microphones, and a parabolic microphone 10 m away; it also survives a Google
Hangouts call. With signal processing and neural networks trained on a screen's
sound, the authors told which of 97 websites was shown (97.09% close range,
91.20% via a phone, 90.9% at a distance), which of 11 windows (10 websites or
the video call) was in front during a Hangouts call (99.4%), which keys were
pressed on an on-screen keyboard, and large-font text. All 31 screens they
tested (12 models, 6 makers) leaked. Limits: text extraction needed a known
background and a 175-pixel font, keyboard snooping needs the layout, and
accuracy drops on a different screen unless the AI is trained on matching
screens. Mitigations: quieter components (difficult or costly), masking noise,
acoustic shielding (hard with cooling), and software such as fonts whose letters
all give the same row brightness.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your screen is whispering what's on it... and a video call can carry that whisper to the other side. | [1] Abstract "subtle acoustic noises emanating from within computer screens can be used to detect the content displayed on the screens. This sound can be picked up by ordinary microphones built into webcams or screens, and is inadvertently transmitted to other parties, e.g., during a videoconference call" |
| 2 | Rio | Screens don't make sound. | — |
| 3 | Mina | They do, very faintly. Your screen redraws its picture, row by row, about sixty times a second, even when nothing changes. That's called the refresh. | [1] §2.1 "The screen then renders the received image by iterating over the pixel rows from top to bottom"; "the screen always re-renders the image it displays ... r times per second, even if no changes occurred"; "a refresh rate of approximately 60Hz being the most common" |
| 4 | Mina | Bright rows and dark rows use different amounts of power. The researchers think parts in the screen's power supply vibrate with that load, making a faint, high-pitched whine. | [1] §2.2 "We localized the source of emanation to within the monitor's power supply board"; "Leakage Mechanism. We conjecture that the momentary power draw, induced by the monitor's digital circuits, varies as a function of the screen content ... This in turn affects the electrical load on the power supply components ... causing them ... to vibrate and emit sound"; §2.3 pixel intensity affects the signal's amplitude (cited in §6.2); §1 "so faint and high-pitched that they are well-nigh inaudible" |
| 5 | Rio | So the whine... follows the picture? | — |
| 6 | Mina | Here's the twist. You can barely hear it, but microphones can. That's a side channel: a secret leaking out by accident, here as sound. A webcam, a phone on the desk, even a smart speaker can pick it up. | [1] §1 "well-nigh inaudible to the human ear"; "Physical side-channel attacks extract information from computing systems by measuring unintended effects of a system on its physical environment"; §1.1 captured by "Webcam microphones", "Mobile phones in proximity to the screen", "'Smart speaker' virtual assistant devices" |
| 7 | Rio | But can anyone actually read a whine? | — |
| 8 | Mina | It's called Synesthesia. Researchers trained an AI on a screen's whine. Through a phone's microphone, it guessed which of 97 websites was open about nine times in ten. Over a Google Hangouts call, it could tell if you were on the call or browsing other sites. | [1] title; §4.1 "the attacker collects training data (audio traces) to characterize the acoustic emanations of a given type of screen, and uses machine-learning"; §6.1 "Our task is to find which of 97 websites is displayed"; "For the smartphone and at-distance test sets, the accuracy was 91.20% and 90.9%"; §6.2 "distinguish the scenario where video-chat is at the foreground from a scenario where the victim is surfing the Web, and also tell what website they are visiting"; "The CNN reaches 99.4% accuracy on the validation set" |
| 9 | Mina | It even picked out keys pressed on an on-screen keyboard. And recordings saved by Google Home and Amazon Echo caught the whine too. | [1] §4 "We show, however, that the pressed on-screen keys can be inferred from the screen's acoustic emanations"; §3.4 Zebra patterns "recorded by a Google Home device and archived on Google's cloud"; "We proceeded to perform the exact same procedure with an Amazon Echo (2nd Gen.), and observed similar results" |
| 10 | Rio | So how do I make my screen shut up? | — |
| 11 | Mina | Makers can build quieter parts, or add masking noise. Software can reshape fonts so every letter sounds alike. And it has limits: reading text needed huge letters, and the AI works best trained on a matching screen. | [1] §9 "minimize 'coil whine' and similar electronic component vibrations within screen circuitry"; "Acoustic noise generators can be used to mask the signal"; "fonts can be changed such that all letters project the same horizontal intensity"; §8 "our text extraction attack currently requires a known background and a large 175pt font"; §7 "To attain high generalization, the attacker can use multiple screens from the same model"; §6.2 cross-screen accuracy "around 0.1 ... overfitted to the training screen" |
| 12 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Refresh** = "the screen redrawing itself, row by row"; **Side channel** = "a secret leaking out by accident". "Neural network" is said as "an AI"; "LCD" and "coil whine" aren't used.
Illustrations (not from the source): the striped monitor with a highlighted row, the "power parts" box, the whine wave, the ear, microphone, webcam, phone and smart-speaker icons. On-screen numbers and names (~60× a second, 97 websites, ~9 in 10 via a phone mic, Hangouts, Google Home, Echo, IEEE S&P 2019) are from the paper.

## What I left out, and why
- Equipment, frequencies, signal processing and the neural-network setup: advertiser-friendly rule (no step-by-step attacks), and too detailed for 80 s.
- The 10 m parabolic microphone and the 3 m bare-microphone range: kept off the voice to stay within 80 s; not needed for the story.
- Exact keyboard and text accuracy numbers: they depend on layout (96.4% portrait vs 40.8% landscape for keys) and huge fonts, so the voice only says "picked out keys" and names the large-text limit.
- The Hangouts window test was trained on the victim's own screen; another screen of the same model scored ~10%. The voice says the AI "works best trained on a matching screen".
- Vendor disclosure or fixes: the paper has no disclosure section, so the video makes no claim about vendors' responses or today's screens.
- No claim of attacks in the wild.

## Sources
1. Daniel Genkin, Mihir Pattani, Roei Schuster, Eran Tromer, "Synesthesia: Detecting Screen Content via Remote Acoustic Side Channels", IEEE Symposium on Security and Privacy 2019, DOI 10.1109/SP.2019.00074. Read in full from arXiv: https://arxiv.org/abs/1809.02629 (v2, 8 May 2019).

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No company or product logos; Google Hangouts, Google Home and Amazon Echo are named only as text, as in the paper.

## QA results (v1)
- Pre-render checks (render.py): PASS after the renderer caught two over-wide signs and cover text too close to the sides on the first attempt (shortened/resized). Safe zone, captions fit, no flicker, no empty screens, hook word "whispering" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 78.8 s.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, LRA 2.7 LU, peak −2.4 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders. Fixed after the first: hook headline ran edge to edge, "faint, high-pitched whine" touched the panel edge, two signs nearly edge to edge ("ON-SCREEN KEYS TOO", "SMART SPEAKERS TOO" now), ~5 s of empty lower panel on the side-channel screen (now "the leak here: sound").
- Remaining minor points: the "screens don't make sound" sign shows on the empty diagram screen for ~0.25 s as it rises (same as earlier videos).

## YouTube metadata
- **Title:** Your Screen Leaks What's On It... Through Sound 🔊
- **Description:**
  Your screen makes a faint whine that follows what it shows, and your video call can send it to the other side. 🔊

  Synesthesia (IEEE S&P 2019): a screen redraws its picture row by row about 60 times a second (the refresh). Bright and dark rows use different power, and the researchers think parts in the screen's power supply vibrate with that load, making a faint, high-pitched whine you can barely hear, but microphones can. That's a side channel. An AI trained on a screen's sound told which of 97 websites was open about 9 times in 10 through a phone's microphone, told whether someone on a Google Hangouts call was watching the call or browsing other sites, and picked out keys pressed on an on-screen keyboard. Google Home and Amazon Echo recordings caught the whine too. Limits: reading text needed huge letters, and the AI works best trained on a matching screen. Fixes: quieter parts, masking noise, and fonts whose letters all sound alike.

  📄 Source
  • Genkin, Pattani, Schuster, Tromer, "Synesthesia: Detecting Screen Content via Remote Acoustic Side Channels", IEEE S&P 2019 (arXiv 1809.02629)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #privacy #infosec #sidechannel #shorts
- **Tags:** cybersecurity, Synesthesia, side channel, acoustic side channel, screen, monitor, webcam, video call privacy, smart speaker, privacy, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
