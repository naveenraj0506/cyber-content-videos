# Production brief

## Goal
Daily YouTube Shorts (2–3 a day) that teach lesser-known cybersecurity
concepts. Each video teaches one real concept.

## Audience
Beginner-friendly: a security beginner must be able to follow every video.
Still technical enough that a security engineer learns the real mechanism.
- Use everyday analogies first (a door opening, twenty questions, a wax seal),
  then the real term once (for example "a door: really, a network port").
- At most two technical terms per video, each defined on screen.
- One idea per scene. No jargon chains.

## Topics
- Hidden gems only. Avoid well-known topics such as confused deputy, SQLi, XSS,
  phishing and Stuxnet.
- Concept first. Real incidents appear only as a short payoff at the end.
- Backlog: house keys partly copied from their sound (National University of Singapore and others, USENIX Security 2021) and skimmers hidden inside gas pumps (University of Florida, USENIX Security 2018, and UC San Diego, USENIX Security 2019), picked on 2026-12-31; both rendered 2026-12-31, awaiting review. (Wi-Fi routers whose location can be looked up (University of Maryland, 2024) and bike gears shifted by a replayed radio message (Northeastern and UC San Diego, USENIX WOOT 2024), picked 2026-12-30, covered PINs guessed from hand movements (Padua and TU Delft, USENIX Security 2022) and private phone calls sent unencrypted by satellite (UC San Diego and Maryland, ACM CCS 2025), picked 2026-12-29, smart TVs that take snapshots of their own screen (automatic content recognition, UCL/UC Davis/UC3M, ACM IMC 2024) and a hack hidden inside DNA (University of Washington, USENIX Security 2017), picked 2026-12-28, headphones overheard through a wall (InjectEave, HKUST Guangzhou and PolyU, USENIX Security 2026) and rental bikes with guessable numbers (Tsinghua University and others, USENIX Security 2024), picked 2026-12-27, ChoiceJacking (a fake charger presses "Allow" on your phone by itself, Graz University of Technology, USENIX Security 2025) and tire sensors that broadcast a fixed ID (South Carolina and Rutgers, USENIX Security 2010), picked 2026-12-26, nRootTag (a bad app makes a laptop trackable like a lost AirTag, George Mason University, USENIX Security 2025) and the straw throat (AI voices give themselves away through an impossible airway, University of Florida, USENIX Security 2022), picked 2026-12-25, WhatsApp enumeration (3.5 billion accounts found by guessing phone numbers, Vienna/SBA Research, NDSS 2026) and Mic-E-Mouse (a sensitive computer mouse picks up speech from desk vibrations, UC Irvine, ACSAC 2025), picked 2026-12-24, Private Eye (glasses reflect your screen into your webcam on video calls, Michigan/Zhejiang, IEEE S&P 2023) and DeepMasterPrints (an AI-made fingerprint that matches many people, NYU/Michigan State, IEEE BTAS 2018, plus CVE-2019-17668), picked 2026-12-23, VoltSchemer (a tampered power port makes a wireless charger send a phone inaudible voice commands, Florida, USENIX Security 2024) and AI package hallucinations (AI recommends software that doesn't exist, so an attacker can register the name, UTSA, USENIX Security 2025), picked 2026-12-22, the song that crashes hard drives (a steady tone at a drive's resonance halts reads and writes, Princeton arXiv 2017, plus CVE-2022-38392, the Rhythm Nation laptop crash) and stickers that fool a stop-sign AI (robust physical adversarial examples, Michigan/Washington/Berkeley, CVPR 2018), picked 2026-12-21, PowerSpy and skill squatting, picked 2026-12-20, the acoustic side channel on printers and keyboards leaking keystrokes by radio, picked 2026-12-19, Bubble Trouble and CAPTCHA-solving farms, picked 2026-12-18, Thermanator (heat left on keyboard keys gives away a password, UC Irvine arXiv 2018 + UC San Diego USENIX WOOT 2011) and the car CD song (a WMA song on a CD, or a phone call, takes over a car, USENIX Security 2011), picked 2026-12-17, Smudge attacks and the cold boot attack, picked 2026-12-16, Lamphone and the keyboard acoustic attack over Zoom, picked 2026-12-15, GhostTouch and Synesthesia, picked 2026-12-14, Trojan Source and DolphinAttack, picked 2026-12-13, the "forbidden attack" and Light Commands, picked 2026-12-12, Loop DoS and TikTag, picked 2026-12-11, FragAttacks and GoFetch, picked 2026-12-10, PKfail and ALPACA, picked 2026-12-09, BlastRADIUS and SMTP smuggling, picked 2026-12-08, Hertzbleed and Terrapin, picked 2026-12-07, and KeyTrap and TunnelVision, picked 2026-12-06, are rendered and awaiting review.)
- Done: Invisible Salamanders (scheduled 2026-11-28 16:00 IST), Partitioning Oracle (2026-11-28 02:55 IST), WorstFit (rendered 2026-11-30, awaiting review), Psychic Signatures (rendered 2026-11-30, awaiting review), Unicode case-mapping collisions / dotless i (rendered 2026-11-30, awaiting review), KeyTrap (rendered 2026-12-06, awaiting review), TunnelVision (rendered 2026-12-06, awaiting review), Hertzbleed (rendered 2026-12-07, awaiting review), Terrapin (rendered 2026-12-07, awaiting review), BlastRADIUS (rendered 2026-12-08, awaiting review), SMTP smuggling (rendered 2026-12-08, awaiting review), PKfail (rendered 2026-12-09, awaiting review), ALPACA (rendered 2026-12-09, awaiting review), FragAttacks (rendered 2026-12-10, awaiting review), GoFetch (rendered 2026-12-10, awaiting review), Loop DoS (rendered 2026-12-11, awaiting review), TikTag (rendered 2026-12-11, awaiting review), forbidden attack / AES-GCM nonce reuse (rendered 2026-12-12, awaiting review), Light Commands (rendered 2026-12-12, awaiting review), Trojan Source (rendered 2026-12-13, awaiting review), DolphinAttack (rendered 2026-12-13, awaiting review), GhostTouch (rendered 2026-12-14, awaiting review), Synesthesia (rendered 2026-12-14, awaiting review), Lamphone (rendered 2026-12-15, awaiting review), keyboard acoustic side channel over Zoom (rendered 2026-12-15, awaiting review), smudge attacks (rendered 2026-12-16, awaiting review), cold boot attack (rendered 2026-12-16, awaiting review), Thermanator (rendered 2026-12-17, awaiting review), car CD song / automotive attack surfaces (rendered 2026-12-17, awaiting review), Bubble Trouble (rendered 2026-12-18, awaiting review), CAPTCHA-solving farms (rendered 2026-12-18, awaiting review), acoustic side channel on printers (rendered 2026-12-19, awaiting review), keyboard electromagnetic emanations (rendered 2026-12-19, awaiting review), PowerSpy (rendered 2026-12-20, awaiting review), skill squatting (rendered 2026-12-20, awaiting review), song that crashes hard drives / acoustic resonance DoS on HDDs (rendered 2026-12-21, awaiting review), stop-sign stickers / physical adversarial examples (rendered 2026-12-21, awaiting review), VoltSchemer / wireless charger voice commands (rendered 2026-12-22, awaiting review), AI package hallucinations (rendered 2026-12-22, awaiting review), Private Eye / glasses reflections on video calls (rendered 2026-12-23, awaiting review), DeepMasterPrints / AI master fingerprints (rendered 2026-12-23, awaiting review), WhatsApp account enumeration (rendered 2026-12-24, awaiting review), Mic-E-Mouse / mouse as microphone (rendered 2026-12-24, awaiting review), nRootTag / laptop as AirTag (rendered 2026-12-25, awaiting review), deepfake voices and the straw throat (rendered 2026-12-25, awaiting review), ChoiceJacking / fake charger presses Allow (rendered 2026-12-26, awaiting review), tire sensors that broadcast an ID (rendered 2026-12-26, awaiting review), headphones overheard through a wall / InjectEave (rendered 2026-12-27, awaiting review), rental bikes with guessable numbers (rendered 2026-12-27, awaiting review), smart TV snapshots / automatic content recognition (rendered 2026-12-28, awaiting review), hack inside DNA (rendered 2026-12-28, awaiting review), covered PIN / hand movements at the ATM (rendered 2026-12-29, awaiting review), private calls from space / unencrypted satellite links (rendered 2026-12-29, awaiting review), Wi-Fi router on the map / Wi-Fi positioning (rendered 2026-12-30, awaiting review), bike gears replay attack (rendered 2026-12-30, awaiting review), the sound of your key / Keynergy (rendered 2026-12-31, awaiting review), gas-pump skimmers found by Bluetooth (rendered 2026-12-31, awaiting review).

