# GoFetch (Apple M-series data memory-dependent prefetcher): v1 (for owner review)

## Mechanism summary (every scene must match this)
Prefetchers are hardware helpers that load data into the processor's cache
before a program asks for it. Classical prefetchers only look at which
addresses a program accesses; a data memory-dependent prefetcher (DMP) also
looks at the contents of memory. The GoFetch paper shows that Apple's
M-series DMP activates on behalf of potentially any program and tries to
fetch any data brought into the cache that resembles a pointer (a memory
address), even if the program never uses it as one. Constant-time
cryptography relies on one rule: a secret must never decide which memory is
accessed, so that cache-timing spies learn nothing. The DMP breaks that
assumption. The attack: an unprivileged attacker process on the same machine
(no shared memory with the victim) sends chosen inputs to the victim's crypto
code, crafted so that an intermediate value mixing input and secret looks
like a pointer if and only if a guess about the secret is right. The attacker
watches the cache (Prime+Probe timing) to see whether the DMP fetched it, and
repeats until the key is recovered. End-to-end key extraction was shown on
Go's RSA-2048 (49 minutes on average), OpenSSL Diffie-Hellman-2048 (about
2.3 hours) and the post-quantum CRYSTALS-Kyber-512 and CRYSTALS-Dilithium-2
(plus hours of offline work). Experiments were on M1; DMPs also exist on
M2/M3 (and a more restricted one on Intel 13th gen). Countermeasures:
disabling the DMP is likely not possible on M1/M2; on M3, setting the DIT bit
disables the DMP behaviour; other options are running crypto on the
efficiency (Icestorm) cores, which have no DMP, or masking ("blinding")
secrets in the crypto code. Disclosure: Apple (investigating), OpenSSL (local
side channels outside its threat model), Go (low severity), CRYSTALS team.
Published at USENIX Security 2024.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Apple's M1 chip has a helper so eager to save time... it handed researchers secret encryption keys. | [1] Abstract "the first end-to-end attacks on security-critical software using the Apple m-series DMP"; "end-to-end key extraction on popular constant-time implementations"; §3 M1 Mac Mini experiments; §2 prefetchers "hide memory access latency" (helper = analogy for the DMP) |
| 2 | Rio | A helper? Inside the chip? | — |
| 3 | Mina | Your processor keeps a small, fast shelf of data. A prefetcher is a helper that fills that shelf before you even ask. | [1] §2 "Modern processors use a hierarchy of caches to reduce memory access latency"; "Prefetchers... work by pre-loading data into the cache before it is requested by the core" (shelf = analogy for the cache) |
| 4 | Mina | Apple's goes further. Anything in your data that looks like a memory address, it fetches. Even if your program never asked. | [1] §2 "DMPs also take into account the contents of data memory directly to determine what to prefetch"; §1.1 "the DMP activates on behalf of potentially any program, and attempts to dereference any data brought into cache that resembles a pointer"; Fig. 1 "architectural/program-level dereferences are unnecessary" |
| 5 | Rio | So what? It's just being helpful. | — |
| 6 | Mina | Encryption code has one rule: a secret must never decide what memory gets touched. That's constant-time code. It stops spying apps from reading secrets off memory timing. | [1] Abstract "do not pass secrets as addresses"; §5 constant-time principle "A secret should not determine which instructions to execute, which memory to access..."; §2 cache side-channel attacks infer secrets from the victim's secret-dependent cache accesses, "mitigated through constant-time programming practices" |
| 7 | Mina | Here's the twist. The helper breaks that rule for you. It turns data into addresses... by itself. | [1] §1 DMP "will attempt to prefetch addresses found in the contents of program memory... even if that memory is never passed as an address"; Abstract DMPs "turn program data into addresses directly from within the memory system" |
| 8 | Rio | But a secret key doesn't look like an address. | — |
| 9 | Mina | Not on its own. So the attacker sends chosen input. Mixed with the secret, it looks like an address... only if their guess about the secret is right. | [1] §1.1 "an attacker can craft program inputs so that when those inputs mix with cryptographic secrets, the resulting intermediate state can be engineered to look like a pointer if and only if the secret satisfies an attacker-chosen predicate"; §6.2 "if an attacker crafts a malicious public key and correctly guesses the target window of the secret key" |
| 10 | Mina | Right guess? The helper fetches, and the attacker's app sees the shelf change. Wrong guess? Nothing. Repeat, until the whole key is out. | [1] §1.1 "infer partial (or even complete) information about s by observing whether the DMP is able to dereference y"; §5–6 Prime+Probe latency differs when the DMP activates; §6.2 "exploit DMP activations to adaptively extract the DH secret key" |
| 11 | Rio | So the attacker needs special access? | — |
| 12 | Mina | Just an ordinary app on the same Mac. No admin rights needed. | [1] §3 "the victim and attacker have two different processes co-located on the same machine"; "the attacker runs unprivileged code"; "the attacker and the victim do not share memory" |
| 13 | Mina | It's called GoFetch. In the lab, it pulled full keys from OpenSSL, Go, and post-quantum encryption. One RSA key took under an hour. | [1] title; Abstract key extraction on "OpenSSL Diffie-Hellman Key Exchange, Go RSA decryption" and "post-quantum cryptography (CRYSTALS-Kyber and CRYSTALS-Dilithium)"; §6.1 Go RSA-2048 "The end-to-end attack takes 49 minutes on average"; Table 1 (RSA-2048: 5 + 18 + 26 min online, ~0 offline) |
| 14 | Mina | The M2 and M3 have the same helper, and you can't patch a chip. The M3 has a setting that switches it off for crypto. On older chips, crypto code must mask its secrets. | [1] §9 "DMPs also exist on the Apple M2/M3"; §8 disabling the DMP "is likely not possible on M1 and M2 CPUs"; footnote 22 "setting the data independent timing (DIT) bit disables the DMP behavior on M3, which is not the case with M1 and M2"; §8 Blinding "add/remove masks to sensitive values" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Prefetcher** = "a helper that fetches data before you ask"; **Constant-time code** = "crypto where secrets never pick memory".
Illustrations (not from the source): the shelf, the data pills ("42", "0x16F3A9C0", "hi"), the INPUT + SECRET → MIXED RESULT diagram, and the key icon. "DIT" is named only in the description; the voice says "a setting".

