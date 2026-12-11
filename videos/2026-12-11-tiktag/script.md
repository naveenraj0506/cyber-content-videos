# TikTag (speculative leakage of ARM Memory Tagging Extension tags): v1 (for owner review)

## Mechanism summary (every scene must match this)
ARM's Memory Tagging Extension (MTE), a hardware feature since ARMv8.5-A
and first adopted by the Google Pixel 8 in October 2023, gives every 16
bytes of memory a 4-bit tag (16 possible values) and stores a tag in the
unused upper bits of every pointer. On each memory access the CPU compares
the two; a mismatch raises a tag check fault. With random tagging (used by
Android's Scudo allocator, Chrome's PartitionAlloc and Linux's hardware
tag-based KASAN), an attacker exploiting a memory-corruption bug has to
guess the tag; a wrong guess (up to 15 times in 16) crashes the process and
alerts defenders. Speculative execution: the CPU runs ahead on a predicted
branch and discards the results if the prediction was wrong. TikTag gadgets
make a tag check happen inside speculative execution. A speculative tag
mismatch is not raised as an exception, but a match and a mismatch leave a
different cache state (on a match, test data is loaded into the cache),
which the attacker measures by timing. So the attacker learns the tag
without a crash and then exploits the bug with the right tag. On Pixel 8
devices, TikTag gadgets leaked an MTE tag with over 95% success in under 4
seconds, and the researchers bypassed MTE-based protections in Google
Chrome (with MTE random tagging switched on in PartitionAlloc, which is not
the default) and in the Linux kernel. Google Project Zero had earlier
reported that it could not find speculative tag leakage. Disclosure: ARM
acknowledged the issue and published a notice (Dec 2023); the Chrome team
decided not to fix it (the V8 sandbox is not meant to protect memory
confidentiality, and Chrome's MTE defence is off by default); the Android
Security Team acknowledged a hardware flaw of the Pixel 8, decided to
address it in Android's MTE-based defence and paid a bounty. Mitigations:
speculation barriers (or instruction padding) at the risky spots in
software, and hardware changes.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A new memory lock on Google's Pixel 8... researchers leaked its secret in under four seconds. | [1] §1 MTE "first adoption with the Pixel 8 device in October 2023"; Abstract "TikTag gadgets can successfully leak an MTE tag with a success rate higher than 95% in less than 4 seconds"; §7 "All experiments were conducted on the Google Pixel 8 devices" (lock = analogy for MTE, secret = the tag) |
| 2 | Rio | Four seconds? What kind of lock? | — |
| 3 | Mina | Picture a hotel. Every room has a coloured lock, and every key card has a coloured tag. Sixteen colours. Match, the door opens. No match... alarm. | [1] §2.1 "MTE assigns a 4-bit tag for each 16 bytes of memory and stores the tag in the unused upper bits of a pointer... If the tags match, access is permitted; otherwise, the CPU raises a tag check fault" (rooms = memory, key cards = pointers, 4 bits = 16 colours) |
| 4 | Mina | In a chip, that's memory tagging. A hacker abusing a memory bug has to guess the colour. Fifteen times out of sixteen... alarm, and the program crashes. | [1] §1 random tags make it "difficult for the attacker to correctly guess the tag"; §2.1 random tagging "maximum detection rate of 15/16 (i.e., 1/16 chance of tag collision)", "requiring them to guess the tag"; §3 "triggering the vulnerabilities imposes a high probability of crashing the target process with a tag check fault, which notifies the system administrator of the attack" |
| 5 | Rio | So they just keep guessing? | — |
| 6 | Mina | Every wrong guess is a crash, and a warning to defenders. Unless... you could guess without the alarm. | [1] §3 (as above); §4 "If the attacker can learn the tag of a specific memory address, it can be used to bypass MTE—e.g., exploiting memory corruption only when the tag match is expected" |
| 7 | Mina | Here's the twist. Modern chips work ahead. They guess what comes next, run it early, and throw the work away if they guessed wrong. That's speculative execution. | [1] §2.2 speculative execution attacks "exploit the CPU's speculative behaviors"; §4.1 template: a branch (BR) is mispredicted and the following code runs speculatively; results of wrong speculation are discarded (standard CPU behaviour, as described in §2.2) |
| 8 | Mina | In that practice run, a wrong colour sets off no alarm. But a right colour leaves a footprint: data lands in the chip's fast memory. Time it... and you know the colour. | [1] §4.1 "Since tag mismatch during speculative execution is not raised as an exception, such an attempt is not detected"; Fig. 1 "Tag Match → Cache Fill test_ptr", "Tag Mismatch → No Cache Fill"; §2.2 attacker infers values "by observing the cache state (e.g., cache hit/miss based on access latency)"; §1 "tag checks indeed generate the cache state difference in speculative execution" (fast memory = cache) |
| 9 | Rio | So the alarm never rings? | — |
| 10 | Mina | Never. The attacker learns the colour first, then uses the bug with the right one. | [1] §4 "exploiting memory corruption only when the tag match is expected"; §6.1.3 the exploit "does not raise a tag check fault utilizing the leaked" tag |
| 11 | Mina | It's called TikTag. On a Pixel 8, it leaked a tag over 95% of the time, in under four seconds. In the lab, it beat this protection in Chrome and the Linux kernel. | [1] title; Abstract "bypass MTE-based mitigations in real-world systems, Google Chrome and the Linux kernel", ">95% in less than 4 seconds"; §7 Pixel 8; §7.1 Chromium tag leakage "successful in 95% of 100 runs, with an average elapsed time of 2.54 seconds"; §6.1.1 threat model assumes "the renderer process enables random MTE tagging in PartitionAlloc" (on screen: "protection on") |
| 12 | Mina | Google's own Project Zero had looked for this leak... and found nothing. | [1] §1 "Project Zero at Google reported that they were not able to find speculative tag leakage from the MTE mechanisms" |
| 13 | Mina | Arm confirmed the issue, and Android's team said it would fix its defence. The fix: barriers that stop the chip running ahead at the risky spots. | [1] §1 "ARM acknowledged and publicly disclosed the issue in December 2023"; "Android Security Team acknowledged the issue as a hardware flaw of Pixel 8, decided to address the issue in Android's MTE-based defense"; §5, §6.1.4, §6.2.4 "Speculation barrier" mitigations |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Memory tagging** = "the chip colour-codes memory and its keys"; **Speculative execution** = "runs ahead on a guess, then discards it".
Illustrations (not from the source): the hotel, doors, key cards, the 16-colour palette, the "NOW → step 2 → step 3" picture and the footprint panel. "Memory tagging" stands for ARM's Memory Tagging Extension (MTE), named in the description.

## What I left out, and why
- "MTE", "cache", "pointer", "branch prediction", "store-to-load forwarding" and the two gadget variants (TikTag-v1, v2): the two-term limit. The cache is "the chip's fast memory"; a pointer is "a key card".
- Gadget code and exploit steps: advertiser-friendly rule (no step-by-step attacks on real systems) and too technical.
- The attacker still needs a real memory-corruption bug: implied by "a hacker abusing a memory bug" and "uses the bug"; TikTag removes MTE's protection, it isn't a bug on its own.
- Chrome's MTE defence is off by default, and the Chrome team decided not to fix the V8 issue: on screen "Chrome (protection on)" and in the description. The kernel experiment used an Android 14 kernel and some gadget code adjustments (paper Fig. 10); the voice says only "in the lab".
- Exact times for the full Chrome and kernel exploits (e.g. ~16–22 s in Chromium, ~7 s in the kernel): only the headline tag-leak figure is used.
- StickyTags (independent prior work that found one TikTag-v1 example): not needed for the story; noted here for accuracy.
- ARM's own notice ("Speculative oracles on memory tagging", developer.arm.com/documentation/109544) was not fetched; ARM's acknowledgement is cited via the paper.
- No claim of attacks in the wild; the voice says "researchers" and "in the lab".

## Sources
1. Juhee Kim, Jinbum Park, Sihyeon Roh, Jaeyoung Chung, Youngjoo Lee, Taesoo Kim, Byoungyoung Lee, "TikTag: Breaking ARM's Memory Tagging Extension with Speculative Execution", arXiv 2406.08719 (2024). https://arxiv.org/abs/2406.08719 · PDF https://arxiv.org/pdf/2406.08719 (v1, read in full)
2. ARM, "Speculative oracles on memory tagging" (cited by [1] as ref. 34). https://developer.arm.com/documentation/109544/latest (not fetched)

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No Google, Pixel, Chrome or Arm logos or product images are used; they are named only as text.

## QA results (v2)
- Pre-render checks (render.py): PASS on both renders. Safe zone, captions fit, no flicker, no empty screens, hook word "lock" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 79.4 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.6 LU, true peak −3.0 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py).
- Reviewed one frame per second over 2 full renders, plus full-size checks. Fixed in v1 → v2: (1) the cover badge text overflowed its red box (now "TIKTAG · MEMORY TAGS"); (2) the "no match: ALARM" text crowded its cross; (3) the hotel screen sat half-empty for ~3 s (the 16-colour palette now shows from the start); (4) "a hacker with a memory bug must guess" nearly touched its box (now "a hacker must guess the colour"); (5) a big cross hid the "step 2 / step 3" labels (now a strike-through line).
- Remaining minor points: ~2 s of empty lower half on the "footprint" and "twist" screens before the next row is spoken; the previous question sign shows faintly for ~0.25 s as a diagram screen fades in (same as earlier videos).

