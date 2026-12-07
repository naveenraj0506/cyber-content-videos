# Terrapin (SSH, CVE-2023-48795): v1 (for owner review)

## Mechanism summary (every scene must match this)
SSH (secure remote login) starts with an unencrypted handshake where client
and server agree on keys, then switches on encryption (NEWKEYS). Each side
keeps hidden, implicit sequence numbers, one counter per direction, that are
never sent but go into every packet's integrity check (MAC); if a packet in
the secure channel is deleted, replayed or reordered, the counters fall out of
step and verification fails. Terrapin uses two flaws in the SSH specification:
(1) the handshake's authentication covers a fixed list of messages, not the
full transcript, so a man-in-the-middle can insert an IGNORE message (which
implementations must accept and ignore) during the handshake; the receiver
still counts it, so its receive counter is one ahead; (2) the counters are not
reset when encryption starts. The attacker then deletes the server's first
encrypted message; the counters line up again and neither client nor server
notices ("prefix truncation"). That first message is typically EXT_INFO
(extension negotiation, RFC 8308), so deleting it downgrades the connection:
e.g. OpenSSH 9.5's keystroke-timing countermeasure stays disabled, or
client-authentication signature algorithms are downgraded. It works with
ChaCha20-Poly1305 and, with significant probability, CBC-EtM; GCM and
Encrypt-and-MAC modes are not affected. The researchers' scan (early October
2023) found 71.6% of SSH servers support an affected mode. Disclosed publicly
on 18 December 2023. Fix: OpenSSH's "strict kex" (adopted by other vendors)
resets sequence numbers when keys are activated and terminates the connection
on unexpected handshake messages; it only applies when both sides support it.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Someone can delete a message from your encrypted connection... and neither side notices. | [1] abstract: "encrypted packets at the beginning of the SSH channel can be deleted without the client or server noticing it" |
| 2 | Rio | Encrypted means tamper-proof. Right? | [1] abstract: "The secure channel prevents message manipulation, replay, insertion, deletion, and reordering" |
| 3 | Mina | Admins log into servers with SSH: a secure, encrypted remote login. Every message carries a hidden sequence number, like page numbers in a letter. Lose a page, and the count stops matching. | [1] §1 "SSH is used by administrators to deploy and maintain these servers"; "a sequence number is included in the MAC computation … If packets in the secure channel are deleted … the sequence numbers get out of sync, and MAC verification will fail"; "implicit sequence numbers that are not transmitted" (page numbers = analogy) |
| 4 | Rio | So deleting one is impossible. | — |
| 5 | Mina | Here's the twist. Before encryption starts, both sides say a quick hello to agree on keys. And not every hello message is checked. | [1] §1.1 the BPP "is used without encryption or authentication for the duration of the handshake until the NEWKEYS message"; root cause 1: "SSH does not protect the full handshake transcript … This gap in authentication allows an attacker to insert messages into the handshake" |
| 6 | Mina | So an attacker in the middle slips one extra 'ignore me' message to your laptop. Your laptop ignores it... but still counts it. Its count is now one ahead. | [1] §4.2 step 1 "increase C.Rcv by one, e.g., by injecting an IGNORE message to the client before NEWKEYS"; §4.1 "All implementations MUST understand (and ignore) this message at any time"; §1.1 "the Rcv counter is incremented after a received packet has been processed" |
| 7 | Rio | Doesn't the count reset when encryption starts? | — |
| 8 | Mina | Nope. It just keeps going. | [1] root cause 2: "SSH does not reset sequence numbers at the beginning of the secure channel … Any manipulation of sequence numbers before the secure channel carries over into the channel" |
| 9 | Mina | Then the attacker deletes the server's first encrypted message. The counts line up again. No alarm. No error. | [1] §4.2 step 2 "The attacker deletes the first message SC1 sent by the server … After the second step, we have C.Rcv = S.Snd, and sequence numbers are back in sync"; "Neither the client nor the server detects this prefix truncation" |
| 10 | Rio | What was in that first message? | — |
| 11 | Mina | Often, a list of extra security features. Delete it, and they're quietly switched off. Like OpenSSH's new defense against keystroke timing attacks. | [1] §5.2 extension downgrade deletes the EXTINFO message; "the recently introduced keystroke timing countermeasures by OpenSSH 9.5 will remain disabled"; [2] "some security features have been downgraded or disabled" |
| 12 | Mina | They named it Terrapin. In the researchers' internet scan, about 7 in 10 SSH servers supported an affected mode. It went public in December 2023. | [1] abstract "71.6% of SSH servers support a vulnerable encryption mode"; §7 scan "early October 2023"; §1 "public disclosure on December 18th, 2023"; [2] CVE-2023-48795 |
| 13 | Mina | The fix? Reset the count when encryption starts, and hang up on surprise hello messages. Update both the client and the server. | [1] §8 "OpenSSH implemented this behavior as part of their so-called 'strict kex' countermeasure … unexpected or unknown messages during the initial key exchange must lead to the connection's termination"; "If and only if both peers signal support for this countermeasure, the sequence numbers will be reset" |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **SSH** = "secure, encrypted remote login"; **Sequence number** = "each message's hidden count".
On-screen numbers: "server sent: 2 / you counted: 3 (+1)" is an illustration of the +1 shift, not real protocol values. "~7 in 10 SSH servers … (71.6%)", CVE-2023-48795, December 2023, OpenSSH 9.5.

