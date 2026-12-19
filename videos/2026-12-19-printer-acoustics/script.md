# Acoustic side channel on printers (a printer's sound gives away what it prints): v1 (for owner review)

## Mechanism summary (every scene must match this)
A dot-matrix printer prints with a head of tiny needles (typically 24) that
strike an ink ribbon against the paper, so every letter is made of dots. The
more needles strike at once, the louder the sound, so printed words leave
characteristic sound patterns. Saarland University researchers (Backes et al.,
USENIX Security 2010) first printed a dictionary of about 1,400 words (the
1,000 most common plus the words of their test texts) on a printer of the same
model and stored each word's sound features. A microphone 10 cm from the
printer then recorded new text; the recording is split into words, each word
is matched to the closest stored sound, and a language model (which word
sequences are likely in English, e.g. "such as the" rather than "such of the")
fixes words that don't fit. Result: 67–72% of words on four test articles
(about 70% on average), and up to 95% when the language model was built from
texts on the same topic. Only words in the dictionary can be recognised, so it
doesn't work on passwords or PINs. Why it matters: a survey in Germany found
about 60% of doctors and 30% of banks used dot-matrix printers, and several
European countries require them by law for narcotics prescriptions. In a real
doctor's office at rush hour (with permission, a prescription for an
artificial patient), the attacker had only the sound of the target
prescription and found the right medication: a public directory of ~14,000
medications narrowed to 29 of the right length, then matched by sound.
Countermeasures (control test on a short text without the language model,
baseline 62%): the printer's foam-lined cover 24%, 2 m away 4%, outside a
closed door (4 m) 0%. Inkjet and laser printers showed no such leak in their
tests. History: the paper notes British spies listened to the acoustic
emanations of cipher machines in the Egyptian embassy in 1956.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your printer's noise can give away what it prints. Researchers proved it... with a doctor's prescription. | [1] abstract "recovers what a dot-matrix printer processing English text is printing based on a record of the sound it makes"; "in-field ... in a doctor's practice to recover the content of medical prescriptions" (the video names dot-matrix printers from line 3 on) |
| 2 | Rio | Wait. From the buzzing? | — |
| 3 | Mina | Some offices still use dot-matrix printers. Tiny needles hit an ink ribbon and stamp each letter out of dots. | [1] §1 "dot-matrix printers continue to play a surprisingly prominent role in businesses"; Fig. 2 "Print-head ... showing the two rows of needles"; "a typical setting of 24 needles at the printhead"; §1 "number of needles striking the ribbon" |
| 4 | Mina | The clue: more needles hitting at once means a louder sound. So each word leaves a sound pattern. | [1] §1.1 "the emitted sound becomes louder if more needles strike the paper at a given time"; Fig. 3 correlation; "characteristic sound features of these words are extracted" |
| 5 | Rio | So someone records it... then what? | — |
| 6 | Mina | In twenty ten, German researchers printed about fourteen hundred common words and recorded each one's sound. Then a microphone ten centimetres from the printer recorded new text, and a computer matched each sound to the closest word. | [1] Saarland University (Germany), USENIX Security 2010; §4.1 "dictionary containing 1,400 words ... the 1,000 most frequent words ... augmented with the words that appeared in our example texts"; §1.1 "access to a dot matrix printer of the same model"; abstract "microphone at a distance of 10cm"; §2 "compare ... the obtained target features with the trained features"; §3.2 "the best match" |
| 7 | Mina | Then, like autocomplete, it fixed words that didn't fit. Up to seventy-two percent of words came back. Ninety-five, when it knew the topic. | [1] §2 "information about the occurrence likelihood of words in their linguistic context (e.g., the sequence 'such as the' is much more likely than 'such of the')"; "most errors ... are due to incorrectly recognized words that do not fit the context"; abstract "up to 72 % of printed words, and up to 95 % if we assume contextual knowledge about the text"; Fig. 6 overall 69.9% |
| 8 | Rio | But who still uses those old printers? | — |
| 9 | Mina | Here's the twist. In a German survey, about sixty percent of doctors and thirty percent of banks did. Some countries even required them by law for narcotics prescriptions. | [1] §1 survey in Germany: "About 60 % of all doctors in Germany use dot matrix printers"; "About 30 % of all banks"; "Several European countries (e.g., Germany, Switzerland, Austria, etc.) require by law the use of dot-matrix (carbon-copy) printers for printing prescriptions of narcotic substances" |
| 10 | Mina | So they tried it in a real doctor's office at rush hour. With permission, the secretary printed a prescription for a made-up patient. From the sound alone, they named the right medicine. | [1] §5 "in-field in a doctor's practice"; "we asked for permission upfront and let the secretary print fresh prescriptions of an artificial client"; "during rush hour, with many people chatting in the waiting room"; "this author obtained no information about the seventh prescription except for its recorded sound"; "medication directory with about 14,000 different medications ... 29 entries ... revealed the correct medication"; "a medication against sore throat" |
| 11 | Rio | Okay. How do I stop it? | — |
| 12 | Mina | Distance and a lid. The foam-lined cover cut correct words from sixty-two to twenty-four percent. Two metres away: four. Behind a closed door: zero. | [1] §4.4 and Fig. 11: "Short distance, no cover 62 %"; "With cover 24 %" ("optional printer cover with embedded acoustic shielding foam"); "From 2 meters 4 %"; "Closed door 0 %" ("outside the printer's room with the door closed ... 4 meters") |
| 13 | Mina | And spies got there first: in nineteen fifty-six, British agents listened to code machines in Egypt's embassy. | [1] §1.2 "the British spied on acoustic emanation of (mechanical) Hagelin encryption devices in the Egyptian embassy in 1956 [39, p. 82]" |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **dot-matrix printer** = "prints with tiny needles hitting an ink ribbon"; the language-model step is shown as "the autocomplete fix" ("it guesses from which words usually go together"), not named. "Side channel" is not used as a term.
On-screen numbers: Saarland University, Germany, USENIX Security 2010; mic 10 cm; ~1,400 words, same printer model; "such of the" → "such as the" (the paper's own example); up to 72% (about 70% on average, 4 test articles), 95% on-topic; ~60% of doctors, ~30% of banks (survey in Germany; the figure is 58.4%); 14,000 medicines → 29 → 1; 62% → 24% (cover) → 4% (2 m) → 0% (closed door, 4 m); 1956. Illustrations (not from the source): the printer drawing, the needle head with 7–8 needles (real heads have 24), the dot letter "A", the made-up sound waves and the 5-word sample dictionary.

## What I left out, and why
- Hidden Markov models, the Viterbi algorithm, sub-band decomposition, the 20–48 kHz band: the mechanism without the jargon ("matched to the closest word", "autocomplete fix").
- Limits worth knowing, kept out of the voice for length: only words in the dictionary can be recognised (so **not passwords or PINs**, as the paper says), the recognition takes about 2 hours per page, and the field test was helped by a long, multi-word medication name. The description and REVIEW.md mention the password limit.
- Inkjet and laser printers showed no such leak in their tests: cut from the voice for length, kept in the description.
- The "foam box" result (51%), cheaper microphones (similar results), the second printer brand: extra numbers.
- The name of the medication: the sign says only "sore-throat tablets".
- The 1956 spy story is the paper's one-line historical note (citing Peter Wright's memoir); it's about cipher machines, not printers, and the voice says only that agents "listened to code machines".

