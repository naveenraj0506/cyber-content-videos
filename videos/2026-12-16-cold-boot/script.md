# Cold boot attack (switched-off memory keeps its secrets, longer when cold): v1 (for owner review)

## Mechanism summary (every scene must match this)
A DRAM memory cell is essentially a capacitor that holds one bit as electric
charge. The charge leaks, so the computer refreshes (re-charges) every cell
within a refresh time on the order of milliseconds. Contrary to popular
assumption, DRAM does not lose its contents the moment power is cut: in the
researchers' 2008 tests it decayed gradually, with complete loss taking about
2.5 s on the fastest machine and about 35 s on average on the slowest, at normal
operating temperature. Cooling the chips to about −50 °C by spraying them with
an inverted can of "canned air" duster typically left fewer than 1% of bits
decayed after 10 minutes without power. An attacker with physical access cuts
the power, reboots into a small custom program that images memory (or moves
the chips to another PC), and copies what's left. Disk-encryption keys stay in
memory while the disk is mounted, including when the computer is screen-locked
or asleep. Software keeps derived, redundant values of a key (such as the AES
key schedule) for speed; the authors use that redundancy like an error-
correcting code and rebuild nearly any 128-bit AES key with 10% of its bits
decayed within a few seconds. They defeated BitLocker, FileVault and TrueCrypt
(2008 versions) and recovered a Mac OS X login password from memory.
Mitigations: power off fully (not sleep) and guard the machine for a minute or
so; require a password or USB key before the disk unlocks at boot; make sleep
safe by encrypting memory under a key derived from a password.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Switching a laptop off doesn't wipe its memory. Not instantly. And chilled chips can keep its secrets for minutes. | [1] Abstract "DRAMs used in most modern computers retain their contents for several seconds after power is lost"; §1 "data will persist for minutes or even hours if the chips are kept at low temperatures" |
| 2 | Rio | Memory is erased the moment the power goes. | — ([1] §1 calls this the common assumption) |
| 3 | Mina | Memory, or RAM, is your computer's short-term whiteboard. Each bit is a tiny bucket of electric charge. The buckets leak, so the computer tops them up every few milliseconds. | [1] §3 "A DRAM cell is essentially a capacitor. Each cell encodes a single bit by either charging or not charging ... Over time, charge will leak out of the capacitor ... the cell must be refreshed, meaning that the capacitor must be re-charged ... The standard refresh time (usually on the order of milliseconds)". "Whiteboard" and "bucket" are analogies. |
| 4 | Rio | So with no power, they drain instantly. | — |
| 5 | Mina | Here's the twist: they don't. They fade slowly, like footprints in wet sand. In the tests, some chips took over half a minute to fully fade. | [1] §1 "Ordinary DRAMs typically lose their contents gradually over a period of seconds"; §3.1 "the fastest exhibiting complete data loss in approximately 2.5 seconds and the slowest taking an average of 35 seconds" |
| 6 | Mina | Then they chilled the chips to about minus fifty degrees with an upside-down air duster. After ten minutes without power, under one percent had faded. | [1] §1 "surface temperatures of approximately −50 °C with a simple cooling technique: discharging inverted cans of 'canned air' duster spray directly onto the chips. At these temperatures, we typically found that fewer than 1% of bits decayed even after 10 minutes without power" |
| 7 | Rio | Why would anyone want old memory? | — |
| 8 | Mina | Because your disk's encryption key sits there while the laptop is on, asleep, or locked. Cut the power, restart it into a tiny program, and copy what's left. | [1] §1 "an adversary who steals a laptop while an encrypted disk is mounted could employ our attacks to access the contents, even if the computer is screen-locked or suspended"; "briefly cuts power to the machine, then restores power and boots a custom kernel"; "launch a custom kernel with a small memory footprint" |
| 9 | Rio | But some bits will have faded. | — |
| 10 | Mina | Computers keep extra worked-out copies of the key, for speed. Like spare puzzle pieces, they let a key with a tenth of its bits wrong be rebuilt in seconds. | [1] §1 "consider values derived from it, such as key schedules, that provide a higher degree of redundancy. For performance reasons, many applications precompute these values ... we treat the decayed key schedule as an error correcting code ... Applying this method to keys with 10% of bits decayed, we can reconstruct nearly any 128-bit AES key within a few seconds" |
| 11 | Rio | Did this ever work on real products? | — |
| 12 | Mina | In two thousand eight, a research team unlocked BitLocker, FileVault and TrueCrypt disks this way, and even pulled a Mac login password out of memory. | [1] USENIX Security 2008; §1 "We demonstrate this risk by defeating several popular disk encryption systems, including BitLocker, TrueCrypt, and FileVault"; "Mac OS X leaves the user's login password in memory, where we were able to recover it" |
| 13 | Rio | So how do I protect my laptop? | — |
| 14 | Mina | Shut it down fully, not sleep, and watch it for a minute after. Ask for a password at startup. And the researchers suggest encrypting memory during sleep. | [1] §8 "users can protect themselves by powering off the machine completely ... the owner should guard the machine for a minute or so after removing power"; §7 BitLocker "Microsoft ... recommends configuring BitLocker in 'advanced mode,' where it protects the disk key using the TPM along with a password or a key on a removable USB device" (protects when powered off, not when asleep or locked); §8 "Suspending can be made safe by requiring a password ... and encrypting the contents of memory under a key derived from the password" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **RAM** = "the computer's short-term whiteboard"; **Encryption key** = "the secret that unscrambles your disk". "Capacitor", "refresh", "key schedule" and "error-correcting code" are said as "bucket", "tops them up", "extra worked-out copies" and "spare puzzle pieces".
On-screen numbers and names (~2.5 s to ~35 s, about −50 °C, under 1% after 10 min, 10% of bits, BitLocker/FileVault/TrueCrypt 2008 versions, Mac login password, USENIX Security 2008, Princeton/EFF) are from the paper. Illustrations (not from the source): memory stick, buckets with leaking drops, the stylised decay graph (shape follows the paper's "slow, rapid, slow" description; not plotted from its data), snowflake, laptop with key icon, the three-step boxes, bit cells.

## What I left out, and why
- Imaging tools, boot methods (PXE/USB/EFI), BIOS settings, key-finding algorithms and the chip-transplant variant: advertiser-friendly rule (no step-by-step), and too detailed for 80 s. The voice only says "restart it into a tiny program".
- Liquid nitrogen (0.17% after 60 min): not needed; the air-duster result makes the point.
- BitLocker "basic mode" (TPM-only) being exposed even when fully off: too nuanced for one line; the voice's "ask for a password at startup" covers the fix the paper cites.
- RSA key recovery from web servers, and DES: not needed.
- No claims about today's laptops or memory (DDR4/DDR5, soldered RAM, hardware memory encryption): not in this 2008 source. The voice says "in two thousand eight" and "in the tests"; the paper itself notes newer, denser memory tended to fade faster.

## Sources
1. J. Alex Halderman, Seth D. Schoen, Nadia Heninger, William Clarkson, William Paul, Joseph A. Calandrino, Ariel J. Feldman, Jacob Appelbaum, Edward W. Felten, "Lest We Remember: Cold Boot Attacks on Encryption Keys", 17th USENIX Security Symposium, 2008. Read in full from usenix.org: https://www.usenix.org/legacy/event/sec08/tech/full_papers/halderman/halderman.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. Product names (BitLocker, FileVault, TrueCrypt, Mac) appear as plain text only; no logos.

## QA results (v1)
- Pre-render checks (render.py): PASS after the renderer caught two problems: the first cut ran 90.1 s (script trimmed to 79.9 s) and one caption chunk was too wide ("researchers unlocked BitLocker" reworded to "a research team unlocked"). Safe zone, captions fit, no flicker, no empty screens, hook word "off" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 79.9 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 3.1 LU, true peak −2.7 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders, plus spot frames of a third. Fixed: the "copy memory" label spilled past its box (wider boxes); the "chilled" label sat on the red curve and the spray can crowded the "room temp" label (label moved right, can replaced by a small snowflake).
- Remaining minor points: the "memory is erased" sign shows on the empty diagram screen for ~0.25 s as it rises (same as earlier videos); 54–80 s is signs over the rooftop scene.

## YouTube metadata
- **Title:** Switched Off, Not Erased: The Cold Boot Attack ❄️
- **Description:**
  Turning a laptop off doesn't wipe its memory instantly, and chilled chips kept their data for minutes. ❄️

  Cold boot attacks (USENIX Security 2008): each bit in RAM is a tiny bucket of charge that leaks and gets topped up every few milliseconds. Cut the power and it doesn't vanish at once; it fades over seconds, and chilling the chips with an upside-down air duster (about −50 °C) left under 1% faded after 10 minutes. Your disk's encryption key sits in memory while the laptop is on, asleep or locked, and extra copies of the key let researchers rebuild it even with a tenth of the bits wrong. In 2008 they unlocked BitLocker, FileVault and TrueCrypt disks this way. Defences: shut down fully instead of sleeping, ask for a password at startup, and encrypt memory during sleep.

  📄 Source
  • Halderman, Schoen, Heninger, Clarkson, Paul, Calandrino, Feldman, Appelbaum, Felten, "Lest We Remember: Cold Boot Attacks on Encryption Keys", USENIX Security 2008

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #encryption #infosec #hardware #shorts
- **Tags:** cybersecurity, cold boot attack, RAM, DRAM remanence, disk encryption, BitLocker, FileVault, encryption key, laptop security, USENIX Security, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
