# Thermanator (heat left on keyboard keys gives away your password): v1 (for owner review)

## Mechanism summary (every scene must match this)
A fingertip (~34 °C skin) is warmer than a keycap at room temperature (~21 °C),
so every key press conducts a little heat into the plastic key. The key then
cools slowly; the paper's physics model puts it at ~56 s before a pressed key
can't be told apart from room temperature. A thermal camera images that heat,
so an attacker doesn't have to watch the typing: they can photograph the
keyboard after the user has left ("post factum"). In the Thermanator study (UC
Irvine), people typed 10 passwords on 4 common external keyboards while a
FLIR SC620 thermal camera recorded the keyboard for a minute afterwards;
8 non-expert volunteers then looked only at the thermal images. They
identified the entire set of pressed keys as late as 30 seconds after entry,
and part of it as late as 1 minute after. Key order couldn't be reliably read,
but word-based passwords turn into an anagram that can be unscrambled.
Hunt-and-peck (two-finger) typists were most exposed (longer contact, bigger
fingertips); touch typists resting on the home row add noise. Earlier,
peer-reviewed work from UC San Diego (USENIX WOOT 2011) did the same on
keypads sold as used in real ATMs: knowing the 4 pressed digits cuts 10,000
possible PINs to about 24; a thermal camera can recover the code even when the
hand hid the keypad during entry; and metal keypads were nearly immune because
heat spreads away within seconds. Mitigations: rest hands on / press other
keys after entry ("chaff"), metal keypads, and, per the authors, perhaps stop
typing passwords on keyboards or abandon passwords altogether.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | You typed your password and walked away. Thirty seconds later, a heat camera can still see which keys you pressed. | [1] Abstract "entire sets of key-presses can be recovered by non-expert users as late as 30 seconds after initial password entry"; §3.2 STEP 2–3 (victim steps away, then thermal images are taken) |
| 2 | Rio | Keys don't remember anything. | — |
| 3 | Mina | Your fingertip is warmer than the key. Each press warms the plastic a little, like a hand on a cold mug. And that heat takes about a minute to fade. | [1] §2.2 skin 307.15 K (34 °C), keyboard at room temperature 294.15 K (21 °C), "the keycap heating up by 0.3092K"; §2.4 keycaps are PBT plastic; §2.3 "t = 55.7 for total time for a pressed key to cool down to the point where it is indistinguishable from room temperature". Mug analogy: illustration. |
| 4 | Mina | A thermal camera sees warmth instead of light. On its screen, the keys you pressed glow. | [1] §2.5 thermal imagers/cameras; §5.1 "each bright spot on the thermal image corresponds to a key-press"; Fig. 9 |
| 5 | Rio | Somebody would have to watch me type. | — |
| 6 | Mina | Here's the twist: they don't. They walk up after you leave. In twenty eighteen, UC Irvine researchers showed heat photos of freshly used keyboards to untrained volunteers. They spotted every key pressed up to thirty seconds later, and some keys a full minute later. | [1] §1.1 "adversary's real time presence is not required"; author affiliations (UC Irvine); arXiv v1 June 2018; §1.2 "8 non-expert subjects acted as adversaries and attempted to derive the set of pressed keys from the thermal imaging data"; Abstract "entire sets ... as late as 30 seconds ... partial sets ... as late as 1 minute after entry" |
| 7 | Rio | Fine, but it can't tell the order. | [1] §6.5 "inspection of thermal images ... did not yield any reliable key-press ordering information" |
| 8 | Mina | Not for a random password. But a word like iloveyou is just an anagram. And two-finger typists were the easiest to read. | [1] §6.2 random passwords: order can't be recovered; §6.1 "ordering can be found indirectly by mapping the set of pressed keys to words (essentially, solving an anagram puzzle)"; "iloveyou" is one of the study's test passwords (§4.2.1, Fig. 17); Abstract "Hunt-and-Peck typists are particularly vulnerable"; §6.3 index fingers, longer contact |
| 9 | Rio | Is this just keyboards? | — |
| 10 | Mina | No. In twenty eleven, a San Diego team tried cash machine keypads. Knowing the four warm keys cut ten thousand possible PINs to about twenty-four. Crooks already hide cameras at cash machines to film PINs. Heat stays even if your hand covered the keypad. | [2] UC San Diego, USENIX WOOT 2011; §3.1 keypads "purchased from eBay and were (at least according to the sellers) used in real ATMs"; Abstract "the search space is reduced from 10,000 possible codes to approximately 24 for a 4-digit code"; §1 "a rash of attacks (typically focused on bank ATMs and gas stations) in which the user's payment card stripe is acquired via a 'skimmer' while a pinhole camera is used to capture the associated PIN"; §2 a thermal camera can "recover the code even in the cases where ... he just covers the keypad with his hand as he types in the PIN" |
| 11 | Rio | So how do I stay safe? | — |
| 12 | Mina | After typing, rest your hands on the keys or tap random ones to bury the heat. Metal keypads resist it. And the researchers' advice: maybe stop typing passwords at all. | [1] §6.6 "asking the users to swipe their hands along the keyboard after password entry, or requiring them to introduce noise by typing arbitrary 'chaff'"; [2] §6 "against metal keypads, the few runs that we did perform were almost completely abortive ... heat residue remained localized to the key ... for only a few seconds"; [1] Abstract "perhaps it is time to either stop using keyboards for password entry, or abandon passwords altogether" |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (1 term): **Thermal camera** = "a camera that sees warmth, not light". "Hunt-and-peck" is said as "two-finger typists".
On-screen numbers: skin ≈ 34 °C / key ≈ 21 °C ([1] §2.2 assumptions), ~1 minute fade, 30 s / 60 s, UC Irvine 2018, 2011 UC San Diego, 10,000 → ~24. Illustrations (not from the source): the fingertip, mug, IR camera icon, the glowing keyboard (keys of "password", which is one of the study's test passwords), and the three-stage fading timeline (stylised, not the paper's images).

