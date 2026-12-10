# Production brief

## Goal
Daily YouTube Shorts (2–3 a day) that teach lesser-known cybersecurity
concepts. Each video teaches one real concept.

## Audience
Beginner-friendly: a security beginner must be able to follow every video.
Still technical enough that a security engineer learns the real mechanism.
- Use everyday analogies first (a door opening, twenty questions, a wax seal),
  then the real term once (for example "a door: really, a network port").
- At most two technical terms per video, each defined on screen.
- One idea per scene. No jargon chains.

## Topics
- Hidden gems only. Avoid well-known topics such as confused deputy, SQLi, XSS,
  phishing and Stuxnet.
- Concept first. Real incidents appear only as a short payoff at the end.
- Backlog: FragAttacks (CVE-2020-24588) and GoFetch (Apple M-series prefetcher), picked from the candidates on 2026-12-10; both rendered 2026-12-10, awaiting review. (PKfail and ALPACA, picked 2026-12-09, BlastRADIUS and SMTP smuggling, picked 2026-12-08, Hertzbleed and Terrapin, picked 2026-12-07, and KeyTrap and TunnelVision, picked 2026-12-06, are rendered and awaiting review.)
- Done: Invisible Salamanders (scheduled 2026-11-28 16:00 IST), Partitioning Oracle (2026-11-28 02:55 IST), WorstFit (rendered 2026-11-30, awaiting review), Psychic Signatures (rendered 2026-11-30, awaiting review), Unicode case-mapping collisions / dotless i (rendered 2026-11-30, awaiting review), KeyTrap (rendered 2026-12-06, awaiting review), TunnelVision (rendered 2026-12-06, awaiting review), Hertzbleed (rendered 2026-12-07, awaiting review), Terrapin (rendered 2026-12-07, awaiting review), BlastRADIUS (rendered 2026-12-08, awaiting review), SMTP smuggling (rendered 2026-12-08, awaiting review), PKfail (rendered 2026-12-09, awaiting review), ALPACA (rendered 2026-12-09, awaiting review), FragAttacks (rendered 2026-12-10, awaiting review), GoFetch (rendered 2026-12-10, awaiting review).

## Backlog candidates
The routine picks the strongest candidates itself each run (no owner OK needed) and moves them into the backlog. Items 3 (TunnelVision) and 8 (KeyTrap) were moved to the backlog on 2026-12-06, items 1 (Terrapin) and 5 (Hertzbleed) on 2026-12-07, items 2 (BlastRADIUS) and 10 (SMTP smuggling) on 2026-12-08, items 7 (ALPACA) and 9 (PKfail) on 2026-12-09, and items 11 (FragAttacks) and 13 (GoFetch) on 2026-12-10; the other numbers are kept so earlier notes still match.

Added 2026-11-30.
4. **The "forbidden attack" (AES-GCM nonce reuse):** reuse one nonce, and an attacker can recover the authentication key and forge messages. Researchers found real HTTPS servers doing it. Böck, Zauner, Devlin, Somorovsky, Jovanovic, "Nonce-Disrespecting Adversaries", USENIX WOOT 2016. https://www.usenix.org/conference/woot16/workshop-program/presentation/bock · https://eprint.iacr.org/2016/475

Added 2026-12-03 (second set).
6. **Raccoon attack (CVE-2020-1968):** the TLS standard (up to 1.2) encourages handling the Diffie-Hellman secret in a way whose timing depends on its value, so handshakes leak the secret's most significant bits; if a server reuses its DH key, enough of those leaks let an attacker recover the premaster secret (via the Hidden Number Problem) and decrypt the session. Merget et al., USENIX Security 2021. https://www.usenix.org/conference/usenixsecurity21/presentation/merget · https://github.com/CVEProject/cvelistV5/blob/main/cves/2020/1xxx/CVE-2020-1968.json

Added 2026-12-09 (third set).
12. **SSID Confusion (CVE-2023-52424):** the Wi-Fi network name (SSID) is not always used to derive the session keys and isn't exchanged in a protected way, so an attacker can trick a device into connecting to an unintended or untrusted network. https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/52xxx/CVE-2023-52424.json (Gollier and Vanhoef, WiSec 2024; the paper PDF was blocked from this session, so check it before producing)