## Backlog candidates
The routine picks the strongest candidates itself each run (no owner OK needed) and moves them into the backlog. Items 3 (TunnelVision) and 8 (KeyTrap) were moved to the backlog on 2026-12-06, items 1 (Terrapin) and 5 (Hertzbleed) on 2026-12-07, items 2 (BlastRADIUS) and 10 (SMTP smuggling) on 2026-12-08, items 7 (ALPACA) and 9 (PKfail) on 2026-12-09, items 11 (FragAttacks) and 13 (GoFetch) on 2026-12-10, items 14 (Loop DoS) and 16 (TikTag) on 2026-12-11, item 4 (forbidden attack) and new item 17 (Light Commands) on 2026-12-12, items 18 (Trojan Source) and 19 (DolphinAttack) on 2026-12-13, item 20 (GhostTouch) and new item 22 (Synesthesia) on 2026-12-14, new items 25 (Lamphone) and 26 (keyboard acoustics over Zoom) on 2026-12-15, new items 27 (smudge attacks) and 28 (cold boot) on 2026-12-16, item 29 (Thermanator) and new item 30 (car CD song) on 2026-12-17, new items 31 (Bubble Trouble) and 32 (CAPTCHA farms) on 2026-12-18, items 33 (printer acoustics) and 34 (keyboard radio leaks) on 2026-12-19, new items 35 (PowerSpy) and 36 (skill squatting) on 2026-12-20, new items 37 (song that crashes hard drives) and 38 (stop-sign stickers) on 2026-12-21, new items 41 (VoltSchemer) and 42 (AI package hallucinations) on 2026-12-22, items 43 (Private Eye) and 44 (DeepMasterPrints) on 2026-12-23, and item 45 (Mic-E-Mouse) and new item 47 (WhatsApp enumeration) on 2026-12-24, and item 48 (nRootTag) and new item 49 (straw throat) on 2026-12-25, and item 50 (tire sensor ID) and new item 51 (ChoiceJacking) on 2026-12-26, and items 52 (rental numbers) and 53 (headphones through a wall) on 2026-12-27, and new items 56 (smart TV snapshots) and 57 (hack inside DNA) on 2026-12-28, and new items 59 (covered PIN) and 60 (calls from space) on 2026-12-29, and items 61 (router on the map) and 62 (bike gears) on 2026-12-30, and new items 64 (sound of your key) and 65 (gas-pump skimmer) on 2026-12-31; the other numbers are kept so earlier notes still match.

