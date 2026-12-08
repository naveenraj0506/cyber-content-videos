# BlastRADIUS (RADIUS, CVE-2024-3596): v1 (for owner review)

## Mechanism summary (every scene must match this)
RADIUS, designed in 1991, is how routers, switches, firewalls and VPN
concentrators (the "RADIUS client") ask a central server whether a user may
log in. The server answers Access-Accept or Access-Reject. The reply is
protected by a "Response Authenticator", an MD5 hash over the reply's code,
ID, length, the request's random nonce, the reply's attributes and a secret
shared by client and server. MD5 has been known not to be collision resistant
for two decades. A request may carry Proxy-State attributes, which the server
MUST copy unmodified into its reply. A man-in-the-middle between client and
server sees the request, computes an MD5 chosen-prefix collision between the
reject it expects and the accept it wants (the prefixes stop before the
secret; appending the same secret keeps the hashes equal), and hides the
collision "gibberish" in Proxy-State attributes it adds to the request. The
server signs its reject over that gibberish; the attacker sends the client an
accept carrying the reject's authenticator, and the client lets the attacker
in without the password or the shared secret. The researchers computed the
collision online in under 5 minutes and forged accepts against FreeRADIUS,
Okta's RADIUS integration (with MFA, using PAP), a Cisco ASA firewall and
Linux PAM. MFA is not a mitigation. Reported 2 Feb 2024; 86 potentially
affected vendors notified via CERT; CVE published 9 July 2024. Fix: clients
and servers always send and require the Message-Authenticator attribute
(HMAC-MD5 over the whole packet, unforgeable without the secret; first
attribute in replies); long term, RADIUS only over TLS/DTLS.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A login server said NO... and an attacker turned it into a YES. Without the password. | [1] §1.1 "forge a valid Access-Accept response to a failed authentication request … without the adversary guessing or brute forcing passwords or shared secrets"; [2] "modify any valid Response (… Access-Reject …) to any other response" |
| 2 | Rio | Wait. Aren't those answers sealed? | — |
| 3 | Mina | They are. Routers, firewalls and VPNs ask a central login server: let this person in? That's RADIUS, a login referee from 1991. Every yes or no gets a seal: a fingerprint of the reply, mixed with a shared secret. | [1] §1 "first designed in 1991"; "supported by essentially every switch, router, access point, and VPN concentrator"; §1.1 "The server responds with an accept or reject message"; §2.1 Response Authenticator = MD5(Code‖ID‖Len‖ReqAuth‖Attributes‖Secret), "the fixed shared secret known to client and server" (seal / fingerprint = analogy for the MD5-based authenticator) |
| 4 | Rio | No secret, no seal. So the attacker's stuck. | — |
| 5 | Mina | Here's the twist. That fingerprint is made with MD5... and MD5 has been broken for twenty years. | [1] §1.2 "The MD5 hash function has been known not to be collision resistant for two decades"; §1.1 Wang et al. MD5 collision in 2004 |
| 6 | Mina | Attackers can now craft two different messages with the same fingerprint: an MD5 collision. | [1] §3 "compute a chosen-prefix MD5 collision … MD5(RejectPrefix‖RejectGib) equals MD5(AcceptPrefix‖AcceptGib)" |
| 7 | Rio | But the attacker can't touch the server's reply. | — |
| 8 | Mina | It doesn't have to. Requests can carry a note the server must copy back, unchanged. The attacker in the middle fills it with carefully computed gibberish. | [1] §2.1 Proxy-State "MUST be copied unmodified and in order into the response packet"; §3 "the Proxy-State attribute … is an ideal place to hide this gibberish"; Step 4 the MITM adds a Proxy-State containing RejectGib |
| 9 | Mina | That gibberish makes the real NO and a fake YES share one fingerprint. So the seal on the NO... fits the YES. | [1] §3 "produce Access-Accept and Access-Reject packets with identical Response Authenticators"; "any identical suffix appended to an MD5 collision will still produce a collision … transfer the observed Response Authenticator sent from the legitimate server to the maliciously constructed colliding packet" |
| 10 | Mina | Swap them, and the router lets them in. No password. No secret. | [1] Step 6–7 "forwards the Access-Accept packet to the victim RADIUS client, who will validate the Response Authenticator … and permit the adversary to log in"; abstract "without knowledge of the shared secret" |
| 11 | Rio | Even with two-factor login on? | — |
| 12 | Mina | Even then. In the researchers' tests, it beat an Okta login with two-factor on, and a Cisco firewall. | [1] §7.7 "Multi-factor authentication (MFA) is not a mitigation either … We carried out a successful proof of concept attack against Okta with MFA enabled"; §5.4 Cisco ASA "We successfully carried out our attack against the Cisco device" |
| 13 | Mina | It's called BlastRADIUS, public since July 2024. | Name: the researchers' site blastradius.fail, linked from the CVE record [2]; [2] datePublished 2024-07-09 |
| 14 | Mina | The fix? Require a second, unforgeable seal on every message, on both ends. Long term, run RADIUS only inside an encrypted tunnel. | [1] §7.1 "clients and servers … always send and require Message-Authenticator attributes for all requests and responses"; "the HMAC-MD5 would be unforgeable without the shared secret"; "it is not enough for senders to always include a Message-Authenticator if the receiving party does not require its presence"; §1.2/abstract "require RADIUS to run over secure channels" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **RADIUS** = "the login referee (since 1991)"; **MD5 collision** = "two different messages, ONE fingerprint".
On-screen illustrations (not real values): the fingerprint "7f3a…c1" and the gibberish strings are made up to show the idea.

