# Review batch: 2026-12-07

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both have a full peer-reviewed USENIX paper that I could read end to end from usenix.org, so every line is sourced from the primary paper (most other candidates' primary write-ups are blocked from this session). Hertzbleed has the broadest hook of the remaining candidates ("your CPU's speed can leak a secret key", and every viewer owns a CPU), an everyday analogy (a runner slowing down on a hot day) and a strong twist (even "constant-time" crypto code leaks). Terrapin has a very clear "how is that even possible?" hook (a message deleted from an encrypted connection with no alarm), a perfect analogy (page numbers in a letter: slip in an extra page, tear out a real one, the count still matches) and a big real-world number (71.6% of SSH servers supported an affected mode). Both moved into "Backlog" in BRIEF.md; 6 candidates remain, so no new research was needed this run.

## 1. Hertzbleed (CVE-2022-24436 / CVE-2022-23823)
- **Title:** Your CPU's Speed Can Leak a Secret Key 🔥
- **Length:** 82.7 s
- **Hook:** "Your CPU's speed... can give away a secret key. Over the network."
- **Summary:** Modern Intel and AMD chips lower their clock speed when they draw too much power, and the power they draw depends on the data they're processing. Different speed means a different finish time, so a secret leaks into reply times, even in "constant-time" code. The researchers sent booby-trapped messages to SIKE (a post-quantum scheme) that make the math get stuck on zeros only when a key-bit guess is right; zeros draw less power, the chip speeds up, and the reply comes sooner. Bit by bit, over the network in their lab, they recovered the full key from Cloudflare's CIRCL (36 h) and Microsoft's PQCrypto-SIDH (89 h). Public June 2022. Fix: the libraries now reject trap messages; turning off Turbo Boost also stops it but costs a lot of performance.
- **Files:** `videos/2026-12-07-hertzbleed/video.mp4`, `videos/2026-12-07-hertzbleed/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.3 dBFS; every frame (1 per second) reviewed over 2 rounds plus spot checks. Fixed: an empty runner screen, a definition overflowing its box, two labels touching their boxes, and rows appearing late. Trimmed from 84.9 s to 82.7 s.
- **Unsure about:** (a) 82.7 s is above the 60–75 s sweet spot (inside the brief's 60–90 s). If you want it shorter, line 8 ("But crypto code takes the same time…") and its answer could go, but they carry the twist. (b) "Turning off turbo mode also blocks it": the paper says this prevented the leak in their tests with standard settings, and adds it "may not be sufficient" with custom power limits. (c) The title says "can leak a secret key": shown on a real library in a lab, not an attack seen in the wild; the cover says "in a lab test". (d) The intel.com and amd.com advisories linked from the CVEs weren't checked (vendor sites have been blocked in earlier runs); everything comes from the paper and the CVE records.

## 2. Terrapin (CVE-2023-48795)
- **Title:** Someone Can Delete an Encrypted Message… Unnoticed 🐢
- **Length:** 77.2 s
- **Hook:** "Someone can delete a message from your encrypted connection... and neither side notices."
- **Summary:** SSH gives every message a hidden sequence number that goes into its integrity check, so deleting one should be caught. But the unencrypted hello isn't fully authenticated: an attacker in the middle slips in one "ignore me" message, which your laptop ignores but still counts, so its count is one ahead. The counts aren't reset when encryption starts, so the attacker deletes the server's first encrypted message and the counts line up again, with no alarm. That message is often the list of extra security features (e.g. OpenSSH 9.5's keystroke-timing defense stays off). 71.6% of SSH servers supported an affected mode in the researchers' Oct 2023 scan; public on 18 Dec 2023. Fix: "strict kex" (reset the count, hang up on unexpected hello messages) on both client and server.
- **Files:** `videos/2026-12-07-terrapin/video.mp4`, `videos/2026-12-07-terrapin/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught one sign outside the safe zone); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −3.8 dBFS; every frame (1 per second) reviewed, then fixed frames re-checked over 2 more renders. Fixed: an off-safe-zone sign, an edge-to-edge hook title and cover line, and an arrow crossing the "ignore me" label.
- **Unsure about:** (a) The title says "Someone Can Delete an Encrypted Message": true for the first message(s) of the connection only, which the video explains; the attacker also has to be in the middle of the connection. (b) The video doesn't name the affected encryption modes in the voice (ChaCha20-Poly1305, CBC-EtM); they're in the description. (c) terrapin-attack.com and vendor advisories were blocked; everything comes from the USENIX paper and the CVE record.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Batch is piling up: publish the backlog.** Seven finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin). Shorts reach and subscriber growth reward a steady cadence; approving them in one go and scheduling 2 a day (10:00 and 16:00 IST, weekdays) would fill the next 3–4 weekdays without any new production.
2. **A "Hidden Gems" playlist plus end-screen loop.** Put every Short in one playlist and, in each pinned comment, point to the most related video (Hertzbleed ↔ KeyTrap: "how one tiny detail freezes or leaks a server"; Terrapin ↔ TunnelVision: "your secure connection isn't as sealed as you think"). Related-video chains raise session time, which helps the 10M Shorts-views path and converts binge-watchers to subscribers.

