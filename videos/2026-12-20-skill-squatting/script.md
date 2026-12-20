# Skill squatting (a smart speaker mishears an app's name and opens a look-alike): v1 (for owner review)

## Mechanism summary (every scene must match this)
Third-party apps for Amazon Alexa are called skills, and you open one by
saying its name ("Alexa, ask Lyft for a ride"). University of Illinois
researchers (Kumar et al., USENIX Security 2018) sent 11,460 recordings of
single words (188 words, 60 speakers from 6 US dialect regions, each sent 50
times, January 2018) to Alexa's speech recognition: 68.9% came back right.
Many errors are random, but some are systematic: the same wrong word comes
back again and again (coal → call, sell → cell, dime → time; homophones, or
words one sound apart). Skill squatting: an attacker registers a skill named
after the misheard word, so a request for the real skill opens the attacker's
skill. In a developer environment (never published to the real store), 25 of
27 squatted skills were opened at least once instead of the target;
Coal → Call and Sell → Cell every time. "Spear" skill squatting: some errors
depend on dialect region or gender; e.g. for female speakers in the test,
"Rip" opened the "Rap" skill 97.9% of the time (66.7% overall). On the real
store they found sound-alike pairs such as "Cat Facts"/"Cat Fax" and "Phish
Geek"/"Fish Geek", where a Phish Geek user's review complained it gave fish
facts; the authors found no clear evidence any were deliberate. Fix: during
certification, check new skill names for word- and sound-alike collisions,
like domain registrars restrict look-alike domains. The attacks were disclosed
to Amazon.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Ask your smart speaker for one app... and a stranger's app could answer instead. Researchers proved it. | [1] abstract "an attacker leverages systematic errors to route a user to malicious application without their knowledge"; demonstrated in a developer environment (§5.1) |
| 2 | Rio | Wait. How? | — |
| 3 | Mina | Apps on Amazon's voice assistant are called skills. You open one just by saying its name. Like: ask Lyft for a ride. | [1] §2.2 "third-party applications, called 'skills'"; "Users interact with skills directly through their voice ... by saying the skill name"; Fig. 1 "Alexa, ask Lyft for a ride." |
| 4 | Mina | But it mishears. In twenty eighteen, University of Illinois researchers played it over eleven thousand recorded words. It got only sixty-nine percent right. | [1] USENIX Security 2018, University of Illinois Urbana-Champaign; abstract "11,460 speech samples"; §4.1 "Alexa successfully interprets only 394,715 (68.9%) out of the 572,319 queries"; §3.3 collected January 2018 |
| 5 | Rio | Everyone mishears sometimes. | — |
| 6 | Mina | Here's the twist: some mistakes happen the same way, again and again. Coal becomes call. Sell becomes cell. Dime becomes time. | [1] abstract "certain misinterpretations appear consistently in repeated trials and are systematic"; Table 3 coal→call, dime→time; §4.3 "sell" to "cell" |
| 7 | Mina | So an attacker registers the misheard name. That's skill squatting: you ask for Coal, and the speaker opens Call. | [1] §5 "an adversary constructs a malicious skill that has a high likelihood of confusion with a target skill"; Table 4 Coal/Call; §5 compares it to domain typosquatting (shown on screen) |
| 8 | Mina | They tested it safely, in a developer setup. Twenty-five of twenty-seven fake skills got opened at least once. Coal and Call? Every single time. | [1] §5.1 "we test our attack by registering our skills in a developer environment and not on the public Alexa skills store"; "We are able to successfully squat skills at least once for 25 (92.6%) of the 27"; Table 4 Coal→Call 100.0% |
| 9 | Rio | Does it hit everyone the same? | — |
| 10 | Mina | No, and that's scarier. Some mix-ups depend on your accent or your voice. For the women in the test, Rip went to Rap ninety-eight percent of the time. | [1] §6 "Alexa interprets speakers differently based on their region and their gender"; Table 7b Rip/Rap, Female, target success 97.9%, overall 66.7% |
| 11 | Mina | And the real store already had sound-alikes, like Cat Facts and Cat Fax. A fan of the band Phish complained its skill kept giving fish facts. Probably not on purpose. | [1] §5.4 and Table 6 ("Cat Facts"/"Cat Fax", "Phish Geek"/"Fish Geek"); review quote "I would love it if this actually gave facts about the band. But instead, it tells you things like 'Some fish have fangs!'"; "we have no clear evidence that any of these skills of interest were squatted intentionally" |
| 12 | Rio | So how do we fix it? | — |
| 13 | Mina | Check new skill names for sound-alikes before they go live, like web registrars do with look-alike domains. The team told Amazon. | [1] §7.2 "Amazon could add to the certification process both a word-based and a phoneme-based analysis of a new skill's invocation name ... domain name registrars commonly restrict the registration of homographs"; §3.5 "We have disclosed these attacks to Amazon" |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

