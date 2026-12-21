# Stickers fool a stop-sign AI (robust physical adversarial examples): v1 (for owner review)

## Mechanism summary (every scene must match this)
An image classifier (a deep neural network) looks at a cropped photo of a
road sign and picks a label: stop, yield, speed limit and so on. It learned
from example images, and small, carefully computed changes to its input
(adversarial examples) can make it pick a wrong label. To work in the real
world, a change has to survive different distances, angles, lighting and
printing errors, and it can only be put on the sign, not the background. The
researchers' algorithm (RP2), with full access to the model, computes one
perturbation over many real photos of the sign taken at different distances
and angles plus synthetic variations, limits it with a mask to graffiti-like
areas on the sign's weak spots, and favours printable colours. It's printed
and stuck on as black-and-white stickers that look like graffiti or art.
Against LISA-CNN (a US road-sign classifier the authors trained: 17 sign
types, 91% test accuracy), "camouflage art" stickers on a real stop sign made
it read "Speed Limit 45" in 100% of lab images (15 distance/angle settings,
5 to 40 ft) and in 84.8% of video frames from a smartphone on a car driving up
to the sign (from ~250 ft, 0–20 mph). A graffiti-style version got 66.67% in
the lab; a second classifier (GTSRB-CNN, stop → Speed Limit 80) was fooled 80%
in the lab and 87.5% drive-by. A single sticker made the standard pre-trained
Inception-v3 classifier read a microwave as "phone" in 90% of settings. The
classifiers were the authors' own (white-box); no real vehicle's system was
tested. Conclusion: defences should not count on physical noise (distance,
angle) for protection.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A few stickers made an AI read a stop sign as speed limit forty-five. | [1] abstract "With a perturbation in the form of only black and white stickers, we attack a real stop sign"; §1 "cause a classifier to interpret a subtly-modified physical Stop sign as a Speed Limit 45 sign" |
| 2 | Rio | Wait. Stickers? Like graffiti? | — |
| 3 | Mina | Exactly. That was the trick. But how does a camera read a sign at all? | [1] §1 "We designed our perturbations to resemble graffiti" |
| 4 | Mina | An AI called an image classifier looks at the picture and picks a label. Stop. Yield. Speed limit. | [1] §4.1 "standard crop-resize-then-classify pipeline for road sign classification"; Table 2 labels (Stop, Yield, Speed Limit 45 ...) |
| 5 | Mina | It learned from example photos, so it doesn't see a sign like we do. It reacts to pixel patterns. | [1] §4.1 trained on the LISA / GTSRB sign datasets; §2 adversarial examples are small input changes that flip the prediction (the "patterns, not meaning" framing is mine) |
| 6 | Rio | So if you change the pattern... | — |
| 7 | Mina | A university team computed exactly where to add marks, so the trick works near, far, and at an angle. That's an adversarial example: an input changed on purpose to fool an AI. | [1] authors (U. Michigan, U. Washington, UC Berkeley, Samsung Research America and Stony Brook); §3.2 samples "varying distances and angles", mask placed on "vulnerable regions"; §2 definition of adversarial examples |
| 8 | Mina | Then they printed black and white stickers and put them on a real stop sign. Signs get graffiti all the time, so who would look twice? | [1] §3.2 "an attacker will print out the optimization result on paper, cut out the perturbation, and put it onto the target object"; §1 "It is common to see road signs with random graffiti ... without arousing suspicion in human operators" |
| 9 | Rio | Did it actually work? | — |
| 10 | Mina | Here's the twist. In the lab, at every distance and angle they tried, the AI read speed limit forty-five. | [1] §4.3 / Table 1 + 2: camouflage art sticker attack, 100% targeted success (15 settings, 5'–40') |
| 11 | Mina | Then they filmed it from a moving car. In almost eighty-five percent of the frames, it still fell for it. | [1] §4.2 "a smartphone camera mounted on a car", ~250 ft, 0–20 mph; Table 3 camouflage abstract art 84.8% |
| 12 | Mina | And it's not just signs. One sticker made a well-known AI call a microwave... a phone. | [1] §1 "pre-trained Inception-v3 classifier misclassifies the microwave as 'phone' by adding a single sticker"; Table 6: 90% |
| 13 | Rio | So could someone do this to my car? | — |
| 14 | Mina | The catch: they attacked sign readers they built themselves, knowing exactly how they work. No real car was tested. | [1] §1 "two standard-architecture classifiers that we built"; §2 "We focus on the white-box setting"; the drive-by test used a phone camera and their classifiers, not a vehicle's system |
| 15 | Mina | The lesson: distance and angle won't save an AI. It has to be built to resist tricks like this. | [1] §6 "future defenses should not rely on physical sources of noise as protection against physical adversarial examples" |
| 16 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **image classifier** = "an AI that looks at a picture and picks a label"; **adversarial example** = "an input changed on purpose to fool an AI".
On-screen numbers: Michigan · Washington · Berkeley + Stony Brook, Samsung Research, CVPR 2018; lab 100% "Speed Limit 45", 5 to 40 feet; road test 84.8% of frames; microwave → "phone", 90% of views (Inception-v3). Illustrations (not from the source): the sticker layout on the drawn sign (the real stickers' shapes differ), the pixel grid, camera, "AI" box, car and microwave drawings.

## What I left out, and why
- The optimisation maths (Lp norms, non-printability score, the mask search): not beginner material, and closer to a how-to.
- The "subtle poster" attack (100% lab and drive-by): it replaces the whole sign face, so it isn't the sticker story.
- The graffiti-style "LOVE/HATE" stickers (66.67%), the second classifier (80% / 87.5%), the right-turn sign (73.33%) and the coffee mug (71.4%): cut for length; the strongest sticker result is shown and its limits are stated.
- Black-box transfer to other models: the paper only says it "may also be possible", so no claim.
- Real-world incidents: none in the source, and I didn't find a primary source for one, so the video uses the paper's own drive-by test as the real-world payoff and states that no real car was tested.

## Sources
1. Kevin Eykholt, Ivan Evtimov, Earlence Fernandes, Bo Li, Amir Rahmati, Chaowei Xiao, Atul Prakash, Tadayoshi Kohno, Dawn Song, "Robust Physical-World Attacks on Deep Learning Visual Classification", CVPR 2018 (the arXiv copy states "This paper appears at CVPR 2018"). Read in full (v5): https://arxiv.org/abs/1707.08945

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images; the road signs are generic drawings.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("stickers") within 1.5 s, end tail 1.1 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 76.1 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, true peak −0.4 dBFS (hotter than the usual −1 to −3; the soft limiter in the template caps samples, not inter-sample peaks; inside spec, noted).
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a pre-render and of the final video, plus full-size spot frames. Fixed: the cover said "85%" (now "84.8%"); first cut was 78.2 s (trimmed lines 3, 5, 7).
- Remaining minor points: question signs show for ~0.3 s while the diagram screen rises (e.g. 24 s), same as earlier videos; 61–76 s is signs over the rooftop scene; 76.1 s is just above the 60–75 s sweet spot.

## YouTube metadata
- **Title:** Stickers Made an AI Read a Stop Sign as Speed Limit 45 🛑
- **Description:**
  A few black and white stickers made an AI read a stop sign as "Speed Limit 45". 🛑

  An image classifier is the AI that looks at a picture and picks a label: stop, yield, speed limit. It reacts to pixel patterns, not meaning, so researchers from Michigan, Washington, Berkeley, Stony Brook and Samsung Research computed exactly where to add marks so the trick works near, far and at an angle: an adversarial example. Printed as stickers that look like graffiti, they fooled the sign reader at every distance and angle tested in the lab, and in 84.8% of video frames filmed from a moving car. One sticker even made a well-known image AI (Inception-v3) call a microwave a phone. The catch: they attacked sign readers they built themselves, with full knowledge of how they work; no real car was tested. The lesson: distance and angle won't protect an AI; it has to be built to resist these tricks.

  📄 Source
  • Eykholt et al., "Robust Physical-World Attacks on Deep Learning Visual Classification", CVPR 2018 (arXiv 1707.08945)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #ai #machinelearning #selfdriving #shorts
- **Tags:** cybersecurity, AI security, adversarial examples, machine learning, stop sign, self-driving, computer vision, CVPR, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