## Notes
- Sources blocked or unreachable from this session this run: hertzbleed.com, terrapin-attack.com, blastradius.fail, sec-consult.com, postfix.org, binarly.io, kb.cert.org, exim.org, eprint.iacr.org, the WOOT'16 PDF on usenix.org.
- Renderer: built from the 2026-12-06 KeyTrap render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only LINES, the overlay timeline, expressions and the cover changed. As before, the render used `python3.13`.

---

# Earlier batch: 2026-12-06 (KeyTrap, TunnelVision), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** per the updated routine I picked topics myself from the 10 candidates. TunnelVision has the broadest appeal of any candidate (almost everyone has used a VPN on café Wi-Fi), an instantly clear hook ("your VPN is on, your traffic isn't in it") and a twist that the 2002 spec already warned about it. KeyTrap has the strongest number hook ("1 packet → 16 hours"), an easy analogy (a guard forced to try every key on every seal), a peer-reviewed paper I could read in full, and a payoff with household names (Google, Cloudflare). Both moved into "Backlog" in BRIEF.md; 8 candidates remain, so no new research was needed this run.

## 1. TunnelVision (CVE-2024-3661)
- **Title:** Your VPN Is On… But Your Traffic Isn't In It 😳
- **Length:** 79.4 s
- **Hook:** "Your VPN is on... but your traffic just walked around it."
- **Summary:** When you join a network, its DHCP server hands your laptop its settings. Since 2002, DHCP option 121 also lets the network add routes. A route-based VPN sends "everything" into its tunnel with a route, but the more specific route always wins, so a fake DHCP server on the same network can push "these exact addresses → Wi-Fi" routes. That traffic skips the tunnel, and the attacker can read, block or possibly change it, while the VPN stays on. The specs themselves warned about this (RFC 2131: rogue DHCP servers "may be easily set up"; RFC 3442: option 121 "can be used to misdirect network traffic"). The CVE was published in May 2024.
- **Files:** `videos/2026-12-06-tunnelvision/video.mp4`, `videos/2026-12-06-tunnelvision/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS; every frame (1 per second) reviewed over 3 rounds. Fixed: an over-wide sign (caught by the renderer), "VPN server" overflowing its box, RFC quotes touching box edges, a half-empty screen, and the cover now says "TRAFFIC: LEAKS" instead of "OUT" (not all traffic leaks).
- **Unsure about:** (a) The researchers' write-up (Leviathan Security) and every vendor advisory linked from the CVE were blocked from this session, so the video rests on the CVE record and the RFCs only, and names no affected or unaffected products. (b) The fix line ("a VPN shouldn't trust routes alone, it should block anything leaving outside the tunnel") is my inference from the CVE's wording ("solutions that rely on routes"); no source I could read states it as a mitigation. Cut it if you'd rather be strict. (c) "And the VPN is still on" is implied by the CVE (the VPN leaks traffic, it isn't disconnected) rather than stated.

## 2. KeyTrap (CVE-2023-50387)
- **Title:** One DNS Packet Froze a Server for 16 Hours 🧊
- **Length:** 77.2 s
- **Hook:** "One single packet... could freeze a key internet server for 16 hours."
- **Summary:** DNSSEC signs DNS answers, and to stay forgiving the standards tell resolvers to try every matching key on every signature. Keys are matched by a short 16-bit tag that can repeat. The researchers' trap domain had 582 keys sharing one tag and 340 signatures that never match, so one lookup forces about 200,000 checks, and the resolver stops answering everyone else: 1,014 s (≈17 min) for Unbound and 58,632 s (≈16 h) for BIND in their lab. Google and Cloudflare were confirmed affected and patched before it went public in February 2024. The fix caps the number of checks, deliberately bending the standard.
- **Files:** `videos/2026-12-06-keytrap/video.mp4`, `videos/2026-12-06-keytrap/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS; every frame (1 per second) reviewed over 2 rounds. Fixed: the DNSSEC term card overlapped its definition, a key icon overlapped its label, and two half-empty screens now fill in earlier.
- **Unsure about:** (a) "16 hours" is the paper's lab result for BIND9 (58,632 s), not a real outage; the hook says "could freeze", the cover says "in a lab test", and the title says a server froze (it did, in the lab). (b) athene-center.de and the vendor advisories (ISC, NLnet Labs, PowerDNS, Microsoft, Red Hat) were blocked, so everything comes from the arXiv paper and the CVE record. (c) The "worst attack on DNS ever discovered" vendor quote is left out because I couldn't read the vendor statements.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Series naming:** both new Shorts are "the rule that backfired" stories (DNSSEC's "be forgiving", DHCP's "let the network set routes"). Consider a recurring title tag such as "Spec Fail #1/#2", plus a matching playlist. Series help Shorts viewers binge, which lifts subscriber conversion.
2. **Pin a comment with a question** on each upload ("Did you know your café Wi-Fi could add routes to your laptop?"). Early comments lift Shorts distribution, and pinned questions are an easy way to get them. Post TunnelVision first, in a weekday 16:00 IST slot: its hook has the widest appeal.

