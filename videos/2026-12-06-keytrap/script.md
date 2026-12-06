# KeyTrap (DNSSEC, CVE-2023-50387): v1 (for owner review)

## Mechanism summary (every scene must match this)
A DNS resolver looks up names (like `shop.example`) and returns their internet
addresses. DNSSEC adds signatures (RRSIG records) to DNS answers, which the
resolver checks with the zone's public keys (DNSKEY records). To keep domains
working during key rollovers or with misconfigured keys, DNSSEC follows
Postel's law ("be liberal in what you accept"): RFC 4035 requires a validating
resolver to try **every** key whose key tag matches a signature, and RFC 6840
recommends trying **every** signature, until one validates. A key tag is a
16-bit number computed from the key, so different keys can share a tag, and an
attacker can generate many that do. In the researchers' setup, an attacker
domain had 582 keys sharing one tag (5353) and 340 signatures that never
validate. One lookup of that domain forces the resolver through 582 × 340
(= 197,880) validations: a 2,000,000× spike in CPU instructions compared with a
normal signed lookup. While busy, the resolver answers no one else: 1,014 s for
Unbound and 58,632 s (≈16.3 h) for BIND9 in their lab. Google, Cloudflare,
OpenDNS and Quad9 were confirmed vulnerable by their developers. Disclosed
2 Nov 2023; the open-resolver operators patched before publication; the CVE
was published on 14 Feb 2024. The patches cap the number of validations, which
the authors note deliberately departs from the standard.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | One single packet... could freeze a key internet server for 16 hours. | [1] abstract: "With just a single DNS packet … stalling some for as long as 16 hours"; Table 4 BIND9 "DoS 58632s" |
| 2 | Rio | One packet? Servers get millions of those. | — |
| 3 | Mina | When you open a website, your device asks a DNS resolver where that name lives on the internet. It's like the internet's phone book. | [1] §3 "The A record contains the mapping of a domain name … to an IPv4 address … queried by a resolver when resolving a domain name" (phone book = analogy) |
| 4 | Mina | To stop fake answers, an answer can carry a signature, like a wax seal, checked with a matching key. That's DNSSEC. | [1] §3–4: RRSIG signatures authenticated with DNSKEY public keys; [2] "DNSSEC aspects of the DNS protocol" |
| 5 | Rio | So far, so safe. | — |
| 6 | Mina | Now the twist. DNSSEC was built to be forgiving. If a seal doesn't check out, don't give up. Try every key... on every seal. | [1] abstract/§1: Postel's law, "resolvers do not fail on the first cryptographic error"; "mandates validating DNS resolvers to try all possible keys … [RFC4035], and also strongly endorses to try all possible signatures [RFC6840]"; [2] "implies that an algorithm must evaluate all combinations of DNSKEY and RRSIG records" |
| 7 | Rio | Why would anyone want that? | — |
| 8 | Mina | So websites keep working while keys are being swapped. Each key carries a short number tag, to find the right one fast. But tags can repeat. | [1] §1: multiple keys "during key rollover", "ensures availability even if … keys are misconfigured"; key tag "to provide a means to distinguish same-algorithm, same-name keys … limited by the 16 bits … collisions … can naturally occur"; on-screen tag 5353 from §5.5 |
| 9 | Mina | So an attacker sets up a domain with 582 keys, all with the same tag, and 340 seals that never match. One lookup... and the resolver must try every key on every seal. Nearly 200,000 checks. | [1] §6.2 "582 DNSKEYs per message and 340 signatures per message"; §5.5 KeySigTrap: "all with the same key tag (5353)", "For each signature the resolver tries, it MUST try all the matching ZSKs"; 582 × 340 = 197,880 |
| 10 | Rio | And while it's checking? | — |
| 11 | Mina | It stops answering everyone else. In the researchers' lab, one request froze the Unbound resolver for 17 minutes... and BIND for over 16 hours. | [1] §6.3 "the resolver does not answer any benign requests … about 1014s"; Table 4 "Unbound DoS 1014s", "BIND9 DoS 58632s" (= 16.3 h) |
| 12 | Mina | They named it KeyTrap. Google and Cloudflare confirmed they were affected, and patched before it went public in February 2024. | [1] Table 1 "Cloudflare / Google: Confirmed by Developers"; §7 "The operators of the open DNS resolvers have already deployed patches"; [2] datePublished 2024-02-14 |
| 13 | Mina | The fix? Resolvers now cap how many checks they'll do, even though that bends the old rules. | [1] §7 "these patches all disobey the Internet standard in certain aspects, including the number of validations they are willing to do"; §7.1 limits on failures, key collisions, total validations |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **DNS resolver** = "turns names into internet addresses"; **DNSSEC** = "signed DNS answers".
On-screen numbers: 582 keys, tag 5353, 340 seals, 582 × 340 ≈ 200,000 checks (exact 197,880), Unbound 1,014 s ≈ 17 min, BIND 58,632 s ≈ 16 h. `shop.example` and `203.0.113.7` are reserved example/documentation values, not real hosts. "tag 4127" is a made-up example of a different tag.