## What I left out, and why
- EAP (most enterprise Wi-Fi) is "less practically exploitable" per the paper; the video says "routers, firewalls and VPNs", not "your Wi-Fi".
- The attack needs the client's timeout to outlast the collision computation: the researchers needed ~5 minutes (under 10 for Okta) and set long timeouts in their lab (common defaults are 30–60 s; the paper argues a well-funded attacker would be tens to hundreds of times faster). Too much detail for 75 s; the video says "in the researchers' tests" and makes no speed claim.
- The attacker must be on the network path between the device and the RADIUS server ("man in the middle"); the voice says "the attacker in the middle".
- FreeRADIUS and Linux PAM targets, Accounting packets, the five big implementations, management-VLAN mitigations: extra detail.
- Name of the second seal (Message-Authenticator, HMAC-MD5): described as "a second, unforgeable seal" (the paper: "unforgeable without the shared secret"). Named in the description.
- The 86 potentially affected vendors CERT notified (cut for length).
- No claim of exploitation in the wild.

## Sources
1. Sharon Goldberg, Miro Haller, Nadia Heninger, Mike Milano, Dan Shumow, Marc Stevens, Adam Suhl, "RADIUS/UDP Considered Harmful", 33rd USENIX Security Symposium, 2024. https://www.usenix.org/conference/usenixsecurity24/presentation/goldberg (PDF: https://www.usenix.org/system/files/usenixsecurity24-goldberg.pdf)
2. CVE-2024-3596 record (CVE Program, assigned by CERT/CC). https://github.com/CVEProject/cvelistV5/blob/main/cves/2024/3xxx/CVE-2024-3596.json

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "no" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 80.7 s.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, LRA 3.0 LU, peak −2.5 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop (checked by render.py).
- Reviewed one frame per second over 2 full rounds, plus full-size spot checks. Fixes applied: (1) first cut was 89.5 s, trimmed to 80.7 s by tightening 6 lines and cutting the "86 vendors" detail; (2) cover badge overflowed its red box and the cover subline said "even with 2FA" (now "shown in lab tests"); (3) the YES/NO pills touched their seal icons; (4) the "ONE SEAL, TWO ANSWERS" header ran edge to edge (now "ONE SEAL FITS BOTH"); (5) three diagram rows now fill in earlier.
- Remaining minor points: the RADIUS screen shows ~3 s of dim placeholder rows before the seal row appears; the red ✘ over the "NO" pill on the swap screen partly covers the word (intended: it's being thrown away).

## YouTube metadata
- **Title:** A Login Server Said "NO". An Attacker Made It "YES" 🔓
- **Description:**
  A login server said NO, and an attacker in the middle turned it into YES, without the password. 🔓

  RADIUS (from 1991) is how many routers, firewalls and VPNs ask a central server "should I let this person in?". Each answer is sealed with an MD5 fingerprint mixed with a shared secret. But MD5 has been broken for two decades: BlastRADIUS (CVE-2024-3596) hides carefully computed gibberish in a note the server must echo back, so the server's real "reject" and a forged "accept" share one fingerprint. The researchers beat an Okta login with two-factor on and a Cisco firewall in their tests. Fix: update both ends and require the Message-Authenticator attribute on every packet; long term, run RADIUS over TLS.

  📄 Sources
  • Goldberg, Haller, Heninger, Milano, Shumow, Stevens, Suhl, "RADIUS/UDP Considered Harmful" (USENIX Security 2024)
  • CVE-2024-3596 (CVE Program)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #networking #hashing #shorts
- **Tags:** cybersecurity, BlastRADIUS, RADIUS, MD5, hash collision, CVE-2024-3596, authentication, VPN, man in the middle, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
