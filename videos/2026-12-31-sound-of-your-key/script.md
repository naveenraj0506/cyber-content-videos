# The sound of your key can help copy it: v1 (for owner review)

## Mechanism summary (every scene must match this)
In a pin tumbler lock, spring-loaded pins ride along the edge of the key as it slides in. When a pin drops
off a ridge, it clicks. The timing of the clicks depends on where the ridges are, and so on the depths of
the cuts: the keycode, five digits on the tested keys. Ramesh et al. (National University of Singapore,
University of Oklahoma, University of Texas at San Antonio, USENIX Security 2021) recorded more than 3,600
insertions. Sound alone ruled out about 75% of candidate keys on average. Adding what a blurry video of
the key shows cut the list to about 63 on average (92% of the time the right key was on it), and to under
ten for 6 of 75 keys. Talking and barking barely mattered; other keys on the ring made it much harder.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | The sound of your key... could help a stranger copy it. | [1] Abstract |
| 2 | Rio | My key makes a sound? | — |
| 3 | Mina | Listen. Click, click, click. Inside the lock are tiny metal pins. The bumps on your key push them up. Then they drop. Click. | [1] §2 "Key Insertion Sound and Click Pattern Formation" |
| 4 | Mina | It's like a music box. Put the bumps in different places, and you get a different tune. | Analogy for [1] §2 (click pattern unique to the key) |
| 5 | Mina | And the cuts in your key are really just a number. On many keys, five digits, called the keycode. Know the number, and you can make the key. | [1] §2 "Key", §3 (key cutting machine or 3D printer) |
| 6 | Rio | So the clicks give away the number? | — |
| 7 | Mina | Partly. That's a side channel, a secret that leaks out by accident. A team led from Singapore recorded over three thousand key insertions. On average, the sound alone ruled out three in four possible keys. | [1] Abstract, §1, §6.1 (3,600+), §6.2.2 (75%) |
| 8 | Rio | That still leaves thousands! | [1] §6.2.2 (average rank about 14,835) |
| 9 | Mina | Right. So here's the twist. They added what a blurry video shows of the key in your hand. Together, that cut the list to about sixty. And for six of their keys, to under ten. | [1] §6.2.1 (63 on average; six keys below 10), §6.3.3 |
| 10 | Rio | So I have to sing at my own door? | — |
| 11 | Mina | Nope. Talking didn't hide it. Neither did a barking dog. You know what made it much harder? The jingle of other keys. | [1] §6.4.2 (little impact from talk or barking; key bunch 93% → 68%) |
| 12 | Mina | This was a lab test. We know of no real burglary done this way. But back in 2008, another team had already worked out keys from pictures alone. | [1] §1, §8 (Laxton, Wang and Savage, ACM CCS 2008) |
| 13 | Mina | So keep your keys on a bunch... and out of your photos. | Follows from [1] §6.4.2 and §8 |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **keycode** = "one digit for the depth of each cut"; **side channel** = "a secret that leaks out by accident".

## What I left out, and why
- **How the software matches clicks, and which recording gear to use:** no build details.
- **The lock brand tested:** the screen says "one common lock type". The authors expect similar locks to be affected but tested only a few others in a preliminary way.
- **The video step was partly simulated.** The team measured the error on five online videos of key insertions, then used it to model all the test keys. The description says so.
- **The 2008 paper itself** couldn't be opened here, so the video says only what [1] says about it.
- **No real-world case.** I found none, and the video says so. The 2008 study stands in as the real precedent.

## Sources
1. Soundarya Ramesh, Rui Xiao, Anindya Maiti, Jong Taek Lee, Harini Ramprasad, Ananda Kumar, Murtuza Jadliwala, Jun Han, "Acoustics to the Rescue: Physical Key Inference Attack Revisited", USENIX Security 2021. https://www.usenix.org/system/files/sec21-ramesh.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects, including the lock clicks, are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 69.5 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −0.8 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed preview frames of each scene and one frame per second of the final video. Fixed after the preview: the big key touched the edge of its panel. Fixed after the first full render: the "side channel" definition was replaced about 3 s too early, and the click sounds pushed the peak to −0.3 dBFS, so the video was rendered and reviewed again.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** The Sound of Your Key Can Help Copy It 🔑
- **Description:**
  Every time you unlock your door, your key gives something away: a string of tiny clicks. 🔑

  Pins inside the lock drop off the bumps on your key, and the timing of those clicks hints at its shape. A team from the National University of Singapore, the University of Oklahoma and the University of Texas at San Antonio showed that sound alone ruled out about 75% of possible keys on average. With what a blurry video of the key adds, the list fell to about 60, and to under ten for 6 of the 75 keys tested. This was a lab test on one common lock type, with the video step partly simulated, and we know of no real burglary that used it. A jingling bunch of keys made it much harder.

  📄 Source
  • Ramesh et al., "Acoustics to the Rescue" (USENIX Security 2021): https://www.usenix.org/conference/usenixsecurity21/presentation/ramesh

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #locks #homesecurity #hacking #shorts
- **Tags:** cybersecurity, lock, house key, home security, side channel, acoustic side channel, keycode, pin tumbler lock, sound, physical security, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
