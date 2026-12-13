# DolphinAttack (inaudible voice commands on ultrasound): v1 (for owner review)

## Mechanism summary (every scene must match this)
Human hearing tops out at about 20 kHz (20,000 vibrations a second), and the
voice-capture hardware of voice assistants (microphone, amplifier, low-pass
filter, converter) is designed to suppress anything above it. DolphinAttack
amplitude-modulates a voice command onto an ultrasonic carrier above 20 kHz:
the ultrasound's loudness rises and falls with the voice, and people hear
nothing. Real microphones are not perfectly linear (their output includes a
small squared term), and that nonlinearity turns the modulated ultrasound back
into the original low-frequency voice inside the microphone, before the
low-pass filter. The filter then removes the high-frequency parts and keeps the
recovered voice, which the speech recognition system accepts as a command. The
authors tested 16 devices and 7 speech recognition systems (including Siri,
Google Now, Samsung S Voice, Huawei HiVoice, Cortana and Alexa) and succeeded
on nearly all; attack distances ranged from 2 cm to 175 cm (165 cm on an
Amazon Echo). Proofs of concept: Siri starting a FaceTime call on an iPhone,
Google Now switching a phone to airplane mode, and manipulating the navigation
system of an Audi (Q3). Defences they propose: microphones designed to
suppress ultrasound (the iPhone 6 Plus microphone "can resist" well), a module
that detects the modulated command and cancels it before the filter, and
software detection (an SVM classifier separated recovered from genuine audio
in a small test: 7/7 and 7/7).

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A sound no human can hear... made Siri start a FaceTime call. | [1] Abstract "a completely inaudible attack"; "activating Siri to initiate a FaceTime call on iPhone" |
| 2 | Rio | A sound you can't hear? That's not even a thing. | — |
| 3 | Mina | It is. Human hearing tops out around 20,000 vibrations a second. Anything higher is ultrasound: sound too high for people to hear. | [1] §1 "The upper bound frequency of human voices and human hearing is 20 kHz"; Abstract "ultrasonic carriers (e.g., f > 20 kHz) to achieve inaudibility" |
| 4 | Mina | Microphones are built for voices, and a filter inside deletes anything too high. So ultrasound should be harmless. | [1] §2.2 "Designed to capture audible sounds, microphones, low-pass filters (LPFs), and ADC in the voice capture subsystem are all designed to suppress signals out of the frequency range of audible sounds"; §1 "Previous work considers it impossible to receive voices above 20 kHz" |
| 5 | Rio | Should be? | — |
| 6 | Mina | Here's the twist. Hide a voice inside an ultrasound wave, by making the wave louder and softer in the shape of the voice. You still hear nothing. | [1] §3 "modulate the low-frequency voice signal (i.e., baseband) on an ultrasonic carrier"; §4.2.1 "In AM, the amplitude of the carrier wave varies in proportion to the baseband signal"; "The lowest frequency of the modulated signal should be larger than 20 kHz to ensure inaudibility" |
| 7 | Mina | But microphones aren't perfect copiers. They bend the signal a little, a flaw called nonlinearity. That bending unpacks the hidden voice inside the microphone, before the filter. And the voice is low enough to pass right through. | [1] §3 "Although electric components such as amplifiers are designed to be linear, in reality they exhibit nonlinearity"; §3.1 square-law model; "with a crafted input signal they can downconvert the signal as well as recover the baseband signal"; "the demodulation shall be accomplished prior to LPF"; "After a LPF, all high-frequency components will be removed and the fm frequency component will remain" |
| 8 | Rio | Did it work on real devices? | — |
| 9 | Mina | It's called DolphinAttack. Siri, Google Now, Alexa, Cortana and more, across 16 devices. Up to 175 centimeters away. It even controlled an Audi's navigation. | [1] title; Abstract "We validate DolphinAttack on popular speech recognition systems, including Siri, Google Now, Samsung S Voice, Huawei HiVoice, Cortana and Alexa"; §5.4 "16 various devices and 7 speech recognition systems, and succeeded on nearly all of them"; §5.3 "The attack distances vary from 2 cm to a maximum value of 175 cm"; Abstract "manipulating the navigation system in an Audi automobile" (Table 2/3: Audi Q3) |
| 10 | Rio | So how do you stop a sound you can't hear? | — |
| 11 | Mina | Build microphones that ignore ultrasound. Some already resist it. Or spot the hidden voice and cancel it. In a small test, simple software could even tell the fake voice from a real one. | [1] §7.1 "a microphone shall be enhanced and designed to suppress any acoustic signals whose frequencies are in the ultrasound range. For instance, the microphone of iPhone 6 Plus can resist to inaudible voice commands well"; "add a module prior to LPF to detect the modulated voice commands and cancel the baseband"; §7.2 SVM "can distinguish the recovered audios from recorded ones with 100% true positive rate (7/7) and 100% true negative rate (7/7)" |
| 12 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Ultrasound** = "sound too high for people to hear"; **Nonlinearity** = "the mic bends the signal a little". "Amplitude modulation" is described in plain words ("louder and softer in the shape of the voice"), the low-pass filter as "a filter that deletes anything too high".
Illustrations (not from the source): the pitch bar, the ear, the MIC → FILTER → APP chain, the modulated wave (blue) with a voice-shaped outline (yellow), and the recovered voice wave. On-screen numbers and names (20,000/s, 16 devices, 175 cm, the assistants, Audi, ACM CCS 2017) are from the paper.

