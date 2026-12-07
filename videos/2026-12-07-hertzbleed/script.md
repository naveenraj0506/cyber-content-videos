# Hertzbleed (CVE-2022-24436 / CVE-2022-23823): v1 (for owner review)

## Mechanism summary (every scene must match this)
Modern Intel (and AMD) x86 CPUs change their own clock speed on the fly
(dynamic voltage and frequency scaling, DVFS). Under a sustained heavy
workload, when the chip hits its power or thermal limits, the hardware lowers
the frequency to stay within them. The researchers found that this
steady-state frequency depends on the power being drawn, and power depends on
the data being processed (its Hamming weight and Hamming distance, down to a
set bit's position). Because a different frequency means a different
execution time, a secret-dependent power difference becomes a timing
difference that a remote attacker can measure, even in "constant-time" code
that runs the same instructions whatever the secret. Their attack on SIKE (a
post-quantum key encapsulation scheme) sends crafted ciphertexts that, only if
a guess about the next key bit is right, make decapsulation get stuck
computing on anomalous 0 values; that draws less power, the CPU runs faster
and the reply comes back sooner. Repeating this bit by bit, they recovered the
full 378-bit key over the network in their lab (attacker and server on the
same network) from Cloudflare's CIRCL (36 h) and Microsoft's PQCrypto-SIDH
(89 h). Reproduced on Intel 8th–11th gen Core; AMD Ryzen verified vulnerable.
CVE-2022-24436 (Intel) and CVE-2022-23823 (AMD), embargo lifted 14 June 2022.
Mitigations: Cloudflare and Microsoft now validate ciphertexts before
processing them (5% / 11% overhead); disabling Turbo Boost (or
SpeedStep/HWP) kept the frequency fixed and prevented the leak in their tests,
but "significantly reduces system performance".

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your CPU's speed... can give away a secret key. Over the network. | [1] abstract: power side channels "turned into timing attacks"; "these variations can be observed by a remote attacker"; "allowing full key extraction via remote timing" |
| 2 | Rio | Speed? That's just a number on the box. | — |
| 3 | Mina | Think of a runner on a hot day. Push harder, burn more energy... and you have to slow down. | analogy for line 4 |
| 4 | Mina | Modern chips do the same. Draw too much power, and they lower their own clock speed to stay inside their limits. That's frequency scaling. | [1] §1 DVFS "dynamically adjusting CPU frequency … to ensure that the system stays below power and thermal limits"; §2 "if the CPU hits a certain power and thermal limit … the hardware will automatically downclock the frequency" |
| 5 | Rio | Okay. So what? | — |
| 6 | Mina | Here's the twist. How much power a chip draws depends on the data it's crunching. Even a secret key. | [1] abstract "DVFS-induced variations in CPU frequency depend on the current power consumption (and hence, data)"; §1 "computing on data with different bit patterns depending on a secret can result in different power consumptions and frequencies depending on that secret" |
| 7 | Mina | Power changes the speed. Speed changes the finish time. So the secret leaks into how long the server takes to reply. That's a timing attack. | [1] §1 "CPU frequency differences directly translate to execution time differences (as 1 hertz = 1 cycle per second)"; "observed … even by a remote attacker" |
| 8 | Rio | But crypto code takes the same time, no matter the secret! | [1] §1 constant-time programming premise: "execution time will be data-independent" |
| 9 | Mina | Same steps, yes. But the chip runs those steps at a different speed. That old defense isn't enough anymore. | [1] §1 "fundamentally undermine constant-time programming … timing becomes a function of data—even when only safe instructions are used"; §8 "even when implemented as constant time, cryptographic code can still leak via remote timing analysis" |
| 10 | Rio | Did anyone actually pull it off? | — |
| 11 | Mina | Yes. The researchers targeted a new quantum-era encryption scheme. They sent booby-trapped messages. If their guess about one key bit was right, the math got stuck on zeros. | [1] §5 SIKE, a post-quantum key encapsulation mechanism; chosen-ciphertext attack; "If m_i ≠ m_{i−1} … produces an anomalous 0 value … the decapsulation algorithm gets stuck: every intermediate value … is 0" (simplified to "guess about one key bit") |
| 12 | Mina | Zeros draw less power, so the chip speeds up, and the reply comes back sooner. In their lab, bit by bit, over the network, they pulled out the full key from Cloudflare's and Microsoft's code. | [1] §5 "the processor consumes less power and runs at a higher steady-state frequency (and therefore decapsulation takes a shorter wall time)"; "full recovery of the (378-bit) private key" from CIRCL and PQCrypto-SIDH; §5.2 attacker and server "connected to the same network"; on screen: 36 h / 89 h (§1) |
| 13 | Mina | They named it Hertzbleed. Intel and AMD chips were affected, and it went public in June 2022. | [1] §1 Disclosure: CVE-2022-23823 and CVE-2022-24436, "embargo until June 14, 2022"; §7 Intel 8th–11th gen, "AMD Ryzen processors are also vulnerable"; [2] Intel CVE record; [3] AMD CVE record |
| 14 | Mina | The fix? Cloudflare and Microsoft now reject those trap messages. Turning off turbo mode also blocks it, but slows the computer down. | [1] §5.4 mitigation validates the ciphertext "before running the three-point ladder and prevents attack ciphertexts from being further processed"; §7 "disable Turbo Boost … preventing leakage via the frequency side channel. However, this approach significantly reduces system performance" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Frequency scaling** = "the chip changes its own speed"; **Timing attack** = "a secret read from reply times". SIKE is named only in small text ("SIKE, a post-quantum scheme") so viewers can look it up; the voice says "a new quantum-era encryption scheme".
On-screen numbers: 36 h (CIRCL), 89 h (PQCrypto-SIDH), June 2022, both CVE IDs. The "0 0 0 0 0" and "1 0 1 1 0 0 1 0 1 …" rows are illustrations, not real key data.

## What I left out, and why
- KASLR break and covert channel (§6): true but a second attack would split the story.
- Hamming weight / Hamming distance details: too technical; the video says "depends on the data".
- "Intel committed to awarding a bug bounty": not needed.
- That SIKE was later broken by classical cryptanalysis (not in this paper). Not from these sources, and not relevant to the mechanism.
- No claim of exploitation in the wild, and no claim that everyday PCs or websites were attacked: the video says "in their lab" and "Cloudflare's and Microsoft's code".
- The paper's caveat that disabling Turbo Boost "may not be sufficient" with custom power limits: summarised as "blocks it" because that's what their tests showed with standard configurations. Flagged under "unsure" in REVIEW.md.

## Sources
1. Yingchen Wang, Riccardo Paccagnella, Elizabeth Tang He, Hovav Shacham, Christopher W. Fletcher, David Kohlbrenner, "Hertzbleed: Turning Power Side-Channel Attacks Into Remote Timing Attacks on x86", 31st USENIX Security Symposium, 2022. https://www.usenix.org/conference/usenixsecurity22/presentation/wang-yingchen (PDF: https://www.usenix.org/system/files/sec22-wang-yingchen.pdf)
2. CVE-2022-24436 (Intel) record. https://github.com/CVEProject/cvelistV5/blob/main/cves/2022/24xxx/CVE-2022-24436.json
3. CVE-2022-23823 (AMD) record. https://github.com/CVEProject/cvelistV5/blob/main/cves/2022/23xxx/CVE-2022-23823.json

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "speed" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 82.7 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.6 LU, true peak −2.3 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop (checked by render.py). It says "over the network, in a lab test" so "LEAKED A KEY" doesn't overclaim.
- Reviewed one frame per second over 2 full rounds, plus spot checks of the final render (its only change was showing one row earlier). Fixes applied: (1) the runner screen was empty for ~2.5 s, so "push harder" now shows from the start; (2) the "timing attack" definition overflowed its box, so it's shorter; (3) "booby-trapped message" touched the envelope icon; (4) "FULL SECRET KEY RECOVERED" touched its box edges; (5) the leak-chain and "sooner" rows now appear earlier; (6) trimmed three lines (from 84.9 s to 82.7 s).
- Remaining minor points: the length (82.7 s) is above the 60–75 s sweet spot but inside the brief's 60–90 s; some screens show 1–2 s of dim placeholder rows before they fill in.

## YouTube metadata
- **Title:** Your CPU's Speed Can Leak a Secret Key 🔥
- **Description:**
  Your CPU's speed can give away a secret key, even to someone across the network. 🔥

  Modern chips slow down when they draw too much power, and how much power they draw depends on the data they're crunching. Hertzbleed (CVE-2022-24436 / CVE-2022-23823) turns that into a timing attack: in the researchers' lab, they pulled a full post-quantum (SIKE) secret key out of Cloudflare's and Microsoft's code over the network, just by timing the replies. Even "constant-time" crypto code wasn't safe.

  📄 Sources
  • Wang, Paccagnella, He, Shacham, Fletcher, Kohlbrenner, "Hertzbleed: Turning Power Side-Channel Attacks Into Remote Timing Attacks on x86" (USENIX Security 2022)
  • CVE-2022-24436 (Intel) and CVE-2022-23823 (AMD), CVE Program

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #cpu #cryptography #shorts
- **Tags:** cybersecurity, Hertzbleed, side channel, timing attack, CPU, Intel, AMD, CVE-2022-24436, CVE-2022-23823, cryptography, post-quantum, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
