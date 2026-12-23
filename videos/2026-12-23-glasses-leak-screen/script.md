# Glasses that leak your screen on video calls (webcam peeking): v1 (for owner review)

## Mechanism summary (every scene must match this)
Light from a screen reflects off the outer surface of eyeglass lenses into the
wearer's own webcam, so a small copy of the screen is sent to everyone on the
video call. Long et al. (University of Michigan and Zhejiang University, IEEE
S&P 2023) call this the webcam peeking attack. One frame is noisy, with parts
missing, but the noise differs from frame to frame, so combining 8 frames
(multi-frame super resolution) gives a clearer picture. In a controlled lab, over
Zoom with a 720p laptop webcam, single capital letters 10 mm tall were
recognised with over 75% accuracy. With 20 people in their own rooms, only big
text could be read and the smallest size scored 0%. Shapes and colours are
easier: 10 people each browsed 25 of 100 popular websites, and the right site
was picked up to 94% of the time. 2 of the 10 gave no usable reflection (bad
light, viewing angle). 4K webcams are predicted to expose headline text on
popular sites. Mitigations: a lamp facing your face (adds noise light), and
filters that cover or blur the glasses.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Your glasses could be leaking your screen on video calls... to everyone watching. | [1] abstract: "eyeglasses ... unwittingly expose partial screen contents"; §II-A: the adversary is another participant ("could": limits in lines 9 and 12) |
| 2 | Rio | Wait. My glasses? How? | — |
| 3 | Mina | Think of a window at night. It turns into a mirror. Your lenses do the same with your bright screen. | Window: everyday analogy (mine). Lens: [1] §II-B, reflectance of the outer lens surface |
| 4 | Mina | Your webcam films your face. So it films that tiny reflection too, and sends it to the whole call. It's called webcam peeking. | [1] §I "The participant's own webcam could capture this information when it is reflected by the participant's eyeglasses"; "webcam peeking attack" |
| 5 | Rio | But it's tiny and blurry. Who could read that? | — |
| 6 | Mina | One frame is a mess. But every frame is messy in a different way. Combine eight of them, and the gaps start to fill in. That's super resolution. | [1] §III-D inter-frame variance, "missing or faded parts"; §III-E multi-frame super resolution, "choose to use 8 frames" |
| 7 | Mina | In the lab, people could read letters just one centimeter tall, over seventy-five percent of the time. With a basic laptop webcam. | [1] §IV-A/B: "10 mm texts can be recognized ... with over 75% accuracy"; 720p built-in webcam, Zoom; 25 crowd workers per image |
| 8 | Rio | Ha! My emails are way smaller than that. | — |
| 9 | Mina | True. The smallest text stayed unreadable. But here's the twist. They didn't need to read anything. | [1] §V-B: 0% of participants had readable text at S1, the smallest size; §VI website recognition from shapes and layout |
| 10 | Mina | Websites have shapes and colors. Volunteers browsed sites from a list of a hundred. Just from the glasses, a researcher picked the right one up to ninety-four percent of the time. | [1] abstract: "closed-world dataset of Alexa top 100 websites ... maximum recognition accuracy of 94% with 10 participants"; §VI, one author acts as the adversary |
| 11 | Rio | So it always works? | — |
| 12 | Mina | No. With bad light or the wrong angle, two of the ten volunteers gave away nothing. But sharper webcams will see more. | [1] §VI "ratio of zero recognition (2 out of 10)"; abstract and §V: 4K prediction |
| 13 | Mina | The fix is easy. Put a lamp in front of your face, and its light drowns the reflection. Or use a video filter that covers your glasses. | [1] §VII-A: "placing a lamp facing their face"; Zoom's opaque cartoon-glasses filters "completely block the eye areas"; the authors' blur prototype |
| 14 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **webcam peeking** = "reading a screen from its reflection on a video call"; **super resolution** = "several bad pictures combined into a better one".
On-screen facts: single capital letters over Zoom, best-case light, 40 cm (§IV-A); 20 people, only very big text readable (§V-B); 10 volunteers, 25 sites each, guessing gets about 1% (§VI); 4K "predicted" (abstract). Illustrations: the web pages, noisy letters and blurred blocks are invented and labelled or obvious as drawings; they are not the authors' images.

## What I left out, and why
- The reflection maths, lens focal lengths and the exact reconstruction method: not needed, and too close to a recipe.
- The blue-light glasses comparison: the paper says it applies only to the pairs it tested.
- The telescope and teapot work from 2008: one idea per video.
- No real-world attack is claimed: the paper reports none. The payoff is the volunteer study.

## Sources
1. Yan Long, Chen Yan, Shilin Xiao, Shivan Prasad, Wenyuan Xu, Kevin Fu, "Private Eye: On the Limits of Textual Screen Peeking via Eyeglass Reflections in Video Conferencing", IEEE Symposium on Security and Privacy 2023 (venue stated on the paper's first page). Main text read from https://arxiv.org/abs/2205.03971

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("glasses") within 1.5 s, end tail 1.4 s or less, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 71.3 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −1.7 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed: a ✔/✘ pair that read the wrong way round (now "leaks" / "safe"); tight labels on the webcam, letter and frame scenes; "at home" changed to "tested on 20 people"; the cover now says "can leak", not "leak".
- Remaining minor points: signs show ~0.3 s while the diagram screen rises or drops, same as earlier videos; the last ~11 s is signs over the rooftop scene.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** Your Glasses Can Leak Your Screen on Video Calls 👓
- **Description:**
  Your glasses can show other people on a video call which website you're looking at. 👓

  Your lenses reflect your screen, your webcam films the reflection, and the call sends it to everyone. Researchers from the University of Michigan and Zhejiang University combined several blurry video frames into a clearer one. In a controlled lab, single letters 1 cm tall were read correctly over 75% of the time with a 720p webcam. Normal small text stayed unreadable, but websites were easier: from a fixed list of 100 popular sites, the right one was picked up to 94% of the time in the best result. It doesn't always work (2 of 10 volunteers leaked nothing), but the team predicts 4K webcams will reveal more. The fix: a lamp shining on your face, or a video filter that covers your glasses.

  📄 Source
  • Long, Yan, Xiao, Prasad, Xu, Fu, "Private Eye: On the Limits of Textual Screen Peeking via Eyeglass Reflections in Video Conferencing" (IEEE S&P 2023): https://arxiv.org/abs/2205.03971

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #privacy #videocall #glasses #shorts
- **Tags:** cybersecurity, webcam peeking, glasses reflection, video call privacy, Zoom privacy, webcam security, remote work, infosec, IEEE S&P, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
