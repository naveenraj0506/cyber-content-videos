# Lamphone (speech recovered from a desk lamp's light bulb): v1 (for owner review)

## Mechanism summary (every scene must match this)
When people talk, the sound causes tiny air-pressure changes on the surface of a
nearby desk lamp's light bulb, and the bulb vibrates very slightly (2–35
millidegrees, a movement of 17–55 microns, i.e. a few hundredths of a
millimetre, in the authors' lab test). An eavesdropper points a telescope with
an electro-optical sensor (a photodiode that turns light into electric current)
at the bulb. Because the bulb moves, the light intensity the sensor captures
changes over time with the sound. In microphone terms, the bulb is the
diaphragm and the light plus sensor are the transducer. The sensor's output is
sampled and an algorithm (the authors' "optical-acoustical transformation")
filters out the lamp's own flicker from the power supply (100 Hz and its
harmonics in their lab) and noise, leaving the audio. The attack is external
(line of sight, no malware), passive (unlike a laser microphone, no beam to
detect) and uses equipment not associated with spying. Speech played at the
volume of a virtual meeting (75 dB) was recovered with "fair" intelligibility
from 35 m when the speaker was 25 cm from the lamp (15 m when 50 cm away).
Quality depends on the equipment. Threat model: a neighbour in an adjacent
building or a person in a nearby car. The authors believe they are not the
first to exploit a bulb, citing the Great Seal Bug. Countermeasures: curtains
(no line of sight), other lighting instead of desk lamps, a windowless inner
room, more distance.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your lamp is listening. Someone thirty-five meters away... could hear your call by watching its light bulb. | [1] Abstract "eavesdroppers can apply Lamphone in order to recover speech at the sound level of a virtual meeting with fair intelligibility when the victim is sitting/working at a desk that contains a desk lamp with a light bulb from a distance of 35 meters"; §3 threat model "exchanging/sharing sensitive information in a phone call or virtual meeting" |
| 2 | Rio | A light bulb can't hear anything. | — |
| 3 | Mina | It doesn't need ears. When you talk, sound waves push on the bulb, and it shakes. Just a few hundredths of a millimetre. | [1] Abstract "fluctuations in the air pressure on the surface of a light bulb, which occur in response to sound and cause the bulb to vibrate very slightly (a millidegree vibration)"; §4.1.1 "the sound caused movements of 17-55 microns" (0.017–0.055 mm) |
| 4 | Rio | That's way too small to notice. | — |
| 5 | Mina | Here's the twist. Point a telescope with a light sensor at the bulb. As the bulb shakes, the light reaching the sensor flickers, very slightly. | [1] §3 Components "(1) Telescope - ... used to focus the field of view on the light bulb from a distance. (2) Electro-optical sensor - ... a photodiode ... that converts light into an electrical current"; "a static electro-optical sensor that is directed ... via a telescope towards the vibrating light bulb captures the changes in the light intensity over time that result from the minuscule bulb vibrations" |
| 6 | Mina | A microphone has a thin skin that shakes with your voice, called a diaphragm. Here, the bulb is the diaphragm, and light carries the sound. That's a side channel: a secret leaking out by accident. | [1] §3 "microphones rely on three components (a diaphragm, transducer, and ADC). In Lamphone, the light bulb is used as a diaphragm, which vibrates when sound waves hit its surface. The transducer ... consists of the light emitted from the light bulb ... and the electro-optical sensor"; Abstract "an optical side-channel attack" |
| 7 | Rio | But lamps flicker on their own. | — |
| 8 | Mina | They do, from their power supply. Software filters out that hum and the noise... and what's left is speech. | [1] §4.2.1 "peaks appears in the FFT at 100 Hz and its harmonics ... the result of power net harmonics ... the LED changes its intensity 100 times a second ... filtering will be required"; §1 "we developed an optical-acoustic transformation (OAT) to isolate the audio signal from the optical signal" |
| 9 | Rio | From how far away? | — |
| 10 | Mina | It's called Lamphone. Researchers recovered speech at video-call volume from thirty-five meters, with fair clarity, when the speaker sat close to the lamp. Think of a neighbour's window, or a parked car. And it's passive: there's no laser beam to spot. | [1] title; §6 Table 4 / text "the quality of Lamphone is considered fair when it is used to recover sound from a distance of: (1) up to 35 meters when the lamp is located 25 cm from the victim"; §1 "virtual meetings (the sound level of such meetings is typically 75 dB)"; §3 "(1) a person located in a room in an adjacent building (e.g., a nosey neighbor), or (2) a person in a nearby car"; §3 Significance "relies on an electro-optical sensor that is passive and does not provide any indication regarding its use (as opposed to the laser microphone)" |
| 11 | Rio | Could spies already be doing this? | — |
| 12 | Mina | The researchers suspect so. In the Great Seal Bug case, Soviet agencies secretly listened with a technology that science only published three decades later. | [1] §9 "we wonder whether our method is already known within the military and espionage realms ... we believe that we are not the first to exploit a light bulb to recover sound"; "the case of the 'Great Seal Bug' showed that a new technology, the RFID, was used secretly by Soviet agencies to eavesdrop sound three decades before it was scientifically discovered and published in 1973" |
| 13 | Rio | So how do I protect my calls? | — |
| 14 | Mina | Close the curtains, so no one can see the bulb. Swap the desk lamp for other lighting. Or take sensitive calls in a room without windows. | [1] §8 "installing curtains to eliminate the line of sight or replacing desk lamps with other lighting solutions to eliminate the vulnerability. Alternatively, an inner room without windows could be used for sensitive conversations" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Diaphragm** = "the part of a mic that shakes with sound"; **Side channel** = "a secret leaking out by accident". "Electro-optical sensor" is said as "light sensor"; "photodiode", "ADC" and "OAT" aren't used.
Illustrations (not from the source): the desk lamp, telescope with sensor, dashed light rays, flicker wave, microphone drawing, raw/filtered waves. On-screen numbers and names (~0.02–0.05 mm in the lab test, 35 m, video-call volume, fair clarity, USENIX Security 2022, Great Seal Bug, "30 years later") are from the paper.

