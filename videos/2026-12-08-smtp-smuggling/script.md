# SMTP smuggling (CVE-2023-51764 Postfix, CVE-2023-51766 Exim): v1 (for owner review)

## Mechanism summary (every scene must match this)
Mail servers pass email to each other with SMTP. A message's data ends with a
line containing only a period: the sequence `<CRLF>.<CRLF>` (CR LF is a
proper line break). RFC 5321 says no other character sequence may be
recognised as a line terminator, and that `<LF>.<LF>` (bare line feeds) MUST
NOT be treated as the end of mail data. Postfix (through 3.8.5) and Exim (up
to 4.97) accepted non-standard end sequences such as `<LF>.<CR><LF>` (a
"sloppy", half line break), which some other popular mail servers do not
treat as the end. An attacker sends one message, through an outbound server
that does not treat that sequence as the end (Exim's advisory calls it a
"buggy relay"), whose body contains the fake end followed by SMTP commands
and data for a second message with a spoofed MAIL FROM. The relay forwards
everything as one message; the receiving Postfix/Exim sees the end of the
first message and accepts the rest as a further message, one "not properly
validated by the buggy relay". The CVE records say this lets remote attackers
inject messages with a spoofed MAIL FROM, bypassing SPF. SPF (RFC 7208) lets a
domain list the hosts allowed to use its name; the smuggled message arrives
from the real relay, so it passes when that relay is authorised for the
spoofed domain. Both CVEs were published on 24 Dec 2023; the Exim advisory
credits SEC Consult. Fixes: Postfix's `smtpd_forbid_bare_newline=yes` (Postfix
3.5.23, 3.6.13, 3.7.9, 3.8.4, 3.9), Exim 4.97.1.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A fake email can hide inside a real one... and still pass the sender check. | [1] "inject e-mail messages with a spoofed MAIL FROM address, allowing bypass of an SPF protection mechanism"; [3] "accept a second message embedded as part of the body of a first message" |
| 2 | Rio | Hide an email... inside an email? How? | — |
| 3 | Mina | Mail servers hand emails to each other in SMTP, the language of email. When a message is done, the sender sends a line with just one dot. Like a card that says: the end. | [4] RFC 5321 §4.1.1.4 "The mail data are terminated by a line containing only a period, that is, the character sequence "<CRLF>.<CRLF>" … This is the end of mail data indication" ("THE END" card = analogy) |
| 4 | Rio | Simple enough. | — |
| 5 | Mina | Here's the twist. That dot line must sit between two proper line breaks. But some servers also accept a sloppy, half line break... and others don't. | [4] §2.3.8 lines end with CR LF, "Conforming implementations MUST NOT recognize or generate any other character or character sequence as a line terminator"; [1] "Postfix supports <LF>.<CR><LF> but some other popular e-mail servers do not"; [2]/[3] Exim likewise |
| 6 | Mina | So an attacker writes an email, adds a fake ending with the sloppy break, and then a whole second email after it, from someone else's address. | [3] "The relay host sends to the Exim MTA message data including one of "LF . LF" or "CR LF . LF" or "LF . CR LF" … further input … as SMTP commands and data. This could include a MAIL, RCPT…"; [1] "spoofed MAIL FROM address" |
| 7 | Mina | Their own mail server sees no ending, so it passes everything along as one email. But the receiving server does see an end... and reads the rest as a brand-new email. | [3] "Given a buggy relay, Exim can be induced to accept a second message embedded as part of the body of a first message"; "Exim interprets the sequence as signalling the end of data … and hence a first message … resulting in a further message acceptance"; [1] "some other popular e-mail servers do not" |
| 8 | Rio | But fake senders get caught. Right? | — |
| 9 | Mina | That's the job of SPF: a list of servers allowed to send a domain's email. But the smuggled email really did arrive from a real mail server. If that server may send for the faked address... SPF says pass. | [5] RFC 7208 abstract: domains "can explicitly authorize the hosts that are allowed to use their domain names, and a receiving host can check such authorization"; [1]/[2] "allowing bypass of an SPF protection mechanism"; [3] the message arrives via the relay. The "if that server may send for the faked address" condition follows from SPF's definition (see Unsure) |
| 10 | Mina | The wild part? The email rulebook already said a sloppy dot line must not count as the end. | [4] RFC 5321 §4.1.1.4 "the sequence "<LF>.<LF>" (bare line feeds, without carriage returns) MUST NOT be treated as equivalent to <CRLF>.<CRLF> as the end of mail data indication"; §2.3.8 |
| 11 | Mina | It's called SMTP smuggling. It went public in December 2023, and mail servers like Postfix and Exim shipped fixes. | [1]/[2] name "SMTP smuggling", datePublished 2023-12-24; [1] fix versions 3.5.23, 3.6.13, 3.7.9, 3.8.4, 3.9; [3] fix 4.97.1 |
| 12 | Mina | The fix? Receiving servers refuse sloppy line breaks instead of guessing. If you run a mail server, update it and turn that on. | [1] "a different solution is required, such as the smtpd_forbid_bare_newline=yes option" ("always disallowing <LF> without <CR>"); [3] "Install a fixed Exim version" |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **SMTP** = "the language mail servers speak"; **SPF** = "servers allowed to send a domain's email".
On-screen illustrations: "From: attacker", "From: boss@company", "Pay this invoice." and "Hi Sam, See you at 5." are made-up example emails, and "company's allowed list (example): server A, big mail server" is an illustration of an SPF list; `<LF> . <CR><LF>` is the real sequence named in the Postfix CVE.