## YouTube metadata
- **Title:** The Pixel 8's New Memory Lock Leaked in Under 4 Seconds 🔐
- **Description:**
  A brand-new memory lock, and researchers leaked its secret in under 4 seconds. 🔐

  TikTag (Kim et al., 2024): ARM's Memory Tagging Extension (MTE), first adopted by the Google Pixel 8, gives every piece of memory one of 16 "colours" (a 4-bit tag) and puts a matching colour on every pointer. Mismatch, and the program crashes, so a hacker abusing a memory bug has to guess, and fails up to 15 times in 16. TikTag uses speculative execution, the chip's habit of running ahead on a guess and throwing the work away: during that practice run, a wrong tag raises no alarm, but a right one leaves a trace in the cache that can be timed. On Pixel 8 devices, a tag leaked with over 95% success in under 4 seconds, and the researchers bypassed MTE-based protections in Chrome (with its MTE defence switched on, which is not the default) and the Linux kernel. Google's Project Zero had earlier looked for this kind of leak and not found it. ARM acknowledged the issue; Android's security team called it a Pixel 8 hardware flaw and said it would address it in Android's MTE defence. The fix in software: speculation barriers at the risky spots.

  📄 Sources
  • Kim, Park, Roh, Chung, Lee, Kim, Lee, "TikTag: Breaking ARM's Memory Tagging Extension with Speculative Execution", arXiv 2406.08719 (2024)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #android #infosec #hardware #shorts
- **Tags:** cybersecurity, TikTag, ARM MTE, memory tagging, speculative execution, side channel, Pixel 8, Android security, Chrome, Linux kernel, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
