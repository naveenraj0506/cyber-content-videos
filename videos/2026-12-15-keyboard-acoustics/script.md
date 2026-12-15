# Keyboard acoustic side channel over Zoom (deep learning): v1 (for owner review)

## Mechanism summary (every scene must match this)
Every keystroke makes a sound, and different keys sound slightly different;
the authors note that a key's position on the keyboard plays a large part
(most of their classifier's mistakes were a key one or two places away from the
right one). They recorded 36 keys (0–9, a–z) of a MacBook Pro 16-inch (2021),
each pressed 25 times with varying pressure and finger, in two ways: with an
iPhone 13 mini 17 cm from the laptop, and with Zoom's built-in "Record on this
Computer" during a call in which the victim used the laptop's built-in
microphones (Zoom's noise suppression set to its lowest, not off). Each
keystroke was cut out of the recording and turned into a mel-spectrogram, a
picture of a sound (time across, pitch up, brightness = loudness), and an
image-recognition model (CoAtNet, which mixes convolution and self-attention)
was trained to name the key. On held-out keystrokes from the same laptop it
named the right key 95% of the time from the phone recording and 93% from the
Zoom recording. Limits: one laptop model, single isolated key presses, training
data from the same keyboard. Defences discussed: touch typing (lowered
recognition in earlier work), randomised passwords with mixed case (no surveyed
paper detected the release of the Shift key), adding fake keystroke sounds to
call audio, muting while typing on calls (from earlier work), and using
biometrics or a second factor instead of a typed password. History: in the
1950s, British spies used the acoustic emanations of Hagelin cipher machines in
the Egyptian embassy.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Typing on a Zoom call? An AI listened to the keys... and named the right one ninety-three percent of the time. | [1] Abstract "When trained on keystrokes recorded using the video-conferencing software Zoom, an accuracy of 93% was achieved" |
| 2 | Rio | Every key sounds the same. | — |
| 3 | Mina | Not quite. Each key sits in a different spot on the keyboard, and its click comes out a little different. Like the drums in a drum kit. | [1] §4.2 "This notion of position playing a large part in keystroke recognition is reinforced by the tendency for false-classifications to be only a single key 'away'"; drum-kit comparison is my analogy |
| 4 | Rio | Too subtle for anyone to hear. | — |
| 5 | Mina | For you, yes. Here's the twist. Turn each click into a picture of its sound, called a spectrogram, and telling keys apart becomes a photo puzzle. So the researchers used an AI built to recognise images. | [1] §3 "Spectrograms represent sound as a map of coloured pixels, with the Y axis representing frequencies and the X axis representing time"; "Given the visually-distinguishable nature of mel-spectrograms, a model proven to work well for image classification was needed. We chose the CoAtNet model ... due to its excellent performance on the ImageNet classification data set" |
| 6 | Mina | Sound that leaks what you type is a side channel: a secret escaping by accident. | [1] §1 "Side channel attacks (SCAs) involve the collection and interpretation of signals emitted by a device"; title "Acoustic Side Channel Attack on Keyboards" |
| 7 | Rio | Did it actually work? | — |
| 8 | Mina | They trained it on a MacBook Pro, pressing each letter and number twenty-five times. From an iPhone seventeen centimetres away, it named the key ninety-five percent of the time. From a recording of a Zoom call, ninety-three. And most of its few misses were the key right next door. | [1] §4.1 "MacBook Pro 16-inch (2021)"; §3.1 "36 of the laptop's keys were used (0-9, a-z) with each being pressed 25 times"; §4.1 "an iPhone 13 mini placed 17cm away from the leftmost side of the laptop"; Table 4 accuracy 0.95; Table 5 / text "the Zoom keystroke classifier ... achieved an accuracy of 93%"; §4.1 "keystrokes were recorded using the built-in function of the video conferencing application Zoom"; §4.2 "5/9 false-classifications are a single key away from the true value, and 6/9 are within 2 keys" |
| 9 | Rio | Has anyone spied on sounds like this before? | — |
| 10 | Mina | In the nineteen-fifties, British spies used the sounds of cipher machines inside the Egyptian embassy. Today, the microphones are already on your desk. | [1] §2 "Encryption devices have been subject to emanation-based attacks since the 1950s, with British spies utilising the acoustic emanations of Hagelin encryption devices (of very similar design to Enigma) within the Egyptian embassy"; §5 "the modern ubiquity of microphones ... smartphones, smartwatches, laptops, webcams, smart speakers" |
| 11 | Rio | So how do I stay safe? | — |
| 12 | Mina | Use random passwords with mixed capitals: no study had caught the moment Shift is let go. Mute before typing secrets on a call. Use a fingerprint or a second factor. One limit: the AI was trained on that same laptop. | [1] §5 "use of randomised passwords featuring multiple cases ... no paper in the surveyed literature succeeded in recognising the 'release peak' of the shift key"; "It is stated in [8] that muting their microphone or not typing at all when on a Skype call may defend victims"; "two-factor authentication: utilising a secondary device or biometric check"; §4.1 single laptop dataset (training and test keystrokes from the same MacBook) |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Spectrogram** = "a picture of a sound"; **Side channel** = "a secret escaping by accident". "Deep learning", "CoAtNet", "mel" and "self-attention" are said as "an AI built to recognise images" or left out.
Illustrations (not from the source): the keyboard with Q/P/M highlighted and their click waves, the click → pixel-picture → "IMAGE AI, key: P" chain (the picture is a stylised spectrogram, not real data), laptop → sound → microphone. On-screen numbers and names (MacBook Pro, 25×, 17 cm, 95%, 93%, Zoom, 1950s, British spies, Egyptian embassy) are from the paper.

## What I left out, and why
- Keystroke isolation, data augmentation, model settings and training details: advertiser-friendly rule (no step-by-step attack), and too detailed for 75 s.
- That Zoom's noise suppression was set to "low" (it can't be turned off): the description says "Zoom recording"; the voice keeps it simple.
- Touch typing (64% → 40% in an earlier study) and fake keystroke sounds in call audio: real defences from the paper, cut for time; fake keystrokes are in the description.
- Exact limits of generalisation: the paper didn't test other laptops or real sentences, so the video says "trained on that same laptop" and the title/voice give the paper's numbers only for single keys.
- No claim of this attack being used in the wild; the 1950s embassy story is the paper's own historical example of acoustic spying, not of this method.

