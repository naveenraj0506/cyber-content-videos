# Trojan Source (invisible direction marks in source code): v1 (for owner review)

## Mechanism summary (every scene must match this)
To mix left-to-right scripts (English) with right-to-left scripts (Hebrew,
Arabic), Unicode has invisible "Bidi" control characters that change the order
in which characters are displayed. Editors and code viewers apply them, but
compilers and interpreters don't process them before parsing: they read the
characters in their logical (stored) order. Because compilers accept almost
any character inside comments and string literals, an attacker can put these
marks there and reorder what a human reviewer sees, so that real code appears
to be a comment, a comment appears to be code, or text appears to sit outside
a string (the paper's "early return", "commenting-out" and "stretched string"
techniques). In the paper's Python demo the code appears to subtract 50 from
Alice's balance of 100, but a `return` hidden in a docstring runs first, so
her balance stays 100. Working examples in C, C++, C#, JavaScript, Java, Rust,
Go, Python, SQL, Bash, Assembly and Solidity; the marks survive copy and
paste. The authors contacted 19 companies under a 99-day embargo;
CVE-2021-42574 tracks the attack. Afterwards GitHub added a warning banner,
GCC added a default-on warning (-Wbidi-chars), Rust added lints that throw
errors, VS Code visualises the characters; the Java team called it an issue
for code editors. Defences: compiler warnings/errors, build pipelines that
fail on these characters, editors/repositories that show them; cursor jumps
on a line can give them away.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | This code looks safe to every human who reads it. But the computer runs something else. | [1] Abstract "source code is maliciously encoded so that it appears different to a compiler and to the human eye"; "vulnerabilities that cannot be perceived directly by human code reviewers" |
| 2 | Rio | Same file? How can it say two different things? | — |
| 3 | Mina | Some languages, like Arabic and Hebrew, are written right to left. To mix them with English, text can carry invisible marks that flip the order of the next part. | [1] §3.1 "support for both left-to-right languages such as English ... and right-to-left languages such as Hebrew and Arabic"; "Bidi control characters are invisible characters that enable switching the display ordering of groups of characters"; example "RLI a b c PDI" displayed as "c b a" |
| 4 | Mina | Here's the twist. Your screen obeys those marks. But the compiler, the program that turns code into an app, ignores them. It reads the letters in their real order. | [1] §3.3 "compilers and interpreters do not typically process formatting control characters, including Bidi control characters, prior to parsing source code ... a targeted gap between the visually-rendered source code as seen by a human eye, and the raw bytes"; §2.1 compilers "translate high-level programming languages into lower-level representations" |
| 5 | Rio | Wait. So the screen and the compiler see different code? | — |
| 6 | Mina | Exactly. Hide the marks inside a comment, a note the compiler skips. Now real code can look like a comment, and a comment can look like code. | [1] §3.4 "Comments – Most programming languages allow comments within which all text (including control characters) is ignored by compilers"; "by placing Bidi control characters exclusively within comments and strings, we can smuggle them into source code"; §8 "enabling comments and strings to appear to be code and vice versa" |
| 7 | Mina | In the paper's demo, a program looks like it takes 50 from Alice's 100. But a hidden return quits early, and her balance never changes. | [1] §4.1 Figs 1–2 "one would expect the value of bank['alice'] to be 50 ... However, the value of bank['alice'] remains 100 ... the word return in the docstring is actually executed ... causing the function to return prematurely" |
| 8 | Rio | Does this work in real languages? | — |
| 9 | Mina | It's called Trojan Source. It worked in C, C++, Java, Python, Rust, Go and six more. And the marks survive copy and paste. | [1] title; Abstract "working examples ... in C, C++, C#, JavaScript, Java, Rust, Go, Python, SQL, Bash, Assembly, and Solidity" (12); §3.5 "Bidi control characters persist through the copy-and-paste functions on most modern browsers, editors, and operating systems" |
| 10 | Mina | Before going public, they warned 19 companies. Now GitHub shows a warning on such code, and GCC and Rust flag it. But Java's team called it a problem for code editors. | [1] §7.9 "We contacted nineteen independent companies ... 99-day embargoed disclosure period"; "CVE-2021-42574 for tracking the Bidi attack"; §7.10 "GitHub now shows a warning banner"; "Rust released a new set of lints ... that will throw errors"; "GCC released a new warning ... -Wbidi-chars, which is enabled by default"; "The Java team ... declared the Trojan source attack to be an issue for code editors rather than for the language" |
| 11 | Rio | So how do I protect my code? | — |
| 12 | Mina | Turn those warnings on, and make your build fail if a hidden direction mark shows up. And if your cursor jumps strangely across a line, look closer. | [1] §7.6 "Build pipelines ... can scan for the presence of Bidi control characters before initiating each build and break the build if such a character is found"; §7.3 "Bidi control characters will typically cause a cursor to jump positions on a line when using arrow keys" |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Compiler** = "the program that turns code into an app"; **Comment** = "a note for humans; the compiler skips it". The Bidi characters are called "invisible marks" / "direction marks" in plain words, not by their technical name.
Illustrations (not from the source): the "A B C → C B A" row (modelled on the paper's "RLI a b c PDI → c b a" example), the eye and chip icons, and the `/* note */ check_admin();` card, labelled on screen as a "simplified illustration" of the paper's commenting-out technique (Figs 3–4). The Alice 100 → 50 / still 100 cards follow the paper's Python demo.

## What I left out, and why
- The exact characters, code points (RLI, PDI, LRO...) and how to build the attack: advertiser-friendly rule (no step-by-step attacks) and the two-term limit.
- Homoglyph attacks (CVE-2021-42694, look-alike letters in function names): a second idea; would break the one-idea rule.
- Bug bounties (5 paid, average $2,246.40) and the vendors that dragged their feet: interesting but not needed for the mechanism.
- GitHub scan (7,444 commits of over 1 billion, 98.8% false positives; some Bidi obfuscation, two embargo recipients experimenting publicly; Rust found no exploitation on crates.io): there's no confirmed malicious Trojan Source attack in the wild in the paper, so the video makes no such claim.
- Solidity's partial pre-existing defence and C's "less elegant" early return: detail.
- "Supply chain" and "Solar Winds" framing: the term limit; the risk is shown as "code that passed review".

## Sources
1. Nicholas Boucher, Ross Anderson, "Trojan Source: Invisible Vulnerabilities", 32nd USENIX Security Symposium (2023). https://www.usenix.org/conference/usenixsecurity23/presentation/boucher · Read in full from arXiv: https://arxiv.org/abs/2111.00169 (v2, 8 Mar 2023).
2. CVE-2021-42574 (named in [1] §7.9). https://www.cve.org/CVERecord?id=CVE-2021-42574

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos; GitHub, GCC, Rust and Java are named only as text.

## QA results (v1)
- Pre-render checks (render.py): PASS on both renders. Safe zone, captions fit, no flicker, no empty screens, hook word "code" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 76.5 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.4 LU, peak −2.4 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed full size.
- Reviewed one frame per second over 2 renders. Fixed after the first: the hook headline ran edge to edge (smaller now), the chip's pins touched the "COMPILER" label, and the "100 → 50" numbers nearly touched their box.
- Remaining minor points: the "wait..." sign shows faintly for ~0.25 s as the diagram screen fades in (same as earlier videos); the "comment" screen is text-dense for ~4 s.

## YouTube metadata
- **Title:** This Code Looks Safe. The Computer Runs Something Else. 👁️
- **Description:**
  Every reviewer saw safe code. The computer ran something else. 👁️

  Trojan Source (Cambridge; USENIX Security 2023): to mix English with right-to-left languages like Arabic and Hebrew, text can carry invisible marks that flip the display order. Your screen obeys them, but the compiler ignores them and reads the characters in their real order. Hide those marks inside comments or strings and real code can look like a comment, and a comment can look like code. In the paper's demo, a program looks like it takes 50 from Alice's balance of 100, but a hidden "return" ends it early and she still has 100. It worked in 12 languages, including C, C++, Java, Python, Rust and Go, and the marks survive copy and paste. The researchers warned 19 companies before going public (CVE-2021-42574); GitHub now shows a warning banner, GCC warns by default and Rust flags it. Protect yourself: keep those warnings on, fail the build when a hidden direction mark appears, and look closer if your cursor jumps oddly across a line.

  📄 Sources
  • Boucher & Anderson, "Trojan Source: Invisible Vulnerabilities", USENIX Security 2023
  • CVE-2021-42574

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #programming #infosec #coding #shorts
- **Tags:** cybersecurity, Trojan Source, Unicode, bidi, invisible characters, code review, compiler, CVE-2021-42574, supply chain security, programming, secure coding, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
