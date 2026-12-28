# Scientists hid a hack inside real DNA: v1 (for owner review)

## Mechanism summary (every scene must match this)
Ney et al. (University of Washington, USENIX Security 2017) wrote a computer exploit as DNA
letters, two bits per letter (A=00, C=01, G=10, T=11), and had the DNA made to order. A
sequencer read it into a text file. A DNA-processing program kept each piece in a buffer of
fixed size; this piece was too long, overflowed it, and gave the team remote control of the
computer. The team had planted that bug in their own copy of the program and switched off
common protections. They then found similar bugs in 3 of 13 real DNA programs and crashed
them with crafted input. Because samples share a sequencing run, 37 copies of the exploit
sequence also showed up in another team's data.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Scientists hid a hack inside real DNA... and it took over a computer. | [1] Abstract, §3 |
| 2 | Rio | DNA? Like, the stuff in my body? | — |
| 3 | Mina | Same stuff, but made to order in a lab. Think of DNA as a long message, written with just four letters. A, C, G, and T. | [1] §2.1, §2.4 |
| 4 | Mina | Computers write in ones and zeros. So give each letter two digits. A is zero zero. Now you can spell computer code in DNA. | [1] §3.1 "A as 00, C as 01, G as 10, and T as 11" |
| 5 | Rio | But how does it get out of the tube? | — |
| 6 | Mina | A machine reads it. It's called a DNA sequencer, and it turns the strand into a plain text file. Then normal software opens that file. | [1] §2.2 (FASTQ), §2.3 |
| 7 | Mina | And that's the weak spot. The software kept a small box for each piece of DNA. This piece was too long. The extra letters spilled over, and the computer obeyed them. That's a buffer overflow. | [1] §3.1, §3.2 |
| 8 | Rio | So a drop of DNA hacked a computer? | — |
| 9 | Mina | Yes. The University of Washington team got remote control. And ordering the DNA? Eighty-nine dollars. | [1] §3.2 "arbitrary remote code execution"; "$89 USD" for up to 500 base pairs |
| 10 | Mina | Now the twist. They gave themselves a head start. They planted that bug on purpose, and switched off the computer's usual protections. | [1] §3.1 "inserted a vulnerability"; "disabled stack canaries and ASLR" |
| 11 | Rio | So it was all fake? | — |
| 12 | Mina | The hack was real. The target was a test. But then they checked thirteen real DNA programs... and three had the same kind of bug. | [1] §6 "buffer overflow vulnerabilities in three of the NGS programs" |
| 13 | Mina | And something else happened. Labs often read many samples at once. Afterwards, thirty-seven copies of their hack turned up in another team's results. | [1] §5 "found 37 times in the target FASTQ file" |
| 14 | Mina | The lesson? Software should check everything it reads. Even if it came from a test tube. | [1] §7.3 (input sanitisation, bounds checking) |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **DNA sequencer** = "a machine that reads DNA letter by letter"; **buffer overflow** = "data spills past its box and gets obeyed".
On-screen figures: 176 letters (§3.2), 8 samples in one run (§5, the exploit plus seven others), 1.5 million sequences in the other team's sample (§5). The "s" = CTAT example is worked out from the paper's own code table.

## What I left out, and why
- **The working exploit:** no commands, addresses or full sequence. The short letter rows on screen are fragments for looks and do nothing.
- **The names of the three programs:** the paper is from 2017 and I didn't check whether each one is fixed. The video says the authors were told, which the paper confirms.
- **It worked on one of four data files,** and about 37% of the reads carried a usable copy: true, but too detailed for a Short. It's in the description.
- **"A saliva sample could hack a testing company":** the paper only discusses this as a hard, untested idea, so it would mislead.

## Sources
1. Peter Ney, Karl Koscher, Lee Organick, Luis Ceze, Tadayoshi Kohno (University of Washington), "Computer Security, Privacy, and DNA Sequencing: Compromising Computers with Synthesized DNA, Privacy Leaks, and More", USENIX Security 2017. Read from https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-ney.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("hack") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 79.1 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, peak −1.6 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed after the preview: the buffer-overflow card appeared at the start of the line and hid the two steps before it; an unsourced "nothing was harmed" note was replaced; one line was shortened.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Scientists Hid a Hack Inside Real DNA 🧬
- **Description:**
  A computer was taken over by a strand of DNA. Here's how, and why it isn't as scary as it sounds. 🧬

  In 2017, University of Washington researchers spelled a computer attack in DNA letters, had the DNA made to order, and read it back with a DNA sequencer. The software reading it was their own test copy, with a bug they added and protections switched off, and it worked on one of four data files. But they also found the same kind of bug in 3 of 13 real DNA programs, and told the authors. No real lab was attacked.

  📄 Source
  • Ney et al., "Computer Security, Privacy, and DNA Sequencing" (USENIX Security 2017): https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/ney

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #dna #science #hacking #shorts
- **Tags:** cybersecurity, DNA, DNA hacking, DNA sequencing, buffer overflow, biohacking, science facts, University of Washington, USENIX Security, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
