# PowerSpy (a phone's power meter gives away where it drove): v1 (for owner review)

## Mechanism summary (every scene must match this)
On Android (at the time of the study), any app could read the phone's total
power use (the battery's voltage and current files) with no permission and no
notification, while GPS and even rough cell or Wi-Fi location need explicit
permission. The cellular radio is one of the biggest power users, and it uses
more power when the signal is weak: when the phone is farther from the cell
tower, or buildings and trees are in the way, the power amplifier turns up
(the paper cites up to ~50% more power at a poor-signal spot). The reading is
very noisy (other apps, the screen, calls), but that noise isn't tied to
location, so a few minutes of readings while driving let the road's pattern
show through. The attacker first drives the routes or area and saves each
road's power profile, then matches a target phone's readings to the closest
saved profile (dynamic time warping). Stanford and Rafael researchers
(Michalevsky et al., USENIX Security 2015) report: choosing among 8 routes
with 10 saved drives each, 85% correct (random guess 13%); in the centre of
Haifa (13 intersections, 35 road segments), routes the attacker had never
recorded end to end were stitched from pre-recorded short segments, and the
final road segment was named in up to 80% of tests (55–72% for the other
three phones; random about 20%). Limits: the phone must be moving (car or
bus), and the attacker needs pre-measured roads. Over a hundred Play Store
apps read these power files. Defences: treat power data as a location
indicator behind a permission (or require root, or report only the
processor's power, not the radio's). Adding noise or lowering the resolution
doesn't work: the method already uses smoothed, downsampled data.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your phone's battery data can give away where you drove. Researchers proved it, with no GPS at all. | [1] abstract "by simply reading the phone's aggregate power consumption over a period of a few minutes an application can learn information about the user's location"; §11 "without accessing the GPS or any other coarse location indicators" |
| 2 | Rio | Wait. The battery? | — |
| 3 | Mina | Apps need your permission to see your location. But on Android, in twenty fifteen, any app could read the phone's power meter. No permission. No warning. | [1] §1 "applications need explicit user permission to access the phone's GPS and even reading coarse location data based on cellular and WiFi connectivity requires explicit user permission"; abstract "reading it requires no user permission or notification"; §1 voltage_now/current_now files on Android; arXiv v4 Aug 2015 / USENIX Security 2015 |
| 4 | Mina | The clue: your phone keeps talking to a cell tower. Far away, or behind buildings, it has to shout... and shouting burns more power. | [1] §1 "affected both by the distance to the cellular base station ... and by obstacles, such as buildings and trees ... The closer the phone is to the base station and the fewer obstacles between them the less power the phone consumes"; §3.1 power amplifier "increases its gain as signal strength drops" |
| 5 | Rio | But my phone is doing a hundred things at once. | — |
| 6 | Mina | So the reading is noisy. But the noise doesn't depend on where you are. Over a few minutes of driving, each road's pattern shows through. | [1] §1 "a very noisy approximation"; "the noise is not correlated with the phone's location. Therefore, a sufficiently long power measurement (several minutes) enables the learning algorithm to 'see' through the noise" |
| 7 | Mina | A Stanford-led team drove the roads first and saved each one's power pattern, like a fingerprint. Then they matched a phone's pattern to the closest one. | [1] authors (Stanford; G. Nakibly, Rafael); §1 "an attacker measures in advance the power profile consumed by a phone as it moves along a set of known routes"; §4 "selecting the known route that yields the minimal distance" (the fingerprint analogy is mine) |
| 8 | Rio | Does that actually work? | — |
| 9 | Mina | Here's the twist. Picking between eight routes, they got it right eighty-five percent of the time. Guessing gets thirteen. | [1] Table 1: 8 unique routes, 10 reference profiles per route, 85% correct, random guess 13% |
| 10 | Mina | In the centre of Haifa, they even tracked routes never recorded end to end, by stitching short street segments together. They found the street where the phone ended, up to eighty percent of the time. | [1] §6 "pre-recording the power profiles of all the road segments ... Each possible route ... is a concatenation of some subset of these road segments"; §7.5.1 "located in the center of Haifa"; Table 3 combined destination localization 80% (Nexus 4 #1), 72%, 55%, 65% for the others; random ~20% |
| 11 | Rio | So any battery app could track me? | — |
| 12 | Mina | Back then, over a hundred Play Store apps read that meter. The catch: you have to be moving, on roads they've measured. | [1] §1 "Over a hundred applications in the Play Store access these files"; §2 "we need the tracked phone to be moving by a car or a bus ... Our system cannot locate a phone that is standing still"; "we assume the attacker has prior knowledge of the area or routes" |
| 13 | Mina | The fix: treat power data like location, and ask permission first. Just blurring the numbers won't help: the attack already works on smoothed data. | [1] §9.5 "power consumption data can also be defined as [a coarse location indicator], and requires appropriate permissions"; §9.1 Non-defenses: "adding noise or limiting the sampling rate or the resolution ... our method does not rely on high sampling frequency or resolution ... we actually performed smoothing and downsampling" |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **power meter** = "how much power the phone is using right now"; **power profile** = "a road's pattern of power use, saved in advance". "Side channel" isn't used as a term.
On-screen numbers: Stanford + Rafael (Israel), USENIX Security 2015; 85% vs 13% (8 routes, 10 saved drives per route); Haifa: 13 intersections, 35 street segments, final street up to 80% vs about 20% random; 100+ Play Store apps (2015). Illustrations (not from the source): the phone, tower, building and power-bar drawings, the made-up power traces and the 4×3 street grid (the real map isn't a grid).

## What I left out, and why
- Dynamic time warping, particle filters, hidden Markov models, OSB: the mechanism without the jargon ("matched to the closest one", "stitching segments").
- Real-time tracking along a known 19 km route (locked on after ~2 minutes, ~90% of errors under 1 km with a motion model): a good number, but a third result made the video too long.
- The other defences (require root; report only the processor's power, not the radio's): cut for length; the first cut had "leave out the radio's share" and ran 78.5 s.
- Whether Android or iOS later restricted access to these power files: not covered by the source, so the video says "in twenty fifteen" and "back then" and makes no claim about today.
- The HTML5 Battery API remark (§8.2): speculative in the paper.
- The test also needed some network traffic to keep the radio awake (§2): a detail; background sync usually does this.

## Sources
1. Yan Michalevsky, Aaron Schulman, Gunaa Arumugam Veerapandian, Dan Boneh (Stanford University), Gabi Nakibly (Rafael), "PowerSpy: Location Tracking using Mobile Device Power Analysis", 24th USENIX Security Symposium, 2015. Read in full (author-posted arXiv copy, v4): https://arxiv.org/abs/1502.03182 · Venue page: https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/michalevsky (the usenix.org PDF redirects to a host blocked from this session)

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("battery") within 1.5 s, end tail 1.4 s, under 90 s. The renderer caught 1 over-wide sign ("the catch"), fixed by shortening it.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 76.8 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, true peak −1.2 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a pre-render and of the final video, plus full-size spot frames. Fixed after the first contact sheet: the "start" label on the Haifa map ran into the footnote; the first cut was 78.5 s (shortened lines 6, 10 and 13).
- Remaining minor points: at 7–8 s and 24–26 s the question sign shows while the diagram screen rises (~0.3 s), same as earlier videos; 64–77 s is signs over the rooftop scene (no diagram); 76.8 s is just above the 60–75 s sweet spot.

## YouTube metadata
- **Title:** Researchers Tracked Phones Using Only Battery Data 🔋
- **Description:**
  Your phone's power use can give away where you drove, with no GPS at all. 🔋

  In 2015, researchers from Stanford and Rafael showed that on Android, any app could read the phone's power meter with no permission, and that this was enough to track where the phone was going. The reason: your phone's radio uses more power when the cell signal is weak (far from the tower, or behind buildings), so every road leaves its own power pattern. The noise from other apps doesn't depend on where you are, so a few minutes of driving is enough for the pattern to show. After recording roads in advance, they picked the right route out of 8 about 85% of the time (guessing: 13%), and in the centre of Haifa they found the street where the phone ended up to 80% of the time. The catch: the phone has to be moving, on roads the attacker measured first. The fix the researchers suggest: treat power data like location, behind a permission. Adding noise doesn't help, because the method already works on smoothed data.

  📄 Source
  • Michalevsky, Schulman, Veerapandian, Boneh, Nakibly, "PowerSpy: Location Tracking using Mobile Device Power Analysis", USENIX Security 2015 (arXiv 1502.03182)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #privacy #android #sidechannel #shorts
- **Tags:** cybersecurity, privacy, location tracking, android, battery, side channel, smartphone security, usenix security, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
