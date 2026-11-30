# Psychic Signatures (CVE-2022-21449): v1 (for owner review)

## Mechanism summary (every scene must match this)
An ECDSA signature is two numbers, r and s. To verify it, the checker tests an
equation involving r, s, the signer's public key and a hash of the message.
One side is r; the other side is multiplied by r and a value derived from s.
If r and s are both 0, the check becomes "0 = 0 × [everything else]", which is
true whatever the message and key. That's why the first verification step is
to check that r and s are both ≥ 1. Java 15 rewrote the elliptic-curve code
from native C++ into Java, and the rewrite skipped that check. So Java 15, 16,
17 and 18 (before the April 2022 Critical Patch Update) accepted an all-zero
signature as valid for any message and any public key. Where ECDSA was used,
this allowed forging signed JWTs, SAML assertions, OIDC id tokens, WebAuthn
authentication messages and some TLS certificates and handshakes. Neil Madden
(ForgeRock) reported it on 2021-11-11, and Oracle fixed it on 2022-04-19.
Project Wycheproof's test suite found it immediately.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A blank signature... accepted as valid. For any message. | [1] "accept it as a valid signature for any message and for any public key"; jshell demo with `new byte[64]` |
| 2 | Rio | Blank? Like, all zeros? | [1] (r and s both 0) |
| 3 | Mina | Think of a wax seal. Only the real sender can make it, but anyone can check it. Online, that's a digital signature. It protects login tokens, security keys, even website certificates. | Analogy; [1] list of uses: SSL certificates, JWTs/OIDC tokens, WebAuthn |
| 4 | Rio | So checking one must be hard. | — |
| 5 | Mina | One popular kind, ECDSA, is just two numbers: r and s. The checker puts them into an equation with the message and the sender's key. Both sides match? Valid. | [1] "an ECDSA signature consists of two values, called r and s… If the two sides of the equation are equal then the signature is valid" |
| 6 | Mina | Now the twist. One side of that equation is just r. The other side is r... times everything else. | [1] "One side of the equation is r and the other side is multiplied by r and a value derived from s" |
| 7 | Rio | Wait. What if they're both zero? | — |
| 8 | Mina | Then it becomes: zero equals zero times anything. Always true. The message and the key stop mattering. That's why the very first check is: r and s must be at least one. | [1] "0 = 0 ⨉ [a bunch of stuff], which will be true regardless… the very first check… is to ensure that r and s are both >= 1" |
| 9 | Mina | Java 15 rewrote this code from C++ into Java... and skipped that check. Java 15 to 18 accepted an all-zero signature for any message and any key. | [1] "a rewrite of the EC code from native C++ code to Java, which happened in the Java 15 release"; "any Java 15, 16, 17, or 18 version before the April 2022 CPU"; [2] |
| 10 | Rio | So a blank paper passes as any ID? | [1] "The digital equivalent of a blank ID card" |
| 11 | Mina | Pretty much. On apps using ECDSA, attackers could forge login tokens, single sign-on messages, even security-key logins. Researcher Neil Madden called it Psychic Signatures. | [1] "forge… signed JWTs, SAML assertions or OIDC id tokens, and even WebAuthn authentication messages" (if using ECDSA); title of [1] |
| 12 | Mina | He reported it in November 2021, and Java was fixed in April 2022. The lesson? Test your crypto. A free test suite, Wycheproof, flagged this bug immediately. | [1] timeline (11 Nov 2021 disclosed; 19 Apr 2022 fix in Oracle CPU); "updated a local copy of Wycheproof… it found this issue immediately"; [2] |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **digital signature** = "a seal made with math" (after the wax-seal analogy); **ECDSA** = "a popular signature type" made of r and s.
The on-screen equation "r = r × [message · key · s]" is a simplification of [1]'s description ("the other side is multiplied by r and a value derived from s"). It is not the literal ECDSA formula.

## What I left out, and why
- The other checks Java also missed (r, s < n; point at infinity) ([1] "A few technical details"). True, but they need modular arithmetic.
- The CVSS argument (Oracle 7.5 vs ForgeRock's internal 10.0). It's inside baseball for a Short.
- The "Doctor Who" psychic paper reference. The name is used, but not the show or its characters.
- Exploitation in the wild. The CVE record's CISA SSVC entry says "Exploitation: none", so the video makes no such claim.
- The early confusion over affected versions (7, 8, 11). [1] says Oracle corrected the advisory to versions 15–18.

## Sources
1. Neil Madden (ForgeRock), "Psychic Signatures in Java", 2022-04-19 (discoverer's write-up). https://neilmadden.blog/2022/04/19/psychic-signatures-in-java/
2. CVE-2022-21449 record (CNA: Oracle; Oracle Critical Patch Update April 2022). https://github.com/CVEProject/cvelistV5/blob/main/cves/2022/21xxx/CVE-2022-21449.json · https://nvd.nist.gov/vuln/detail/CVE-2022-21449 · https://www.oracle.com/security-alerts/cpuapr2022.html

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "blank" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, DAR 9:16, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 82.6 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.5 LU.
- Cover: 1080×1920; text sits in the centre 4:5 crop (checked by render.py).
- Reviewed one frame per second (83 frames): no overlaps, clipping or unsafe text. Fixes applied: the "forged" section now has a header ("ATTACKERS COULD FORGE / on apps using ECDSA") instead of a near-empty screen. The cover now says "VALID IN JAVA 15–18" instead of "VALID IN JAVA" (the old wording overclaimed). Remaining minor point: the screen shows only that header for ~2.5 s before the first row.
- Overclaim check: the title names Java and the cover names versions 15–18. Nothing claims it was exploited in the wild.

## YouTube metadata
- **Title:** Java Accepted a Blank Signature as Valid 😳
- **Description:**
  An all-zero signature. Any message. Any key. Java said: "valid." ✅

  ECDSA signatures are two numbers, r and s. Rule #1 of checking them: both must be at least 1, because if they're zero, the math becomes 0 = 0 × anything. Java 15–18 skipped that check, so a blank signature could forge login tokens and security-key logins on apps using ECDSA. It's called "Psychic Signatures" (CVE-2022-21449). Fixed in April 2022.

  📄 Sources
  • Neil Madden, "Psychic Signatures in Java" (2022)
  • CVE-2022-21449 / Oracle Critical Patch Update, April 2022

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #java #cryptography #shorts
- **Tags:** cybersecurity, psychic signatures, CVE-2022-21449, ECDSA, Java, digital signature, cryptography, infosec, hacking explained
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg
