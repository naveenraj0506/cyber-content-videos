# Some computer mice can hear you talk (Mic-E-Mouse): v1 (for owner review)

## Mechanism summary (every scene must match this)
An optical mouse photographs the surface under it thousands of times a second
and compares the pictures to measure movement. Sound makes the surface vibrate
slightly, and very sensitive sensors report that as tiny movements while the
mouse is still. Fakih et al. (UC Irvine, ACSAC 2025) call the attack Mic-E-Mouse.
16 volunteers heard no significant speech in the raw data, but filtering plus a
neural network recovered some. In the lab the mouse sat on a thin membrane above
a loudspeaker: the spoken digit was recognised 61.57% of the time at 80 dB and
19.86% at 60 dB. Ordinary programs can read mouse movement without elevated
privileges; the proof of concept was a patched open-source block game. Moving
the mouse degrades it, and rigid or thick surfaces inhibit it. A
vibration-absorbing mouse pad reduces it. The team informed the vendors of 26
products and the sensor manufacturer.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Some computer mice can hear you talk... no microphone needed. | [1] abstract; Conclusion: "without physical access or a microphone" ("some": high-end sensors only, limits in line 12) |
| 2 | Rio | My mouse has ears now? | — |
| 3 | Mina | It has an eye. A tiny camera underneath photographs your desk, thousands of times a second. That's how it knows it moved. | [1] §II-A: CMOS camera, "thousands of snapshots of the illuminated surface", compares successive images |
| 4 | Mina | Now, ever rest your hand on a table while loud music plays? You feel it buzz. Your voice does that too, just much softer. | Everyday analogy (mine); [1] §IV-A, sound-induced surface vibration |
| 5 | Mina | You can't feel it. But a very sensitive mouse sees the buzz as tiny movements. An accidental leak like that is called a side channel. | [1] §IV-A: vibrations "which the sensor interprets as movement"; abstract, side-channel attack |
| 6 | Rio | So it just records my voice? | — |
| 7 | Mina | Not quite. The raw data is a mess. Sixteen volunteers listened, and heard no speech at all. | [1] §VII-A.3, Table III: 16 volunteers; for raw audio "all participants reported an absence of significant speech presence" |
| 8 | Mina | Then the researchers cleaned it up with AI. Now a computer named the right spoken digit about sixty-two percent of the time. Blind guessing gets ten. | [1] Table II: AudioMNIST digit 61.57%. 10% is my arithmetic (ten digits) |
| 9 | Rio | But who can even see my mouse data? | — |
| 10 | Mina | Here's the twist. Almost any app you install. Reading mouse movement needs no special permission. The team hid their test inside a block puzzle game. | [1] abstract; §II-B.2 user-space access without elevated permissions; §III-A.2 patched OpenBlok |
| 11 | Rio | Great. I'm whispering forever. | — |
| 12 | Mina | Relax. In the lab, the mouse sat right above a loud speaker. Turn the volume down, and it fell to twenty percent. And using the mouse spoils it. | [1] §V-B setup; Table IV: 60 dB = 19.86%; §IX-B: mouse movements degrade reconstruction |
| 13 | Mina | Still, the team warned the makers of twenty-six mice, plus the company behind the sensors. | [1] §X-A: "informed vendors of 26 affected products and the OEM sensor manufacturer" |
| 14 | Mina | The easy fix? A soft mouse pad. It helps soak up the shaking, before your mouse can see it. | [1] §IX-C: "signal-absorbing mouse pad reduces vibration-based eavesdropping" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definition (1 term): **side channel** = "a secret leaking out by accident, not by design".
Prices ("about $25 to $350") are from the paper's Table VIII. "Mostly gaming mice" is my reading of that model list. The vibrating desk and waveforms are drawings, labelled as exaggerated or illustration.

## What I left out, and why
- The human word error rate after clean-up (16.79%): it conflicts at first glance with the 61.57% machine score and would need explaining. The lower-key number is used.
- "First-ever": the paper itself cites a related attack using modified mouse firmware.
- Browsers: the paper says no mainstream browser exposes mouse data fast enough, so the line says "app you install", not websites.
- Product names: listed in the paper, not needed here.
- No attack in the wild is claimed: the paper reports none. The real-world line is the disclosure to vendors.

## Sources
1. Mohamad Habib Fakih, Rahul Dharmaji, Youssef Mahmoud, Halima Bouzidi, Mohammad Abdullah Al Faruque, "Invisible Ears at Your Fingertips: Acoustic Eavesdropping via Mouse Sensors", ACSAC 2025 (venue per the arXiv comments). Main text and appendix read from https://arxiv.org/abs/2509.13581

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("mice") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 73.9 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −2.9 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed: the permission scene and the moving-mouse note appeared at the wrong words; a loudspeaker label touching two borders; "never asks" softened to "usually doesn't ask"; the cover now says "some mice" and "shown in a lab" instead of "this mouse".
- Remaining minor points: signs or a blank panel show for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Some Computer Mice Can Hear You Talk 🖱️
- **Description:**
  Some computer mice can pick up your voice, with no microphone at all. 🖱️

  An optical mouse has a tiny camera that photographs the desk thousands of times a second. Your voice makes the desk shake very slightly, and a very sensitive mouse sees that as movement. Researchers at UC Irvine cleaned up that data with AI and recognized the right spoken digit about 62% of the time in a best-case lab setup, with the mouse right above a loud speaker. At a quieter 60 decibels it fell to about 20%, and moving the mouse spoils it. Ordinary installed apps can read mouse movement without special permission, but the paper found that web browsers don't share it fast enough. The team informed the makers of 26 mice. The easy fix: a soft, vibration-absorbing mouse pad.

  📄 Source
  • Fakih, Dharmaji, Mahmoud, Bouzidi, Al Faruque, "Invisible Ears at Your Fingertips: Acoustic Eavesdropping via Mouse Sensors" (ACSAC 2025): https://arxiv.org/abs/2509.13581

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #gamingmouse #privacy #sidechannel #shorts
- **Tags:** cybersecurity, Mic-E-Mouse, side channel, gaming mouse, mouse sensor, eavesdropping, privacy, AI, ACSAC, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