## What I left out, and why
- The "2,000,000× CPU instructions" figure: true and sourced ([1] §2), but a second huge number would compete with "16 hours". Kept to one headline number.
- The paper's other variants (SigJam, LockCram, HashTrap) and the patch-break-fix rounds (Akamai's limits of 4 colliding keys / 16 failures / 8 validations in ANY responses). Too much detail for a Short; the video only says resolvers now cap checks.
- "Worst attack on DNS ever discovered": a quote the paper attributes to DNS vendors. Dramatic, but I couldn't read the vendor statements themselves (athene-center.de and vendor sites were blocked), so it's left out.
- That KeyTrap "could disable Internet access": the paper says it, but the video only says what was measured.
- Exploitation in the wild: none claimed. CISA's record says "Exploitation: none".
- How the attacker gets the resolver to look up their domain (e.g. asking an open resolver, or making a user's device look it up). The video only says "one lookup".

## Sources
1. Elias Heftrig, Haya Schulmann, Niklas Vogel, Michael Waidner, "The Harder You Try, The Harder You Fail: The KeyTrap Denial-of-Service Algorithmic Complexity Attacks on DNSSEC", arXiv:2406.03133 (June 2024). https://arxiv.org/abs/2406.03133
2. CVE-2023-50387 record (CVE Program), incl. CISA ADP data. https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/50xxx/CVE-2023-50387.json

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "packet" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 77.2 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.6 LU, peak −3.9 dBFS.
- Cover: 1080×1920; text sits in the centre 4:5 crop (checked by render.py). The cover says "in a lab test" so "16 HOURS" doesn't overclaim.
- Reviewed one frame per second (78 frames), 2 review rounds. Fixes applied: (1) the "DNSSEC" term card overlapped its definition, so it's now stacked; (2) the key icon overlapped "seal checks out", so it moved left; (3) the tag list and the Unbound result now appear earlier, so those screens aren't half-empty for 3–4 s.
- Remaining minor points: for under 0.3 s at about 0:47 the diagram screen fades out behind Rio's "And while it's checking?" sign; the first ~2 s of the resolver and DNSSEC screens show dim placeholder rows before they fill in.

## YouTube metadata
- **Title:** One DNS Packet Froze a Server for 16 Hours 🧊
- **Description:**
  One packet. Sixteen hours of a DNS server answering no one. 🧊

  DNSSEC was designed to be forgiving: if a signature doesn't check out, try every key on every signature. KeyTrap (CVE-2023-50387) abuses that rule with 582 keys sharing one tag and 340 signatures that never match, forcing nearly 200,000 checks from a single lookup. In the researchers' lab, that stalled the BIND resolver for over 16 hours. Google, Cloudflare and other big resolvers patched before it went public in February 2024.

  📄 Sources
  • Heftrig, Schulmann, Vogel, Waidner, "The Harder You Try, The Harder You Fail: The KeyTrap Denial-of-Service Algorithmic Complexity Attacks on DNSSEC" (arXiv:2406.03133)
  • CVE-2023-50387 (CVE Program)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #dns #dnssec #shorts
- **Tags:** cybersecurity, KeyTrap, DNSSEC, DNS, CVE-2023-50387, denial of service, DNS resolver, BIND, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
