# Your TV may be taking snapshots of its own screen: v1 (for owner review)

## Mechanism summary (every scene must match this)
Many smart TVs have automatic content recognition (ACR) built in. The TV regularly captures
frames of whatever is on its screen, turns them into a fingerprint (a hash) and sends that to
the maker's servers. The servers compare it with a library of known content. A match tells the
company what was on, and viewers are sorted into groups for ads. Anselmi, Vekaria et al. (ACM
IMC 2024) tested two big brands in the UK and the US by watching network traffic, without
decrypting it. ACR traffic was high with live TV and with a laptop or console on HDMI, and far
lower inside Netflix and YouTube. After opting out, it stopped completely. The FTC sued Vizio
in 2017 over ACR tracking without consent.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your TV may be taking snapshots of its own screen... while you watch. | [1] Abstract, §2 "periodically captures frames" |
| 2 | Rio | Wait, my TV watches me? | — |
| 3 | Mina | Not you. What's on it. Think of the apps that name a song from a few seconds of sound. Your TV can do that with pictures. | [1] §1 "a Shazam-like technology for audio/video content" |
| 4 | Mina | First, it grabs a frame. Then another. One brand's own documents say every ten milliseconds. That's a hundred times a second. | [1] §4.1, quoting LG's documentation (10 ms); on screen, Samsung's (500 ms) |
| 5 | Rio | And it sends them all somewhere? | — |
| 6 | Mina | Not the pictures. It turns them into a short code, called a fingerprint. The company compares that code with a library of shows and ads. A match? Now they know what you watched. | [1] §2 and Fig. 1: "hash of content rather than raw content is sent" |
| 7 | Mina | The real name is automatic content recognition. It helps them sort viewers into groups, and pick your ads. | [1] §2 "audience segments ... used to target personalized ads" |
| 8 | Rio | Fine. I'll just plug in my laptop. | — |
| 9 | Mina | Researchers in Europe and California tried exactly that, on two big brands. With a laptop or game console plugged in... the tracking kept going. | [1] §3.2 (HDMI scenario), §4.1, §6 finding (1) |
| 10 | Rio | Even on Netflix? | — |
| 11 | Mina | That's the odd part. Inside apps like Netflix and YouTube, it went quiet. And one honest catch. The messages were scrambled. So they saw when the TV called home, not what it said. | [1] §1 finding (2), §4.1 (peaks up to 12× lower), §3.2 "without decrypting it" |
| 12 | Mina | But this isn't new. In twenty seventeen, US regulators sued the TV maker Vizio, for tracking viewers without consent. | [1] §1 and §2, citing the FTC complaint 2:17-cv-00758 |
| 13 | Mina | The good news? The off switch works. When researchers opted out, the tracking traffic stopped completely. | [1] §4.2 "complete absence of communication", §4.3 (same in the US) |
| 14 | Mina | So open your TV's privacy settings, find viewing information, and turn it off. | [1] Appendix B, Table 1 (both brands use the words "viewing information") |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **fingerprint** = "a short code that stands for a picture"; **automatic content recognition** = "a TV working out what's on its screen".
The show, the codes and the traffic bars are made-up drawings, labelled where it matters.

## What I left out, and why
- **Brand names for the two tested TVs:** the description names them because the paper does. The video keeps to "two big brands" so it doesn't read as an attack on one company.
- **The Texas cases (2025 and 2026):** the Texas Attorney General's site was blocked in this session, so I only saw search summaries of its press releases. Not used in the video.
- **The Vizio settlement amount:** the FTC page was blocked too, and the paper doesn't give the figure.
- **UK/US differences** (the makers' own free channels were tracked in the US but not in the UK): a second story.

## Sources
1. Gianluca Anselmi, Yash Vekaria, et al. (University College London, UC Davis, UC3M), "Watching TV with the Second-Party: A First Look at Automatic Content Recognition Tracking in Smart TVs", ACM IMC 2024. Read from https://arxiv.org/abs/2409.06203

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("TV") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 78.4 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, peak −0.5 dBFS. That's within the loudness target, but the peak is higher than in recent videos.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed after the preview: the library and "match found" cards appeared before their words; the hook and cover said "Your TV takes snapshots", now a question, because not every TV does it all the time; "stays home" became "isn't sent" to match the paper.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Your TV May Be Taking Snapshots of Its Own Screen 📺
- **Description:**
  Your TV can recognise what's on its screen, even when it's only showing your laptop. 📺

  It's called automatic content recognition (ACR). The TV captures frames, turns them into a short code, and the maker matches that code to known shows and ads. Researchers from University College London, UC Davis and UC3M tested Samsung and LG TVs in the UK and the US. The tracking traffic continued with a laptop or game console plugged in, dropped inside Netflix and YouTube, and stopped completely after opting out. They measured encrypted traffic, so they saw when it was sent, not its contents. To turn it off, look for "viewing information" in your TV's privacy settings. Names vary by brand.

  📄 Source
  • Anselmi et al., "Watching TV with the Second-Party" (ACM IMC 2024): https://arxiv.org/abs/2409.06203

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #privacy #smarttv #techtips #shorts
- **Tags:** cybersecurity, smart TV, ACR, automatic content recognition, TV tracking, privacy settings, Samsung TV, LG TV, Vizio, online privacy, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
