# AI recommends software that doesn't exist (package hallucination): v1 (for owner review)

## Mechanism summary (every scene must match this)
Programmers build software from ready-made packages kept in public libraries
such as PyPI (Python) and npm (JavaScript), where anyone can upload. AI models
that write code sometimes name a package that doesn't exist: a package
hallucination. An attacker can look for such names, publish a malicious package
under one of them, and wait: later users who trust the AI's code install it.
Spracklen et al. (USENIX Security 2025) tested 16 code-writing models with
576,000 code samples. Of 2.23 million suggested packages, 19.7% didn't exist
(205,474 different made-up names): 5.2% for commercial models, 21.7% for
open-source ones. It isn't just random error: when 500 prompts that had caused
a made-up name were repeated 10 times each, 43% of those names came back all 10
times (39% never did). Earlier work cited in the paper published a hallucinated
package and showed that it was actively downloaded and became part of the
dependency chains of other packages and code. Checking that a name exists isn't
enough, because the attacker may already have registered it.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | AI recommends software that doesn't exist... and a stranger can make it real. | [1] §1 "recommends or contains a reference to a package that does not actually exist. An adversary can exploit package hallucinations ... by publishing a package ... with the same name" |
| 2 | Rio | Wait. How do you make a fake thing real? | — |
| 3 | Mina | Say an AI writes you a recipe, with a flour brand it made up. You go to the shop... and it isn't on the shelf. | Analogy (mine) for Fig. 1, "Package not found" |
| 4 | Rio | Annoying. But harmless? | — |
| 5 | Mina | Until a crook prints that exact name on a bag, and puts it on the shelf. Your recipe says buy it. So you do. | Analogy (mine) for Fig. 1, "Publishes Package X with malicious code" → "Package X installed" |
| 6 | Mina | Coding works the same way. Programmers build apps from ready-made parts called packages. And anyone can upload one to the public library. | [1] §2.1 "The open nature of these repositories, where anyone can upload new code packages/libraries" |
| 7 | Mina | When AI writes code, it sometimes invents a package name. That's called a hallucination. | [1] §1, definition of package hallucination |
| 8 | Rio | Sometimes? How often are we talking? | — |
| 9 | Mina | Researchers tested sixteen AI models, and checked over two million suggestions. Almost one in five didn't exist. | [1] §5.1 "2.23 million packages ... of which 440,445 (19.7%) were determined to be hallucinations"; "16 models tested" |
| 10 | Mina | And here's the twist. It isn't random. They asked the same questions ten more times. Forty-three percent of the fake names came back every single time. | [1] §5.3 "43% of hallucinated packages were repeated in all 10 queries"; "not simply random errors, but a repeatable phenomenon" |
| 11 | Rio | So a crook just waits for the name? | [1] §5.3 "a persistent hallucination is more valuable for malicious actors" |
| 12 | Mina | Exactly. And it's been tried. A security researcher uploaded a package under a name AI had made up. People downloaded it, and it ended up inside other projects. | [1] §3, citing B. Lanyado: "publishing a hallucinated package to an open source repository and demonstrating that the package is actively downloaded and was incorporated into the dependency chains of other packages/code" |
| 13 | Mina | So don't just check that it exists. The crook may have got there first. Check who made it, and stick to well-known packages. | [1] §1 "the mere presence of a package ... does not confirm its credibility"; §6.1 "an attacker could immediately publish a hallucinated package"; a curated known-good list based on popularity "would be a more effective method". "Check who made it" is my plain advice |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **package** = "ready-made parts that programmers build apps from"; **hallucination** = "when an AI confidently makes something up".
On-screen numbers: 16 AI models; 2.23 million suggestions; 19.7%; open-source AIs 21.7%, commercial AIs 5.2%; 500 questions, 10 more times each; 43%; "millions of packages" (npm 5.1 million, §4.2). Invented for illustration: "Zorbly" flour, "charts", "dates", "made-up-name".

## What I left out, and why
- Which model did best or worst: the models are from early 2024 or before, so a ranking would be out of date and unfair.
- The other side of the twist: 39% of made-up names never came back. The voice says 43%, not "most"; the 39% is in the description. This repeat test used four of the models, on Python only.
- The real hallucinated name used in the earlier test, and any real made-up names: the authors withhold their list so it can't be misused.
- The word "slopsquatting": not used in the source, and a third term.
- Lab fixes (retrieval, self-checks, fine-tuning): too technical for this audience.
- No criminal use is claimed: the source describes a researcher's test, not an attack.

## Sources
1. Joseph Spracklen, Raveen Wijewickrama, A H M Nazmus Sakib, Anindya Maiti, Bimal Viswanath, Murtuza Jadliwala, "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", 34th USENIX Security Symposium, 2025. Main text read from https://arxiv.org/abs/2406.10279; official copy: https://www.usenix.org/system/files/usenixsecurity25-spracklen.pdf
2. The upload test (line 12) is described as reported in [1]; the original write-up (Bar Lanyado, "Diving Deeper into AI Package Hallucinations", vulcan.io) was blocked from this session, so nothing beyond [1]'s wording is claimed.

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images; no AI product is named.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("software") within 1.5 s, end tail 1.4 s or less, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 70.5 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −1.6 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, plus full-size spot frames. Fixed: chart labels ran into the bars and then touched the panel edge; "?" was hard to read on the package cubes; a half-empty screen in the "tried" scene; "installed" changed to "downloaded" to match the source; tight cover badge.
- Remaining minor points: question signs show ~0.3 s while the diagram screen rises (14–15 s), same as earlier videos; the last ~10 s is signs over the rooftop scene.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** AI Keeps Inventing Fake Software. Hackers Can Make It Real 🤖
- **Description:**
  AI coding tools sometimes recommend software that doesn't exist. The scary part: a stranger can claim that name and make it real. 🤖

  Programmers build apps from ready-made packages in public libraries where anyone can upload. Researchers tested 16 AI models from early 2024 or before and checked 2.23 million package suggestions: 19.7% didn't exist (5.2% for commercial models, 21.7% for open-source ones). And it isn't random: when they repeated 500 of those questions 10 times each, 43% of the made-up names came back every time (39% never did). So an attacker could register a predictable fake name and wait. In an earlier test, a security researcher published a package under an AI-invented name; it was downloaded and ended up in other projects. Before you install something an AI suggests, don't just check that it exists: check who made it, and prefer well-known packages.

  📄 Source
  • Spracklen, Wijewickrama, Sakib, Maiti, Viswanath, Jadliwala, "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs" (USENIX Security 2025): https://arxiv.org/abs/2406.10279

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #ai #coding #programming #shorts
- **Tags:** cybersecurity, AI hallucination, package hallucination, AI coding, supply chain attack, npm, PyPI, vibe coding, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