## Notes
- The routine now pushes to `main`. Earlier runs on 2026-12-04 and 2026-12-05 were only on branch `claude/kind-shannon-a9ahd1`; this push brings them to main too (fast-forward).
- Sources blocked from this session: leviathansecurity.com, tunnelvisionbug.com, mullvad.net, all vendor PSIRT pages, athene-center.de, kb.isc.org, nlnetlabs.nl, docs.powerdns.com, msrc.microsoft.com, access.redhat.com, openwall.com.

---

# Earlier run: 2026-12-05

**No new Shorts this run, and no new candidates.** Nothing is published or scheduled.

Why: same as 2026-12-04. The BRIEF.md backlog is still empty and none of the 10 candidates (items 1–10 under "Backlog candidates (needs owner OK)") has been approved yet, so there was nothing I'm allowed to produce. I checked main and all branches for an approval before stopping.

To unblock the next run, reply in Claude with 2+ candidate numbers (e.g. "approve 1, 7"), or move them into "Backlog" in BRIEF.md. WorstFit, Psychic Signatures and Dotless i are also still awaiting your review.

---

# Earlier run: 2026-12-04

**No new Shorts this run, and no new candidates.** Nothing is published or scheduled.

Why: the BRIEF.md backlog is still empty, and all 10 researched candidates (items 1–10 under "Backlog candidates (needs owner OK)", added 2026-11-30 and 2026-12-03) are still waiting for your OK. Videos are only made from approved backlog topics. I didn't add a third set of 5 because 10 unreviewed candidates are already waiting; more wouldn't unblock anything.

To unblock the next run, reply in Claude with 2+ candidate numbers to approve (e.g. "approve 1, 7"), or move them into "Backlog" in BRIEF.md. Also still awaiting review: WorstFit, Psychic Signatures and Dotless i (see below).

---

# Earlier run: 2026-12-03

**No new Shorts this run.** Nothing is published or scheduled.

Why: the BRIEF.md backlog is empty, and the 5 candidates added on 2026-11-30 (Terrapin, BlastRADIUS, TunnelVision, AES-GCM "forbidden attack", Hertzbleed) are still waiting for your OK. The routine only produces videos from backlog topics, so I didn't make videos from unapproved candidates.

