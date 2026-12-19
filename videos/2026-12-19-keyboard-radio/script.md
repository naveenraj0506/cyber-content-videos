# Keyboards leak keystrokes by radio (compromising electromagnetic emanations): v1 (for owner review)

## Mechanism summary (every scene must match this)
A keyboard sends each key press to the computer as fast electric pulses (on
PS/2: an 11-bit scan code on a data line, clocked at 10–16.7 kHz). The sharp
edges of those pulses make wires and circuit parts act as antennas and give
off radio waves by accident: compromising electromagnetic emanations. EPFL
researchers (Vuagnoux and Pasini, USENIX Security 2009) recorded the raw
signal from an antenna and found four different ways keyboards leak. They
tested 12 models bought 2001–2008 (7 PS/2, 2 USB, 2 laptop, 1 wireless); all
were vulnerable to at least one of the four techniques. Their best attack
fully recovered 95% of the keystrokes of a PS/2 keyboard up to 20 m away,
even through walls: in a five-floor building, with the keyboard on the fifth
floor and the antenna as far as the basement, where metal pipes and electric
wiring (the shared ground) acted as antennas (these results depended heavily
on the building and weren't stable). USB and wireless keyboards leak through
the matrix scan: the keyboard's controller checks its key grid column by
column in a continuous loop; when it finds a pressed key it sends the key
code, so the next column pulse comes late, and that delay reveals the column
(on one keyboard, about 5 possible keys per press; 2–5 m range in their
lab). Countermeasures: shield the keyboard, cable and part of the computer (a
manufacturer said this would at least double the price), shielded rooms or a
secure perimeter, encrypting the keyboard-to-computer signal, or randomising
the scan order. History: during WWII, Bell engineers captured the emanations
of a Bell 131-B2 encrypted teletypewriter from a building across the street,
about 25 m away, and recovered 75% of the plaintext (from a declassified NSA
document cited by the paper).

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your keyboard might be broadcasting what you type. Researchers read one from twenty metres away... through walls. | [1] abstract "These emanations could reveal sensitive information such as keystrokes"; "our best practical attack fully recovered 95% of the keystrokes of a PS/2 keyboard at a distance up to 20 meters, even through walls" |
| 2 | Rio | It has a cable! There's no radio in it. | — |
| 3 | Mina | That's the trick. Each key press travels down the cable as fast electric pulses, and fast pulses turn wires into tiny antennas. These accidental radio waves are called emanations. | [1] §5.1 "the keyboard sends a packet of information known as a scan code to the computer ... bi-directional serial communication"; §2 "data is encoded with logic states ... short burst of square waves with sharp rising and falling edges. During the transition time between two states, electromagnetic waves are eventually emitted"; "Radiative coupling occurs when a part of the internal circuit acts as an antenna and transmits undesired electromagnetic waves"; title "Compromising Electromagnetic Emanations" |
| 4 | Rio | Surely that's way too weak to catch? | — |
| 5 | Mina | In twenty oh nine, Swiss researchers aimed an antenna at twelve keyboards: wired, USB, laptop and wireless. Every one leaked, in at least one of four ways. | [1] LASEC/EPFL (Lausanne, Switzerland), USENIX Security 2009; abstract "We tested 12 different keyboard models bought between 2001 and 2008 (PS/2, USB, wireless and laptop). They are all vulnerable to at least one of the four attacks"; §4 "7 PS/2 keyboards ..., 2 USB keyboards ..., 2 Laptop keyboards ... and 1 wireless keyboard" |
| 6 | Mina | Here's the twist. In an apartment block, an older wired keyboard sat on the fifth floor, the antenna down in the basement. Twenty metres apart, it still read over ninety-five percent of the keystrokes. The building's metal pipes and wiring carried the signal. | [1] §4 Setup 4 "a flat which is in a building of five floors ... The keyboard was in the fifth floor ... we moved the antenna as far as the basement (up to 20 meter from the keyboard)"; §6.2 "successfully recover the keystroke with a probability higher than 95% 20 meters away from the keyboard"; "metallic structures such as pipes or electric wires may act as antennas"; "the main (metallic) water pipe of the building acts as an antenna"; abstract "PS/2 keyboard" (shown on screen as "older wired (PS/2)") |
| 7 | Rio | Okay, but mine is USB. | — |
| 8 | Mina | Still leaks, just less. Your keyboard checks its keys column by column, nonstop. Like a roll call: when someone answers, there's a tiny pause. That pause gives away the column: about five possible keys. | [1] §5.4 "this compromising emanation ... concerns all keyboard types: PS/2, USB, Notebooks and even wireless"; "The keyboard controller ... parses columns one-by-one"; "the matrix scan routine loops continuously"; "The keyboard starts a subroutine to transmit the scan code ... Thus, the next column pulse sent by the scan routine is delayed"; "he can easily recover the column of the pressed key"; "in average 5.14286 potential key codes for a keystroke"; Fig. 12 "12: 3 8 C D E I K"; §6.1 "limited to a range of 2 to 5 meters" (roll-call analogy is mine) |
| 9 | Rio | So how do you stop a keyboard from talking? | — |
| 10 | Mina | Shielding works, but one maker said it would at least double the price. Cheaper fixes: shuffle the order the keys are checked, or scramble the signal in the cable. | [1] §7 "We should shield the keyboard ... We discussed with a manufacturer and he pointed out that the price to shield the entire keyboard will at least double the price of the device"; "encrypt the bi-directional serial communication"; "the loop routine can be randomized ... change the order randomly" ("cheaper" is my wording: these don't need shielding) |
| 11 | Mina | And it's an old trick. In World War Two, Bell engineers read seventy-five percent of a coded teletype's messages from its radio leaks, across the street. | [1] §1 "During World War II, the American Army used teletypewriter communications encrypted with Bell 131-B2 mixing devices ... Bell engineers captured the compromising emanations emitted by a Bell 131-B2, placed in a building across the street and about 25 meters away. They were able to recover 75% of the plaintext" (from a declassified NSA document, [26] in the paper) |
| 12 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **emanations** = "radio waves a device gives off by accident"; **matrix scan** = "the keyboard checking its keys column by column".
On-screen numbers: EPFL, Switzerland, USENIX Security 2009, models from 2001–2008; 12 keyboards (7 wired PS/2, 2 USB, 2 laptop, 1 wireless), all leaked by at least 1 of 4 methods; 5th floor → basement, 20 m, 95% of keystrokes, older wired (PS/2) keyboard; column 12 = 3 8 C D E I K (Fig. 12, one keyboard); ~5 possible keys per press, a few metres; shielding could double the price; WWII, 75% from ~25 m. Illustrations (not from the source): keyboard and cable drawings, square pulses, radio arcs, the building cross-section, the spike train with a pause.

## What I left out, and why
- The four techniques by name (falling edge, generalised transition, modulation, matrix scan) and the oscilloscope/USRP set-up: one technique (matrix scan) is enough to explain, and the rest is equipment detail. No how-to: no frequencies to tune to, no trigger settings.
- The 20 m result is the paper's best case and, as the authors say, "impossible to provide stable measurements since they highly depend on the environment"; in an ordinary office the range was 3–7.5 m. The voice says "an older wired keyboard" and the screen says PS/2, but the hook and title don't repeat that. See REVIEW.md.
- That each keyboard has its own radio "fingerprint", so identical keyboards can be told apart: a nice extra, cut for length.
- The portable version (a copper wire taped under the attacker's clothes, under 2 m): left out so the video doesn't read as a how-to.
- Wireless keyboards' own (sometimes weak) encryption: the paper explicitly doesn't study it.
- **This is a 2009 study of keyboards from 2001–2008.** Nothing in the source covers today's keyboards; the voice says "In twenty oh nine". The title is in the present tense; see REVIEW.md.

## Sources
1. Martin Vuagnoux, Sylvain Pasini (LASEC/EPFL), "Compromising Electromagnetic Emanations of Wired and Wireless Keyboards", 18th USENIX Security Symposium, 2009. Read in full: https://www.usenix.org/legacy/event/sec09/tech/full_papers/vuagnoux.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word within 1.5 s, end tail 1.4 s, under 90 s. The renderer caught 4 signs outside the safe zone (shortened) and an 82.5 s first cut (trimmed to 79.4 s).
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 79.4 s.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, true peak −3.3 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of the final video, plus full-size spot frames. Fixed after the contact sheets: the hook's "20 m away" box was too narrow, floor labels touched the panel edge, "of keystrokes" was clipped at the panel edge, and the cover badge text ran past its box (re-rendered).
- Remaining minor points: around 21.5 s Rio's question sign is still showing for ~0.3 s as the diagram screen rises; 57–79 s is signs over the rooftop scene (no diagram), same as earlier videos.

## YouTube metadata
- **Title:** Your Keyboard Leaks What You Type by Radio 📡
- **Description:**
  Your keyboard might be broadcasting what you type. Researchers read one from 20 metres away, through walls. 📡

  Every key press travels down the cable as fast electric pulses, and fast pulses turn wires into tiny antennas. In 2009, EPFL researchers in Switzerland aimed an antenna at 12 keyboards (wired, USB, laptop and wireless, bought 2001–2008) and every one leaked in at least one of four ways. Their best result: an older wired (PS/2) keyboard on the fifth floor of a building, read from the basement 20 m away, over 95% of keystrokes, with the building's metal pipes and wiring carrying the signal. USB and wireless keyboards leaked less: the keyboard checks its keys column by column, and the tiny pause after a key press gives away the column. Fixes: shielding (one maker said it would at least double the price), shuffling the scan order, or scrambling the signal in the cable. And it's an old problem: in World War Two, Bell engineers read 75% of a coded teletype's messages from across the street.

  📄 Source
  • Vuagnoux, Pasini, "Compromising Electromagnetic Emanations of Wired and Wireless Keyboards", USENIX Security 2009

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #sidechannel #tempest #infosec #shorts
- **Tags:** cybersecurity, side channel, electromagnetic emanations, tempest, keyboard, keystrokes, radio, usenix security, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