Added 2026-12-03 (second set).
6. **Raccoon attack (CVE-2020-1968):** the TLS standard (up to 1.2) encourages handling the Diffie-Hellman secret in a way whose timing depends on its value, so handshakes leak the secret's most significant bits; if a server reuses its DH key, enough of those leaks let an attacker recover the premaster secret (via the Hidden Number Problem) and decrypt the session. Merget et al., USENIX Security 2021. https://www.usenix.org/conference/usenixsecurity21/presentation/merget · https://github.com/CVEProject/cvelistV5/blob/main/cves/2020/1xxx/CVE-2020-1968.json Update 2026-12-22: the full paper now loads at https://www.usenix.org/system/files/sec21-merget.pdf, so this one can be sourced.

Added 2026-12-09 (third set).
12. **SSID Confusion (CVE-2023-52424):** the Wi-Fi network name (SSID) is not always used to derive the session keys and isn't exchanged in a protected way, so an attacker can trick a device into connecting to an unintended or untrusted network. https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/52xxx/CVE-2023-52424.json (Gollier and Vanhoef, WiSec 2024; the paper PDF was blocked from this session, so check it before producing)

Added 2026-12-10 (fourth set).
15. **BLUFFS (CVE-2023-24023):** a man-in-the-middle can force two Bluetooth devices to agree on a short, weak session key, which "might lead to discovery of the encryption key and live injection"; it sits in the Bluetooth Core Specification itself (4.2 through 5.4), and the paper's title frames it as breaking Bluetooth's forward and future secrecy. "BLUFFS: Bluetooth Forward and Future Secrecy Attacks and Defenses" (ACM paper linked from the CVE record). https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/24xxx/CVE-2023-24023.json · https://dl.acm.org/doi/10.1145/3576915.3623066 · Bluetooth SIG notice https://www.bluetooth.com/learn-about-bluetooth/key-attributes/bluetooth-security/bluffs-vulnerability/ (only the CVE record and the paper's title were checked this run; read the paper before producing)