## What I left out, and why
- Camera model, price and placement: advertiser-friendly rule (no how-to). The video only says "a heat camera".
- The subject count: the abstract says 30 users, §1.2/§4.3 say 31 (16 + 15). Not voiced.
- Per-password timings (e.g. "12341234" 45–48 s, secure passwords for touch typists 14–18 s): too detailed; the voice uses the abstract's headline numbers.
- The acrylic-nails outlier (one volunteer left no readable heat): fun but a single subject.
- Mowery's automated (computer-vision) results and the ~50% / 20–30% after-a-minute rates: too much for one Short.
- The paper's "2014 Sony hack" mention is about insider attacks in general, not thermal attacks, so it isn't used.
- No real-world thermal-camera theft is reported in either paper. The incident line is the real-world ATM skimmer + pinhole camera attacks that [2] cites; the video says crooks film PINs, and that heat would still be there even if the hand covered the keypad. It doesn't claim crooks have used heat cameras.

## Sources
1. Tyler Kaczmarek, Ercan Ozturk, Gene Tsudik (UC Irvine), "Thermanator: Thermal Residue-Based Post Factum Attacks on Keyboard Password Entry", arXiv 1806.10189 (v2, July 2018). Read in full: https://arxiv.org/abs/1806.10189 (the arXiv copy doesn't name a peer-reviewed venue, and DBLP/ACM/Crossref were blocked from this session, so the video doesn't claim one)
2. Keaton Mowery, Sarah Meiklejohn, Stefan Savage (UC San Diego), "Heat of the Moment: Characterizing the Efficacy of Thermal Camera-Based Attacks", 5th USENIX Workshop on Offensive Technologies (WOOT '11), 2011. Read in full: https://www.usenix.org/legacy/event/woot11/tech/final_files/Mowery.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "password" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 75.2 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.9 LU, true peak −2.7 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders, plus full-size spot frames. The renderer caught 5 over-wide signs and an 84.9 s first cut (trimmed to 75.2 s). Fixed after the frame review: the mug icon overlapped its caption, and "pressed keys glow" was drawn on top of "pointed at the keyboard".
- Remaining minor points: 46–75 s is signs over the rooftop scene (no diagram), same as earlier videos.

## YouTube metadata
- **Title:** Your Password Is Still Warm 🔥
- **Description:**
  Walked away after typing your password? A heat camera can still see which keys you pressed. 🔥

  Thermanator (UC Irvine, 2018): your fingertip is warmer than the key, so every press leaves a little heat in the plastic, and it takes about a minute to fade. Untrained volunteers looking only at thermal images found every key of a password up to 30 seconds later, and some keys a full minute later. The order is hidden, but a word-based password is just an anagram, and two-finger typists were the easiest to read. In 2011, a UC San Diego team showed the same on cash machine keypads: knowing the 4 warm keys cuts 10,000 possible PINs to about 24, while metal keypads resist it. Defences: rest your hands on the keys after typing, prefer metal keypads, or skip typed passwords altogether.

  Part 2 of "What your fingers leave behind" (part 1: smudge attacks).

  📄 Sources
  • Kaczmarek, Ozturk, Tsudik, "Thermanator: Thermal Residue-Based Post Factum Attacks on Keyboard Password Entry", arXiv 1806.10189
  • Mowery, Meiklejohn, Savage, "Heat of the Moment: Characterizing the Efficacy of Thermal Camera-Based Attacks", USENIX WOOT 2011

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #passwords #privacy #infosec #shorts
- **Tags:** cybersecurity, thermanator, thermal camera, password security, keyboard, PIN, side channel, privacy, hacking explained, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