## What I left out, and why
- "Cache", "pointer", "DMP", "Prime+Probe" and "eviction sets" as terms: the two-term limit. The cache is "a small, fast shelf"; a pointer is "a memory address".
- The exact attack inputs and the swap/window maths: advertiser-friendly rule (no step-by-step attacks) and too technical.
- Running crypto on efficiency (Icestorm) cores as a defence: the paper only says the M1's Icestorm cores lack the DMP; the video mentions masking as the older-chip defence instead. Both are in the description.
- Intel 13th gen (Raptor Lake) also has a DMP with "more restrictive activation criteria": left out to keep the story on Apple; mentioned in the description.
- The DH (≈2.3 h), Kyber and Dilithium timings (Kyber and Dilithium also need ~5 h offline): only the fastest, RSA (49 min average), is quoted.
- Vendor responses (Apple investigating; OpenSSL said local side channels are outside its threat model; Go called it low severity): not covered in the voice. Apple's own developer guidance on DIT was not fetched; the M3/DIT claim comes from the paper's footnote only.
- No claim of real-world attacks; the voice says "in the lab" and "handed researchers".

## Sources
1. Boru Chen, Yingchen Wang, Pradyumna Shome, Christopher W. Fletcher, David Kohlbrenner, Riccardo Paccagnella, Daniel Genkin, "GoFetch: Breaking Constant-Time Cryptographic Implementations Using Data Memory-Dependent Prefetchers", 33rd USENIX Security Symposium (2024). https://www.usenix.org/conference/usenixsecurity24/presentation/chen-boru · PDF https://www.usenix.org/system/files/usenixsecurity24-chen-boru.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No Apple logos or product images are used; Apple and M1/M2/M3 are named only as text.

## QA results (v1)
- Pre-render checks (render.py): PASS (after the renderer caught a 90.8 s first draft; trimmed to 82.5 s). Safe zone, captions fit, no flicker, no empty screens, hook word "helper" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 82.5 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.4 LU, peak −3.0 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py).
- Reviewed one frame per second over 2 full renders. Fixed: (1) length (90.8 → 82.5 s); (2) shelf labels overflowing their pills; (3) the "golden rule" screen sat half-empty for ~3 s; it's now two boxes and the "spy learns nothing" panel arrives with the term; (4) the key icon touching its label.
- Remaining minor points: ~2–3 s of empty space at the bottom of the "trick" and "watching the shelf" screens before the next row is spoken; the question sign from the line before stays visible for ~0.25 s as a diagram screen fades in (same as earlier videos).

## YouTube metadata
- **Title:** This Mac Chip Feature Can Leak Secret Keys 🔑
- **Description:**
  Apple's M-series chips have a helper so eager to save time that researchers used it to pull secret encryption keys. 🔑

  GoFetch (USENIX Security 2024): the M1's data memory-dependent prefetcher fetches anything in memory that looks like an address, even if the program never asked. That breaks the golden rule of constant-time crypto (secrets must never decide what memory is touched). An ordinary app on the same Mac, with no admin rights, sends chosen inputs so that the mixed value looks like an address only when its guess about the secret is right, then times the cache to see if the prefetcher fetched it. In the lab: full keys from OpenSSL Diffie-Hellman, Go RSA (about 49 minutes on average) and post-quantum Kyber and Dilithium. M2 and M3 have the same kind of prefetcher (and Intel's 13th gen a more limited one). On M3, crypto code can set the DIT bit to switch it off; on older chips the defences are masking secrets or running crypto on the efficiency cores.

  📄 Source
  • Chen, Wang, Shome, Fletcher, Kohlbrenner, Paccagnella, Genkin, "GoFetch: Breaking Constant-Time Cryptographic Implementations Using Data Memory-Dependent Prefetchers", USENIX Security 2024

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #apple #infosec #cryptography #shorts
- **Tags:** cybersecurity, GoFetch, Apple M1, Apple silicon, prefetcher, side channel, constant-time, cryptography, encryption keys, post-quantum, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