## What I left out, and why
- Equipment, carrier frequencies, modulation depths, the portable phone-based transmitter and its parts cost: advertiser-friendly rule (no step-by-step attacks).
- How the wake word was beaten (synthesised "Hey Siri" voices, 35 of 89 activated a Siri trained by another voice): a second idea, and too detailed for 70 s.
- Stealth tricks (lowering volume, dimming the screen), opening malicious websites, fake messages: advertiser-friendly rule.
- "Open the back door" on the Echo: it appears only as a test command in Table 2; the paper doesn't show a door being opened, so it's left out.
- Vendor disclosure or patches: the paper has no disclosure section, so the video makes no claim about vendors' responses or today's devices. The results are described as the 2017 tests.
- No claim of attacks in the wild.
- The name: the paper doesn't explain "Dolphin", so the video doesn't either.

## Sources
1. Guoming Zhang, Chen Yan, Xiaoyu Ji, Tianchen Zhang, Taimin Zhang, Wenyuan Xu, "DolphinAttack: Inaudible Voice Commands", ACM CCS 2017. https://doi.org/10.1145/3133956.3134052 · Read in full from arXiv: https://arxiv.org/abs/1708.09537 (v1, 31 Aug 2017).

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code; no ultrasound is used in the audio. No company or product logos; Siri, Alexa, Google Now, Cortana and Audi are named only as text, as in the paper.

## QA results (v1)
- Pre-render checks (render.py): PASS after the renderer caught three over-wide signs on the first attempt (shortened). Safe zone, captions fit, no flicker, no empty screens, hook word "hear" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 69.3 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.9 LU, peak −3.5 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders. Fixed after the first: hook headline ran edge to edge, the "20,000/s" label touched the "PITCH" label, the ear covered "you hear: nothing", ~1.5 s of empty wave panel, and the green output wave touched the box edge.
- Remaining minor points: the "should be?" sign shows faintly for ~0.25 s as the diagram screen fades out (same as earlier videos); the lower half of the "mic unpacks it" panel is empty for ~3 s before the filter appears.

## YouTube metadata
- **Title:** Siri Obeyed a Sound No Human Can Hear 🐬
- **Description:**
  A sound no human can hear made Siri start a FaceTime call. 🐬

  DolphinAttack (ACM CCS 2017): people can't hear sound above about 20,000 vibrations a second (ultrasound), and voice assistants' microphones have a filter that deletes anything that high. But hide a voice inside an ultrasound wave, making its loudness rise and fall with the voice, and the microphone itself unpacks it: microphones aren't perfect copiers (nonlinearity), so the hidden voice reappears inside the microphone, before the filter, and passes right through. In 2017 the researchers tested 16 devices and 7 voice systems, including Siri, Google Now, Alexa and Cortana, succeeded on nearly all, worked from up to 175 cm away, and even controlled an Audi's navigation. Fixes: microphones that ignore ultrasound (some already resisted), cancelling the hidden voice before the filter, and software that spots the fake voice.

  Part of our "things your devices hear that you can't" series. See also: Light Commands, the laser that talks to smart speakers.

  📄 Source
  • Zhang, Yan, Ji, Zhang, Zhang, Xu, "DolphinAttack: Inaudible Voice Commands", ACM CCS 2017

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #siri #infosec #smarthome #shorts
- **Tags:** cybersecurity, DolphinAttack, ultrasound, inaudible voice commands, voice assistant, Siri, Alexa, Google Now, Cortana, microphone, IoT security, smart home, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
- **Note:** only keep the "See also: Light Commands" line if Light Commands is published first.
