# TunnelVision (DHCP option 121, CVE-2024-3661): v1 (for owner review)

## Mechanism summary (every scene must match this)
When a device joins a network, the network's DHCP server hands it its
configuration, including its address and where to send traffic (RFC 2131).
DHCP option 121, the "classless static route" option defined in RFC 3442
(December 2002), lets the DHCP server add routes to the client's routing table.
A route-based VPN steers traffic into its encrypted tunnel by adding routes.
When more than one route matches a destination, the route with the longest
prefix, i.e. the most specific one, wins (RFC 1812 §5.2.4.3). So a DHCP server
on the same local network, such as a rogue one run by an attacker, can push
more specific routes that beat the VPN's routes. The CVE record: "VPN-based
security solutions that rely on routes to redirect traffic can be forced to
leak traffic over the physical interface. An attacker on the same local network
can read, disrupt, or possibly modify network traffic that was expected to be
protected by the VPN." The VPN itself stays up; only the redirected traffic
skips it. RFC 2131 already warned that "Unauthorized DHCP servers may be easily
set up", and RFC 3442 that option 121 "can be used to misdirect network
traffic". CVE-2024-3661 was published on 6 May 2024; its references
(tunnelvisionbug.com, leviathansecurity.com/research/tunnelvision) give the
nickname TunnelVision.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your VPN is on... but your traffic just walked around it. | [1] "VPN-based security solutions … can be forced to leak traffic over the physical interface" |
| 2 | Rio | Around it? That's the whole point of a VPN! | — |
| 3 | Mina | Picture café Wi-Fi. When you join, the network's DHCP server hands your laptop its settings. Your address, and which way to send traffic. | [3] §1 DHCP "for passing configuration information to hosts", allocates network addresses; router option; §7 "incorrect routing information" (café = example of a local network) |
| 4 | Mina | Then your VPN switches on. It builds an encrypted tunnel, and adds a route: a rule that says, send everything through the tunnel. | [1] "VPN-based security solutions that rely on routes to redirect traffic" |
| 5 | Rio | Sounds airtight. | — |
| 6 | Mina | Now the twist. Since 2002, DHCP has an option, number 121, that lets the network add its own routes to your device. | [2] RFC 3442, December 2002, "using DHCP to update the routing table on a DHCP client", "option code 121"; [1] "DHCP can add routes to a client's routing table via the classless static route option (121)" |
| 7 | Rio | Wait. The café Wi-Fi can add rules to my laptop? | — |
| 8 | Mina | Yes. And when two routes match, the more specific one wins. The VPN's route says: everything. A fake DHCP server's route says: these exact addresses. The attacker's route wins. | [4] RFC 1812 §5.2.4.3 "Longest Match … keep only the first (10.144.2.0/24) because its prefix length is longest"; [1] "can be forced to leak traffic" |
| 9 | Mina | So that traffic never enters the tunnel. It leaves over plain Wi-Fi, where the attacker can read it, block it, maybe even change it. And the VPN is still on. | [1] "leak traffic over the physical interface … can read, disrupt, or possibly modify network traffic that was expected to be protected by the VPN" ("still on": the CVE describes leaking from a running VPN, not disconnecting it) |
| 10 | Rio | So who can pull this off? | — |
| 11 | Mina | Anyone on the same network running a fake DHCP server. The DHCP standard warns those are easy to set up. And option 121's own spec warned it could misdirect traffic. | [1] "An attacker on the same local network"; [3] §7 "Unauthorized DHCP servers may be easily set up"; [2] Security Considerations "can be used to misdirect network traffic" |
| 12 | Mina | In May 2024, it finally got a CVE, nicknamed TunnelVision. | [1] CVE-2024-3661, datePublished 2024-05-06; reference URLs tunnelvisionbug.com and leviathansecurity.com/research/tunnelvision |
| 13 | Mina | The fix? A VPN shouldn't trust routes alone. It should block anything that tries to leave outside the tunnel. | Derived from [1]: the flaw affects solutions "that rely on routes"; blocking non-tunnel traffic removes that reliance. See "Unsure" below. |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **DHCP** = "the network's auto-setup service"; **route** = "a rule for which way traffic goes".
On-screen quotes are exact text from RFC 2131 §7 and RFC 3442 "Security Considerations". `192.168.1.23` is a private example address.

