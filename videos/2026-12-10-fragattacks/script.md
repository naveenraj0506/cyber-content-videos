# FragAttacks (Wi-Fi frame aggregation, CVE-2020-24588): v1 (for owner review)

## Mechanism summary (every scene must match this)
Vanhoef's paper reports three design flaws in the 802.11 standard itself that
affect every protected Wi-Fi network, from WEP up to WPA3; because even WEP is
affected, the root cause of several of them has been part of Wi-Fi since its
release in 1997, and every device tested was vulnerable to at least one
attack. The simplest ("most trivial") flaw is in frame aggregation: since
802.11n (where receiving these frames is mandatory), several small packets
can be packed into one encrypted frame (an A-MSDU). A flag in the frame
header says whether the payload is one packet or a bundle, and that flag is
not authenticated. An attacker in radio range takes a machine-in-the-middle
position between the victim and the access point (by cloning the AP on
another channel; two Wi-Fi antennas are enough), gets the victim to receive
an IP packet whose content the attacker controls (for example by making the
victim connect to the attacker's server or website), spots that encrypted
frame by its length and sets the flag. The victim now reads the payload as a
bundle: the first subframe is ignored and the second is a packet the attacker
wrote, which the victim processes. The paper used this to inject an IPv6
router advertisement naming a malicious DNS server (confirmed on Linux,
Windows 10, Android 8.1, iOS 13.4.1 and macOS 10.15.4), after which the
attacker can redirect the victim's traffic. All major operating systems
(Windows, Linux, Android, macOS, iOS) and every access point tested were
vulnerable; only NetBSD and OpenBSD, which don't accept these bundles, were
not. The standard already had an optional feature that authenticates the
flag (SPP A-MSDU), but none of the tested devices supported it; the paper
says the attack "could have been avoided if devices had implemented optional
security improvements earlier". Disclosure was coordinated through ICASI and
the Wi-Fi Alliance; the CVE was published on 11 May 2021 and links vendor
advisories (Intel, Cisco, Debian, Siemens, Arista). Fixes: only accept
authenticated bundles (SPP A-MSDU required), or drop bundles whose first
subframe looks like a normal packet header.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Researchers found flaws hiding in Wi-Fi itself... some since 1997. Every device they tested fell for at least one. | [1] Abstract "three design flaws in the 802.11 standard that underpins Wi-Fi"; "the discovered flaws have been part of Wi-Fi since its release in 1997"; "all devices were vulnerable to one or more of our attacks"; Introduction "every single device we tested was vulnerable to at least one of our attacks" |
| 2 | Rio | Even the newest Wi-Fi? Even WPA3? | — |
| 3 | Mina | Even WPA3. Here's the simplest one. Wi-Fi sends your data in sealed envelopes. To save time, it can pack several small packets into one envelope: frame aggregation. | [1] "affect all protected Wi-Fi networks, ranging from WEP all the way to WPA3"; "The most trivial design flaw is in 802.11's frame aggregation functionality"; §2.1 "When the packet is small it is more efficient to aggregate multiple packets into one larger frame"; [2] WEP, WPA, WPA2, WPA3 (envelope / seal = analogy for encryption + authentication) |
| 4 | Mina | A little flag on the outside says: one packet, or a bundle. The seal protects what's inside... but not that flag. | [1] §2.1 "the A-MSDU flag in the QoS field is set"; "although the QoS field is authenticated, by default the A-MSDU flag is masked to zero, meaning this flag is not actually authenticated"; [2] "doesn't require that the A-MSDU flag in the plaintext QoS header field is authenticated" |
| 5 | Rio | So someone could just flip it? | — |
| 6 | Mina | Yes. An attacker within radio range slips in between you and your router, and flips the flag. Your device now unpacks one packet... as a bundle. | [1] §3.1 "The adversary must be within radio range of the victim such that a multi-channel MitM can be obtained"; §2.4 multi-channel MitM (clone the AP on another channel, two Wi-Fi antennas); §3.2 "The adversary sets the A-MSDU flag in the unauthenticated QoS field, causing the client to treat the frame's payload as A-MSDU subframes" |
| 7 | Rio | But they still can't write what's inside. It's encrypted. | — |
| 8 | Mina | Here's the twist. They don't need to. They get you to load something from their own server, like a web page. Read as a bundle, that data hides a second packet they wrote. | [1] §3.1 "the adversary is able to make the victim connect to a server under the adversary's control"; "the victim is social engineered into visiting the attacker's website"; §3.2 "The second subframe will contain the packet that the adversary wants to inject, and the client will parse and process this injected packet" |
| 9 | Mina | That hidden packet tells your device: use my DNS server. DNS is the internet's phone book. Now the attacker decides where your traffic goes. | [1] §3.3 "we can inject ICMPv6 router advertisements to trick the victim into using a DNS server under our control"; "Once the victim is using the malicious DNS server, the adversary can redirect all traffic to their malicious server" (DNS = phone book is the standard analogy) |
| 10 | Rio | Did that work on real devices? | — |
| 11 | Mina | Windows, Linux, Android, macOS and iOS all fell for it. So did every router they tested. | [1] §3.6 "All major operating systems are vulnerable to our attack, including Windows, Linux, Android, macOS, and iOS"; "All APs we tested were also vulnerable, including home routers and professional APs" |
| 12 | Mina | The painful part? Wi-Fi already had an optional fix: a sealed version of that flag. None of the tested devices used it. | [1] §3.2 "Only when the sender and receiver support Signaling and Payload Protected (SPP) A-MSDUs is the A-MSDU flag authenticated. However, none of the devices we tested support this feature"; §8 "our aggregation attack could have been avoided if devices had implemented optional security improvements earlier" |
| 13 | Mina | It's called FragAttacks, public since May 2021. The fix came as updates from device and router makers, so keep yours updated. | [2] references "https://www.fragattacks.com", "github.com/vanhoefm/fragattacks"; CVE published 2021-05-11; vendor advisories referenced (Intel INTEL-SA-00473, Cisco cisco-sa-wifi-faf, Debian LTS, Siemens, Arista); [1] §1 coordinated disclosure via ICASI and the Wi-Fi Alliance |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Frame aggregation** = "several packets packed in one envelope"; **DNS** = "the internet's phone book".
Illustrations (not from the source): the envelope, seal and "flag: 1 packet / BUNDLE" tag; the "where is my bank's site?" lookup example. "WPA3" and "CVE-2020-24588" appear as names, not taught terms.

## What I left out, and why
- The two fragmentation flaws (mixed-key, CVE-2020-24587; fragment cache, CVE-2020-24586) and the implementation bugs: one mechanism per video. The hook says "flaws... some since 1997" because the 1997 claim covers the set (the aggregation flaw itself dates from 802.11n); the video then says "Here's the simplest one".
- How the injected packet is laid out (IP ID field as subframe length, etc.) and the router-advertisement details: advertiser-friendly rule (no step-by-step attacks) and too technical.
- The attack on access points (needs a client with predictable IP IDs) and the port scan.
- NetBSD and OpenBSD were not affected (they don't accept bundles): no room; in the description.
- HTTPS: the paper says the attacker can redirect traffic; I make no claim about reading encrypted (HTTPS) content, so the video only says "decides where your traffic goes".
- The name "FragAttacks" comes from the researchers' site and repository linked from the CVE record; the paper itself doesn't use it. fragattacks.com itself was not fetched.

## Sources
1. Mathy Vanhoef, "Fragment and Forge: Breaking Wi-Fi Through Frame Aggregation and Fragmentation", 30th USENIX Security Symposium (2021). https://www.usenix.org/conference/usenixsecurity21/presentation/vanhoef · PDF https://www.usenix.org/system/files/sec21-vanhoef.pdf
2. CVE-2020-24588 record (CVE Program). https://github.com/CVEProject/cvelistV5/blob/main/cves/2020/24xxx/CVE-2020-24588.json

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code.

## QA results (v1)
- Pre-render checks (render.py): PASS (after the renderer caught an over-wide name sign and a cover line too close to the edges). Safe zone, captions fit, no flicker, no empty screens, hook word "flaws" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 82.8 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.6 LU, peak −2.8 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py).
- Reviewed one frame per second over 2 full renders, plus full-size spot checks. Fixed: (1) the DNS screen showed an empty box for ~2 s; its definition and lookup example now appear with the screen; (2) YOU / ATTACKER / ROUTER labels touched their boxes; (3) the "flag flipped" envelope's seal sat under the packet label; (4) the twist sign now appears at the start of the line instead of ~0.3 s in.
- Remaining minor points: the question sign from the line before stays visible for ~0.25 s as a diagram screen fades in (same as earlier videos).

## YouTube metadata
- **Title:** Wi-Fi Hid These Flaws Since 1997. Even WPA3. 📶
- **Description:**
  Every Wi-Fi device the researchers tested fell for at least one of these flaws, and some have been in Wi-Fi since 1997. Even WPA3. 📶

  The simplest one is frame aggregation (CVE-2020-24588): Wi-Fi can pack several packets into one encrypted frame, and a flag says "one packet or a bundle", but that flag isn't protected. An attacker in radio range who sits between you and your router flips it, and a packet you loaded from their server is read as a bundle hiding a second packet they wrote. In the paper, that packet told devices to use the attacker's DNS server. Windows, Linux, Android, macOS, iOS and every access point tested were affected (NetBSD and OpenBSD were not). An optional fix that protects the flag (SPP A-MSDU) already existed, but none of the tested devices used it. Fixed through vendor updates since May 2021: keep your devices and router updated.

  📄 Sources
  • Mathy Vanhoef, "Fragment and Forge: Breaking Wi-Fi Through Frame Aggregation and Fragmentation", USENIX Security 2021
  • CVE-2020-24588 (CVE Program)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #wifi #infosec #networking #shorts
- **Tags:** cybersecurity, FragAttacks, Wi-Fi security, WPA3, WPA2, frame aggregation, A-MSDU, CVE-2020-24588, DNS, Mathy Vanhoef, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
