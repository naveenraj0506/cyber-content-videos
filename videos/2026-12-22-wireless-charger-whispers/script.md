# A wireless charger that whispers to your phone (VoltSchemer): v1 (for owner review)

## Mechanism summary (every scene must match this)
A Qi wireless charger turns DC power from an adapter into an alternating
magnetic field; a coil in the phone turns that field back into power. There is
no data wire: phone and charger exchange Qi messages (raise or lower power,
stop) by modulating the same field. University of Florida and CertiK
researchers (Zhan et al., USENIX Security 2024) put a disguised device between
the power adapter and the charger that adds voltage noise to the supply.
Chargers filter fast noise but not slow noise, so low-frequency noise passes
through and modulates the magnetic field. Attack 1: noise shaped like a
recorded voice command induces a signal in the phone's microphone circuit, so
Siri and Google Assistant obey an inaudible command. Attack 2: fake Qi messages
tell the charger to keep raising power while the phone's real "stop" message is
corrupted; a Galaxy S8 reached 179 °F at the surface on the most powerful
charger. Attack 3: faked messages defeat foreign object detection, so the pad
heats metal items (a key fob burst; paper clips passed 536 °F). All 9 chargers
tested were vulnerable, to different degrees. Fix: noise suppression in the
charger (for example an extra DC/DC converter), or watching the supply voltage
for abnormal noise.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your wireless charger could give your phone secret voice commands... and you wouldn't hear a thing. | [1] abstract: "control voice assistants via inaudible voice commands" ("could": needs a tampered power port, said in lines 6 and 14) |
| 2 | Rio | My charger? Talking to my phone? | — |
| 3 | Mina | Start with the pad. It makes a magnetic field, and your phone turns that field back into power. | [1] §2.1 "generating a strong alternating magnetic field ... captures this magnetic field through the RX coil ... provides power" |
| 4 | Mina | They also chat through it. More power. Less power. Stop. That shared language is called Qi. | [1] §2.1 "in-band communication ... modulating and demodulating power signals"; CE packets adjust power; EPT packet ends it (Qi is the standard; "shared language" is my wording) |
| 5 | Rio | But no cable to my phone means no way in, right? | [1] §2.1 SC 1 "eliminates physical connections to a charged device" |
| 6 | Mina | The pad still has one cable: its own. University of Florida researchers hid a gadget there, disguised as a normal power port. | [1] §3 "disguised voltage manipulation device between the power adapter and wireless charger"; §6.1 "appears to be a regular USB-C port from the front". Authors: 5 of 6 listed at the University of Florida only, 1 at Florida and CertiK |
| 7 | Mina | It makes the electricity wobble on purpose. That's voltage noise. And the wobble passes through the pad, into the magnetic field. | [1] §4.1 "low-frequency interference from the power adapter can easily propagate to the TX coil and modulate the power signal's amplitude" |
| 8 | Rio | So it wobbles. What can that do? | — |
| 9 | Mina | Here's the twist. Shape the wobble like a voice, and the phone's microphone circuit picks up words nobody said out loud. | [1] §5.1 "magnetic-induced sound (MIS) in the microphone circuits of modern smartphones" |
| 10 | Mina | The voice assistants obeyed. Call Alice. Open a website. Take a selfie. Nine chargers tested. All nine fell for it. | [1] §6.2.2, Fig. 14 (six commands, two phones, nine chargers; all 108 combinations injected, 105 of them at low interference); §1 "all the tested chargers are vulnerable" |
| 11 | Mina | It gets worse. Fake the phone's messages, and the pad ignores stop. One test phone hit eighty-two degrees Celsius. | [1] §6.3 (EPT packets corrupted, "the charger kept transferring power"); Table 2, charger 7: surface 179 °F = 81.7 °C |
| 12 | Rio | And if it's not a phone on the pad? | — |
| 13 | Mina | Pads should refuse to heat random metal. The gadget faked that check too. In the lab, a car key fob burst open. | [1] §2.1 Foreign Object Detection; §6.4 "it detonated and caused the disintegration of the device" (toned down) |
| 14 | Mina | This was a lab test, and someone must tamper with the plug. But pads now sit in airports, cafes and hotels. The fix: chargers that filter out the noise. | [1] §3 threat model; §1 "public places such as airports, restaurants, hotels, and coffee shops"; §7.3 countermeasures |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Qi** = "the shared language of phones and charging pads"; **voltage noise** = "small, unwanted wobbles in the electricity".
On-screen facts: iPhone SE and Pixel 3 XL; "tests used recordings of the owner's voice" (§5.1); 9 of 9 chargers, 5 to 15 watts (Table 1); 82°C (179°F); key fob damaged on 5 of 9 chargers (Table 3); paper clips over 280°C (536 °F). Illustrations: the pad, phone, port, wobble, thermometer and key fob drawings are not to scale and not the authors' figures.

## What I left out, and why
- Circuit values, noise depth and frequencies, packet contents and how the gadget is built: not needed to understand it, and too close to a recipe.
- The paper's warning about possible battery failure or explosion: it's a stated risk, not an observed result, and it would be alarmist here.
- Destroyed SSDs, USB drives, passports and NFC cards: one object is enough.
- Eavesdropping on Qi messages: one idea per scene.
- No real-world attack is claimed: the paper describes none. The payoff is the lab demo plus where pads are used.

## Sources
1. Zihao Zhan, Yirui Yang, Haoqi Shan, Hanqiu Wang, Yier Jin, Shuo Wang, "VoltSchemer: Use Voltage Noise to Manipulate Your Wireless Charger", 33rd USENIX Security Symposium, 2024. Read from https://arxiv.org/abs/2402.11423 (sections 1 to 10); venue confirmed at https://www.usenix.org/conference/usenixsecurity24/presentation/zhan

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images. The narration never says an assistant's name or wake word, so it can't wake viewers' phones; the names are only on screen.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("charger") within 1.5 s, end tail 1.4 s or less, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 76.7 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −1.2 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, plus full-size spot frames. Fixed: cover text too close to the sides (caught by the renderer); the "wobbles too" label touched the pad; "9 of 9" and key fob captions made exact; "Siri" removed from the narration.
- Remaining minor points: question signs show ~0.3 s while the diagram screen rises, same as earlier videos; the last ~12 s is signs over the rooftop scene; 76.7 s is just above the 60–75 s sweet spot.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Researchers Made Wireless Chargers Secretly Command Phones 🔌
- **Description:**
  A wireless charger that gives your phone voice commands you can't hear? Researchers did it on 9 out of 9 chargers they tested. 🔌

  Wireless chargers have no data cable to your phone, so they seem safe. But the pad still has its own power cable. University of Florida researchers hid a small gadget there, disguised as a normal power port, that makes the voltage wobble on purpose. The wobble passes into the pad's magnetic field and into the phone's microphone circuit, so Siri and Google Assistant (tested on an iPhone SE and a Pixel 3 XL, using recordings of the owner's voice) obeyed commands nobody could hear. Fake charging messages also made pads ignore a phone's "stop" (one test phone reached about 82°C) and heat metal objects they should refuse. This was lab research, someone has to tamper with the plug, and the researchers reported it to vendors. The fix: chargers that filter out voltage noise.

  📄 Source
  • Zhan, Yang, Shan, Wang, Jin, Wang, "VoltSchemer: Use Voltage Noise to Manipulate Your Wireless Charger" (USENIX Security 2024): https://arxiv.org/abs/2402.11423

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #wirelesscharging #iphone #android #shorts
- **Tags:** cybersecurity, wireless charger, VoltSchemer, Qi charging, voice assistant, phone security, hardware security, infosec, USENIX Security, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
