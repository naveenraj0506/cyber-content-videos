# A stranger could stop some rental bikes by guessing a number: v1 (for owner review)

## Mechanism summary (every scene must match this)
A rental app reads a serial number from the bike's QR code and sends it to the company's
server, which controls the bike. He et al. (Tsinghua University and others, USENIX Security
2024) found that many serial numbers are short and patterned, so valid ones could be worked
out for 56 of 92 products. Alone that is only a risk. It becomes an attack when the server
checks that someone is a valid user but not whether that device is theirs. In three e-bike
apps, one account could switch off another user's active bike. A moving e-bike would slow
and stop; a lock engaging is a greater risk. The team tested only its own devices and
accounts. 28 app bugs reported in 2022 and 2023 were fixed.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | A stranger could stop some rental bikes mid-ride... by guessing a number. | [1] §5 "Manipulating Remote Devices" (three e-bike apps); §6.4 and Table 7 (their numbers could be enumerated) |
| 2 | Rio | Wait, my bike has a number? | — |
| 3 | Mina | It's in the square code you scan. The app reads the bike's serial number, and sends it to the company. The company unlocks that bike. | [1] §2.1, §2.2 |
| 4 | Mina | But many of those numbers are short, and follow a pattern. City, batch, then one, two, three. See one, and you can guess the rest. | [1] §2.2 (6 to 9 digits), §6.1, Fig. 5 |
| 5 | Rio | So what? It's just a number. | — |
| 6 | Mina | True. On its own, it's harmless. The real hole is at the front desk. | [1] Table 1 note: "Without other vulnerabilities, ID enumeration is only a security risk" |
| 7 | Mina | Picture a hotel. You ask for the key to room twelve. The clerk sees you're a guest, and hands it over. Nobody checks if it's your room. That missing check is called access control. | The hotel is my analogy for [1] §1 "New Insights" |
| 8 | Rio | So I could open any room? | — |
| 9 | Mina | Some bike apps worked just like that. They checked you were a real user. Not which bike was yours. So a stranger's account could switch yours off. | [1] §1, §5 |
| 10 | Mina | Now the twist. A bike may just slow down and stop. But if it has a remote lock, the wheels could lock suddenly. | [1] §5: "gradually slow down and halt"; "suddenly locks and immobilizes the bicycles" |
| 11 | Rio | Did that happen to anyone? | — |
| 12 | Mina | Not in this study. Researchers in China tested only their own devices and accounts. But of ninety-two rental apps, fifty-six had numbers they could work out. | [1] "Ethics Consideration", §6.2, Table 1 |
| 13 | Mina | And one scooter app exposed its test accounts. That meant free rides, on any scooter. | [1] §5 "Payment Bypass", §6.4 (the GO-ON app; not named in the video) |
| 14 | Mina | The good news? Companies fixed the first twenty-eight app bugs. Some are adding decoy numbers. Touch too many fakes, and you're blocked. | [1] §7.1, §7.2, §7.3(3) |
| 15 | Mina | So if your ride ever slows by itself, coast to the side, get off, and report it. | Advice (mine) |
| 16 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **serial number** = "the number that names one single bike"; **access control** = "checking what each person may use".
The QR code is a made-up drawing, and 123001002 is a made-up example modelled on the paper's Fig. 5.

## What I left out, and why
- How the requests were changed, the tool's search method and the payment tricks: they would read as instructions.
- Company names: some reports weren't confirmed as fixed, and naming them adds risk without helping the viewer. The paper names them.
- Leaked user data and hijacked accounts: a second story.
- "Millions of bikes affected": the paper says "millions of users" across all products, which would overstate the bike part.

## Sources
1. Yi He, Yunchao Guan, et al., "Demystifying the Security Implications in IoT Device Rental Services", USENIX Security 2024. Read from https://www.usenix.org/system/files/usenixsecurity24-he-yi.pdf

## AI-content disclosure
The narration is synthetic (Kokoro TTS) and the visuals are cartoons generated in code. No real people or footage. YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload to be safe. Music and sound effects are generated in code. No logos or third-party images.

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word ("stranger") within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 77.5 s. The whole file decodes without errors.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, peak −3.7 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py); reviewed.
- Reviewed one frame per second of a preview and of the final video, on contact sheets. Fixed after the preview: "someone else's room" and the scooters running past the panel edge; the helmet covering cover text; captions too close together; two cards appearing before their words; "own bikes" changed to "own devices" to match the paper.
- Remaining minor point: a sign or a blank panel shows for up to ~0.3 s while the diagram screen rises or drops, same as earlier videos.
- Not checked: nobody has listened to the audio; this session can only measure it.

## YouTube metadata
- **Title:** A Stranger Could Stop Some Rental Bikes by Guessing a Number 🚲
- **Description:**
  The code on your rental bike hides a number. Some apps trusted anyone who knew it. 🚲

  Researchers led by Tsinghua University studied 92 rental apps. In 56 of them, the device numbers could be worked out. Three e-bike apps also forgot to check whose bike it was, so another account could switch it off. The team tested only its own devices and accounts. App bugs reported in 2022 and 2023 were fixed; some later reports were still being discussed when the paper came out in 2024. If your ride slows by itself, pull over safely and report it.

  📄 Source
  • He et al., "Demystifying the Security Implications in IoT Device Rental Services" (USENIX Security 2024): https://www.usenix.org/conference/usenixsecurity24/presentation/he-yi

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #ebike #scooter #appsecurity #shorts
- **Tags:** cybersecurity, rental bike, e-bike, e-scooter, QR code, access control, IDOR, app security, IoT security, USENIX Security, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