**The voice never says the wake word "Alexa"**, so the video can't wake viewers' smart speakers (it would annoy viewers and could start unwanted actions). The name is shown on screen only.

On-screen definitions (2 terms): **skill** = "an app for Amazon's Alexa, opened by saying its name"; **skill squatting** = "registering the name it mishears".
On-screen numbers: University of Illinois, USENIX Security 2018; 11,460 recordings, 60 speakers, 6 US regions, 188 words; 69% right; coal→call, sell→cell, dime→time; 25 of 27 (27 dots); Coal → Call 100%; Rip → Rap 98% (women) vs 67% (everyone); Cat Facts/Cat Fax; Phish Geek/Fish Geek. Illustrations (not from the source): the speaker drawing, skill tiles ("Weather" and "Cat Facts" as example skill names; Cat Facts is in the paper), and the typo'd-web-address footnote, which paraphrases the paper's own comparison to typosquatting.

## What I left out, and why
- Phonemes and ARPAbet, the phoneme error model that predicts new errors (3,606 words, 28.8%), the 381 confused pairs and the theoretical 72.5% of skills squattable: too technical, and the 72.5% is unvalidated by the authors' own account.
- The authors also built a phishing demo on top of skill squatting (against a banking skill, footnote video): sounds like a how-to; left out of the voice.
- Accent-region results (e.g. Dock→Doc in the West): the gender example is clearer and has the biggest gap; the voice says "your accent or your voice" to cover both.
- Whether Amazon changed the certification process afterwards: not covered by the source, so the video makes no claim about today; data is from January 2018.

## Sources
1. Deepak Kumar, Riccardo Paccagnella, Paul Murley, Eric Hennenfent, Joshua Mason, Adam Bates, Michael Bailey (University of Illinois Urbana-Champaign), "Skill Squatting Attacks on Amazon Alexa", 27th USENIX Security Symposium, 2018. Read in full: https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-kumar.pdf · https://www.usenix.org/conference/usenixsecurity18/presentation/kumar

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images (product and skill names appear as plain text only).

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("speaker") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 75.8 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, true peak −2.7 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a pre-render and of the final video, plus full-size spot frames. Fixed after the first contact sheet: the typosquatting footnote ran past both panel edges (now shrinks to fit); the first cut was 78.5 s (shortened lines 4, 11 and 13).
- Remaining minor points: at 6–7 s and 27 s the question sign shows while the diagram screen rises or falls (~0.3 s), same as earlier videos; 53–76 s is signs over the rooftop scene (no diagram); 75.8 s is at the top of the 60–75 s sweet spot.

## YouTube metadata
- **Title:** Researchers Tricked Alexa Into Opening the Wrong App 🔊
- **Description:**
  Ask your smart speaker for one app, and a sound-alike could answer instead. 🔊

  In 2018, University of Illinois researchers played over 11,000 recorded words to Amazon's Alexa and found it got only about 69% right. Worse, some mistakes were the same every time: "coal" became "call", "sell" became "cell". That enables skill squatting: an attacker registers an Alexa skill (a voice app) under the name Alexa mishears, so asking for the real one opens the attacker's. In a safe developer setup, 25 of 27 fake skills got opened at least once, and Coal → Call worked every time. Some mix-ups even depend on your accent or gender. On the real store, they found sound-alike pairs like "Cat Facts" and "Cat Fax", with no sign they were made on purpose. The fix they propose: check new skill names for sound-alikes before they go live, like domain registrars block look-alike domains. They reported it to Amazon. (This is a 2018 study; Alexa may have changed since.)

  📄 Source
  • Kumar, Paccagnella, Murley, Hennenfent, Mason, Bates, Bailey, "Skill Squatting Attacks on Amazon Alexa", USENIX Security 2018

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #alexa #voiceassistant #infosec #shorts
- **Tags:** cybersecurity, skill squatting, alexa, voice assistant, smart speaker, speech recognition, typosquatting, usenix security, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
