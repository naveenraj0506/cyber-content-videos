# Review batch: 2026-12-10

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** of the 5 remaining candidates, these two have the broadest audience and both rest on full peer-reviewed USENIX papers I could read end to end. FragAttacks is about Wi-Fi, which every viewer uses, and its hook is quotable straight from the paper: flaws in Wi-Fi "since its release in 1997", affecting everything up to WPA3, with every tested device vulnerable to at least one. It has a clean everyday analogy (a sealed envelope whose "one letter or a bundle?" sticker isn't sealed) and a strong twist (the standard already had an optional fix that no tested device used). GoFetch is about Apple's M-series chips, a brand viewers care about, with a counter-intuitive hook ("a helper so eager to save time it handed researchers secret keys"), an analogy anyone gets (an over-eager assistant who fetches anything that looks like a shelf number), and concrete numbers (an RSA key in under an hour). Skipped: Raccoon (mechanism too hard for 80 s), the "forbidden attack" (primary sources still blocked), SSID Confusion (paper still blocked). Both picks moved into "Backlog" in BRIEF.md. Only 3 candidates were left after that, so I added 3 new ones (Loop DoS, BLUFFS, TikTag); see Notes.

## 1. FragAttacks (CVE-2020-24588)
- **Title:** Wi-Fi Hid These Flaws Since 1997. Even WPA3. 📶
- **Length:** 82.8 s
- **Hook:** "Researchers found flaws hiding in Wi-Fi itself... some since 1997. Every device they tested fell for at least one."
- **Summary:** Wi-Fi can pack several small packets into one encrypted "envelope" (frame aggregation), and a flag on the outside says "one packet or a bundle". The seal protects the contents but not that flag. An attacker in radio range, sitting between you and your router, flips the flag on a packet you loaded from their server; read as a bundle, it hides a second packet they wrote, telling your device to use their DNS server (the internet's phone book), so they decide where your traffic goes. Windows, Linux, Android, macOS, iOS and every router tested fell for it. Twist: an optional sealed version of the flag already existed, and none of the tested devices used it. Public since May 2021; fixed through vendor updates.
- **Files:** `videos/2026-12-10-fragattacks/video.mp4`, `videos/2026-12-10-fragattacks/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught an over-wide name sign and a cover line too close to the edges); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −2.8 dBFS; every frame (1 per second) reviewed over 2 renders, plus full-size spot checks. Fixed: an empty box on the DNS screen (~2 s), labels touching their boxes, a seal icon under a label, and a late twist sign.
- **Unsure about:** (a) "Since 1997" is the paper's claim for the set of flaws (it holds because even WEP is affected); the aggregation flaw the video explains came with 802.11n. The hook says "flaws... some since 1997" and then "here's the simplest one", so it doesn't pin 1997 on this flaw, but the title "Wi-Fi Hid These Flaws Since 1997" leans on the set. (b) "Every router they tested": the paper says "All APs we tested were also vulnerable, including home routers and professional APs". (c) The fix line ("updates from device and router makers") rests on the vendor advisories listed in the CVE record (Intel, Cisco, Debian, Siemens, Arista); I didn't open them. (d) The name "FragAttacks" comes from the researchers' site and repository linked from the CVE record, not the paper. (e) No claim about HTTPS: the video says the attacker "decides where your traffic goes", matching the paper's "redirect all traffic".

## 2. GoFetch (Apple M-series prefetcher)
- **Title:** This Mac Chip Feature Can Leak Secret Keys 🔑
- **Length:** 82.5 s
- **Hook:** "Apple's M1 chip has a helper so eager to save time... it handed researchers secret encryption keys."
- **Summary:** A prefetcher is a hardware helper that fills the processor's fast shelf (cache) before you ask. Apple's goes further: anything in your data that looks like a memory address, it fetches, even if the program never asked. Encryption code follows one rule (constant-time code: a secret never decides what memory is touched), and the helper breaks it for you. An ordinary app on the same Mac, no admin rights, sends chosen input so the mix of input and secret looks like an address only if its guess is right, then watches whether the shelf changed. Repeat until the whole key is out. In the lab: full keys from OpenSSL, Go and post-quantum encryption, one RSA key in under an hour. M2 and M3 have the same helper; you can't patch a chip; M3 has a setting (DIT) that switches it off for crypto; on older chips, crypto code must mask its secrets.
- **Files:** `videos/2026-12-10-gofetch/video.mp4`, `videos/2026-12-10-gofetch/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught a 90.8 s first draft, now 82.5 s); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −3.0 dBFS; every frame (1 per second) reviewed over 2 renders. Fixed: length, overflowing shelf labels, a half-empty "golden rule" screen, a key icon touching its label. Remaining: ~2–3 s of empty space at the bottom of two screens before the next row is spoken.
- **Unsure about:** (a) The only source is the USENIX paper; there's no CVE, and Apple's own developer note on DIT wasn't fetched, so "the M3 has a setting that switches it off for crypto" rests on the paper's footnote 22. (b) "M2 and M3 have the same helper": the paper says DMPs "also exist on the Apple M2/M3" and the M2/M3 activates on all tested patterns, but the end-to-end key attacks were run on M1. (c) "One RSA key took under an hour": Go RSA-2048, 49 minutes on average (Table 1); the other keys took longer (DH about 2.3 h; Kyber and Dilithium also need ~5 h offline). (d) The title says "Can Leak"; the voice says "in the lab" and "handed researchers", and makes no claim of attacks in the wild. (e) No Apple logos or product images; Apple is named in text only.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post GoFetch with a comment question that splits the audience: "Which chip are you on: M1, M2 or M3?"** It's a one-word answer anyone with a Mac can give, which is the easiest kind of comment to earn, and the replies naturally lead to "M3 has a fix, older chips rely on the software", which keeps the thread going. Early comment volume is a strong Shorts signal, and an Apple-branded topic should travel beyond security viewers.
2. **Use a fixed on-screen series tag in the first second, e.g. "HIDDEN GEM #N", next to the hook.** With 13 Shorts now waiting, a numbered series makes binge-watching feel like progress, gives returning viewers instant recognition in the feed, and turns "Follow 0xLore for more hidden gems" into a concrete promise. It costs nothing in the renderer (one small label in the hook overlay) and can be added at approval time if you like the idea.

## Notes
- 13 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA, FragAttacks, GoFetch). At 2 a day (10:00 and 16:00 IST, weekdays), that's well over a week of uploads already made.
- New candidates added to BRIEF.md (3 were left, below the 4 minimum): 14 Loop DoS (CVE-2024-2169; only the CVE record was read, so it needs the CERT/CC note and the researchers' write-up before producing), 15 BLUFFS (CVE-2023-24023, Bluetooth; CVE record and paper title checked), 16 TikTag (arXiv 2406.08719, ARM memory tagging; abstract read). 6 candidates remain.
- Sources reachable this run: usenix.org (both papers, read in full via their PDFs), the CVE Program records on GitHub, arxiv.org. Blocked: export.arxiv.org. Not attempted: fragattacks.com, vendor advisories, Apple developer docs.
- Renderer: built from the 2026-12-09 PKfail render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, the overlay timeline, word cues, expressions and the cover changed. FragAttacks adds two small drawing helpers (big envelope, packet pills); GoFetch adds two (chip, shelf). Rendered with `python3`.

---

# Earlier batch: 2026-12-09 (PKfail, ALPACA), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** of the 4 remaining candidates, PKfail has the strongest curiosity hook of anything we've made: the master key guarding a PC's startup was literally named "DO NOT TRUST". That's a real, quotable fact (the certificate name in Binarly's advisory), and it comes with a real incident (the secret half leaked in a data breach) plus brands everyone knows (Dell, Acer, Lenovo, Gigabyte, Supermicro). It was skipped last run because binarly.io was blocked; this time I found Binarly's full advisory in their own GitHub repository, so every line is sourced. ALPACA targets the most familiar security symbol there is, the browser padlock ("the padlock was real, the server was wrong"), with an everyday analogy (one ID badge for a whole company that says which company, not which job) and a full peer-reviewed USENIX paper I could read end to end. Raccoon was skipped because its mechanism (timing of leading zero bytes plus the Hidden Number Problem) is hard to make beginner-friendly in 80 s, and the "forbidden attack" because its primary sources (eprint, the WOOT PDF) are still blocked. Both picks moved into "Backlog" in BRIEF.md. Only 2 candidates were left after that, so I researched and added 3 new ones (FragAttacks, SSID Confusion, GoFetch), each with a primary source.

## 1. PKfail (CVE-2024-8105)
- **Title:** Hundreds of Devices Trusted a Key Named "DO NOT TRUST" 🔑
- **Length:** 80.0 s
- **Hook:** "DO NOT TRUST. That was the real name on a master key... guarding the startup of hundreds of devices."
- **Summary:** Secure Boot works like a bouncer: startup code only runs if it's signed by someone on the guest list. At the top sits one master key, the Platform Key; whoever holds its secret half can rewrite the list. AMI made test keys for developers, named "DO NOT TRUST - AMI Test PK", and device makers shipped them as the real key. Binarly found the secret half of one in a leaked data breach, so an attacker who already has admin rights can add their own key, sign any startup code, and it runs with Secure Boot still on. Found in firmware from Acer, Dell, Gigabyte, Lenovo, Supermicro and more; public since July 2024. Fix: a firmware update that replaces the master key. Quick check: a Platform Key named DO NOT TRUST means the device is affected.
- **Files:** `videos/2026-12-09-pkfail/video.mp4`, `videos/2026-12-09-pkfail/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −2.4 dBFS; every frame (1 per second) reviewed over 2 renders. Fixed: four diagram screens that sat half-empty for 3–4 s, and a cover line made more exact ("was the name of a real PC master key"). Remaining: ~2 s of dim placeholder on two screens.
- **Unsure about:** (a) "Through your device maker's firmware update": Binarly's fix is "rekeying the Platform Key with a new trusted key"; that this comes as a firmware update is my reading of the vendor advisories linked from the advisory and CVE (Intel, Supermicro, Dell, Fujitsu, Gigabyte), which were blocked here. (b) "Hundreds of devices" is Binarly's wording; its table lists 822 firmware images (648 of them Gigabyte), released 2012–2024. The list is "potentially vulnerable" firmware, not confirmed attacks. (c) The video stresses the attacker needs admin rights first (CVSS PR:H), and makes no claim of use in the wild. (d) The Platform Key → KEK → db chain is simplified to "master key → guest list"; the description names KEK and db.

## 2. ALPACA (CVE-2021-3618)
- **Title:** The Padlock Was Real. The Server Was Wrong. 🔒
- **Length:** 79.9 s
- **Hook:** "The padlock was real... but your browser was talking to the wrong server."
- **Summary:** The padlock checks a server's ID badge (its certificate). Many companies use one badge for every server (*.bank.com), and the badge says which company, not which job. So with a web page the attacker controls and a position on your network, a request meant for the bank's website is rerouted to the bank's file server; the badge matches and the padlock stays on. A lenient file server skips the web lines it doesn't understand and obeys hidden commands like "save this as a file", and that file holds your login cookie, so the attacker can act as you. 1.4 million web servers were exposed to this mix-up; in the lab, 13 of 25 popular mail and file servers could be abused. Fix: browsers already say which protocol they want (ALPN); servers should hang up when it isn't theirs.
- **Files:** `videos/2026-12-09-alpaca/video.mp4`, `videos/2026-12-09-alpaca/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught an over-wide header and a cover line too close to the edge); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −2.9 dBFS; every frame (1 per second) reviewed over 2 renders plus full-size spot checks. Fixed: two half-empty screens, an arrow crossing a label, and a box touching a label.
- **Unsure about:** (a) The FTP "upload attack" really takes two requests and a guessed data port; the video simplifies it to "save this as a file". (b) The paper gives two different counts for actually exploitable web servers (114k in the abstract, 119k in the introduction), so the video uses only the 1.4M "mix-up was possible" figure. (c) The paper itself says real-world impact "is limited and difficult to assess from lab experiments alone"; the video says "where this mix-up was possible" and "in their lab", and claims no attacks in the wild. (d) alpaca-attack.com and the Red Hat/Debian links in the CVE record were blocked; everything comes from the USENIX paper and the CVE record.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Make PKfail the next upload, and use its built-in call to action.** "Check if your PC's master key says DO NOT TRUST" is something viewers can actually do, which drives comments ("mine says…"). Pin a comment like "Did you check yours? If your Platform Key is named DO NOT TRUST, look for a firmware update." (Binarly's advisory also gives a one-line check for Linux and Windows, which could go in the pinned comment.) Comment activity in the first hour is one of the strongest Shorts distribution signals.
2. **A recurring "Trust Issues" series for the padlock / certificate / key stories.** PKfail, ALPACA, Psychic Signatures, Terrapin and BlastRADIUS are all "the thing you trust didn't check what you think". A consistent title prefix ("Trust Issues #1: …") or end-card line, plus a playlist, gives binge-watchers an obvious next video and makes the channel's theme clear to new viewers deciding whether to subscribe. Pair it with the earlier "Broken Seals" idea, or pick one of the two names.

## Notes
- 11 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA). At 2 a day (10:00 and 16:00 IST, weekdays), that's over a week of uploads already made.
- New candidates added to BRIEF.md: 11 FragAttacks (USENIX Security 2021, readable), 12 SSID Confusion (CVE record only; the WiSec paper and the Top10VPN write-up were blocked), 13 GoFetch (USENIX Security 2024, readable). 5 candidates remain.
- Sources blocked or unreachable this run: binarly.io, kb.cert.org, supermicro.com, intel.com, gigabyte.com, uefi.org, security.ts.fujitsu.com, alpaca-attack.com, raccoon-attack.com, eprint.iacr.org, the WOOT'16 PDF, papers.mathyvanhoef.com, top10vpn.com. Reachable: usenix.org, the CVE Program records on GitHub, Binarly's GitHub advisory repository.
- Renderer: built from the 2026-12-08 BlastRADIUS render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, the overlay timeline, word cues, expressions and the cover changed, and the cover check also flags text too close to the sides. As before, the render used `python3.13`.