Added 2026-12-12 (fifth set).
17. ~~Light Commands~~ (moved to the backlog and rendered 2026-12-12).
18. ~~Trojan Source~~ (moved to the backlog and rendered 2026-12-13).
19. ~~DolphinAttack~~ (moved to the backlog and rendered 2026-12-13).

Added 2026-12-13 (sixth set).
20. ~~GhostTouch~~ (moved to the backlog and rendered 2026-12-14).
21. **LogoFAIL (CVE-2023-40238 and related):** the boot logo a PC shows at power-on is parsed by firmware image decoders before the operating system starts; a crafted logo image can corrupt memory during boot (an integer signedness bug in the BMP decoder of InsydeH2O on certain Lenovo devices), below every OS-level defence. https://github.com/CVEProject/cvelistV5/blob/main/cves/2023/40xxx/CVE-2023-40238.json · Insyde advisory SA-2023053 https://www.insyde.com/security-pledge/SA-2023053 · Binarly write-up (linked from the CVE record) https://binarly.io/posts/finding_logofail_the_dangers_of_image_parsing_during_system_boot/index.html (only the CVE record was read this run; read the advisory and write-up before producing) Update 2026-12-14: the Insyde advisory, Binarly write-up, CERT/CC note, AMI and Phoenix advisories and NetApp page were all blocked from this session; the CVE records for CVE-2023-39538/39539 (AMI AptioV, BMP and PNG logos) and CVE-2023-5058 (Phoenix SecureCore, "user-supplied splash screen during system boot", "arbitrary code execution") were readable. Not enough to source "before the OS / bypasses Secure Boot", so it was skipped again.

Added 2026-12-14 (seventh set).
22. ~~Synesthesia~~ (screen content leaking through sound; Genkin et al., IEEE S&P 2019, arXiv 1809.02629): picked and rendered 2026-12-14.
23. **Pixnapping (CVE-2025-48561):** a malicious Android app can read pixels other apps show on screen through a side channel, with no extra permissions; coverage says it stole Google Authenticator 2FA codes in under 30 seconds on Pixel 6–9 and a Galaxy S25. Big-name hook (2FA codes) and very recent. CVE record (read): "possible way to access data displayed on the screen due to side channel information disclosure ... User interaction is not needed" https://github.com/CVEProject/cvelistV5/blob/main/cves/2025/48xxx/CVE-2025-48561.json · Android Security Bulletin September 2025 https://source.android.com/security/bulletin/2025-09-01 (only the CVE record was read this run; the 2FA/timing details are from press coverage, so read the paper, "Pixnapping: Bringing Pixel Stealing out of the Stone Age", ACM CCS 2025, before producing) Update 2026-12-15: pixnapping.com, escholarship.org (the open-access copy) and source.android.com were all blocked from this session, so it was skipped again.