Added 2026-12-10 (fourth set).
14. **Loop DoS (CVE-2024-2169):** crafted packets can trap UDP application servers in "network loops" (servers endlessly answering each other), a denial of service that needs no login. ("Loop DoS" is the name I recall the researchers using; it is not in the CVE record, so confirm it.) Strong everyday analogy (two answering machines calling each other). CVE record (assigned by CERT/CC): "Implementations of UDP application protocol are vulnerable to network loops. An unauthenticated attacker can use maliciously-crafted packets against a vulnerable implementation that can lead to Denial of Service (DOS) and/or abuse of resources." https://github.com/CVEProject/cvelistV5/blob/main/cves/2024/2xxx/CVE-2024-2169.json (only the CVE record was read; the CERT/CC note VU#417980 it links to and the researchers' write-up are needed for which protocols and products are affected, so read them before producing)
15. **BLUFFS (CVE-2023-24023):** a man-in-the-middle can force two Bluetooth devices to agree on a short, weak session key, which "might lead to discovery of the encryption key and live injection"; it sits in the Bluetooth Core Specification itself (4.2 through 5.4), and the paper's title frames it as breaking Bluetooth's forward and future secrecy. "BLUFFS: Bluetooth Forward and Future Secrecy Attacks and Defenses" (ACM paper linked from the CVE record). https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/24xxx/CVE-2023-24023.json · https://dl.acm.org/doi/10.1145/3576915.3623066 · Bluetooth SIG notice https://www.bluetooth.com/learn-about-bluetooth/key-attributes/bluetooth-security/bluffs-vulnerability/ (only the CVE record and the paper's title were checked this run; read the paper before producing)
16. **TikTag (ARM Memory Tagging Extension):** MTE, a newer ARM chip feature, tags memory so memory-corruption bugs get caught (like a coloured wristband that must match); speculative-execution "gadgets" leak those tags in under 4 seconds with over 95% success, which bypasses MTE-based protections in Google Chrome and the Linux kernel. "TikTag: Breaking ARM's Memory Tagging Extension with Speculative Execution", arXiv 2406.08719 (2024). https://arxiv.org/abs/2406.08719

## Accuracy (strict)
- Every claim is checked against primary sources (papers, CVE advisories,
  vendor docs), fetched only from official or author-hosted copies.
- Sources are listed in each video's script.md.
- No assumptions and no invented stories. If a claim can't be verified, it's left out.

## Storytelling
- Format: cartoon characters Rio and Mina talk on the rooftop; a glowing screen
  rises for diagram moments.
- Not a textbook reading. Hook with stakes → open question → basics → twist →
  mechanism → real-world payoff → fix → CTA ("Follow for more hidden gems").
- Keep open loops, use short punchy lines and pauses, and put sound cues on twists.
- 60–90 s.

## Visual style
- 1080×1920, 30 fps, H.264 MP4. Dark navy background, faint grid, glowing
  yellow diagrams.
- Bold captions word by word: white, with the key word in yellow.
- Progress bar at the top. "◆ 0xLore" brand watermark top-right; no topic header.
- Cover image (cover.jpg) for every Short, branded 0xLore.
- AI voiceover. Music must be royalty-free or generated in code.

## Posting schedule (YouTube, Asia/Calcutta)
Based on Metricool's best-time data for the channel (checked 2026-11-28):
- 2 a day: **10:00** and **16:00**
- 3 a day: **10:00**, **13:00**, **16:00**
- Weekdays are much stronger than weekends. The 16:00 slot peaks every day.

## Published log
| Date (IST) | Topic | Metricool post |
|---|---|---|
| 2026-11-28 02:55 | Partitioning Oracle (v3.1), published on request | id 444874944 |
| 2026-11-28 16:00 | Invisible Salamanders (v3) | id 444814380 |

## Production QA checklist (every video, before it's sent for review)
1. **Before writing:** one-paragraph mechanism summary from the source. Every
   scene and visual must match it, not just every sentence.
2. **Automatic checks in the renderer (the render aborts on failure):** text
   inside the safe zone (x 40–1040, y 250–1540), captions fit (auto-shrink), no
   overlay flicker, no empty diagram screen over 0.25 s, hook within 1.5 s,
   end tail ≤ 1.8 s, length ≤ 90 s.
3. **Output format:** 1080×1920 9:16, SAR 1:1, 30 fps, H.264 yuv420p (high
   profile), AAC 48 kHz stereo, −14 LUFS (±1). Cover 1080×1920, with its text
   inside the centre 4:5 crop.
4. **After rendering:** review one frame per second. Check that the title and
   cover don't overclaim, and that the facts in the visuals match the sources.
   Send the QA results with the video.

## Platform safe zones (Shorts / Reels)
- Top ~250 px: status bar and search/menu icons. Only the watermark (top
  centre) goes here.
- Bottom ~380 px: channel name, caption text, sound/remix bar. Characters' feet
  can go here; never text.
- Right ~140 px of the lower half: like/comment/share buttons.
