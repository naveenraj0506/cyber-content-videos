# Light Commands (laser-based voice command injection): v1 (for owner review)

## Mechanism summary (every scene must match this)
The tiny MEMS microphones in smart speakers, phones and tablets
unintentionally respond to light as if it were sound. If an attacker aims a
laser at the microphone's opening and varies the laser's brightness in step
with an audio recording (amplitude modulation), the microphone outputs that
audio, so the voice assistant "hears" a spoken command. The authors traced
the cause to light hitting the microphone's chip (the photoelectric effect
creates a small current the chip treats as a real signal) and to light-induced
movement of the microphone's diaphragm (membrane); they believe their attacks
used a combination of both. They injected commands into devices using Alexa,
Siri, Google Assistant and Facebook Portal, at up to 110 m (the longest hallway
safely available to them) and, at 5 mW, from a bell tower 75 m away into a
Google Home through a closed double-pane window. About 5 mW (laser-pointer
power) was enough for many smart speakers; about 60 mW for phones and tablets.
Smart speakers had no voice authentication at the time, and some PIN checks
had no attempt limit, so in their tests the authors opened a garage door,
unlocked a smart lock (by trying every PIN), and unlocked a Tesla and started a
Ford linked to the owner's account. Limits: the laser needs line of sight and
careful aiming. Defences: compare a device's several microphones (sound
reaches all of them, a single laser only one), light-blocking barriers or
covers over the microphone, and extra checks such as a random question
before a command. Vendors were notified; the work went public on 4 November
2019 and appeared at USENIX Security 2020.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | One laser beam... and a smart speaker heard: open the garage door. | [1] Abstract "we show how to use light to obtain control over these devices"; "open garage doors"; §5 command "Open the Garage Door" (Table 2) |
| 2 | Rio | A laser? Speakers don't have eyes! | — |
| 3 | Mina | No, but they have ears. Tiny microphones, with a thin membrane that moves when sound hits it. | [1] §2.5 "MEMS-based microphones, which are particularly popular in ... smartphones and smart speakers"; "The diaphragm is a thin membrane that flexes in response to an acoustic wave" |
| 4 | Mina | Here's the twist. Those microphones react to light too. Make a laser's brightness flicker in the exact shape of a voice... and the microphone hears that voice. | [1] §1.1 "microphones often unintentionally respond to light as if it was sound ... we can inject sound into microphones by simply modulating the amplitude of a laser light"; Abstract "inject arbitrary audio signals to a target microphone by aiming an amplitude-modulated light at the microphone's aperture" |
| 5 | Rio | Wait. How does light turn into sound? | — |
| 6 | Mina | Light hitting the chip inside makes a tiny electric signal. It can also make the membrane move. The researchers think it's a mix of both. That's signal injection: sneaking a fake signal into a sensor. | [1] §4.3 "As strong light hits a semiconductor chip, it induces a photocurrent ... The analog part of the microphone's ASIC recognizes this photocurrent as a genuine signal"; "there is another light-induced transduction within the MEMS diaphragm ... light-induced mechanical vibration"; "We hypothesize that our attacks illuminated both the microphone's ASIC and diaphragm, resulting in some combination of the photoacoustic and photoelectric effects"; Abstract "a new class of signal injection attacks on microphones" |
| 7 | Rio | From how far away? | — |
| 8 | Mina | 110 meters, the longest hallway they could safely use. And from a bell tower 75 meters away, through a closed window. Laser pointer power was enough for many smart speakers. | [1] §1.1 "distances of up to 110 meters (the maximum distance safely available to us)"; §6.1 "The attacker's laser was placed on a platform inside a nearby bell tower ... the distance between the attacker's and laser was 75 meters"; "penetrating a closed double-pane glass window"; §1.1 "5 mW of laser power (the equivalent of a laser pointer) is sufficient to control many popular voice-activated smart home devices" |
| 9 | Mina | It's called Light Commands. It worked on devices with Alexa, Siri, Google Assistant and Portal. Smart speakers had no voice check, and some PINs could be guessed forever. So in tests they opened a garage door, unlocked a smart lock, and even unlocked cars. | [1] title, Abstract "products that use Amazon's Alexa, Apple's Siri, Facebook's Portal, and Google Assistant"; §5.4 "voice authentication is not available for smart speakers at the time of writing"; §6.2 August lock "does not limit the number of wrong attempts ... the door was successfully unlocked when the correct PIN was reached"; "open the garage door ... often do not require any authentication"; §6.3 Tesla "locking and unlocking the doors and trunk", Ford "we were able to remotely open the doors and start the engine" |
| 10 | Rio | So how do you stop it? | — |
| 11 | Mina | The laser needs a clear view of the microphone. And sound reaches every microphone, but a laser hits just one, so devices can compare them. Light-blocking covers, or a quick question before risky commands, help too. | [1] §7.3 "LightCommands assumes a line-of-sight threat model"; §7.1 "voice assistants often have multiple microphones, which should receive similar signals ... when the attacker uses a single laser, only one microphone receives a signal"; "having the VC system ask the user a simple randomized question before command execution"; §7.2 "a non-transparent cover on top of the microphone hole" |
| 12 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Signal injection** = "sneaking a fake signal into a sensor"; the membrane ("diaphragm" in the paper) is described in plain words, not named.
Illustrations (not from the source): the speaker, the microphone cut-away with a "CHIP" box and membrane, the laser box, the beam, the voice-shaped wave and sparkles. On-screen "5 mW", "75 m", "110 METERS" and the vendor list are from the paper.