## What I left out, and why
- Equipment models, telescope sizes, sampling hardware and the signal-processing steps: advertiser-friendly rule (no step-by-step attack), and too detailed for 80 s.
- The 15 m result when the speaker sits 50 cm from the lamp: the voice says "when the speaker sat close to the lamp" instead.
- The "behind a closed door" and visual-microphone/laser-microphone comparisons: not needed for the story.
- The 2020 preprint's hanging-bulb / 25 m / Shazam song results: that version (IACR ePrint 2020/708) was behind a bot check, so only the peer-reviewed USENIX 2022 paper is used.
- The paper's lab demo sentence (a quote from a politician): not used, to keep the video non-political.
- No claim of Lamphone being used in the wild; the Great Seal Bug line is the authors' own historical comparison, and the voice says "the researchers suspect".
- No vendor disclosure applies (it's a physics side channel, not a product bug).

## Sources
1. Ben Nassi, Yaron Pirutin, Raz Swissa, Adi Shamir, Yuval Elovici, Boris Zadov, "Lamphone: Passive Sound Recovery from a Desk Lamp's Light Bulb Vibrations", 31st USENIX Security Symposium, 2022. Read in full from usenix.org: https://www.usenix.org/system/files/sec22-nassi.pdf (presentation page https://www.usenix.org/conference/usenixsecurity22/presentation/nassi).

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS after the renderer caught one over-wide sign ("THE RESEARCHERS SUSPECT SO", shortened). Safe zone, captions fit, no flicker, no empty screens, hook word "lamp" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 78.5 s.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, LRA 2.8 LU, true peak −2.8 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders. Fixed after the first: hook headline ran nearly edge to edge (smaller font), the microphone drawing read as an empty box (now a clear mic with a highlighted diaphragm), "A NEIGHBOUR'S WINDOW?" sign nearly edge to edge (now "FROM NEXT DOOR?").
- Remaining minor points: the "a light bulb can't hear!" sign shows on the empty diagram screen for ~0.25 s as it rises (same as earlier videos); the middle third (41–66 s) is sign-only over the rooftop scene.

## YouTube metadata
- **Title:** This Light Bulb Is a Microphone 💡
- **Description:**
  A desk lamp's bulb shakes when you talk, and from 35 meters away, researchers turned that shake back into speech. 💡

  Lamphone (USENIX Security 2022): sound waves push on a light bulb and it vibrates by a few hundredths of a millimetre. Point a telescope with a light sensor at it and the light flickers with every word; filter out the lamp's own power hum and what's left is speech. In microphone terms, the bulb becomes the diaphragm. That's a side channel. The researchers recovered speech at video-call volume, with fair clarity, from 35 m when the speaker sat close to the lamp, and it's passive: no laser beam to spot. Defences: close the curtains, swap the desk lamp for other lighting, or take sensitive calls in a room without windows.

  📄 Source
  • Nassi, Pirutin, Swissa, Shamir, Elovici, Zadov, "Lamphone: Passive Sound Recovery from a Desk Lamp's Light Bulb Vibrations", USENIX Security 2022

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #privacy #infosec #sidechannel #shorts
- **Tags:** cybersecurity, Lamphone, side channel, optical side channel, eavesdropping, light bulb, desk lamp, privacy, video call privacy, USENIX Security, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