## Sources
1. Michael Backes, Markus Dürmuth, Sebastian Gerling, Manfred Pinkal, Caroline Sporleder (Saarland University / MPI-SWS), "Acoustic Side-Channel Attacks on Printers", 19th USENIX Security Symposium, 2010. Read in full: https://www.usenix.org/legacy/event/sec10/tech/full_papers/Backes.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word within 1.5 s, end tail 1.4 s, under 90 s. The renderer caught 1 over-wide caption, 1 overlay that flickered (shown under 0.6 s) and a 93.9 s first cut; fixed by shortening lines to 83 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 83.0 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, true peak −2.9 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of the final video, plus full-size spot frames. Fixed after the first contact sheets: the hook's prescription line sat over the cartoon heads and then over busy background (moved up, now in a box); three headlines ran past their boxes (headlines now shrink to fit); the dictionary footnote ran off the panel's left edge; the mic icon touched the dictionary title.
- Remaining minor points: the first ~0.25 s of each diagram section shows the screen rising before its card fades in; 64–83 s is signs over the rooftop scene (no diagram), same as earlier videos; the needle head is simplified to 7–8 needles (real ones have 24).

## YouTube metadata
- **Title:** Researchers Read a Prescription From a Printer's Sound 🖨️
- **Description:**
  A printer's noise gave away what it was printing, even a doctor's prescription. 🖨️

  In 2010, Saarland University researchers showed that an old-school dot-matrix printer leaks its text through sound: the more of its tiny needles hit the ribbon at once, the louder it gets, so every word leaves a sound pattern. They recorded the sound of about 1,400 common words on the same printer model, then put a microphone 10 cm from the printer and matched each new sound to the closest word, with an "autocomplete" step that fixes words that don't fit. Up to 72% of words came back, and up to 95% when it knew the topic. Then they tried it (with permission) in a real doctor's office at rush hour and named the right medicine on a test prescription from its sound alone. Why it matters: in a German survey, about 60% of doctors and 30% of banks used these printers. The fixes are simple: the printer's foam-lined cover, distance, or a closed door. It only recognises words it was trained on, so it can't read passwords or PINs, and laser and inkjet printers didn't leak like this in their tests.

  📄 Source
  • Backes, Dürmuth, Gerling, Pinkal, Sporleder, "Acoustic Side-Channel Attacks on Printers", USENIX Security 2010

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #sidechannel #privacy #infosec #shorts
- **Tags:** cybersecurity, side channel, acoustic side channel, printer, dot matrix printer, privacy, medical privacy, usenix security, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