Added 2026-12-15 (eighth set).
24. **Video-based cryptanalysis:** a device's power LED gets slightly brighter or dimmer as the CPU works, so ordinary video of the LED can leak a secret key; the camera's rolling shutter lifts the sampling from 60 to about 60,000 measurements a second. Demos: a 256-bit ECDSA key from a smart card via a hijacked Internet-connected security camera 16 m from the card reader's LED, and a SIKE key from a Galaxy S8 via the power LED of USB speakers on the same USB hub, filmed with an iPhone 13 Pro Max. Nassi et al., IEEE S&P 2024. Abstract (read): https://eprint.iacr.org/2023/923 (the PDF there is behind a bot check, so find another official copy before producing)
25. ~~Lamphone~~ (speech from a desk lamp's bulb; USENIX Security 2022, https://www.usenix.org/system/files/sec22-nassi.pdf): picked and rendered 2026-12-15.
26. ~~Keyboard acoustics over Zoom~~ (Harrison, Toreini, Mehrnezhad, IEEE EuroS&P Workshops 2023, https://arxiv.org/abs/2308.01074): picked and rendered 2026-12-15.

Added 2026-12-16 (ninth set).
27. ~~Smudge attacks~~ (Aviv et al., USENIX WOOT 2010, https://www.usenix.org/legacy/event/woot10/tech/full_papers/Aviv.pdf): picked and rendered 2026-12-16.
28. ~~Cold boot attack~~ (Halderman et al., USENIX Security 2008, https://www.usenix.org/legacy/event/sec08/tech/full_papers/halderman/halderman.pdf): picked and rendered 2026-12-16.
29. ~~Thermanator~~ (picked and rendered 2026-12-17; venue still unconfirmed, so the video cites arXiv plus the peer-reviewed USENIX WOOT 2011 keypad study). **Thermanator:** a thermal camera reads which keys were just pressed from the heat fingers leave on a keyboard: all keys of a password up to ~30 s after typing, some up to 1 minute later, read by non-expert volunteers from thermal images; hunt-and-peck typists are most exposed; the key order is not reliably recovered. Pairs with the smudge Short ("what your fingers leave behind"). Kaczmarek, Ozturk, Tsudik (UC Irvine), arXiv 1806.10189 (read in full): https://arxiv.org/abs/1806.10189 (the arXiv copy doesn't name a venue; confirm the peer-reviewed version before producing)

Added 2026-12-17 (tenth set).
30. ~~Car CD song~~ (a WMA song on a CD that plays fine on a PC took over a car's media player and sent its own CAN messages; a phone call playing an audio "song" did the same; Checkoway et al., USENIX Security 2011, https://www.usenix.org/legacy/event/sec11/tech/full_papers/Checkoway.pdf): picked and rendered 2026-12-17.

Added 2026-12-18 (eleventh set).
31. ~~Bubble Trouble~~ (pencil-filled bubbles identify who filled them; Calandrino, Clarkson, Felten, USENIX Security 2011, https://www.usenix.org/legacy/event/sec11/tech/full_papers/Calandrino.pdf): picked and rendered 2026-12-18.
32. ~~CAPTCHA-solving farms~~ (bots outsource CAPTCHAs to paid human workers; Motoyama et al., USENIX Security 2010, https://www.usenix.org/legacy/event/sec10/tech/full_papers/Motoyama.pdf): picked and rendered 2026-12-18.
33. ~~Acoustic side channel on printers~~ (Backes et al., USENIX Security 2010, https://www.usenix.org/legacy/event/sec10/tech/full_papers/Backes.pdf, read in full): picked and rendered 2026-12-19.
34. ~~Keyboards leak keystrokes by radio~~ (Vuagnoux and Pasini, USENIX Security 2009, https://www.usenix.org/legacy/event/sec09/tech/full_papers/vuagnoux.pdf, read in full): picked and rendered 2026-12-19.

Added 2026-12-20 (twelfth set).
35. ~~PowerSpy~~ (location from a phone's power meter; Michalevsky, Schulman, Veerapandian, Boneh, Nakibly, USENIX Security 2015, read in full from https://arxiv.org/abs/1502.03182): picked and rendered 2026-12-20.
36. ~~Skill squatting~~ (Alexa mishears skill names; Kumar et al., USENIX Security 2018, read in full from https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-kumar.pdf): picked and rendered 2026-12-20.

Added 2026-12-21 (thirteenth set).
37. ~~Song that crashes hard drives~~ (Shahrad et al., "Acoustic Denial of Service Attacks on HDDs", Princeton, read in full from https://arxiv.org/abs/1712.07816, plus CVE-2022-38392 https://github.com/CVEProject/cvelistV5/blob/main/cves/2022/38xxx/CVE-2022-38392.json): picked and rendered 2026-12-21.
38. ~~Stop-sign stickers~~ (Eykholt et al., CVPR 2018, read in full from https://arxiv.org/abs/1707.08945): picked and rendered 2026-12-21.
39. **AquaSonic:** sound travels far underwater, so an underwater data centre's drives can be attacked acoustically: RAID 5 throughput cut 17% to 100%, a distributed file system node dropped after 2.4 minutes of sound, load balancers tricked into sending up to 74% of work to one server. Natural sequel to item 37. IEEE S&P 2024 (per arXiv comments). Abstract read: https://arxiv.org/abs/2404.11815 (read the full paper before producing)
40. **Fansmitter:** malware sends data out of an air-gapped computer with no speakers by changing its fan speed, so the fan's noise carries bits to a nearby phone's microphone. Guri et al., Ben-Gurion University. Abstract read: https://arxiv.org/abs/1606.05915 (the arXiv copy names no venue; confirm the peer-reviewed version and read the full paper before producing)

Added 2026-12-22 (fourteenth set).
41. ~~VoltSchemer~~ (a wireless charger hijacked through its power port; Zhan et al., USENIX Security 2024, https://arxiv.org/abs/2402.11423): picked and rendered 2026-12-22.
42. ~~AI package hallucinations~~ (Spracklen et al., USENIX Security 2025, https://arxiv.org/abs/2406.10279): picked and rendered 2026-12-22.
43. ~~Glasses that leak your screen (Private Eye)~~ (Long et al., IEEE S&P 2023, https://arxiv.org/abs/2205.03971): picked and rendered 2026-12-23.
44. ~~DeepMasterPrints~~ (Bontrager et al., IEEE BTAS 2018, https://arxiv.org/abs/1705.07386): picked and rendered 2026-12-23.

Added 2026-12-23 (fifteenth set).
45. ~~Mic-E-Mouse~~ (Fakih et al., ACSAC 2025, https://arxiv.org/abs/2509.13581): picked and rendered 2026-12-24.
46. **SonarSnoop:** a phone's own speaker plays sound you can't hear and its microphone records the echo off your finger, like sonar, which cut the number of unlock patterns to try on a Samsung S4 by up to 70%. Cheng et al. Abstract read: https://arxiv.org/abs/1808.10250 (no venue checked; confirm it and read the full paper before producing; pairs with the smudge attack Short) Update 2026-12-24: the arXiv copy says only that it was submitted to USENIX Security and CCS in 2018, so the venue is still unconfirmed. It tested 12 common patterns on one phone model, and the app needs microphone access.

Added 2026-12-24 (sixteenth set).
47. ~~WhatsApp enumeration~~ (Gegenhuber et al., NDSS 2026, https://arxiv.org/abs/2511.20252): picked and rendered 2026-12-24.
48. ~~nRootTag~~ (Chen et al., USENIX Security 2025, https://www.usenix.org/system/files/usenixsecurity25-chen-junming.pdf): picked and rendered 2026-12-25.

Added 2026-12-25 (seventeenth set).
49. ~~The straw throat~~ (deepfake voices detected through the vocal tract; Blue et al., USENIX Security 2022, https://www.usenix.org/system/files/sec22-blue.pdf): picked and rendered 2026-12-25.
50. ~~Tire sensors that broadcast an ID~~ (Rouf et al., USENIX Security 2010, https://www.usenix.org/legacy/event/sec10/tech/full_papers/Rouf.pdf): picked and rendered 2026-12-26.

Added 2026-12-26 (eighteenth set).
51. ~~ChoiceJacking~~ (a charger that accepts the phone's data prompt itself; Draschbacher et al., USENIX Security 2025, https://www.usenix.org/system/files/usenixsecurity25-draschbacher.pdf): picked and rendered 2026-12-26.
52. ~~Rental scooters and bikes with guessable numbers~~ (He et al., USENIX Security 2024, https://www.usenix.org/system/files/usenixsecurity24-he-yi.pdf): picked and rendered 2026-12-27.
53. ~~Headphones overheard through a wall~~ (Yan et al., USENIX Security 2026, https://www.usenix.org/system/files/usenixsecurity26-yan-haoran.pdf): picked and rendered 2026-12-27.

Added 2026-12-27 (nineteenth set).
54. **Your laptop's microphone is also a radio station:** the tiny digital microphones in laptops and smart speakers leak what they hear as radio pulses, which an ordinary FM radio receiver can turn back into sound; spoken digits were recognised with up to 94.2% accuracy from 2 m away, with the laptop behind a 25 cm concrete wall, and a copper-tape antenna worked too. Onishi et al. (University of Electro-Communications and University of Florida), USENIX Security 2025. Abstract read; the full PDF loads: https://www.usenix.org/system/files/usenixsecurity25-onishi.pdf (close to item 53, so leave a gap of a few weeks)
55. **The USB hub that gossips (HubBub):** devices sharing one USB hub have to take turns, and the small delays reveal what the others are doing: websites visited, what a camera sees moving, and keystrokes, with 85% to 99% accuracy. Wan et al. (Purdue University and CUHK), USENIX Security 2025. Abstract read; the full PDF loads: https://www.usenix.org/system/files/usenixsecurity25-wan.pdf (read the rest before producing)

Added 2026-12-28 (twentieth set).
56. ~~Smart TV snapshots~~ (automatic content recognition works even when the TV is just a screen for a laptop; Anselmi, Vekaria et al., ACM IMC 2024, https://arxiv.org/abs/2409.06203): picked and rendered 2026-12-28.
57. ~~Hack inside DNA~~ (synthesised DNA that took over a test computer; Ney et al., USENIX Security 2017, https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-ney.pdf): picked and rendered 2026-12-28.
58. **The invisible permission box (TapTrap):** an Android app with no permissions uses the animation between two screens to hide a sensitive pop-up, so you tap something you can't see. 76.3% of 99,705 Play Store apps were vulnerable, all 20 people in a user study missed at least one version, and it led to two CVEs. No use in the wild was found. Beer et al. (TU Wien and University of Bayreuth), USENIX Security 2025. Abstract read: https://www.usenix.org/conference/usenixsecurity25/presentation/beer (read the full paper and check what is fixed before producing; leave a gap after the ChoiceJacking Short)

Added 2026-12-29 (twenty-first set).
59. ~~Covered PIN~~ (software guesses a PIN from the movements of a hand that hides the keys; Cardaioli et al., USENIX Security 2022, https://www.usenix.org/system/files/sec22-cardaioli.pdf): picked and rendered 2026-12-29.
60. ~~Private calls from space~~ (unencrypted satellite links; Zhang et al., ACM CCS 2025, https://par.nsf.gov/biblio/10655870): picked and rendered 2026-12-29.
61. ~~Wi-Fi router on the map~~ (anyone could look up a router's location; Rye and Levin, University of Maryland, https://arxiv.org/abs/2405.14975): picked and rendered 2026-12-30.
62. ~~Bike gears shifted by a stranger~~ (replay attack on wireless gears; Motallebighomi et al., USENIX WOOT 2024, https://www.usenix.org/system/files/woot24-motallebighomi.pdf): picked and rendered 2026-12-30.

Added 2026-12-30 (twenty-second set).
63. **The train brakes that trusted any radio (CVE-2025-1727):** a box on the last car of US freight trains takes brake commands by radio, protected only by a checksum, which proves a message arrived intact, not who sent it. CISA says forged commands could cause a sudden stop or brake failure; it knows of no real attacks, and the rail industry is working on replacement equipment. CVE record and CISA advisory (read): https://github.com/CVEProject/cvelistV5/blob/main/cves/2025/1xxx/CVE-2025-1727.json · https://github.com/cisagov/CSAF/blob/develop/csaf_files/OT/white/2025/icsa-25-191-10.json (find one more primary source on how the device works, keep it to the idea and the fix, and leave a gap after the bike-gears Short)

Added 2026-12-31 (twenty-third set).
64. ~~The sound of your key~~ (lock clicks plus a blurry video narrow down a house key; Ramesh et al., USENIX Security 2021, https://www.usenix.org/system/files/sec21-ramesh.pdf): picked and rendered 2026-12-31.
65. ~~Skimmer hidden inside a gas pump~~ (its Bluetooth gives it away; Scaife et al., USENIX Security 2018, https://www.usenix.org/system/files/conference/usenixsecurity18/sec18-scaife.pdf, and Bhaskar et al., USENIX Security 2019, https://www.usenix.org/conference/usenixsecurity19/presentation/bhaskar): picked and rendered 2026-12-31.
66. **Your old phone number still opens your accounts:** carriers give disconnected numbers to new customers. Of 259 numbers offered at two US carriers, 171 were tied to existing accounts at popular websites, which could let the new owner take them over. Lee and Narayanan (Princeton), APWG eCrime 2021. Strong everyday hook. https://recyclednumbers.cs.princeton.edu/ (only a search summary was seen; the Princeton sites were blocked, so read the paper before producing)

## Accuracy (strict)
- Every claim is checked against primary sources (papers, CVE advisories,
  vendor docs), fetched only from official or author-hosted copies.
- Sources are listed in each video's script.md.
- No assumptions and no invented stories. If a claim can't be verified, it's left out.

## Storytelling
- Format: cartoon characters Rio and Mina talk on the rooftop; a glowing screen
  rises for diagram moments.
- Not a textbook reading. Hook with stakes → open question → basics → twist →
  mechanism → real-world payoff → fix → CTA ("Follow for more hidden gems").
- Keep open loops, use short punchy lines and pauses, and put sound cues on twists.
- 60–90 s.

## Visual style
- 1080×1920, 30 fps, H.264 MP4. Dark navy background, faint grid, glowing
  yellow diagrams.
- Bold captions word by word: white, with the key word in yellow.
- Progress bar at the top. "◆ 0xLore" brand watermark top-right; no topic header.
- Cover image (cover.jpg) for every Short, branded 0xLore.
- AI voiceover. Music must be royalty-free or generated in code.

## Posting schedule (YouTube, Asia/Calcutta)
Based on Metricool's best-time data for the channel (checked 2026-11-28):
- 2 a day: **10:00** and **16:00**
- 3 a day: **10:00**, **13:00**, **16:00**
- Weekdays are much stronger than weekends. The 16:00 slot peaks every day.

## Published log
| Date (IST) | Topic | Metricool post |
|---|---|---|
| 2026-11-28 02:55 | Partitioning Oracle (v3.1), published on request | id 444874944 |
| 2026-11-28 16:00 | Invisible Salamanders (v3) | id 444814380 |

## Production QA checklist (every video, before it's sent for review)
1. **Before writing:** one-paragraph mechanism summary from the source. Every
   scene and visual must match it, not just every sentence.
2. **Automatic checks in the renderer (the render aborts on failure):** text
   inside the safe zone (x 40–1040, y 250–1540), captions fit (auto-shrink), no
   overlay flicker, no empty diagram screen over 0.25 s, hook within 1.5 s,
   end tail ≤ 1.8 s, length ≤ 90 s.
3. **Output format:** 1080×1920 9:16, SAR 1:1, 30 fps, H.264 yuv420p (high
   profile), AAC 48 kHz stereo, −14 LUFS (±1). Cover 1080×1920, with its text
   inside the centre 4:5 crop.
4. **After rendering:** review one frame per second. Check that the title and
   cover don't overclaim, and that the facts in the visuals match the sources.
   Send the QA results with the video.

## Platform safe zones (Shorts / Reels)
- Top ~250 px: status bar and search/menu icons. Only the watermark (top
  centre) goes here.
- Bottom ~380 px: channel name, caption text, sound/remix bar. Characters' feet
  can go here; never text.
- Right ~140 px of the lower half: like/comment/share buttons.
