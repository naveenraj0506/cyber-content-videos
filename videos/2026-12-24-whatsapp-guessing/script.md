# 3.5 billion WhatsApp accounts found by guessing (enumeration): v1 (for owner review)

## Mechanism summary (every scene must match this)
To show you which of your contacts use the app, WhatsApp's servers answer
whether a phone number has an account. Asking about every plausible number is
called enumeration. Gegenhuber et al. (University of Vienna and SBA Research,
NDSS 2026) generated 63 billion candidate mobile numbers for 245 countries and
asked about them from one university server with five accounts, at over 100
million numbers an hour, without effective rate limiting. They found 3.5 billion
accounts. Message contents were not exposed. About 57% of accounts had a public
profile picture, which could be used to build a face-to-number "reverse phone
book". 58% of the 488 million phone numbers in the 2021 Facebook leak were still
active on WhatsApp. The team deleted the data before publishing. WhatsApp added
limits, which the team confirmed were effective by early October 2025.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | Three and a half billion WhatsApp accounts... found just by guessing phone numbers. | [1] abstract; §II-C: 3,546,479,731 accounts from generated candidate numbers |
| 2 | Rio | Guessing? So somebody hacked WhatsApp? | — |
| 3 | Mina | Nobody broke in. Think of a hotel front desk. You ask, is Rio staying here? They say yes, or no. | Analogy (mine). No break-in: [1] §VII, the work "exploited intended modes of interaction" |
| 4 | Mina | Harmless, once. But ask about every name there is, and you walk out with the whole guest list. That's called enumeration. | Analogy (mine); [1] §VII "a search space ... is (entirely) enumerated to find active accounts" |
| 5 | Rio | So what's the front desk in WhatsApp? | — |
| 6 | Mina | Finding your friends. Share your contacts, and WhatsApp tells you which numbers have an account. | [1] §I: users can upload their address book; "In return, the user is informed which contacts are registered" |
| 7 | Mina | So a team in Vienna made a list of sixty-three billion possible phone numbers. And asked about all of them. | [1] §II-B/C, Table II: 63.17 B candidates, 245 countries |
| 8 | Rio | Come on. Something must have stopped them. | — |
| 9 | Mina | That's the twist. One university server. Five accounts. Over a hundred million numbers an hour. And no real limit. | [1] abstract: "over a hundred million phone numbers per hour without encountering blocking or effective rate limiting"; §I "the same five accounts"; §II "a single server at our university" |
| 10 | Mina | The missing piece is a rate limit. A front desk that says, that's enough questions for today. | [1] §VIII-B "Rate Limiting"; analogy mine |
| 11 | Rio | Wait. Did they read my chats? | — |
| 12 | Mina | No. Messages stayed private. But over half the accounts had a public photo. Pair faces with numbers, and someone could build a reverse phone book. | [1] Table III: 56.7% picture; §III: "effectively a 'reverse phone book'"; WhatsApp statement: messages remain end-to-end encrypted |
| 13 | Mina | And numbers stay useful. Half a billion leaked from Facebook, back in twenty twenty-one. Fifty-eight percent were still active on WhatsApp. | [1] §VI: 488,410,549 numbers, 58% (281 M) found; leaked April 2021, scraped 2019 |
| 14 | Mina | The team deleted the data, and WhatsApp added limits. Your move? Show your profile photo to contacts only. | [1] Ethics: dataset "securely deleted"; Addendum A: limits effective by early October 2025; §VIII-B: "non-public picture" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **enumeration** = "trying every possible value to see which are real"; **rate limit** = "a cap on how often you can ask".
All phone numbers shown are placeholders (+00 is not a country code). No WhatsApp logo is used.

## What I left out, and why
- The tools, protocol details and how the candidate numbers were generated: too close to a recipe, and not needed.
- "Largest data leak in history": the authors' own hypothetical framing. No criminal leak is known, so the video doesn't call it one.
- The one short ban: the paper's footnote says one temporary ban was caused by the team's own error. The video says "no real limit", not "never blocked".
- The reports that went unanswered from September 2024: a good story, but it needs both sides' statements to be fair.
- Key reuse and device details: a second idea.

## Sources
1. Gabriel K. Gegenhuber, Philipp É. Frenzel, Maximilian Günther, Johanna Ullrich, Aljosha Judmayer, "Hey there! You are using WhatsApp: Enumerating Three Billion Accounts for Security and Privacy", NDSS 2026 (venue on the paper's first page). Main text and addendum read from https://arxiv.org/abs/2511.20252 (includes WhatsApp's official statement of November 8, 2025).

The menu path "Settings → Privacy → Profile photo → My contacts" is from general knowledge, not the paper. Check it in the app before publishing.

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing shows a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("billion") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 72.3 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, peak −1.9 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed: speech bubbles covering the clerk's head; tick marks running into the next number; a guest-list step that was too short and tripped the flicker check; a tight server label; "with no blocking" changed to "all from the same internet address".
- Remaining minor points: signs or a blank panel show for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** They Found 3.5 Billion WhatsApp Accounts by Guessing 📱
- **Description:**
  Researchers found 3.5 billion WhatsApp accounts just by guessing phone numbers. 📱

  Nobody broke in. When you share your contacts, WhatsApp tells you which numbers have an account. A team from the University of Vienna and SBA Research asked about 63 billion possible numbers, from one university server, at over 100 million an hour, and no effective limit stopped them. Messages stayed end-to-end encrypted, but about 57% of accounts had a public profile photo. The researchers deleted the data, and WhatsApp has since added limits, which the team confirmed were working by early October 2025. What you can do: show your profile photo and About text to your contacts only.

  📄 Source
  • Gegenhuber, Frenzel, Günther, Ullrich, Judmayer, "Hey there! You are using WhatsApp: Enumerating Three Billion Accounts for Security and Privacy" (NDSS 2026): https://arxiv.org/abs/2511.20252

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #whatsapp #privacy #infosec #shorts
- **Tags:** cybersecurity, WhatsApp, WhatsApp privacy, enumeration, rate limiting, phone number privacy, data scraping, NDSS, infosec, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