What I did instead: researched 5 more hidden-gem candidates from primary sources and added them to BRIEF.md under "Backlog candidates (needs owner OK)" (items 6–10):
- **Raccoon attack** (CVE-2020-1968): a timing leak in TLS-DH(E) up to 1.2; USENIX Security 2021 paper.
- **ALPACA** (CVE-2021-3618): HTTPS redirected to FTP/mail servers that share a wildcard certificate; USENIX Security 2021 paper.
- **KeyTrap** (CVE-2023-50387): one DNSSEC packet stalls resolvers for up to 16 hours; arXiv paper by the ATHENE authors.
- **PKfail** (CVE-2024-8105): hard-coded Secure Boot Platform Key; CVE record and vendor advisories.
- **SMTP smuggling** (CVE-2023-51764 / CVE-2023-51766): spoofed emails that pass SPF, hidden inside another email; CVE records.

To unblock the next run, move any 2+ candidates (from either set) into "Backlog" in BRIEF.md, or reply in Claude with the ones you approve.

**Unsure about:** several primary sites were unreachable from this session (athene-center.de, binarly.io, kb.cert.org, openssl.org, postfix.org, raccoon-attack.com, alpaca-attack.com, saddns.net). The pitches only use what I could read: the USENIX abstracts, the arXiv abstract and the CVE Program records. I dropped SAD DNS as a candidate because I couldn't reach the paper.

---

# Earlier batch: 2026-11-30 (run 2), still awaiting review

**One** new Short is rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

Why only one: the backlog had a single topic left (Unicode case-mapping collisions). Per the routine, I added 5 researched candidates to BRIEF.md under "Backlog candidates (needs owner OK)" instead of making videos from topics you haven't approved: Terrapin (SSH), BlastRADIUS, TunnelVision, the AES-GCM "forbidden attack", and Hertzbleed. Approve any of them and the next run can produce them.

## 1. Dotless i: Unicode case-mapping collision (Django CVE-2019-19844)
- **Title:** One Missing Dot Could Hijack Your Password Reset 🔓
- **Length:** 64.4 s
- **Summary:** Django's password-reset form matched accounts while ignoring capitals, then emailed the reset link to the address the requester typed. The Turkish dotless ı uppercases to a plain "I", so `mıke@example.org` and `mike@example.org` both become `MIKE@EXAMPLE.ORG`. An attacker who submits the look-alike address gets Mike's reset link sent to an address they control, which means account takeover. Django fixed it on 18 Dec 2019 (3.0.1 / 2.2.9 / 1.11.27): reset links now go only to the email on file, and matches are re-checked with Unicode's stricter comparison (TR36: NFKC + casefold). Django's own regression tests use exactly `mike` vs `mıke`.
- **Files:** `videos/2026-11-30-dotless-i/video.mp4`, `videos/2026-11-30-dotless-i/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS; every frame (1 per second) reviewed over 3 rounds. Fixes applied: half-empty diagram screens now use dim placeholder rows, an overlapping "ı → I" badge was moved, a label that touched its box got a smaller font, and an off-by-one highlight on the cover and the term card was fixed.
- **Unsure about:** (a) Django's notes say the addresses matched "when lower-cased"; the dotless-i collision actually happens when uppercasing, so the video says "compare in capitals" and makes no claim about specific databases. (b) The video doesn't explain how the attacker gets a mailbox at the look-alike address (e.g. a look-alike domain); it only says "an address they control". (c) There's no in-the-wild claim, and the often-cited 2019 GitHub case is left out because I found no primary source for it. (d) Under 1 s around 0:25, the diagram screen rises while the previous "DOTLESS ı" card is still showing.

## Notes
- Sources not reachable from this session (proxy-blocked): djangoproject.com, unicode.org, nvd.nist.gov. I used Django's own docs and fix commit from its GitHub repo, the CVE Program record, and the official Unicode data files mirrored in unicode-org/icu.
- Environment note: in this container, `python3` (3.11) can't load the pip-installed Pillow; the render used `python3.13`.

---

# Earlier batch: 2026-11-30 (WorstFit, Psychic Signatures), still awaiting review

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
