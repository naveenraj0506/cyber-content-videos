# CAPTCHA-solving farms (bots pay humans to solve CAPTCHAs): v1 (for owner review)

## Mechanism summary (every scene must match this)
A CAPTCHA is a test meant to tell humans from computers, most commonly
distorted letters that people can read but computer vision struggles with.
UC San Diego researchers (Motoyama et al., USENIX Security 2010) found that
automated solvers mostly lose the arms race: building one takes skilled work,
and sites simply change their CAPTCHA when a solver appears (a reCaptcha solver
they tested was right 18–30% of the time, versus 75–90% for people). So the
market moved to paid human labour. A bot sends the CAPTCHA image to a retail
solving service through an API; the service queues it for a worker on a
"job site", the worker types the answer, and it goes back to the bot. Across
8 services the median response was about 14 s, and most services were 86–89%
correct. Retail prices were commonly $2 and as low as $1 per 1,000 solved;
workers earned $0.50–1 per 1,000 (the top 100 workers on one site averaged
$106 a month on 1 Dec 2009 and $47 on 1 Jan 2010). To learn where workers
were, the researchers sent CAPTCHAs with number words in 21 languages
(including Klingon as a control) and one that said "Enter the current time":
of the answers in a time format, 77.9% were from UTC+8 (China), 5.7% from
UTC+5.5 (India). Conclusion: CAPTCHAs still tell humans from computers, but
they don't stop large-scale abuse; they add a cost to each account that cuts
an attacker's profit, so sites need secondary defences (SMS validation,
account shutdowns). The Koobface botnet asked infected users to solve
CAPTCHAs under the guise of a Microsoft system task.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | That CAPTCHA you just solved? Spammers pay real people to solve them... for as little as a tenth of a cent each. | [1] §1 "many service providers that can solve large numbers of CAPTCHAs via on-demand services with retail prices as low as $1 per thousand" ($1 / 1,000 = 0.1 ¢); §7 "E-mail spammers ... solve CAPTCHAs to gain access to Web mail accounts" |
| 2 | Rio | Wait. CAPTCHAs are supposed to stop bots. | [1] §1 "CAPTCHAs were developed as a means to limit the ability of attackers to scale their activities using automated means" |
| 3 | Mina | A CAPTCHA is a test to tell humans from computers. Squiggly letters your eyes can read, but software can't. | [1] §2 "a test that can differentiate humans from computers"; §1 "alphanumeric characters that are distorted in such a way that available computer vision algorithms have difficulty ... humans, with some effort, have the ability to decipher the text" |
| 4 | Mina | And against software, it mostly works. Bot makers build a solver, the website just changes its letters, and the solver is useless. | [1] §1 "the conscientious defender has largely won the war"; §3.1 phpBB/vBulletin modified their CAPTCHAs to defeat Xrumer, reCaptcha changed its CAPTCHA and reCaptchaOCR "has not been updated to solve this new variant"; accuracy 30% / 18% vs "75–90%" for humans; §3.2 "new solvers stopped working too quickly" |
| 5 | Rio | So how do spammers get in? | — |
| 6 | Mina | Here's the twist: they skip the robot. In twenty ten, UC San Diego researchers studied solving services. The bot sends the picture to a website where human workers type the answer and send it back. About fourteen seconds, right almost nine times out of ten. | [1] §4 "their design point can be entirely sidestepped by outsourcing the task to human labor"; UC San Diego, USENIX Security 2010; Fig. 3 workflow (tool → solving service → worker job site → solution returned); §5 eight retail services; §5.6 "a median response of 14 seconds (across all services)"; "with the exception of BypassCaptcha, 86–89% of responses were correct" |
| 7 | Mina | The price? Customers paid as little as one dollar per thousand. The workers got even less. | [1] §4.3 "the customer cost to have 1,000 CAPTCHAs solved is now commonly $2/1,000 and can be as low as $1/1,000"; §6.3 worker pay "$0.50/1,000 up to over $0.75/1,000" (Kolotibablo) and "$1/1,000" (PixProfit); top-100 average monthly payout $106.31 (1 Dec 2009) and $47.32 (1 Jan 2010) |
| 8 | Rio | Who's doing all that typing? | — |
| 9 | Mina | The researchers sent CAPTCHAs with numbers written in twenty-one languages, including Klingon, and one that said: enter the current time. Most answers came from China's time zone, then India's. | [1] §6.4 "we selected 21 languages ... and lastly one synthetic language as a control (Klingon)"; "Enter the current time"; "Of those, 77.9% of them came from UTC+8, further reinforcing the estimation of a large labor pool from China; the two other top time zones were the Indian UTC+5.5 with 5.7% ..." |
| 10 | Rio | So CAPTCHAs are pointless? | — |
| 11 | Mina | Not quite. They still stop pure bots, and they turn every fake account into a cost. One botnet, Koobface, even tricked infected users into solving its CAPTCHAs. So sites add backup checks, like text-message codes. | [1] §7 "no completely general means of solving CAPTCHAs has emerged ... In this regard, then, CAPTCHAs have succeeded"; "a CAPTCHA reduces an attacker's expected profit by the cost of solving the CAPTCHA"; §4.1 "the Koobface botnet, which asks infected users to solve a CAPTCHA (under the guise of a Microsoft system management task)"; §7 "secondary defenses (e.g., SMS validation, account shutdowns, additional CAPTCHA screens, etc.)" |
| 12 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (1 term): **CAPTCHA** = "a test to tell humans from computers".
On-screen numbers: one 2010 solver right 18–30% vs people 75–90%; UC San Diego 2010, 8 solving services; ~14 s, ~9 in 10 right; $1 per 1,000 (cheapest, 2010); customer $1–2 and worker $0.50–1 per 1,000; top workers on one site ~$47–106 a month; 21 languages incl. Klingon; 78% China's time zone, India's 6% (of answers giving a time). Illustrations (not from the source): the drawn CAPTCHA images (made-up letters), the robot/eye/worker icons, and the bot → service → worker pipeline (it mirrors the paper's Fig. 3).

## What I left out, and why
- Names of the solving services, the spam tools and the job sites: naming them would advertise them, and it isn't needed to understand the mechanism. No how-to for buying or using solving services.
- The "culturally-restricted CAPTCHA" (Russian prime minister's name in Cyrillic) and the Asirra cat-photo CAPTCHA (one service added it within 5 weeks): fun, but extra ideas.
- Capacity (~a million CAPTCHAs a day industry-wide; one service 27–41 per second, ≥400–500 workers): extra numbers.
- The economics example (break-even after ~100 spam messages per account): too detailed.
- **This is a 2010 study.** CAPTCHAs have changed since (image grids, checkbox and invisible risk checks), and prices will have changed. None of that is in this source, so the voice says "In twenty ten" and "paid" (past tense) for prices, and makes no claim about today's CAPTCHA types. The hook's "pay real people" is in the present tense; see REVIEW.md.
- The workers are described neutrally ("human workers", "real people"); the paper compares their earnings to low-income textile workers, which the video doesn't repeat.

## Sources
1. Marti Motoyama, Kirill Levchenko, Chris Kanich, Damon McCoy, Geoffrey M. Voelker, Stefan Savage (UC San Diego), "Re: CAPTCHAs – Understanding CAPTCHA-Solving Services in an Economic Context", 19th USENIX Security Symposium, 2010. Read in full: https://www.usenix.org/legacy/event/sec10/tech/full_papers/Motoyama.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "CAPTCHA" within 1.5 s, end tail 1.4 s, under 90 s. The renderer caught 4 over-wide signs and cover text too close to the sides on the first try (shortened / smaller font).
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 72.2 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.5 LU, true peak −2.9 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second, plus full-size spot frames over 3 renders. Fixed: the arms-race boxes overlapped their arrows and then ran past the panel edge (resized twice), and the hook headline sat close to the left edge (smaller font).
- Remaining minor points: 43–72 s is signs over the rooftop scene (no diagram), same as earlier videos. The "THE TWIST" card shows for about 2 s.

## YouTube metadata
- **Title:** Bots Can't Solve CAPTCHAs, So Spammers Pay Humans 🤖
- **Description:**
  That CAPTCHA you just solved? Spammers pay people to solve them, for as little as a tenth of a cent each. 🤖

  In 2010, UC San Diego researchers looked inside the CAPTCHA-solving business. Software solvers kept losing because websites just change their letters, so spammers skipped the robot: a bot sends the image to a service where human workers type the answer back in about 14 seconds, right almost 9 times out of 10. Customers paid as little as $1 per 1,000; workers earned even less. To find out where the workers were, the researchers sent CAPTCHAs in 21 languages (including Klingon) and one asking for the current time: most answers came from China's time zone, then India's. So are CAPTCHAs pointless? No. They still stop pure bots and turn every fake account into a cost, which is why sites add backup checks like text-message codes.

  📄 Source
  • Motoyama, Levchenko, Kanich, McCoy, Voelker, Savage, "Re: CAPTCHAs – Understanding CAPTCHA-Solving Services in an Economic Context", USENIX Security 2010

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #captcha #spam #infosec #shorts
- **Tags:** cybersecurity, captcha, captcha solving, spam, bots, fake accounts, security economics, koobface, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