## What I left out, and why
- Which outbound servers passed the sequence through (named in SEC Consult's write-up): sec-consult.com was blocked from this session, so no provider is named.
- The researchers' own name and talk (SEC Consult, 37C3): only the Exim advisory's credit line could be read; kept to the description.
- Sendmail (CVE-2023-51765) and other affected servers: not checked this run.
- The Postfix short-term workaround (`reject_unauth_pipelining`, disabling CHUNKING) and Exim's workaround: too technical for the voice.
- DKIM and DMARC (the other email checks): not covered by the sources I read; the video only claims SPF.
- No claim of exploitation in the wild.

## Sources
1. CVE-2023-51764 record (Postfix; CVE Program). https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/51xxx/CVE-2023-51764.json
2. CVE-2023-51766 record (Exim; CVE Program). https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/51xxx/CVE-2023-51766.json
3. Exim security advisory for CVE-2023-51766 (Exim project repository). https://github.com/Exim/exim/blob/master/doc/doc-txt/cve-2023-51766
4. RFC 5321, "Simple Mail Transfer Protocol" (J. Klensin, October 2008), §2.3.8 and §4.1.1.4. https://www.rfc-editor.org/rfc/rfc5321
5. RFC 7208, "Sender Policy Framework (SPF) for Authorizing Use of Domains in Email, Version 1" (S. Kitterman, 2014), abstract. https://www.rfc-editor.org/rfc/rfc7208

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code.

## QA results (v1)
- Pre-render checks (render.py): PASS (after the renderer caught the hook title and a screen header leaving the safe zone). Hook word "fake" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 79.7 s.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, LRA 2.5 LU, peak −3.7 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop (checked by render.py).
- Reviewed one frame per second over 2 full rounds, plus full-size spot checks. Fixes applied: (1) the hook title and the "TWO SERVERS, TWO READINGS" header were too wide (caught by the renderer; now smaller / "TWO READINGS"); (2) the SPF screen had ~4 s of empty rows, so it now shows an example allowed-list and the PASS result inside one box; (3) the SMTP term card appears earlier; (4) the cover's two headline lines ran edge to edge and are now smaller.
- Remaining minor points: the "two readings" screen shows ~2 s of dim placeholder rows before the receiving-server row appears.

## YouTube metadata
- **Title:** A Fake Email Was Hiding Inside a Real One 📨
- **Description:**
  A fake email can hide inside a real one, and still pass the SPF sender check. 📨

  Mail servers mark the end of an email with a line holding just one dot, wrapped in proper line breaks. But Postfix and Exim also accepted a "sloppy" line break (`<LF>.<CR><LF>`) that other servers ignore. So one email can carry a fake ending plus a whole second, spoofed email: the sending server forwards it as one message, the receiving server reads two. The email standard (RFC 5321) already said a bare-line-feed dot must NOT end a message. Fix: update (Postfix: smtpd_forbid_bare_newline=yes; Exim 4.97.1 or later).

  📄 Sources
  • CVE-2023-51764 (Postfix) and CVE-2023-51766 (Exim), CVE Program
  • Exim security advisory for CVE-2023-51766 (credits SEC Consult)
  • RFC 5321 (SMTP) and RFC 7208 (SPF)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #email #spoofing #shorts
- **Tags:** cybersecurity, SMTP smuggling, email spoofing, SPF, SMTP, Postfix, Exim, CVE-2023-51764, CVE-2023-51766, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
