# The "forbidden attack" (AES-GCM nonce reuse in HTTPS): v1 (for owner review)

## Mechanism summary (every scene must match this)
AES-GCM, the most widely used cipher in TLS (the encryption behind HTTPS),
encrypts each record with a secret key and a nonce, and attaches an
authentication tag so the receiver can detect any change. The tag is computed
as a polynomial in a secret authentication key H, plus a secret mask derived
from the nonce (Enc_k(J0)). If a server ever uses the same nonce twice under
the same key, both tags carry the same mask; adding the two equations cancels
the mask and leaves a fully known polynomial whose root is H. This is Antoine
Joux's "forbidden attack" (named so because nonce uniqueness is a ground rule).
Factoring gives a short list of candidates, further repeats narrow it, and "a
single repeated nonce is usually enough to fully recover the connection's
authentication key". With H, a man-in-the-middle can forge valid tags and
inject seemingly valid content into an HTTPS session. TLS gives no clear
guidance on how to choose the 64-bit explicit nonce. In a January 2016
Internet-wide scan, Böck et al. found 184 HTTPS servers repeating nonces (66
sent the same value twice, 84 sent a random value then zeros, 23 always sent
zero), including several web pages of VISA, the Polish banking association
ZBP and Deutsche Börse, plus about 70,000 servers using random nonces, which
are at risk only after very large amounts of data on one connection. Radware,
IBM (Lotus Domino) and A10 fixed their products. The fix: use a counter; TLS
1.3 builds nonces deterministically from the record sequence number; nonce
misuse-resistant modes (e.g. AES-GCM-SIV) also exist.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Encryption has one forbidden rule. In 2016, 184 HTTPS servers broke it. | [1] Abstract "we identified 184 HTTPS servers repeating nonces"; §3 Joux "called his attack the 'forbidden attack'" because "the uniqueness of nonces is typically a ground rule"; scan Jan 2016 (§4.2), paper WOOT 2016 |
| 2 | Rio | One rule? What happens if you break it? | — |
| 3 | Mina | Picture every message from a website carrying a seal. Change the message, and the seal breaks. That seal is an authentication tag. | [1] §2.1 AES-GCM "provides authenticated encryption"; "the encryptor computes the authentication tag", output "C ∥ T" (seal = analogy) |
| 4 | Mina | Each seal is made with a secret seal key, plus a fresh number that must never repeat. A nonce: a number used once. | [1] §1 "a so-called nonce as an additional input ... If, however, the same nonce-key pair is ever repeated"; §3 tag is "the evaluation of the following polynomial g at the authentication key H"; §3.2 "nonce uniqueness is essential for GCM's security" |
| 5 | Rio | And if a server uses the same number twice? | — |
| 6 | Mina | Then both seals hide the same secret mask. Put them together, and the mask cancels out. What's left is a puzzle with one unknown: the secret seal key. | [1] §3.1 "Enc_k(J0) is a secret nonce-derived value"; "since Enc_k(J0) is a nonce-derived value, it is common to both polynomials. Adding these polynomials, we obtain [a polynomial] which is fully known to the attacker and satisfies g'(H)=0"; "we can factor the polynomial to recover a short list of candidates for the authentication key" |
| 7 | Mina | Here's the twist. One repeat is usually enough. Now an attacker on the network can seal fake content into a real encrypted web page, and the browser accepts it. Cryptographers call it the forbidden attack. | [1] §3.3 "A single repeated nonce is usually enough to fully recover the connection's authentication key"; Abstract "inject seemingly valid content into encrypted sessions"; §6 man-in-the-middle "may observe all of C's traffic and modify or drop messages", injects "malicious content into the response"; §3 "Joux called his attack the 'forbidden attack'" |
| 8 | Rio | Surely real servers don't do that? | — |
| 9 | Mina | In 2016, researchers scanned the internet. 184 HTTPS servers repeated nonces. Some sent one number twice, some always sent zero. Affected pages included several Visa websites and Germany's stock exchange. | [1] §4 Internet-wide survey (Jan 2016); §5 "We found 184 devices that used a duplicate nonce. ... 66 devices were using the value 0100000003001741 twice ... 23 devices simply always used zero"; "The affected parties include several web pages of the credit card company VISA, the polish banking association ZBP (Związek Banków Polskich), and Deutsche Börse (German stock exchange)" |
| 10 | Mina | Why? The standard never clearly said how to pick the number. About 70,000 more servers picked it at random: a risk only on enormous connections. | [1] §3.2 "the TLS specification does not provide clear guidelines to developers how to choose the 64-bit explicit nonce"; Abstract "over 70,000 HTTPS servers using random nonces, which puts them at risk of nonce reuse, in the unlikely case that large amounts of data are sent via the same session"; §3.4 "most likely in the area of Terabytes" |
| 11 | Mina | The fix: count up, never guess. Radware, IBM and A10 patched, and the newest HTTPS encryption builds the number for you. | [1] §3.4 "random nonces should be avoided and a counter should be used"; §5 "Radware has since fixed the issue and published a security advisory"; IBM "confirmed the vulnerability and published an update"; A10 "confirmed and fixed it"; §8 "TLS 1.3 enforces a similar approach" (nonces generated "from record sequence numbers and shared secrets in a deterministic way") |
| 12 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Authentication tag** = "a seal proving nobody changed the message"; **Nonce** = "a number used once".
Illustrations (not from the source): envelopes and wax seals, the "#1 #2 #3" numbers, the "SEAL A = mask + mix(A, key)" rows (a simplified picture of the paper's polynomial: the mask is Enc_k(J0), "mix" stands for the ciphertext and length terms multiplied by powers of H), the browser window, and the "FAKE CONTENT" bar. "TLS 1.3 (newest HTTPS)" on screen; the voice says "the newest HTTPS encryption" to stay within the two-term limit.

## What I left out, and why
- The Galois-field maths, GHASH, polynomial factoring and the 4-byte salt / 8-byte explicit nonce split: too technical; shown only as "a puzzle with one unknown".
- The confidentiality side of nonce reuse (XOR of two plaintexts leaks): true ([1] §1) but a second idea; the paper's attack is about forgery.
- How the attacker gets the browser to talk to the server (phishing or injected HTTP content), the polling loop and the XOR injection: advertiser-friendly rule (no step-by-step attacks), and not needed for the mechanism.
- ZBP (Polish banking association): not in the voice or on screen; the voice names Visa and "Germany's stock exchange" (Deutsche Börse on screen) to stay short; all three are in the description.
- The Ars Technica and Golem coverage and the visa.dk demo video linked from the authors' repository: secondary sources, not used.
- Whether each affected site was fixed later: the paper says most contact attempts went unanswered; no claim is made either way, and the video says "in 2016".
- Citrix's advisory (CVE-2017-5933) and Check Point's LFSR nonces: from the repository README / paper but outside the story; Citrix not fetched.
- Sangfor (19,120 hosts with random nonces, no reply) and the Lotus Domino count (~7,700): only "about 70,000" is used.

## Sources
1. Hanno Böck, Aaron Zauner, Sean Devlin, Juraj Somorovsky, Philipp Jovanovic, "Nonce-Disrespecting Adversaries: Practical Forgery Attacks on GCM in TLS", 10th USENIX Workshop on Offensive Technologies (WOOT 2016). Programme page https://www.usenix.org/conference/woot16/workshop-program/presentation/bock · Read from the authors' own LaTeX source of the WOOT camera-ready version: https://github.com/nonce-disrespect/nonce-disrespect/tree/master/paper/woot (content.tex, read in full). The usenix.org PDF and IACR ePrint 2016/475 were blocked from this session.
2. Authors' repository README (abstract, list of vendor advisories: IBM CVE-2016-0270, Radware CVE-2016-10212, A10 CVE-2016-10213): https://github.com/nonce-disrespect/nonce-disrespect
3. Antoine Joux, "Authentication Failures in NIST version of GCM" (comments to NIST, 2006), cited via [1] for the name "forbidden attack" (not fetched).

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No company logos are used; Visa, Deutsche Börse, Radware, IBM and A10 are named only as text, as in the paper.

## QA results (v2)
- Pre-render checks (render.py): PASS on both renders. Safe zone, captions fit, no flicker, no empty screens, hook word "forbidden" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 80.5 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.8 LU, peak −3.4 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders. Fixed after v1: the red strike-through on the "mask cancels" screen hit the word "mix" instead of "mask" (now placed from measured text widths), and the length (85.3 s → 80.5 s, by tightening lines 3, 7, 9, 10 and 11).
- Remaining minor points: the "same number used twice?" sign shows faintly for ~0.25 s as the diagram screen fades in (same as earlier videos); the top envelope screen has only the "original" envelope for ~2 s before the "changed" one appears.

## YouTube metadata
- **Title:** 184 HTTPS Servers Broke Encryption's Forbidden Rule 🔏
- **Description:**
  Encryption has one rule you must never break, and in 2016 researchers found 184 HTTPS servers breaking it. 🔏

  AES-GCM, the most common cipher behind HTTPS, seals every message with a tag made from a secret key and a nonce, a number that must be used only once. Reuse a nonce even once and the two seals share the same secret mask: combine them and the mask cancels out, leaving an equation whose only unknown is the sealing key. Cryptographer Antoine Joux called this the "forbidden attack". With that key, an attacker on the network can forge seals and slip fake content into a real encrypted page. In a 2016 Internet-wide scan, Böck, Zauner, Devlin, Somorovsky and Jovanovic found 184 HTTPS servers repeating nonces (some sent the same value twice, some always sent zero), including several web pages of Visa, the Polish banking association ZBP and Deutsche Börse, plus about 70,000 servers using random nonces (a risk only on enormous connections). Radware, IBM and A10 fixed their products. The fix: count, never guess. TLS 1.3 now builds nonces from a counter for you.

  📄 Sources
  • Böck et al., "Nonce-Disrespecting Adversaries: Practical Forgery Attacks on GCM in TLS", USENIX WOOT 2016
  • Vendor advisories: IBM CVE-2016-0270, Radware CVE-2016-10212, A10 CVE-2016-10213

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #cryptography #encryption #infosec #shorts
- **Tags:** cybersecurity, forbidden attack, AES-GCM, nonce reuse, nonce, HTTPS, TLS, encryption, cryptography, authentication tag, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