## Sources
1. Joshua Harrison, Ehsan Toreini, Maryam Mehrnezhad, "A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards", 2023 IEEE European Symposium on Security and Privacy Workshops (SiLM'23), DOI 10.1109/EuroSPW59978.2023.00034. Read in full from arXiv: https://arxiv.org/abs/2308.01074 (v1, 2 Aug 2023; the arXiv page notes the EuroS&PW acceptance).

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos; Zoom, MacBook Pro and iPhone are named only as text, as in the paper.

## QA results (v1)
- Pre-render checks (render.py): PASS after the renderer caught one over-wide sign ("RANDOM, MIXED-CASE PASSWORDS", shortened). Safe zone, captions fit, no flicker, no empty screens, hook word "Zoom" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 76.9 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.8 LU, true peak −2.7 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders. Fixed after the first: keyboard drawing too small and left-heavy, click waves overlapping the key letters, empty right half of the spectrogram panel (picture now appears on "turn"), "built for photos" label spilling past its box, four signs nearly edge to edge (shortened).
- Remaining minor points: on "for you, yes" (~16–17 s) the twist panel shows only the click wave on the left for ~1.5 s; the "every key sounds the same!" sign shows on the empty diagram screen for ~0.25 s as it rises (same as earlier videos).

## YouTube metadata
- **Title:** An AI Heard Which Keys Were Typed... Over Zoom ⌨️
- **Description:**
  Every key on your keyboard sounds a little different, and an AI trained on those clicks named the right key 93% of the time from a Zoom recording. ⌨️

  Researchers (IEEE EuroS&P Workshops 2023) pressed each letter and number on a MacBook Pro 25 times and turned every click into a picture of its sound (a spectrogram). An image-recognition AI then learned to tell the keys apart: 95% right from an iPhone 17 cm away, 93% from Zoom's own recording of the call, and most misses were the key next door. That's an acoustic side channel. Limits: one laptop, single key presses, and the AI was trained on that same laptop. Defences: random passwords with mixed capitals, mute before typing secrets on calls, fingerprints or a second factor instead of passwords, and apps that mix in fake keystroke sounds.

  📄 Source
  • Harrison, Toreini, Mehrnezhad, "A Practical Deep Learning-Based Acoustic Side Channel Attack on Keyboards", IEEE EuroS&P Workshops 2023 (arXiv 2308.01074)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #privacy #infosec #sidechannel #shorts
- **Tags:** cybersecurity, acoustic side channel, keyboard, keystrokes, Zoom, video call privacy, deep learning, password security, side channel, privacy, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