## What I left out, and why
- Which encryption modes are affected (ChaCha20-Poly1305, CBC-EtM; not GCM). Too technical for the voice; the video says "an affected mode". Listed in the description.
- The AsyncSSH "rogue session" attack (CVE-2023-46446): needs an implementation bug and an attacker account on the same server; a second story.
- The 63.2% "prefer" figure, the 3.4M patched servers, and the 33 vendors: too many numbers.
- The attacker must be in the middle of the connection (on the network path) and know the message lengths. The voice says "an attacker in the middle"; the length detail is left out.
- The stop-gap of disabling affected ciphers (use AES-GCM/CTR): the fix line covers the real fix only.
- No claim of exploitation in the wild.

## Sources
1. Fabian Bäumer, Marcus Brinkmann, Jörg Schwenk, "Terrapin Attack: Breaking SSH Channel Integrity By Sequence Number Manipulation", 33rd USENIX Security Symposium, 2024. https://www.usenix.org/conference/usenixsecurity24/presentation/b%C3%A4umer (PDF: https://www.usenix.org/system/files/usenixsecurity24-baumer.pdf)
2. CVE-2023-48795 record (CVE Program). https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/48xxx/CVE-2023-48795.json

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "delete" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 77.2 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.7 LU, true peak −3.8 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop (checked by render.py).
- Reviewed one frame per second (1 full round), then spot-checked every fixed frame in 2 more renders. Fixes applied: (1) the renderer caught Rio's "what was in that first message?" sign leaving the safe zone, so it's now two lines; (2) the hook title ran nearly edge to edge, so its font is smaller; (3) "NOBODY NOTICED" on the cover was nearly full width; (4) the "ignore me" arrow crossed its label and the label touched its pill.
- Remaining minor points: some screens show 1–3 s of dim placeholder rows before they fill in; the red ✘ over the "first" message pill partly covers the word (intended: it's being deleted).

## YouTube metadata
- **Title:** Someone Can Delete an Encrypted Message… Unnoticed 🐢
- **Description:**
  Someone can delete a message from an encrypted SSH connection, and neither side notices. 🐢

  SSH numbers every message with a hidden count, so deleting one should break everything. Terrapin (CVE-2023-48795) slips one extra "ignore me" message into the unencrypted hello, so the count is one ahead, then deletes the first encrypted message, often the one that turns on extra security features. In the researchers' scan, 71.6% of SSH servers supported an affected mode (ChaCha20-Poly1305 or CBC with Encrypt-then-MAC). The fix: update both client and server to versions with "strict kex".

  📄 Sources
  • Bäumer, Brinkmann, Schwenk, "Terrapin Attack: Breaking SSH Channel Integrity By Sequence Number Manipulation" (USENIX Security 2024)
  • CVE-2023-48795 (CVE Program)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #ssh #encryption #shorts
- **Tags:** cybersecurity, Terrapin attack, SSH, OpenSSH, CVE-2023-48795, encryption, man in the middle, sequence number, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