---

# Earlier batch: 2026-12-08 (BlastRADIUS, SMTP smuggling), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** of the 6 remaining candidates, these have the broadest everyday hooks. SMTP smuggling is about email, which every viewer uses: "a fake email hidden inside a real one that still passes the sender check", with a "THE END card" analogy and a strong twist (the 2008 email standard already said the sloppy ending must NOT count). BlastRADIUS has the clearest stakes of any candidate ("a login server said NO, the attacker turned it into YES, no password"), a wax-seal analogy, and a payoff with recognisable names (Okta with two-factor on, a Cisco firewall). BlastRADIUS also has a full peer-reviewed USENIX paper I could read end to end; SMTP smuggling rests on the two CVE records, Exim's own advisory and the RFCs, which together cover the whole mechanism. PKfail and the AES-GCM "forbidden attack" were skipped because their primary write-ups (binarly.io, kb.cert.org, eprint, the WOOT PDF) are blocked from this session. Both moved into "Backlog" in BRIEF.md; 4 candidates remain (forbidden attack, Raccoon, ALPACA, PKfail), so no new research was needed this run.

## 1. BlastRADIUS (CVE-2024-3596)
- **Title:** A Login Server Said "NO". An Attacker Made It "YES" 🔓
- **Length:** 80.7 s
- **Hook:** "A login server said NO... and an attacker turned it into a YES. Without the password."
- **Summary:** Routers, firewalls and VPNs ask a central RADIUS server (from 1991) "let this person in?". Each yes/no carries a seal: an MD5 fingerprint of the reply plus a shared secret. MD5 has been broken for two decades, so an attacker in the middle can make two different messages share one fingerprint. Requests can carry a note the server must copy back unchanged; the attacker fills it with computed gibberish so the server's real NO and a fake YES share one fingerprint. The seal on the NO fits the YES, so the attacker swaps them and gets in, with no password and no secret. In the researchers' tests it beat an Okta login with two-factor on and a Cisco firewall. Public since July 2024. Fix: require the Message-Authenticator (a second, unforgeable seal) on every message, on both ends; long term, RADIUS only inside TLS.
- **Files:** `videos/2026-12-08-blastradius/video.mp4`, `videos/2026-12-08-blastradius/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.1 LUFS, peak −2.5 dBFS; every frame (1 per second) reviewed over 2 rounds plus full-size spot checks. Fixed: length (89.5 → 80.7 s), an overflowing cover badge, a cover line that overclaimed ("even with 2FA" → "shown in lab tests"), pills touching seal icons, an edge-to-edge header, and three late-filling rows. Remaining: ~3 s of dim placeholder rows on the RADIUS screen.
- **Unsure about:** (a) The name "BlastRADIUS" comes from the researchers' site (blastradius.fail), which the CVE record links to; the paper itself doesn't use the name, and the site is blocked here. (b) The attack only works if the device waits long enough: the researchers needed about 5 minutes (under 10 for Okta) and set long timeouts in their lab, while common defaults are 30–60 s. The paper says a well-funded attacker would be tens to hundreds of times faster, and it rejects shorter timeouts as a fix. The video makes no speed claim and says "in the researchers' tests". (c) Most enterprise Wi-Fi uses EAP, which the paper calls "less practically exploitable", so the video says "routers, firewalls and VPNs", not Wi-Fi. (d) First draft was 89.5 s; I trimmed it to 80.7 s and cut "86 vendors notified" for length.

## 2. SMTP smuggling (CVE-2023-51764 Postfix / CVE-2023-51766 Exim)
- **Title:** A Fake Email Was Hiding Inside a Real One 📨
- **Length:** 79.7 s
- **Hook:** "A fake email can hide inside a real one... and still pass the sender check."
- **Summary:** Mail servers end each email with a line holding a single dot between two proper line breaks. Postfix and Exim also accepted a "sloppy" half line break (`<LF>.<CR><LF>`) that some other popular servers don't treat as the end. So an attacker writes one email with a fake ending and then a whole second email from someone else's address. Their own mail server passes it along as one email; the receiving server sees an end and reads the rest as a brand-new email. Because it really arrived from a real mail server, SPF (the list of servers allowed to send a domain's email) passes if that server is on the faked domain's list. RFC 5321 already said a bare-line-feed dot line must NOT end an email. Public December 2023; Postfix and Exim shipped fixes (Postfix `smtpd_forbid_bare_newline=yes`, Exim 4.97.1).
- **Files:** `videos/2026-12-08-smtp-smuggling/video.mp4`, `videos/2026-12-08-smtp-smuggling/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught two over-wide titles); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.1 LUFS, peak −3.7 dBFS; every frame (1 per second) reviewed over 2 rounds plus full-size spot checks. Fixed: two over-wide titles, a half-empty SPF screen (now shows an example allowed-list and the PASS result), a late SMTP term card, and edge-to-edge cover lines. Remaining: ~2 s of dim placeholder rows on the "two readings" screen.
- **Unsure about:** (a) The CVE records say smuggling allows "bypass of an SPF protection mechanism"; the condition "if that server may send for the faked address" is my reading of how SPF works (RFC 7208), shown on screen as an example list. SEC Consult's write-up, which explains the SPF part in detail, was blocked. (b) No outbound mail provider is named, because I couldn't read the researchers' write-up. (c) "Went public in December 2023" uses the CVE publication date (24 Dec 2023). (d) The video only talks about SPF; DKIM/DMARC aren't covered by the sources I read, so they're left out.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Lead the queue with SMTP smuggling on a weekday 16:00 IST slot.** It's the most mainstream hook so far (everyone has email, and "fake email that passes the check" connects to phishing awareness without being a phishing video). Use its pinned comment to ask "Would your company's mail server have caught this?" to pull early comments, which help Shorts distribution.
2. **A "Broken Seals" mini-series.** BlastRADIUS, Invisible Salamanders, Psychic Signatures and Terrapin are all "the seal/checksum that should have caught it, didn't" stories. Put them in one playlist titled "Broken Seals" and add "Broken Seals #N" to the end card or the first description line. Viewers who finish one have an obvious next video, which lifts session time and subscriber conversion.

## Notes
- Sources blocked or unreachable this run: blastradius.fail, sec-consult.com, postfix.org, binarly.io, kb.cert.org, lwn.net, openwall.com, fahrplan.events.ccc.de. Reachable: usenix.org (BlastRADIUS paper), the CVE Program records on GitHub, the Exim advisory in the Exim GitHub repository, rfc-editor.org.
- Renderer: built from the 2026-12-07 Terrapin render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only LINES, the overlay timeline, word cues and the cover changed. As before, the render used `python3.13`.
- 9 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling).

---

# Earlier batch: 2026-12-07 (Hertzbleed, Terrapin), still awaiting review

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