## What I left out, and why
- Equipment (laser drivers, telephoto lenses, geared tripods, telescope, infrared lasers, laser flashlight) and costs: advertiser-friendly rule (no step-by-step attacks) and laser-safety concerns. The paper itself urges formal laser-safety training.
- "MEMS", "ASIC", "photoacoustic" and "photoelectric": the two-term limit; explained in plain words ("chip", "membrane").
- Shopping online: the abstract lists it, but the paper only shows the "purchase a laser pointer" command being recognised, not a completed purchase, so it is left out of the voice and the description.
- Phones and tablets (needed about 60 mW, and Siri/Assistant voice matching was bypassed with off-the-shelf text-to-speech voices): true and interesting, but a second idea; the video focuses on smart speakers.
- Stealth tricks (whisper mode, volume to zero, invisible infrared): advertiser-friendly rule.
- Cars: the Tesla link was via the third-party "EV Car" integration, and neither car could be driven away (Tesla needed the key nearby to start; Ford stopped the engine when shifted out of Park). The voice says only "unlocked cars"; the description adds that they couldn't be driven away.
- No claim of attacks in the wild: the paper reports lab and field demonstrations only.

## Sources
1. Takeshi Sugawara, Benjamin Cyr, Sara Rampazzi, Daniel Genkin, Kevin Fu, "Light Commands: Laser-Based Audio Injection Attacks on Voice-Controllable Systems", 29th USENIX Security Symposium (2020). https://www.usenix.org/conference/usenixsecurity20/presentation/sugawara · Read in full from arXiv: https://arxiv.org/abs/2006.11946 (v1, 22 Jun 2020). The usenix.org PDF was not reachable from this session.

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No company or product logos are used; Alexa, Siri, Google Assistant and Portal are named only as text, as in the paper.

## QA results (v1)
- Pre-render checks (render.py): PASS after the renderer caught one over-wide sign on the first attempt ("110 METERS" subline, now "the longest hallway safely available"). Safe zone, captions fit, no flicker, no empty screens, hook word "laser" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 75.5 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.9 LU, peak −1.1 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders. Fixed after v1: the "CHIP" box disappeared from the "light → sound" screen once the membrane bulged (now stays, with the beam), and the "SMART SPEAKER" label touched its box edge.
- Remaining minor points: the "a laser?" sign shows faintly for ~0.25 s as the diagram screen fades in (same as earlier videos); the microphone drawings are small at phone size, but the labels carry the idea.

## YouTube metadata
- **Title:** A Laser Beam Can Give Orders to Your Smart Speaker 🔦
- **Description:**
  Researchers shined a laser at a smart speaker, and it heard "open the garage door". 🔦

  Light Commands (USENIX Security 2020): the tiny microphones inside smart speakers, phones and tablets react to light as if it were sound. Make a laser's brightness flicker in the shape of a voice, aim it at the microphone opening, and the voice assistant hears a spoken command. The researchers think it's a mix of two effects: light creating a small electric signal in the microphone's chip, and light making its membrane move. They tested devices with Alexa, Siri, Google Assistant and Facebook Portal, reached 110 metres down a hallway and 75 metres from a bell tower through a closed window, and found laser-pointer power (5 mW) enough for many smart speakers. Because smart speakers had no voice check and some PIN checks had no attempt limit, they opened a garage door, unlocked a smart lock, and unlocked cars linked to the owner's account (the cars couldn't be driven away). Defences: the laser needs a clear line of sight, devices can compare their several microphones (sound reaches all, a laser only one), light-blocking covers, and a quick question before risky commands. The team notified the vendors before going public in November 2019.

  📄 Source
  • Sugawara, Cyr, Rampazzi, Genkin, Fu, "Light Commands: Laser-Based Audio Injection Attacks on Voice-Controllable Systems", USENIX Security 2020

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #smarthome #infosec #iot #shorts
- **Tags:** cybersecurity, Light Commands, laser, smart speaker, voice assistant, Alexa, Siri, Google Assistant, microphone, signal injection, IoT security, smart home, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