## What I left out, and why
- The researchers' own write-up (Leviathan Security) and the many vendor advisories linked from the CVE (Cisco, Palo Alto Networks, Fortinet, Citrix, WatchGuard, F5, Zscaler, Mullvad): all blocked from this session, so I couldn't check which products are or aren't affected. The video names no products and claims no specific platform behaviour (e.g. I've seen it said that Android ignores option 121, but couldn't read a primary source, so it's out).
- How the rogue server wins the race against the real DHCP server, ARP tricks, etc.: no primary source read, and it would edge toward attack instructions.
- Prefix lengths and CIDR notation (/24, /32): accurate but jargon; the video says "these exact addresses".
- That HTTPS still protects page contents inside leaked traffic: true in general, but not in the sources I read, and the CVE's wording is about the VPN's protection. The video says the attacker "can read it", quoting the CVE's "read".
- Exploitation in the wild: none claimed. CISA's record says "Exploitation: none".

## Sources
1. CVE-2024-3661 record (CVE Program; CNA: CISA), incl. CISA ADP data. https://github.com/CVEProject/cvelistV5/blob/main/cves/2024/3xxx/CVE-2024-3661.json
2. RFC 3442, "The Classless Static Route Option for Dynamic Host Configuration Protocol (DHCP) version 4", December 2002. https://www.rfc-editor.org/rfc/rfc3442
3. RFC 2131, "Dynamic Host Configuration Protocol", March 1997, §1 and §7. https://www.rfc-editor.org/rfc/rfc2131
4. RFC 1812, "Requirements for IP Version 4 Routers", §5.2.4.3 (Longest Match). https://www.rfc-editor.org/rfc/rfc1812

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code.

## QA results (v1)
- Pre-render checks (render.py): PASS (the first run failed on an over-wide sign, which was split into 2 lines). Safe zone, captions fit, no flicker, no empty screens, hook word "VPN" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 79.4 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.9 LU, peak −1.6 dBFS.
- Cover: 1080×1920; text sits in the centre 4:5 crop (checked by render.py). Changed "TRAFFIC: OUT" to "TRAFFIC: LEAKS" (the CVE's word; only redirected traffic leaks, not all of it), and shrank the banner text that touched its box.
- Reviewed one frame per second (80 frames), 3 review rounds. Fixes applied: (1) "VPN server" overflowed its box, so it's in a smaller font now; (2) the two RFC quotes touched their box edges, so they moved up; (3) the RFC quote boxes now appear when the standards are mentioned, so the "WHO?" screen isn't half-empty for 4 s.
- Remaining minor point: on the "two rules match" screen the rule boxes fill in after the "more specific wins" box (narration order), so they're dim placeholders for ~2 s.

## YouTube metadata
- **Title:** Your VPN Is On… But Your Traffic Isn't In It 😳
- **Description:**
  Your VPN says it's on. Some of your traffic is quietly going around it. 😳

  Since 2002, DHCP (the service that sets up your laptop when you join Wi-Fi) has had option 121, which lets the network add its own routes. A fake DHCP server on the same network can push routes more specific than your VPN's, and the more specific route wins, so that traffic leaves over plain Wi-Fi instead of the encrypted tunnel. It's CVE-2024-3661, nicknamed TunnelVision.

  📄 Sources
  • CVE-2024-3661 (CVE Program)
  • RFC 3442: DHCP classless static route option (2002)
  • RFC 2131: DHCP, security considerations
  • RFC 1812 §5.2.4.3: longest-match routing

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #vpn #infosec #wifi #shorts
- **Tags:** cybersecurity, VPN, TunnelVision, CVE-2024-3661, DHCP, option 121, VPN leak, public Wi-Fi, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
