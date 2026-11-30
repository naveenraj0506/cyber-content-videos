# Review batch: 2026-11-30

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

## 1. WorstFit (CVE-2024-4577)
- **Title:** One Fake Dash Bypassed a 12-Year-Old PHP Fix 🪤
- **Length:** 74.0 s
- **Summary:** In 2012, PHP blocked web requests starting with a dash, so attackers couldn't pass it command options. On Windows set to Chinese or Japanese, Windows' "Best-Fit" conversion turns a soft hyphen (`%AD`) into a real dash after that guard has checked it. PHP then sees an option again, and attackers can run code. Found by Orange Tsai (DEVCORE) and fixed in PHP 8.3.8/8.2.20/8.1.29 on 2024-06-06. CISA listed it as actively exploited on 2024-06-12.
- **Files:** `videos/2026-11-30-worstfit/video.mp4`, `videos/2026-11-30-worstfit/cover.jpg`
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.1 LUFS; every frame (1 per second) reviewed. One fix applied: the Best-Fit examples appear earlier, so the screen isn't half-empty.
- **Unsure about:** (a) I couldn't reach unicode.org to verify that the soft hyphen is normally invisible, so the video says "fake dash" / "a different character" instead. (b) "Six days later" compares the PHP release (June 6) with the CISA KEV entry (June 12). Both dates are sourced. (c) The cover says "BEAT", the title says "Bypassed". Both mean bypassing the 2012 patch, and the video says this only applies to Chinese/Japanese Windows.

## 2. Psychic Signatures (CVE-2022-21449)
- **Title:** Java Accepted a Blank Signature as Valid 😳
- **Length:** 82.6 s
- **Summary:** An ECDSA signature is two numbers, r and s. If both are zero, the verification equation becomes "0 = 0 × anything", which is always true. That's why the first rule is that r and s must be ≥ 1. Java 15's rewrite of the EC code skipped that check, so Java 15–18 accepted an all-zero signature for any message and any key. On apps using ECDSA, that meant forged login tokens, SSO messages and security-key logins. Neil Madden reported it in Nov 2021, Oracle fixed it in April 2022, and Wycheproof flags it immediately.
- **Files:** `videos/2026-11-30-psychic-signatures/video.mp4`, `videos/2026-11-30-psychic-signatures/cover.jpg`
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS; every frame reviewed. Fixes applied: the cover now says "VALID IN JAVA 15–18" (it overclaimed before), and the "forged" section got a header.
- **Unsure about:** (a) The on-screen equation "r = r × [message · key · s]" simplifies the source's description; it isn't the literal ECDSA formula. (b) This topic is better known among appsec people than our usual hidden gems, but it was in the backlog. (c) There's no in-the-wild claim: CISA's record says exploitation "none".

## Notes
- The backlog now has only one topic left (Unicode case-mapping collisions). The next run will need to research new candidates for your OK.
- Sources not reachable from this session (proxy-blocked): blog.orange.tw, cisa.gov, openjdk.org, unicode.org. I used the official PHP advisory, the CVE Program records (which include CISA's KEV data) and the researchers' own write-ups instead.
