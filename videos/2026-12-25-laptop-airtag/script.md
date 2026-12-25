# Your laptop can be turned into an AirTag (nRootTag): v1 (for owner review)

## Mechanism summary (every scene must match this)
A lost AirTag broadcasts a public key over Bluetooth. Nearby Apple devices report
their own location, encrypted to that key, so only the holder of the matching
private key can read it. Nobody checks that the sender is an Apple device. Part of
the key must match the sender's Bluetooth address, and changing that address needs
root. nRootTag (Chen et al., George Mason University, USENIX Security 2025) leaves
the address alone and searches for a key pair that already matches it: a 90% chance
in 2.76 minutes with 200 rented RTX 3080 GPUs, about 2.20 USD. A trojan must be
running on the target. Windows and Android hide their address from normal programs,
so a second infected device in Bluetooth range has to read it. On a 91-minute
flight, 17 location reports let the team deduce the flight number. Apple confirmed
the vulnerability.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your laptop can be turned into an AirTag... without anyone touching it. | [1] abstract, §4.2: remote attack over the Internet (needs a trojan, said in line 6) |
| 2 | Rio | But it doesn't even have GPS! | [1] §4.2: no GPS module required |
| 3 | Mina | Neither does an AirTag. It just shouts, I'm lost, over Bluetooth. iPhones passing by hear it, and quietly report where they are. | [1] §1: trackers rely on finders' GPS; "over a billion active" Apple devices |
| 4 | Mina | Think of a lost dog with a numbered collar. Strangers don't know the dog. They just call in the number, and only the owner learns where. | Analogy (mine) for [1] §2.2: end-to-end encrypted reports, looked up by hashed public key |
| 5 | Rio | So how does my laptop get a collar? | — |
| 6 | Mina | First, a bad app has to run on it. Then it hits a wall. The number must match the laptop's Bluetooth address, and changing that needs full control. | [1] §4.2 threat model; §1, Figure 2: 46 bits must match; changing the address requires root |
| 7 | Mina | So here's the trick. Leave the address alone. Just make up new numbers, until one fits. That's called brute force. | [1] §1, §5.4: search for a key pair matching the address |
| 8 | Rio | That must take forever. | — |
| 9 | Mina | About three minutes. With two hundred rented graphics cards, they'd find a match nine times out of ten. The price? Around two dollars. | [1] §5.4.2, §6.2.2: q = 0.9, 2.76 min, 2.20 USD; measured curve "closely aligns" |
| 10 | Mina | Now the twist. They took a game console, running their test code, on a plane. Seventeen reports came back. Enough to work out the flight number. | [1] §6.3, §6.3.2: Steam Deck, 17 reports, flight number deduced with Flight Radar 24 |
| 11 | Rio | Okay, that's creepy. | — |
| 12 | Mina | It worked on Windows, Linux and Android. But Windows and Android need a second infected device nearby. | [1] Tables 5 and 6; §4.2: Attack-II needs two trojan instances in range |
| 13 | Mina | The George Mason University team told Apple, and Apple confirmed it. Their suggested fix? iPhones should ignore the fake calls. | [1] Ethics Considerations; §7.3 Mitigation |
| 14 | Mina | Your part? Only install apps you trust. Be picky about Bluetooth permission. And keep your devices updated. | General advice (mine); [1] §4.2: trojan needed, Android asks for Bluetooth permission |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Bluetooth address** = "the ID a device uses when it talks over Bluetooth"; **brute force** = "trying again and again until something fits".
Other on-screen facts: about 5 billion tries a second per card (4.90 billion, Table 2); 12 Linux versions, 9 Android devices, 2 PCs (Tables 5 and 6, including a Sony TV). The codes and flight path are examples, labelled as such.

## What I left out, and why
- How the attack avoids Apple's anti-stalking alerts: it would help misuse.
- Whether Apple has fixed it: the paper only says Apple confirmed it, and Apple's site was blocked in this session.
- Precomputed "rainbow tables" for Linux: a third technical term.
- MacBooks: the paper needed another tool and old macOS versions.
- No attack in the wild is claimed: the paper reports none. The team's own flight test and Apple's confirmation are the real-world payoff.

## Sources
1. Junming Chen, Xiaoyue Ma, Lannan Luo, Qiang Zeng, "Tracking You from a Thousand Miles Away! Turning a Bluetooth Device into an Apple AirTag Without Root Privileges", USENIX Security 2025. Read from https://www.usenix.org/system/files/usenixsecurity25-chen-junming.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("laptop") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 75.5 s.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, peak −2.0 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed: "BAD APP" touching its box; "this can't happen to a clean laptop" softened to "the trick needs code on your laptop first"; the $2 is now "per search"; the cover no longer implies that one app is always enough.
- Remaining minor points: signs or a blank panel show for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Your Laptop Can Be Turned Into an AirTag 📍
- **Description:**
  Your laptop has no GPS, but researchers made one trackable like a lost AirTag. 📍

  AirTags have no GPS either. They call out over Bluetooth, and nearby Apple devices report where they are. A George Mason University team found that a malicious app can make a Windows, Linux or Android device join in, without full control of it, by searching for a key that fits the device's Bluetooth address. With 200 rented graphics cards, that took about 3 minutes and about $2 for a 90% chance. They even worked out a flight number from a game console on board. The catch: a bad app must already be running, and on Windows and Android a second infected device must be nearby. Apple confirmed the vulnerability. Only install apps you trust, and keep your devices updated.

  📄 Source
  • Chen, Ma, Luo, Zeng, "Tracking You from a Thousand Miles Away!" (USENIX Security 2025): https://www.usenix.org/conference/usenixsecurity25/presentation/chen-junming

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #airtag #privacy #bluetooth #shorts
- **Tags:** cybersecurity, nRootTag, AirTag, Find My, Bluetooth, tracking, privacy, laptop, USENIX Security, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
