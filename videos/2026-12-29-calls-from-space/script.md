# Private phone calls were raining down from space: v1 (for owner review)

## Mechanism summary (every scene must match this)
Remote phone towers often reach the phone company's network over a satellite link, called backhaul.
A geostationary satellite mostly just repeats what it receives over an area thousands of kilometres
wide, so any dish in that area can pick it up. Zhang et al. (UC San Diego and University of Maryland,
ACM CCS 2025) used about $650 of consumer parts on one roof, only listening. They scanned 39
satellites and found that 50% of the links carried unencrypted internet traffic. This included
T-Mobile calls and texts: 2,711 users' phone numbers in one 9-hour recording. When they found
calls and texts they stopped recording those links, encrypted the data and consulted lawyers. Satellite TV has
been encrypted for decades. T-Mobile quickly turned encryption on after being told.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Private phone calls were raining down from space... with no lock on them. | [1] Abstract, §6.1.1, §6.2 |
| 2 | Rio | From space? How? | — |
| 3 | Mina | Some phone towers are too remote for a cable. So a satellite carries your call between the tower and the phone company. That hop is called backhaul. | [1] §6.1 "satellite backhaul is common to connect remote cell towers to the core network" |
| 4 | Mina | But a satellite is like someone shouting from a rooftop. Everyone below can hear. And its beam can cover thousands of kilometers. | [1] §1, §2 ("basic repeaters"; "a diameter of thousands of kilometers") |
| 5 | Rio | So it's scrambled, right? | — |
| 6 | Mina | That's what researchers in California and Maryland checked. They put a normal TV dish on a roof, with about six hundred fifty dollars of parts. Then they scanned thirty nine satellites. | [1] §4.1 ($180 + $15 + $195 + $230 + $30 = $650), Acknowledgments (roof), §4.6 |
| 7 | Mina | Half of the links carried internet traffic with no lock. | [1] Abstract "50% of GEO links contained cleartext IP traffic" |
| 8 | Mina | In nine hours, they saw the numbers of twenty seven hundred T-Mobile users. Plus texts, and the sound of real calls. So they stopped recording, and called their lawyers. | [1] §6.1.1 (2,711 users, 9-hour recording, SMS and voice contents), §1.1 |
| 9 | Rio | Why wasn't it locked? | — |
| 10 | Mina | Here's the twist. Satellite TV has been locked for decades, so nobody watches for free. The missing lock is encryption. It can cost extra. And some companies thought it was already on. | [1] §1 (TV encryption, piracy), §7 "Economic incentives", "Abstraction", "Usability" |
| 11 | Mina | The good news? The team warned them, and T-Mobile quickly locked its links. | [1] §1.2, §6.1.1 "T-Mobile quickly enabled encryption" |
| 12 | Mina | For private calls, use an app with end-to-end encryption. Then the lock travels with you. | General advice, in line with [1] §7 (app and web traffic was nearly all encrypted by the apps themselves) |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **backhaul** = "the link from a tower to the main network"; **encryption** = "scrambling only the right key can undo". "End-to-end encrypted" also appears in the fix, explained as "only your two phones can open it".
The messages, phone numbers and scrambled text on screen are made up or hidden.

## What I left out, and why
- **Other organisations:** the paper also names AT&T Mexico, TelMex, Walmart Mexico, banks, a power company and military users. One clear example is enough for a Short.
- **One direction only:** the team received the link from the hub out to the remote sites. The paper doesn't say whether both sides of a call could be heard, so the video doesn't either.
- **"$800" and "anyone could listen":** the paper says about $600 in one place, and its own parts list adds up to $650, so I used the list. Decoding the signals took real skill, so the video doesn't say it was easy.
- **How to do it:** no frequencies, satellite names or software.
- **Current status:** the project website was blocked here, so I couldn't check who else has fixed it. The screen says "not every company's fix is confirmed".

## Sources
1. Wenyi Morty Zhang, Annie Dai, Keegan Ryan, Dave Levin, Nadia Heninger, Aaron Schulman, "Don't Look Up: There Are Sensitive Internal Links in the Clear on GEO Satellites", ACM CCS 2025. https://doi.org/10.1145/3719027.3765198. Read from the US National Science Foundation's public copy: https://par.nsf.gov/biblio/10655870

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people, recordings or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("phone") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 66.4 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, peak −3.4 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed preview frames of each scene and one frame per second of the final video. Fixed after the preview: three scenes changed on the wrong word; the satellite arrows now point both ways; "deserts, mountains, islands" was removed because the paper doesn't say it.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it. "Backhaul" is spelled "back hall" for the voice, so listen to that word.

## YouTube metadata
- **Title:** Private Phone Calls Were Raining Down From Space 🛰️
- **Description:**
  Researchers pointed a TV dish at the sky and found private calls and texts with no encryption. 🛰️

  Remote phone towers can use satellites to reach the phone network. A team from UC San Diego and the University of Maryland used about $650 of consumer parts to scan 39 satellites from one roof. Half of the links carried unencrypted internet traffic. In one 9-hour recording they saw 2,711 T-Mobile users' phone numbers, plus texts and call audio. They stopped recording, secured the data and warned the companies. T-Mobile quickly turned encryption on. This affected calls and texts passing through certain remote towers, not every call. For private calls, an end-to-end encrypted app protects you whatever the network does.

  📄 Source
  • Zhang et al., "Don't Look Up" (ACM CCS 2025): https://doi.org/10.1145/3719027.3765198

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #satellite #privacy #space #shorts
- **Tags:** cybersecurity, satellite, encryption, phone calls, privacy, T-Mobile, satellite dish, space, end-to-end encryption, UC San Diego, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
