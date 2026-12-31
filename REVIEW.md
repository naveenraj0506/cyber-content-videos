# Review batch: 2026-12-31

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both were newly researched this run, and both are about something people do every week. **The key Short** starts from a sound everyone knows, has a simple analogy (a music box), a twist (sound isn't enough, so add video) and a funny, useful payoff (jingling keys help, singing doesn't). **The gas-pump Short** is about people's money, has a real police result (64 skimmers recovered) and a neat reversal: the thief's shortcut gives the hiding place away. The other candidates were weaker: TapTrap needs a gap after the fake-charger Short, the train-brake topic needs one after the bike Short, the laptop-microphone topic is too close to the headphones Short, and several older ones have been blocked. Both picks are under "Backlog" in BRIEF.md (items 64 and 65).

## 1. The sound of your key can help copy it
- **Title:** The Sound of Your Key Can Help Copy It 🔑
- **Length:** 69.5 s
- **Hook:** "The sound of your key... could help a stranger copy it."
- **Summary:** Pins in a lock click as they drop off the bumps on your key, like a music box. The cuts are really a number, the keycode (term 1), and the clicks leak part of it: a side channel (term 2). A team led from Singapore (USENIX Security 2021) recorded over 3,600 key insertions, and sound alone ruled out three in four keys. Twist: adding what a blurry video shows cut the list to about 60, and under ten for 6 of 75 keys. Talking and barking didn't hide the clicks, but other jingling keys made it much harder. Payoff: a 2008 team had already worked out keys from pictures. Fix: keep keys on a bunch and out of photos.
- **Files:** `videos/2026-12-31-sound-of-your-key/video.mp4`, `videos/2026-12-31-sound-of-your-key/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −0.8 dBFS; preview frames of each scene and one frame per second of the final video reviewed, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **It was a lab test, and I found no real burglary that used it.** The video says so. The title says "can help copy", not "can copy". (b) The video step was partly simulated, which only the description says. (c) The right key was on the short list 92% of the time, shown on screen. (d) I couldn't open the 2008 paper, so that line rests on the 2021 paper's account of it. (e) The advice to use a bunch of keys follows from the results; the authors don't give it as a tip.

## 2. This gas pump could be copying your card
- **Title:** This Gas Pump Could Be Copying Your Card ⛽
- **Length:** 68.9 s
- **Hook:** "This gas pump could be copying your card... and it looks completely normal."
- **Summary:** Some thieves hide a skimmer (term 1) inside the pump, on the wires behind the card slot, so there's nothing to spot. It uses the pump's power and can stay for up to six months. Many have Bluetooth, so the thief collects card numbers from a parked car. Twist: Bluetooth answers when called, like Marco Polo. Researchers (USENIX Security 2019) scanned 1,185 gas stations in six states and found 64 skimmers, all recovered by police. A phone scan isn't a safe check, though: harmless gadgets answer too, and the cash-machine skimmers New York police found had no wireless. Fix: pay inside and check your statement.
- **Files:** `videos/2026-12-31-gas-pump-skimmer/video.mp4`, `videos/2026-12-31-gas-pump-skimmer/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −1.1 dBFS; preview frames of each scene and one frame per second of the final video reviewed, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **The studies are from 2018 and 2019.** Newer pumps may take chip or tap payments, which I didn't research. The description says pumps have changed. (b) The 2019 paper's PDF was blocked here, so its facts come from the official abstract. (c) "Six months" is the longest case police described, not the average; the screen says so. (d) Paying inside isn't perfect, since shop terminals can be skimmed too. Only the description says that. (e) The PIN Short also mentions skimmers, so post them a few weeks apart.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post the gas-pump Short just before a travel weekend.** More people are filling up, and it's easy to send to family. Pin: "Do you pay at the pump or inside?"
2. **Pin a one-word question on the key Short:** "How many keys are on your ring?" Anyone can answer it, and the answer ties back to the payoff.

## Notes
- **55 finished Shorts are now waiting for review** (53 from earlier batches plus these 2). At 2 a day that's almost 4 weeks of posts. Approving a batch would help the channel more than new renders.
- Both videos are inside the 60 to 75 s sweet spot.
- New candidate in BRIEF.md: old phone numbers that still open their previous owner's accounts (Princeton). It has a strong hook, but the paper was blocked here.

---

# Earlier batch: 2026-12-30 (router on the map, bike gears), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both papers load in full, and each has a hook anyone gets. **The router Short** is about a box in almost every home, has a twist that includes everyone (you don't need an Apple device), and ends with a fix that takes a minute. **The bike Short** has a clear twist (the message was encrypted, and it didn't matter), a memorable analogy (a parrot at the door), and brings in cycling fans. The other candidates were weaker: TapTrap needs a gap after the fake-charger Short, the laptop-microphone topic is too close to the headphones Short, USB hubs are harder to picture, and several older ones have been blocked. Both picks are under "Backlog" in BRIEF.md (items 61 and 62).

## 1. Your Wi-Fi router may be on a world map
- **Title:** Your Wi-Fi Router May Be on a World Map 🗺️
- **Length:** 61.1 s
- **Hook:** "Your router may be on a world map... that anyone could search."
- **Summary:** Phones use Wi-Fi routers the way sailors use lighthouses. Each router calls out an ID number, the BSSID (term 1), and passing phones report the number and the place. Apple's list told anyone where a router was. Two University of Maryland researchers guessed numbers, and each hit also gave up to 400 neighbors: over 2 billion in a year. Twist: a neighbor's iPhone is enough, and a router you take along shows up at your new home. Payoff: Apple added an opt-out after their report, and Starlink had begun shuffling its routers' numbers. Fix: add "_nomap" to your Wi-Fi name, and get a new router when you move.
- **Files:** `videos/2026-12-30-router-on-the-map/video.mp4`, `videos/2026-12-30-router-on-the-map/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −0.8 dBFS; preview frames of each scene and one frame per second of the final video reviewed, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **Apple may have tightened access since the 2024 paper.** I couldn't check, so the video uses the past tense and the description says rules may have changed. (b) Apple's own help page was blocked here. The "_nomap" advice comes from the paper; a search summary of Apple's page agrees and adds that it doesn't work for hidden networks. That would make a good pinned comment. (c) It names Apple, Google and Starlink, as the paper does. (d) "Two billion" counts IDs; one router can have several. The screen says so. (e) I couldn't open a page confirming the venue (search results say IEEE S&P 2024), so the video names only the university and year.

## 2. A stranger could shift your bike's gears
- **Title:** A Stranger Could Shift Your Bike's Gears 🚴
- **Length:** 63.6 s
- **Hook:** "This bike could change gear... because a stranger told it to."
- **Summary:** Some high-end bikes shift by radio. The message was scrambled, so nobody could read or fake it. Twist: you don't need to. Like a parrot repeating "open the door", a recording works just as well: a replay attack (term 1). Researchers from Northeastern and UC San Diego (USENIX WOOT 2024) did it to Shimano gears from up to 10 meters, and a recording still worked two months later. In a race, two recordings would be enough to control a rival's gears. The cure is the rolling code (term 2) used by many car keys. Payoff: Shimano confirmed the problem and began work on a fix. Tip: update your bike.
- **Files:** `videos/2026-12-30-bike-gears-replay/video.mp4`, `videos/2026-12-30-bike-gears-replay/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −2.4 dBFS; preview frames of each scene and one frame per second of the final video reviewed, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **A fix has probably shipped.** Press reports say Shimano released new firmware from August 2024, but its site was blocked here, so the video says only that work on a fix began. (b) The title says "your bike's gears", but only wireless ones are affected; the video says "some fancy ones" straight away. (c) It was a lab test on Shimano's 105 and Dura-Ace gears. I found no real race where it happened, and the screen says so. (d) Please listen to the word "Shimano"; I spelled it differently for the voice. (e) Its title is close to the rental-bike Short's, so post them a few weeks apart.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Pin the fix on the router Short:** "Add _nomap to the very end of your Wi-Fi name, then reconnect your devices. Did you rename yours?" People can copy it, and it invites replies.
2. **Post the bike Short during a big race week** (the spring classics start around March, the Tour de France is in July). Cycling fans are searching then, and it also creates the gap from the rental-bike Short.

## Notes
- **53 finished Shorts are now waiting for review** (51 from earlier batches plus these 2). At 2 a day that's almost 4 weeks of posts. Approving a batch would help the channel more than new renders.
- Both videos are inside the 60 to 75 s sweet spot.
- New candidate in BRIEF.md: US freight-train brakes that accepted radio commands from anyone (CVE-2025-1727, CISA advisory).

---

# Earlier batch: 2026-12-29 (cover your PIN, calls from space), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both were newly researched this run, and both main papers loaded in full. **The PIN Short** is about something almost everyone does, challenges a habit people trust, and ends with a fix they can use today. **The satellite Short** has a very visual "wait, what?" hook, a recent disclosure (October 2025), a household name that fixed the problem, and a twist (TV shows were better protected than phone calls). The existing candidates were weaker: the laptop-microphone topic is too close to the headphones Short, USB hubs are harder to picture, TapTrap needs a gap after the fake-charger Short, and several older ones have been blocked. Both picks are under "Backlog" in BRIEF.md (items 59 and 60).

## 1. You cover your PIN. Is it enough?
- **Title:** You Cover Your PIN. Is It Enough? 🏧
- **Length:** 63.7 s
- **Hook:** "Covering your PIN at the cash machine may not be enough."
- **Summary:** Like a puppet, a covered hand still shows how the hidden fingers move, and the beeps show when. Researchers in Padua and Delft (USENIX Security 2022) filmed 58 volunteers and trained a neural network (term 1). In three tries it guessed 30% of 5-digit and 41% of 4-digit PINs; people got about 8%. Twist: how you cover matters. A hand on its side: 53% guessed. A hand raised over the whole pad: 7%. Payoff: New York police really have found skimmers (term 2) working with cameras hidden behind the lights. Fix: make a roof over every key.
- **Files:** `videos/2026-12-29-cover-your-pin/video.mp4`, `videos/2026-12-29-cover-your-pin/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −3.0 dBFS; preview frames of each scene and one frame per second of the final video reviewed, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **53% and 7% come from the study's best-scoring set-up, with a small test group.** Other set-ups gave 30% vs 12% and 12% vs 10%. The advice holds in all three, but the gap is smaller. The screen notes the small group. (b) It was a simulated machine, and I found no evidence that criminals use this software. The video says "test machine" but doesn't say outright that no real cases are known. (c) The police cases are from 2016 and 2017, as shown on screen. (d) The "hand on its side" drawing is simplified and leaves more keys visible than a careful person would.

## 2. Private phone calls were raining down from space
- **Title:** Private Phone Calls Were Raining Down From Space 🛰️
- **Length:** 66.4 s
- **Hook:** "Private phone calls were raining down from space... with no lock on them."
- **Summary:** Remote phone towers send calls by satellite, a hop called backhaul (term 1). But a satellite is like someone shouting from a rooftop. Researchers at UC San Diego and Maryland (ACM CCS 2025) used about $650 of parts to scan 39 satellites. Half of the links had no lock. In nine hours they saw 2,711 T-Mobile users' numbers, plus texts and calls, so they stopped and called their lawyers. Twist: satellite TV has been locked for decades. The missing lock is encryption (term 2). Payoff: T-Mobile quickly fixed it. Fix: use an end-to-end encrypted app for private calls.
- **Files:** `videos/2026-12-29-calls-from-space/video.mp4`, `videos/2026-12-29-calls-from-space/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, peak −3.4 dBFS; preview frames of each scene and one frame per second of the final video reviewed, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **It names T-Mobile.** The paper does too, and the video says it fixed the problem quickly. (b) The title doesn't say it affected only calls through certain remote towers. The video and description do. (c) The project website was blocked here, so I couldn't check which other companies have fixed their links. (d) This story had press coverage in October 2025, so it's less hidden than most. (e) Please listen to the word "backhaul"; I spelled it differently for the voice.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Start a "Try This Today" playlist** with the PIN, TV and fake-charger Shorts. Each ends with something viewers can do in a minute, which suits saving and sharing with family.
2. **Pin a question on the PIN Short:** "Be honest: side hand, roof hand, or no hand?" It's quick to answer. Post it on a weekday at 16:00, the strongest slot.

## Notes
- **51 finished Shorts are now waiting for review** (49 from earlier batches plus these 2). At 2 a day that's over 3 weeks of posts. Approving a batch would help the channel more than new renders.
- Both videos are inside the 60 to 75 s sweet spot.
- New candidates in BRIEF.md: Wi-Fi routers whose location can be looked up (University of Maryland), and wireless bike gears that can be shifted by someone else (USENIX WOOT 2024).

---

# Earlier batch: 2026-12-28 (TV snapshots, hack inside DNA), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both were newly researched this run, and both papers loaded in full. **The TV Short** is about something in most living rooms, has an analogy everyone knows (apps that name a song), a twist people can check at home (it still tracks when the TV is only a laptop screen), and a fix that takes a minute and was shown to work. **The DNA Short** has the strongest "wait, what?" hook on the list, brings in science viewers, and has two honest turns: the team planted the bug, but then found real ones. The existing candidates were weaker: the laptop-microphone topic is too close to the headphones Short, USB hubs are harder to picture, AquaSonic repeats the hard-drive topic, and several older ones have been blocked. Both picks are under "Backlog" in BRIEF.md (items 56 and 57).

## 1. Your TV may be taking snapshots of its own screen (automatic content recognition)
- **Title:** Your TV May Be Taking Snapshots of Its Own Screen 📺
- **Length:** 78.4 s
- **Hook:** "Your TV may be taking snapshots of its own screen... while you watch."
- **Summary:** Like an app that names a song, many smart TVs can name what's on their screen. The TV grabs frames, turns them into a fingerprint (term 1), and the maker matches it with a library of shows and ads: automatic content recognition (term 2). Researchers from University College London, UC Davis and UC3M (ACM IMC 2024) tested two big brands. Twist: it kept going with a laptop or console plugged in, yet went quiet inside Netflix and YouTube. Payoff: US regulators sued Vizio over this in 2017. Fix: turn off "viewing information"; the tracking traffic then stopped completely.
- **Files:** `videos/2026-12-28-tv-takes-snapshots/video.mp4`, `videos/2026-12-28-tv-takes-snapshots/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, peak −0.5 dBFS (higher than usual); one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **The researchers couldn't read the messages,** only when and how much was sent. The video says so. (b) The Vizio case comes from the paper's account of it; the FTC's own page was blocked here. (c) **There is newer news I left out.** Search summaries of the Texas Attorney General's press releases say Samsung (February 2026) and LG (May 2026) agreed to ask Texans before collecting this data. The site was blocked here, so please check it; it would make a good pinned comment. (d) The tests are from 2024, and menus change. The description says setting names vary. (e) The video names Vizio, Netflix and YouTube. Samsung and LG are named only in the description.

## 2. Scientists hid a hack inside real DNA
- **Title:** Scientists Hid a Hack Inside Real DNA 🧬
- **Length:** 79.1 s
- **Hook:** "Scientists hid a hack inside real DNA... and it took over a computer."
- **Summary:** DNA is a message in four letters, so computer code can be spelled in it. A DNA sequencer (term 1) turns the strand into a text file, and software opens it. The piece was too long for its box, spilled over and was obeyed: a buffer overflow (term 2). The University of Washington team (USENIX Security 2017) got remote control, with $89 of DNA. Twist: they had planted that bug and switched off protections. But 3 of 13 real DNA programs had the same kind of bug. Payoff: 37 copies of their hack turned up in another team's results. Lesson: check everything you read, even from a test tube.
- **Files:** `videos/2026-12-28-hack-inside-dna/video.mp4`, `videos/2026-12-28-hack-inside-dna/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, peak −1.6 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **The title and cover don't say it was a lab test on a computer the team weakened itself.** The video says so clearly at about 0:48, and the description says so too. (b) It's a 2017 study, so the video shows the year, and I didn't check whether the three programs are fixed. (c) No real-world attack like this is known to me, and I didn't invent one; the 37 stray copies are the real incident. (d) "DNA made to order" shouldn't trigger any policy issue, but it is the one science-lab topic on the channel.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post the TV Short this week, in a 16:00 slot.** New TVs are being set up after the holidays, and the fix is easy to pass on. Pin: "Did you find the setting? Tell us your TV brand and what it's called." The answers help other viewers and bring them back.
2. **Start an "Impossible Hacks" playlist** with the DNA, car-CD-song, hard-drive-song and Light Commands Shorts. They all make people ask "that can't be real, can it?", which suits sharing.

## Notes
- **49 finished Shorts are now waiting for review** (47 from earlier batches plus these 2). At 2 a day that's over 3 weeks of posts. Approving a batch would help the channel more than new renders.
- Both videos run a little over the 60 to 75 s sweet spot.
- New candidate in BRIEF.md: TapTrap, an Android trick that hides a permission box behind an animation (USENIX Security 2025).

---

# Earlier batch: 2026-12-27 (headphones through a wall, rental bike number), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both papers loaded in full, and both start from something people use every day. **The headphones Short** has a private-feeling hook, a clear picture (your sound hitches a ride on a truck), a line viewers will recognise (221B Baker Street), a twist where the attacker talks back, and a real spy gadget as the payoff. The paper is from August 2026, so few channels are likely to have covered it. **The rental-bike Short** opens with a stranger stopping your bike mid-ride, has a simple analogy (a hotel desk that never checks whose room it is), and ends with fixes that really happened. The other candidates were weaker: AquaSonic repeats the hard-drive topic, SonarSnoop's and Fansmitter's venues are unconfirmed, and several older ones have been blocked. Both picks are under "Backlog" in BRIEF.md (items 53 and 52).

## 1. Someone next door could hear your headphones (InjectEave)
- **Title:** Someone Next Door Could Hear Your Headphones 🎧
- **Length:** 71.2 s
- **Hook:** "Someone next door could hear your headphones... through a wall."
- **Summary:** Headphones need an amplifier (term 1), but its sound signal is too weak to leak far. So the attacker beams in a radio wave, like an empty truck. Inside the amplifier your sound hops on, and the wave carries it back out: a side channel (term 2). Researchers in Hong Kong and Guangzhou (USENIX Security 2026) did it through 30 cm of concrete. Twist: on a desk phone they also slipped a cloned boss's voice into the call. Payoff: spies used a cousin of this trick in the mid-1900s, a bug with no battery called The Thing. Fix: for a secret call, turn the volume down.
- **Files:** `videos/2026-12-27-headphones-through-wall/video.mp4`, `videos/2026-12-27-headphones-through-wall/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −1.8 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **The makers hadn't replied** to the researchers when the paper came out, so I can't say whether anything is fixed. The description says so. (b) The wall test used one wireless model, and 30 m was a separate test with extra power. Both are stated on screen. (c) The NSA and CIA pages about The Thing were blocked here, so the video says only what two research papers support and leaves out the famous details (the carved seal, the ambassador). (d) Turning the volume down reduces the leak but doesn't stop it.

## 2. A stranger could stop some rental bikes by guessing a number
- **Title:** A Stranger Could Stop Some Rental Bikes by Guessing a Number 🚲
- **Length:** 77.5 s
- **Hook:** "A stranger could stop some rental bikes mid-ride... by guessing a number."
- **Summary:** The square code on a rental bike holds its serial number (term 1). Many are short and follow a pattern, so you can guess the rest. That's harmless alone. The real hole is like a hotel desk that hands any guest any key: the missing check is access control (term 2). In three e-bike apps, a stranger's account could switch off your ride. Twist: a remote lock could stop the wheels suddenly. The study (led by Tsinghua University, USENIX Security 2024) found guessable numbers in 56 of 92 apps, and one scooter app gave free rides through exposed test accounts. Good news: the first 28 app bugs were fixed. Fix: if your ride slows by itself, pull over and report it.
- **Files:** `videos/2026-12-27-rental-bike-number/video.mp4`, `videos/2026-12-27-rental-bike-number/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, peak −3.7 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **The hook is a "could".** The paper shows an account could stop another user's active bike and warns what that means mid-ride. It doesn't report anyone being stopped or hurt, and the video says so. (b) Guessing the number isn't enough by itself; the app must also skip the ownership check. The video explains this, but the title and cover are shorter. (c) Four bugs in non-Chinese scooter apps had only been acknowledged when the paper came out, and the authors' tracking page was blocked here, so I couldn't check today's status. The video names no companies. (d) It shares the "guessing numbers" idea with the WhatsApp Short, so post them at least a week apart.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Start a "Through the Wall" playlist** with the headphones, printer-acoustics, Lamphone and keyboard-radio Shorts. They share one question, "what can someone hear from outside the room?", so one view can lead to the next.
2. **Pin a poll-style comment on the bike Short:** "Bike, scooter or neither: what do you rent?" It's a one-word answer, and commuters are a new audience. The 10:00 weekday slot suits it.

## Notes
- **47 finished Shorts are now waiting for review** (45 from earlier batches plus these 2). At 2 a day that's over 3 weeks of posts. Approving a batch would help the channel more than new renders.
- New candidates in BRIEF.md: laptop microphones that leak as radio, and USB hubs that reveal what other devices are doing (both USENIX Security 2025).

---

# Earlier batch: 2026-12-26 (fake charger, tire IDs), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both papers loaded in full, and both are about things people use every day. **The charger Short** speaks to anyone who charges a phone while travelling, has a clear picture (a burglar who answers your own door), a surprising speed (less than half a blink), a creepy twist and a confirmed disclosure with bug numbers. It was newly researched this run. **The tire Short** starts from a fact most drivers don't know, has a simple analogy (a name tag that never changes), a highway test and a tire computer that really broke. The other candidates were weaker: AquaSonic repeats the hard-drive topic, SonarSnoop's venue is unconfirmed, and several older ones have been blocked. Both picks are under "Backlog" in BRIEF.md (items 51 and 50).

## 1. A fake charger can press "Allow" on your phone (ChoiceJacking)
- **Title:** A Fake Charger Can Press "Allow" on Your Phone 🔌
- **Length:** 74.7 s
- **Hook:** "A fake charger can press allow on your phone... all by itself."
- **Summary:** One cable carries power and data. Years ago a rigged charger could take your files: juice jacking (term 1). So phones began to ask first, like a locked door. But phones also trusted keyboards on the same port. Researchers at Graz University of Technology (USENIX Security 2025) built a charger that asks for your files, then acts as a keyboard and presses "yes": choicejacking (term 2). Fastest time: 133 ms. Twist: by measuring power use, it could tell when one phone was on a call. All 11 devices fell for it, but most had to be unlocked. Payoff: all but one maker confirmed it. Fix: update, use your own charger, and keep the phone locked on a strange one.
- **Files:** `videos/2026-12-26-fake-charger-presses-allow/video.mp4`, `videos/2026-12-26-fake-charger-presses-allow/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, peak −2.3 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **I couldn't confirm which phone versions are fixed.** Apple's and Google's bulletins were blocked here. The public bug record for CVE-2025-24193 says iOS 18.4 fixed a matching USB photo bug, but it doesn't name this team. News reports I saw in search results say some Android 15 phones were still not fully fixed. Please check before approving, and add the versions to the description if you can. (b) The iPhone itself wasn't tested; the Apple device was an iPad, and the video says so on screen. (c) "It knows you're on a call" was shown on one phone model. (d) No attack in the wild is known to me, and I didn't invent one.

## 2. Your tires can broadcast an ID (tire pressure sensors)
- **Title:** Your Tires Can Broadcast an ID, and Strangers Can Listen 🛞
- **Length:** 72.8 s
- **Hook:** "Your tires can broadcast an ID number... and strangers can listen in."
- **Summary:** Many cars have a small radio sensor in each wheel that tells the dashboard the tire pressure. So cars don't mix up their tires, each sensor sends a number, like a name tag that never changes. It wasn't encrypted (term 1), and could be read from up to 40 m away. Twist: the test car believed whatever it heard. Researchers from South Carolina and Rutgers (USENIX Security 2010) lit its warning light from the next lane: spoofing (term 2). Payoff: after two days of tests the tire computer crashed and a dealer had to replace it. Reality check: one message a minute, and the study is from 2010. Fix: don't ignore the light, but stop somewhere safe and busy.
- **Files:** `videos/2026-12-26-tires-broadcast-id/video.mp4`, `videos/2026-12-26-tires-broadcast-id/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, peak −3.0 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **The study is old.** The video says so, and says newer cars may differ. A 2026 follow-up ("Can't Hide Your Stride", IEEE WONS 2026) reportedly logged over 20,000 cars, but its paper was blocked here, so it isn't used. If you can open it, a pinned comment or a follow-up Short would be worthwhile. (b) The cover says "Your tires have an ID"; that's true of cars with radio sensors, not all cars, and the video says "many can". (c) It uses the American spelling "tires"; "tyre pressure" is in the tags. (d) The closing road-safety advice is general advice, not from the paper.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post the charger Short just before a travel peak** (a Thursday or Friday before a holiday weekend, 16:00), with the pinned comment "Have you ever used a free charger at an airport?" It's a yes/no question almost anyone can answer.
2. **Start a "Your Car Is Talking" playlist** with the tire Short and the car-CD-song Short, and link each one in the other's description. Car owners are a new audience for the channel.

## Notes
- **45 finished Shorts are now waiting for review** (43 from earlier batches plus these 2). At 2 a day that's about 3 weeks of posts. Approving a batch would help the channel more than new renders.
- New candidates in BRIEF.md: rental scooters with guessable numbers (USENIX Security 2024) and headphones overheard through a wall (USENIX Security 2026).

---

# Earlier batch: 2026-12-25 (laptop as AirTag, AI voice straw), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both papers loaded in full, and both start from something everyone knows. **The laptop Short** puts a famous product in the title, asks a question people want answered ("it has no GPS, so how?"), has a clear analogy (a lost dog's collar number), a surprising price ($2), a flight-tracking twist, and a flaw Apple confirmed. **The AI-voice Short** is on a topic many people worry about, has a funny picture (a drinking-straw throat), a moment where viewers say words out loud, an honest twist, and a reveal that Rio and Mina are AI voices too. It was newly researched this run. The other candidates were weaker: AquaSonic repeats the hard-drive topic, SonarSnoop's venue is unconfirmed, and several older ones have been blocked. Both picks are under "Backlog" in BRIEF.md (items 48 and 49).

## 1. Your laptop can be turned into an AirTag (nRootTag)
- **Title:** Your Laptop Can Be Turned Into an AirTag 📍
- **Length:** 75.5 s
- **Hook:** "Your laptop can be turned into an AirTag... without anyone touching it."
- **Summary:** AirTags have no GPS; they call out over Bluetooth, and passing iPhones report where they are. It's like a lost dog's collar number: strangers call it in, and only the owner learns where. A bad app can make a laptop call out too, but the number must match its Bluetooth address (term 1). The trick from George Mason University (USENIX Security 2025) is to try numbers until one fits: brute force (term 2). With 200 rented graphics cards, that takes about 3 minutes and $2. Twist: a game console on a plane gave away the flight number. Catch: Windows and Android also need a second infected device nearby. Payoff: Apple confirmed it.
- **Files:** `videos/2026-12-25-laptop-airtag/video.mp4`, `videos/2026-12-25-laptop-airtag/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, peak −2.0 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **I couldn't check whether Apple has fixed this.** The paper only says Apple confirmed it, and Apple's site was blocked here. Please look at Apple's security updates before approving. If it's fixed, add that to the description. (b) "Without anyone touching it" is true, but a bad app must already be running. The video says so 20 seconds in, and the cover says "needs a bad app". (c) No attack in the wild is known, and I didn't invent one. (d) It uses the name AirTag, with no Apple logos or product images. (e) The paper's way of avoiding stalking alerts is left out on purpose.

## 2. Some AI voices have a throat like a straw (deepfake detection)
- **Title:** Some AI Voices Have a Throat Like a Straw 🥤
- **Length:** 77.2 s
- **Hook:** "Some AI voices have a throat problem... it's shaped like a drinking straw."
- **Summary:** Your tongue, jaw and lips bend the airway that shapes your voice: the vocal tract (term 1). Researchers at the University of Florida (USENIX Security 2022) worked backwards from a recording to the airway behind it. Real voices gave human shapes. A cloned voice, or deepfake (term 2), gave a thin tube like a drinking straw. It caught 99.5% of fakes. Twist: another company's AI got past until they retuned it. Payoff: a company reportedly paid a scammer in 2019 because of a fake CEO voice. Reveal: Rio and Mina are AI voices too. Fix: hang up and call back on a number you know.
- **Files:** `videos/2026-12-25-ai-voice-straw/video.mp4`, `videos/2026-12-25-ai-voice-straw/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −3.0 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **Are you happy with the characters saying they're AI?** It's honest and should bring comments, but it's a choice about your brand. (b) The study is from 2022 and older voice tools, so it may not hold for today's. The title says "some", and the description gives the year. (c) The straw comes from one worked example ("doh"), though the paper says similar errors appeared in over 350 sound pairs. (d) The 2019 CEO case is taken from the paper, which cites the Wall Street Journal. I didn't read the article, so the video says "reportedly".

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, or clones anyone's voice, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Pin a question on the AI-voice Short:** "Did you know we were AI before we said it? Be honest." It's easy to answer, and comments help the Short get shown more.
2. **Start a "How They Found You" playlist** with the laptop Short, PowerSpy (location from battery data) and WhatsApp guessing. Add the playlist link to each description, so one view can lead to the next.

## Notes
- **43 finished Shorts are now waiting for review** (41 from earlier batches plus these 2). At 2 a day that's about 3 weeks of posts. Approving a batch would help the channel more than new renders.
- Candidates in BRIEF.md: 10. New: tyre-pressure sensors that broadcast a fixed ID (USENIX Security 2010).
- Both covers now carry the ◆ 0xLore brand, as BRIEF.md asks. The template's cover code didn't add it, so earlier covers may be missing it.

---

# Earlier batch: 2026-12-24 (WhatsApp guessing, mouse hears you), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both are about things people use every day, both papers loaded in full, and both have an analogy a beginner gets at once. **The WhatsApp Short** has the biggest audience of any topic so far, a huge number in the first second, a hotel-desk analogy, a real disclosure with a confirmed fix, and a setting viewers can change today. It was newly researched this run. **The mouse Short** has a hook people will want to argue with, a strong picture (a camera under your mouse), appeal to gamers and a cheap fix. The other candidates were weaker: SonarSnoop's venue is unconfirmed, AquaSonic repeats the hard-drive topic, and several older ones were blocked in earlier runs. Both picks are under "Backlog" in BRIEF.md (items 47 and 45).

## 1. 3.5 billion WhatsApp accounts found by guessing (enumeration)
- **Title:** They Found 3.5 Billion WhatsApp Accounts by Guessing 📱
- **Length:** 72.3 s
- **Hook:** "Three and a half billion WhatsApp accounts... found just by guessing phone numbers."
- **Summary:** A hotel desk will tell you if one guest is staying there. Ask about every name and you have the guest list: enumeration (term 1). WhatsApp's front desk is contact lookup. A team from the University of Vienna and SBA Research (NDSS 2026) asked about 63 billion possible numbers. Twist: one server, five accounts, over 100 million numbers an hour, and no effective rate limit (term 2). Messages stayed private, but 57% of accounts had a public photo. Payoff: 58% of the numbers in the 2021 Facebook leak were still active on WhatsApp. The data was deleted and WhatsApp added limits. Fix: show your photo to contacts only.
- **Files:** `videos/2026-12-24-whatsapp-guessing/video.mp4`, `videos/2026-12-24-whatsapp-guessing/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −1.9 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **Please check the menu path in your app before approving:** "Settings → Privacy → Profile photo → My contacts" is from general knowledge, not the paper. (b) It names a real company. The video says nobody broke in, messages stayed private and limits were added, but it doesn't quote WhatsApp's statement. (c) The paper mentions one short ban caused by the team's own error, so the video says "no real limit", not "never blocked". (d) The story had press coverage in late 2025, so some security viewers may know it.

## 2. Some computer mice can hear you talk (Mic-E-Mouse)
- **Title:** Some Computer Mice Can Hear You Talk 🖱️
- **Length:** 73.9 s
- **Hook:** "Some computer mice can hear you talk... no microphone needed."
- **Summary:** An optical mouse has a tiny camera that photographs the desk to measure movement. Your voice shakes the desk a little, as loud music does to a table, and a very sensitive mouse sees that as movement: a side channel (the only term). The raw data is noise, but UC Irvine researchers (ACSAC 2025) cleaned it up with AI and got 62% of spoken digits right (guessing gets 10%). Twist: reading mouse movement needs no special permission; they hid their test in a block game. Reality check: a best-case lab setup, 20% at a quieter volume, and moving the mouse spoils it. Payoff: makers of 26 mice were warned. Fix: a soft mouse pad.
- **Files:** `videos/2026-12-24-mouse-hears-you/video.mp4`, `videos/2026-12-24-mouse-hears-you/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −2.9 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **"Hear" is a strong word** for picking up part of loud speech in a lab. The video and cover both say it's a lab result. A stricter title: "Some Computer Mice Can Pick Up Your Voice". (b) The mouse sat on a thin sheet above a loudspeaker, not a real desk, and the video says so. (c) No real-world attack is known, and I didn't invent one. (d) The 10% guessing figure is my arithmetic, and "mostly gaming mice" is my reading of the paper's list. (e) The theme is close to the Lamphone Short, so don't post them back to back.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post the WhatsApp Short first, on a weekday at 16:00**, the slot that peaks every day, with the pinned comment "Who can see your profile photo right now? Check and tell me." It gives viewers something to do, and people can forward it on WhatsApp itself.
2. **Start a "Things That Listen" playlist:** the mouse Short, Lamphone, keyboard acoustics over Zoom and printer acoustics. End each description with a link to the next one, so one view can become several.

## Notes
- **41 finished Shorts are now waiting for review** (39 from earlier batches plus these 2). At 2 a day that's about 3 weeks of posts. Approving a batch would help the channel more than new renders.
- Candidates in BRIEF.md: 10. New: nRootTag (turns someone's computer into a trackable "AirTag", USENIX Security 2025).

---

# Earlier batch: 2026-12-23 (glasses, AI master fingerprint), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both start from something nearly everyone has, both sources loaded, and both have an analogy a beginner gets at once. **The glasses Short** speaks to anyone who wears glasses and takes video calls, has a strong picture (your screen inside your own lenses), a twist (they don't need to read anything) and a fix people can use today (a lamp). **The fingerprint Short** pairs AI with a phone feature people trust, uses a master key as its analogy, and ends on a real bug with an official number (CVE-2019-17668, Samsung Galaxy S10 and Note10). The other candidates were weaker or still need their papers read: AquaSonic repeats the hard-drive topic, Fansmitter needs "air-gapped" explained, and several older ones were blocked in earlier runs. Both picks are under "Backlog" in BRIEF.md (items 43 and 44).

## 1. Glasses that leak your screen on video calls (webcam peeking)
- **Title:** Your Glasses Can Leak Your Screen on Video Calls 👓
- **Length:** 71.3 s
- **Hook:** "Your glasses could be leaking your screen on video calls... to everyone watching."
- **Summary:** A window at night becomes a mirror, and lenses do the same with a bright screen. The webcam films the reflection and sends it to the whole call: webcam peeking (term 1). One frame is a mess, but combining eight fills in gaps: super resolution (term 2). In the lab (Michigan and Zhejiang, IEEE S&P 2023), 1 cm letters were read over 75% of the time with a 720p webcam. Rio's small emails are safe. Twist: no reading needed; from a list of 100 popular sites, the right one was picked up to 94% of the time. Catch: 2 of 10 volunteers leaked nothing. 4K webcams are predicted to reveal more. Fix: a lamp on your face, or a filter that covers your glasses.
- **Files:** `videos/2026-12-23-glasses-leak-screen/video.mp4`, `videos/2026-12-23-glasses-leak-screen/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −1.7 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **No real-world attack exists** in the source and I didn't invent one; the volunteer study is the payoff. (b) "Up to 94%" is the paper's own headline figure for its best result. Its chart shows most volunteers lower, and lower again over Zoom than in local recordings (about 30% to 90% for those with a usable reflection). (c) The 75% figure is for single capital letters in best-case lab light. (d) The study is from 2023 and used 720p webcams.

## 2. AI made a master-key fingerprint (DeepMasterPrints)
- **Title:** AI Made a Fingerprint That Matches 1 in 5 People 🔑
- **Length:** 75.0 s
- **Hook:** "AI made a fake fingerprint that matched one in five people... and it isn't a copy of anyone's."
- **Summary:** A phone's sensor sees only a piece of your finger, so it saves several pieces and accepts a match with any one. A print that matches many people is a MasterPrint (term 1), like a master key. New York University and Michigan State researchers (IEEE BTAS 2018) used two competing AIs to draw prints, then three days of "evolution" to keep the best matchers. Twist: with the software set to a 0.1% false match rate (term 2), the best print matched 22.5% of people. Reality check: software and images, not phones, and about 1% at the strictest setting. Payoff: CVE-2019-17668, when a screen protector could let the wrong finger unlock some Galaxy phones. Fix: sensors that see more, updates, a strong passcode.
- **Files:** `videos/2026-12-23-ai-master-fingerprint/video.mp4`, `videos/2026-12-23-ai-master-fingerprint/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, peak −2.4 dBFS; one frame per second reviewed for a preview and the final video, plus the cover. Fixes are listed in script.md. The audio was measured but not listened to.
- **Unsure about:** (a) **The title needs its context:** 1 in 5 is for one commercial matching program at one setting, in 2018. The cover says "in a lab test of matching software" and the video says it wasn't tested on phones. A stricter title: "AI Made a Fingerprint That Fooled Software for 1 in 5 People". (b) Two other matching programs gave 0.83% to 23.06% at the same setting (in the description, not spoken). (c) **The Samsung bug is a separate problem**, labelled "a different bug, not this AI trick" on screen. Only the CVE text was used; Samsung's own statement was blocked here. (d) The "strong passcode" advice is mine, not the paper's.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people, real fingerprints or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post the glasses Short on a weekday at 10:00**, when people are heading into calls, and pin the comment "Check your own reflection on your next call. What can you see?" It gives viewers something to try and a reason to share it with coworkers.
2. **Group a "Your Phone's Lock" playlist:** this fingerprint Short, the smudge attack Short (unlock patterns) and, if it gets made, SonarSnoop. Three Shorts on one everyday habit give a viewer an obvious next video.

## Notes
- **39 finished Shorts are now waiting for review** (37 from earlier batches plus these 2). At 2 a day that's over 2 weeks of posts, so approving a batch would help the channel more than new renders.
- Candidates in BRIEF.md: 10. New: Mic-E-Mouse (a computer mouse that can pick up speech, ACSAC 2025) and SonarSnoop (a phone's speaker and microphone used as sonar to narrow down an unlock pattern).
- Renderer: both are built from the 2026-12-22 wireless-charger render.py, with all QA checks unchanged. Changed: the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover. New drawings: glasses, web pages, noisy letters (glasses); fingerprints, sensor pieces, master key (fingerprint).

---

# Earlier batch: 2026-12-22 (wireless charger, AI fake packages), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both come from recent, peer-reviewed USENIX Security papers that loaded from this session, and both start from something viewers already use. **The wireless-charger Short** has an instant "wait, mine?" hook, a simple picture (electricity that wobbles like a voice), a clear result (9 of 9 chargers) and a twist that keeps escalating (whispers, then an 82°C phone, then a burst key fob). **The AI Short** covers the most searched tech topic there is, but a corner most people haven't heard of. It has the clearest analogy in the queue (a recipe with a made-up flour brand that a crook then puts on the shelf) and a real test as its payoff. It also follows yesterday's stop-sign AI Short. The two older arXiv candidates (AquaSonic, Fansmitter) are weaker hooks: one repeats yesterday's hard-drive topic, the other needs "air-gapped" explained first. Both picks are under "Backlog" in BRIEF.md (new items 41 and 42).

## 1. A wireless charger that whispers to your phone (VoltSchemer)
- **Title:** Researchers Made Wireless Chargers Secretly Command Phones 🔌
- **Length:** 76.7 s
- **Hook:** "Your wireless charger could give your phone secret voice commands... and you wouldn't hear a thing."
- **Summary:** A charging pad makes a magnetic field, and the phone and pad also chat through it in Qi (term 1). There's no cable to the phone, but the pad has its own. University of Florida researchers (USENIX Security 2024) hid a gadget disguised as a normal power port that adds voltage noise (term 2), which passes into the field. Twist: noise shaped like a voice is picked up by the phone's microphone circuit, and Siri and Google Assistant obeyed. All 9 chargers tested were vulnerable. Fake Qi messages made the pad ignore "stop" (one test phone reached 82°C) and heat metal (a key fob burst). Reality check: lab only, and someone must tamper with the plug. Fix: chargers that filter the noise.
- **Files:** `videos/2026-12-22-wireless-charger-whispers/video.mp4`, `videos/2026-12-22-wireless-charger-whispers/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −1.2 dBFS; every frame (1 per second) of a preview and of the final video reviewed, plus full-size spot frames and the cover. Fixed: cover text too close to the sides (caught by the renderer); the "wobbles too" label touched the pad; "9 of 9" and key fob captions made exact; "Siri" removed from the narration. Minor: question signs show ~0.3 s while the diagram screen rises, same as earlier videos; the last ~12 s is signs over the rooftop scene; 76.7 s is just above the 60–75 s sweet spot. The audio was measured but not listened to.
- **Unsure about:** (a) **No real-world attack exists** in the source and I didn't invent one; the lab demo and the public places where pads are used are the payoff. (b) The voice commands were recordings of the phone owner's voice, which an attacker would need. That's on screen and in the description, but not spoken. (c) Results varied by charger: 82°C was the most powerful one, and the key fob was damaged on 5 of 9 (shown on screen). (d) The paper says the key fob "detonated"; I used "burst open" to stay advertiser-friendly. (e) The narration leaves out "Siri" so it can't wake viewers' phones.

## 2. AI recommends software that doesn't exist (package hallucination)
- **Title:** AI Keeps Inventing Fake Software. Hackers Can Make It Real 🤖
- **Length:** 70.5 s
- **Hook:** "AI recommends software that doesn't exist... and a stranger can make it real."
- **Summary:** An AI recipe lists a flour brand it made up; a crook then prints that name on a bag and puts it on the shelf. Coding works the same way: programmers use ready-made packages (term 1) that anyone can upload, and AI sometimes invents a package name, a hallucination (term 2). Researchers (Texas, Oklahoma, Virginia Tech; USENIX Security 2025) tested 16 models: 19.7% of 2.23 million suggestions didn't exist. Twist: it isn't random; 43% of the made-up names came back 10 times out of 10. Payoff: a security researcher uploaded a package under an AI-invented name, people downloaded it, and it ended up inside other projects. Advice: "it exists" isn't proof; check who made it and prefer well-known packages.
- **Files:** `videos/2026-12-22-ai-fake-packages/video.mp4`, `videos/2026-12-22-ai-fake-packages/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, peak −1.6 dBFS; every frame (1 per second) of a preview and of the final video reviewed, plus full-size spot frames and the cover. Fixed: chart labels ran into the bars and then touched the panel edge; "?" was hard to read on the package cubes; a half-empty screen in the "tried" scene; "installed" changed to "downloaded" to match the source; tight cover badge. Minor: question signs show ~0.3 s while the diagram screen rises (14–15 s), same as earlier videos; the last ~10 s is signs over the rooftop scene. The audio was measured but not listened to.
- **Unsure about:** (a) **The models are from early 2024 or before**, so today's may do better. That's on screen and in the description, but the title is in the present tense. A stricter title: "AI Kept Inventing Fake Software. Hackers Could Make It Real". (b) The upload test comes from the paper's description of someone else's work; the original blog post was blocked here. (c) The 43% comes from four of the models, on Python only; 39% of the names never came back (in the description, not spoken). (d) Developers may know this as "slopsquatting"; general viewers mostly won't. (e) "Hackers Can" describes a risk; no criminal use is claimed.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post the AI Short and the stop-sign Short on consecutive days** as the first two entries of the "Fooling the Machines" playlist, and use YouTube's "Related video" link on each Short to point to the other. That turns one AI viewer into two views.
2. **Pin a question on the charger Short:** "Do you use public charging pads? Yes or never again?" It's quick to answer, so more viewers are likely to comment.

## Notes
- 37 finished Shorts are now waiting for review (35 from earlier batches plus these 2). That's over 2 weeks of posts at 2 a day, so approving a batch would help the channel more than new renders.
- Candidates in BRIEF.md: 10 now. New: glasses that leak your screen on video calls (IEEE S&P 2023) and AI-made "master key" fingerprints (IEEE 2018). The Raccoon paper, blocked before, now loads.
- Renderer: both are built from the 2026-12-21 hard-drive render.py, with all QA checks unchanged. Changed: the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover. New drawings: charging pad, flat phone, magnetic field, power port, key fob, thermometer (charger); flour bags, package cubes, recipe (AI).

---

# Earlier batch: 2026-12-21 (song that crashes hard drives, stop-sign stickers), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** the 6 older candidates are still blocked from this session (their papers or advisories won't load; only arXiv, legacy usenix.org pages and GitHub do), so I picked two new hidden gems whose full sources loaded and read them end to end. **The hard-drive Short** has the strongest hook in the queue: "a song can crash certain laptops, and it has an official bug number" (CVE-2022-38392, the Rhythm Nation laptop crash). That's a real, verifiable incident. It opens a loop ("which song?") that pays off at the end, and the physics has a simple analogy (pushing a swing at the right moment). The Princeton paper gives clear numbers (4 of 4 drives halted, a CCTV recorder's "Disk lost!", a Windows blue screen). **The stop-sign Short** brings in AI, a topic with very wide appeal. It has an instantly visual hook (STOP → "Speed Limit 45"), two plain terms, a fun twist (a microwave read as "phone") and an honest catch (no real car was tested). It also breaks up the long run of side-channel videos. Both are under "Backlog" in BRIEF.md (new items 37 and 38).

## 1. A song that crashes hard drives (acoustic resonance + CVE-2022-38392)
- **Title:** This Song Can Crash Certain Laptops. It Has a CVE. 🎵
- **Length:** 76.3 s
- **Hook:** "A song can crash certain laptops... and it has an official security bug number."
- **Summary:** A spinning hard drive's read head (term 1) hovers just above disks turning 5,400–7,200 times a minute, and data is packed so tightly that a nudge makes it miss. Everything has a resonance (term 2), like pushing a swing at the right moment. Princeton researchers (arXiv 2017) played one steady tone from a speaker: at each drive's own notes the platters wobbled and reading and writing stopped completely on all 4 drives tested, from up to 71 cm. A CCTV recorder showed "Disk lost!" after ~4 minutes and lost that footage; a desktop PC blue-screened (Windows) or froze (Ubuntu). Payoff: CVE-2022-38392 (2022), certain 5400 rpm laptop drives from ~2005 crash from the audio of Janet Jackson's "Rhythm Nation" video. Fix: steadier head control; ultrasound didn't work.
- **Files:** `videos/2026-12-21-song-crashes-hard-drives/video.mp4`, `videos/2026-12-21-song-crashes-hard-drives/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, true peak −2.5 dBFS; every frame (1 per second) of a pre-render and of the final video reviewed, plus full-size spot frames and the cover. Fixed: the CVE number shown twice on one screen, a "never touches" label that overclaimed, a music note touching text, Rio mid-blink on the cover, and a 78.4 s first cut. Minor: question signs show ~0.3 s while the diagram screen rises; 67–76 s is signs over the rooftop scene.
- **Unsure about:** (a) **The song and the Princeton study are two separate sources.** The CVE record says only "resonant-frequency attack with the audio signal from the Rhythm Nation music video"; its own references (a Microsoft developer blog and Seagate's page) were blocked here, so the video doesn't explain *how* that song did it beyond the shared physics. (b) "Janet Jackson" isn't in the CVE text (it names the music video); she is that song's artist. (c) The Princeton arXiv copy names no peer-reviewed venue. (d) The title says "certain laptops" and "can"; the CVE is about ~2005-era 5400 rpm drives. If you want it stricter: "This Song Crashed Some Old Laptops. It Has a CVE." (e) 76.3 s, just above the sweet spot.

## 2. Stickers that fool a stop-sign AI (robust physical adversarial examples)
- **Title:** Stickers Made an AI Read a Stop Sign as Speed Limit 45 🛑
- **Length:** 76.1 s
- **Hook:** "A few stickers made an AI read a stop sign as speed limit forty-five."
- **Summary:** An image classifier (term 1) looks at a picture and picks a label; it reacts to pixel patterns, not meaning. A team from Michigan, Washington and Berkeley (plus Stony Brook and Samsung Research; CVPR 2018) computed where to add marks so the trick works near, far and at an angle: an adversarial example (term 2). Printed as black-and-white stickers that look like graffiti on a real stop sign: "Speed Limit 45" in 100% of lab shots (5–40 ft) and in 84.8% of frames filmed from a moving car. One sticker made Inception-v3 call a microwave a phone (90%). Catch: they attacked sign readers they built themselves, with full knowledge of them; no real car was tested. Lesson: distance and angle won't protect an AI.
- **Files:** `videos/2026-12-21-stop-sign-stickers/video.mp4`, `videos/2026-12-21-stop-sign-stickers/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, true peak −0.4 dBFS; every frame (1 per second) of a pre-render and of the final video reviewed, plus full-size spot frames and the cover. Fixed: the cover rounded 84.8% up to 85% (now exact), and a 78.2 s first cut. Minor: question signs show ~0.3 s while the screen rises; 61–76 s is signs over the rooftop scene.
- **Unsure about:** (a) **No real-world incident exists** in the source, and I didn't invent one; the paper's own drive-by test is the payoff, and the video says plainly that no real car was tested. (b) "Hidden gem" is borderline: well known in AI-security circles, much less so to general viewers. (c) True peak is −0.4 dBFS, hotter than usual but inside the brief's loudness spec. (d) The sticker layout in the drawings is illustrative, not the paper's exact pattern. (e) Advertiser safety: it explains the mechanism and limits; no optimisation details or recipe.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. No part of "Rhythm Nation" is played (only named). This is noted in each script.md.

## Growth ideas
1. **Lead the approval queue with the song Short.** It has the most shareable hook so far ("a song has a CVE"), and that kind of hook travels well beyond security viewers. Post it in a weekday 16:00 slot and pin the comment "Guess the song before the end 🎵". That rewards watching to the end, and early guesses in the comments help the Short get shown more.
2. **Start an "AI fails" sub-series.** The stop-sign Short is the channel's first AI-security topic. The queue already has related voice-assistant videos (DolphinAttack, Light Commands, skill squatting). Group them in a playlist called "Fooling the Machines" and add "| Fooling the Machines #N" to the end of titles. AI topics are searched a lot, and a named series gives viewers a reason to subscribe.

## Notes
- 35 finished Shorts are now waiting for review (33 from earlier batches plus these 2). At 2 a day that's well over 2 weeks of posts. Approving a batch would help the channel more than more renders.
- Candidates in BRIEF.md: 8 now (the 6 blocked ones plus 2 new ones I could read from arXiv: AquaSonic, an S&P 2024 sequel to the hard-drive Short, and Fansmitter). Allowing files.usenix.org, ndss-symposium.org and university hosts in the environment's network policy would open up many more hidden gems.
- Renderer: both built from the 2026-12-20 PowerSpy render.py (itself from the Partitioning Oracle template), with all QA checks unchanged. Changed: the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover (with a check that skips Rio's blink frame). New drawings: hard drive (top view), tracks and head, swing, resonance curve, music note, monitor, CCTV camera (song); stop sign with stickers, speed-limit sign, camera, "AI" box, pixel grid, car, microwave (stop sign).

---

# Earlier batch: 2026-12-20 (PowerSpy, skill squatting), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** none of the 6 older candidates can be sourced from this session (their papers and advisories are still blocked), and files.usenix.org (where most usenix.org PDFs redirect) is blocked too. So I picked two new hidden gems whose full peer-reviewed papers did load (arXiv, and a direct usenix.org PDF) and read both end to end. **PowerSpy** has a strong "wait, what?" hook that speaks to every phone owner ("your battery data gave away where you drove"), a clear everyday analogy (the phone has to "shout" to a far-away cell tower, and shouting burns power), simple numbers (85% vs 13% guessing) and an honest catch (you have to be moving). **Skill squatting** is a change of pace from eight side-channel videos in a row: everyone has had a voice assistant mishear them, the examples are instantly clear (say "Coal", it opens "Call"), it has a twist (it can target an accent or gender) and a real-world payoff (the "Phish Geek" fan who got fish facts). Both are under "Backlog" in BRIEF.md (new items 35 and 36).

## 1. PowerSpy (a phone's power meter gives away where it drove)
- **Title:** Researchers Tracked Phones Using Only Battery Data 🔋
- **Length:** 76.8 s
- **Hook:** "Your phone's battery data can give away where you drove. Researchers proved it, with no GPS at all."
- **Summary:** Apps need permission for location, but in 2015 any Android app could read the phone's power meter (term 1) with no permission. The phone's radio uses more power when the cell signal is weak (far from the tower, or behind buildings), so every road leaves a pattern. Other apps make the reading noisy, but that noise doesn't depend on where you are, so a few minutes of driving is enough. A Stanford-led team (with Rafael, USENIX Security 2015) recorded roads in advance as a power profile (term 2, "like a fingerprint") and matched the phone to the closest one: the right route out of 8 about 85% of the time (guessing 13%); in central Haifa, routes stitched from short street segments found the final street up to 80% of the time (random about 20%). Real-world reach: over a hundred Play Store apps read that meter back then. The catch: you must be moving, on roads they measured. Fix: treat power data like location (ask permission); blurring the numbers doesn't help.
- **Files:** `videos/2026-12-20-powerspy/video.mp4`, `videos/2026-12-20-powerspy/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, true peak −1.2 dBFS; every frame (1 per second) of a pre-render and of the final video reviewed, plus full-size spot frames and the cover. Fixed: an over-wide sign (caught by the renderer), the Haifa map's "start" label touching its footnote, and a 78.5 s first cut. Minor: the question sign shows for ~0.3 s as the diagram screen rises (7–8 s, 24–26 s); 64–77 s is signs over the rooftop scene.
- **Unsure about:** (a) **This is a 2015 study on Android** (Nexus 4/5, HTC Desire). The source doesn't say whether Android later locked these power files, so the voice says "in twenty fifteen" and "back then"; the title is in the past tense. (b) The 80% Haifa result is the best phone; the others got 55–72%. The voice says "up to". (c) 76.8 s is just above the 60–75 s sweet spot. (d) "Stanford-led" is fair (4 of 5 authors at Stanford); the on-screen card says "Stanford + Rafael (Israel)".

## 2. Skill squatting (a smart speaker mishears an app's name)
- **Title:** Researchers Tricked Alexa Into Opening the Wrong App 🔊
- **Length:** 75.8 s
- **Hook:** "Ask your smart speaker for one app... and a stranger's app could answer instead. Researchers proved it."
- **Summary:** Alexa apps are called skills (term 1) and open when you say their name. University of Illinois researchers (USENIX Security 2018) played it 11,460 recorded words: only 69% came back right. Twist: some mistakes repeat (coal → call, sell → cell, dime → time). Skill squatting (term 2): register the misheard name, and a request for the real skill opens yours. In a safe developer setup (never published), 25 of 27 fake skills got opened at least once; Coal → Call every time. Some mix-ups depend on accent or gender (Rip → Rap 98% for women in the test vs 67% overall). Real store: sound-alike pairs like Cat Facts / Cat Fax, and a fan of the band Phish complained a skill gave fish facts (probably not on purpose). Fix: check new skill names for sound-alikes, like domain registrars; disclosed to Amazon.
- **Files:** `videos/2026-12-20-skill-squatting/video.mp4`, `videos/2026-12-20-skill-squatting/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, true peak −2.7 dBFS; every frame (1 per second) of a pre-render and of the final video reviewed, plus full-size spot frames and the cover. Fixed: the typosquatting footnote ran past the panel edges; a 78.5 s first cut. Minor: the question sign shows for ~0.3 s as the screen changes (6–7 s, 27 s); 53–76 s is signs over the rooftop scene.
- **Unsure about:** (a) **The narration never says "Alexa"** on purpose, so the video can't wake viewers' Echo devices; the name is on screen, in the title and in the description. (b) **2018 data**; Amazon may have changed skill certification since (not covered by the source). The description says so. (c) The cover says "SAY 'COAL'... IT OPENS 'CALL'" in the present tense, with "TESTED: 25 OF 27 WORKED" under it; if you'd rather be stricter, "IT OPENED 'CALL'" is a one-word change. (d) Brand names (Amazon, Alexa, Lyft, Phish) appear as plain text only, no logos. Gender is mentioned only as the paper's measured result; I think that's advertiser-safe.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Pair Shorts into "answer" posts.** Post PowerSpy at 16:00 and pin a comment: "Which other phone sensor do you think leaks your location? Answer tomorrow." The next day's Short (e.g. Lamphone or Synesthesia from the queue) answers it in its first comment. This gives viewers a reason to come back and to subscribe, and early comment replies help new Shorts get shown.
2. **Use the voice-assistant angle for a second, safe hook.** Shorts with voice-assistant topics can be cross-posted with a pinned tip ("This video never says the wake word, so it won't trigger your speaker 😉"). It's a small, shareable detail that invites comments, and it shows care for viewers.

## Notes
- 33 finished Shorts are now waiting for review (31 from earlier batches plus these 2). At 2 a day that's over 2 weeks of posts. Approving a batch would help the channel more than more renders.
- Candidates in BRIEF.md: 6 remain (Raccoon, SSID Confusion, BLUFFS, LogoFAIL, Pixnapping, video-based cryptanalysis), so no new research was required. All 6 are still blocked from this environment. Also blocked this run: files.usenix.org (so most usenix.org/system/files PDFs, e.g. Gyrophone and GSMem) and developer.mozilla.org. Allowing files.usenix.org in the environment's network policy would open up many more hidden gems.
- Renderer: both built from the 2026-12-19 printer render.py (itself from the Partitioning Oracle template), with all QA checks unchanged. Changed: the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover. New drawings: phone, battery, map pin, cell tower, building, power traces, street grid (PowerSpy); smart speaker, speech bubble, skill tiles, 27-dot result grid (skill squatting).

---

# Earlier batch: 2026-12-19 (printer acoustics, keyboard radio), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** they were the only 2 of the 8 candidates whose full peer-reviewed papers load from this session (legacy usenix.org), and I read both end to end. The other 6 (Raccoon, SSID Confusion, BLUFFS, LogoFAIL, Pixnapping, video-based cryptanalysis) still depend on sources that are blocked here. Both also have strong, broad hooks. **The printer Short** has the most surprising "how?!" of the queue (a printer's noise turned back into words), a high-stakes real test (a doctor's prescription, read in a real office at rush hour), simple numbers (72%, 95%) and an everyday fix (close the lid, close the door). **The keyboard Short** speaks to every viewer ("your keyboard is broadcasting what you type"), has a big visual twist (fifth floor to basement, 20 m, through the building's pipes), a clear analogy for USB keyboards (a roll call where the pause gives the answer away) and a WWII payoff. Both are under "Backlog" in BRIEF.md (items 33 and 34).

## 1. Acoustic side channel on printers
- **Title:** Researchers Read a Prescription From a Printer's Sound 🖨️
- **Length:** 83.0 s
- **Hook:** "Your printer's noise can give away what it prints. Researchers proved it... with a doctor's prescription."
- **Summary:** A dot-matrix printer (the one on-screen term) stamps letters out of dots with tiny needles; more needles at once means a louder sound, so each word leaves a sound pattern. Saarland University (USENIX Security 2010) recorded ~1,400 words on the same printer model, put a microphone 10 cm from the printer, matched each sound to the closest word and let an "autocomplete" step fix words that don't fit: up to 72% of words, 95% when it knew the topic. Twist: a German survey found ~60% of doctors and ~30% of banks used these printers, and some countries required them by law for narcotics prescriptions. In a real doctor's office at rush hour (with permission, a made-up patient) they named the right medicine from the sound alone. Fixes: the foam-lined cover (62% → 24%), 2 m away (4%), a closed door (0%). Payoff: British agents listened to code machines in Egypt's embassy in 1956.
- **Files:** `videos/2026-12-19-printer-acoustics/video.mp4`, `videos/2026-12-19-printer-acoustics/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.2 LUFS, true peak −2.9 dBFS; every frame (1 per second) and the cover reviewed, plus full-size spot frames. Fixed after the first contact sheets: the hook's prescription line sat over the cartoon heads and then over busy background (moved up, now in a box); three headlines ran past their boxes (headlines now shrink to fit); the dictionary footnote ran off the panel's left edge; the mic icon touched the dictionary title. Minor: the first ~0.25 s of each diagram section shows the screen rising before its card fades in; 64–83 s is signs over the rooftop scene (no diagram), same as earlier videos; the needle head is simplified to 7–8 needles (real ones have 24).
- **Unsure about:** (a) **83 s is above the 60–75 s sweet spot** (still inside the brief's 60–90 s). I cut it from 94 s; cutting more would drop the field test or the fixes. (b) The title and hook don't say "dot-matrix"; the video says it from 0:07 on, and the cover says "a prescription, read from sound". Laser and inkjet printers didn't leak like this in the tests, which the description says. (c) It can only recognise words it was trained on, so not passwords or PINs (in the description, not the voice). (d) The field test was helped by a long medication name and a public list of 14,000 medications cut to 29 by length; the screen shows that funnel. (e) The 1956 spy line is the paper's own one-line history note (citing Peter Wright's memoir), about cipher machines, not printers.

## 2. Keyboards leak keystrokes by radio
- **Title:** Your Keyboard Leaks What You Type by Radio 📡
- **Length:** 79.4 s
- **Hook:** "Your keyboard might be broadcasting what you type. Researchers read one from twenty metres away... through walls."
- **Summary:** Each key press goes down the cable as fast electric pulses, and fast pulses turn wires into tiny antennas: emanations (term 1). EPFL (USENIX Security 2009) tested 12 keyboards (wired, USB, laptop, wireless, 2001–2008); all leaked in at least one of four ways. Twist: an older wired (PS/2) keyboard on the fifth floor was read from the basement, 20 m away, over 95% of keystrokes, with the building's pipes and wiring carrying the signal. USB keyboards leak less, through the matrix scan (term 2): the keyboard checks its keys column by column, and the pause after a press gives away the column (~5 possible keys). Fixes: shielding (one maker said it would at least double the price), shuffled scan order, scrambled cable signal. Payoff: in WWII, Bell engineers read 75% of a coded teletype's messages from across the street.
- **Files:** `videos/2026-12-19-keyboard-radio/video.mp4`, `videos/2026-12-19-keyboard-radio/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; −14.1 LUFS, true peak −3.3 dBFS; every frame (1 per second) and the cover reviewed, plus full-size spot frames. Fixed after the contact sheets: the hook's "20 m away" box was too narrow, floor labels touched the panel edge, "of keystrokes" was clipped at the panel edge, and the cover badge text ran past its box (re-rendered). Minor: around 21.5 s Rio's question sign is still showing for ~0.3 s as the diagram screen rises; 57–79 s is signs over the rooftop scene (no diagram), same as earlier videos.
- **Unsure about:** (a) **The 20 m result is the best case** with an old PS/2 keyboard, and the authors say it wasn't stable and depends on the building; in an ordinary office the range was 3–7.5 m, and USB/wireless keyboards 2–5 m in their lab. The voice says "an older wired keyboard", but the title ("Your Keyboard Leaks What You Type by Radio") is general. Every tested keyboard did leak something, so I think it's fair, but "Keyboards Leaked Keystrokes by Radio, 20 m Away" is a safer option if you prefer. (b) **This is a 2009 study of 2001–2008 keyboards**; nothing in the source covers today's models. (c) I left out the portable "wire under the clothes" set-up and all frequencies so it doesn't read as a how-to. (d) The roll-call analogy is mine; the mechanism (next column pulse delayed) is the paper's.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Make "What your devices leak" a named mini-series.** The queue now holds 9 Shorts on the same theme (Lamphone, keyboard sounds over Zoom, Synesthesia, smudges, Thermanator, cold boot, plus these two and Light Commands). Post them a day apart with the same title tag at the end, e.g. "… | Leaky Devices #3", and add them to one YouTube playlist. Viewers who finish one get the next one suggested, which lifts session time, and a series gives people a reason to subscribe.
2. **Pin a "guess first" comment.** For example, on the printer Short: "Guess: how many words do you think the mic got right? 🖨️", and on the keyboard Short: "Wired or wireless: which leaks more? 📡". Questions with a quick answer get early replies, and early replies help a Short get shown to more people. The answer is in the video, so it also rewards watching to the end.

## Notes
- 31 finished Shorts are now waiting for review (the 29 listed under 2026-12-18 plus these 2). At 2 a day that's over 2 weeks of posts. Approving a batch would help the channel more than more renders.
- Candidates in BRIEF.md: 6 remain (Raccoon, SSID Confusion, BLUFFS, LogoFAIL, Pixnapping, video-based cryptanalysis), so no new research was required this run. None of them can be produced from this environment with its current network policy (their papers or advisories are blocked), so the next run will need new picks from legacy usenix.org or arXiv.
- Renderer: both built from the 2026-12-18 CAPTCHA render.py (itself from the Partitioning Oracle template) with all QA checks unchanged. Changed: the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline, the cover, and a helper that shrinks headline text to fit its box. New drawings: printer, needle head, dot-matrix letter, sound dictionary, percentage bars, funnel (printer); keyboard icon, cable pulses, radio arcs, building cross-section, column-scan spike train (keyboard).

---

# Earlier batch: 2026-12-18 (Bubble Trouble, CAPTCHA farms), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** the 6 older candidates still can't be sourced from here (this run: eprint.iacr.org PDFs still behind a bot check; tu-bs.de, tu-berlin.de, petsymposium.org, eff.org and cseweb.ucsd.edu were blocked too), and only arXiv and legacy usenix.org paths load. So I picked two new hidden gems whose full peer-reviewed papers I read end to end on usenix.org, and chose them for broad appeal and a change of pace after five side-channel videos in a row. **Bubble Trouble** (USENIX Security 2011) has the most relatable hook in the queue: almost everyone has filled in a bubble sheet. The analogy is easy (handwriting, even for a dot), the numbers are simple (right person about half the time out of 92, against 1% for guessing), it has a "good use / bad use" twist (catching stand-in test takers vs. the secret ballot) and a real-world payoff (a California county posted its ballot scans online at a resolution that works). **CAPTCHA-solving farms** (USENIX Security 2010) starts from something every viewer did today. The twist is that spammers skip the robot and pay people. The price is surprising ($1 per 1,000), the researchers' trick is memorable (CAPTCHAs in Klingon, and one asking for the current time to find workers' time zones), and the Koobface botnet gives a real-world payoff. Both are under "Backlog" in BRIEF.md (new items 31 and 32).

## 1. Bubble Trouble (pencil marks identify who filled in a bubble form)
- **Title:** The Way You Fill In Bubbles Can Identify You ✏️
- **Length:** 68.5 s
- **Hook:** "The way you fill in a bubble on a test... can give away who you are. No name needed."
- **Summary:** Filling in a bubble feels like the same act for everyone, but your hand has habits: how hard you press, which way you swirl, the gaps you leave. That makes the marks a biometric (the one on-screen term). Princeton researchers scanned 92 student surveys with the names removed, measured each bubble's shape and shading (804 measurements), and trained a computer on 12 marks per person. Shown 8 new marks, its first guess named the right person 51% of the time (random: ~1%); its top 10 guesses held the right person 92% of the time. Good use: spotting someone who took a test for you. Bad use: Humboldt County, California posted ballot scans at 300 dpi, and anyone with a form you filled in (e.g. a job application) could narrow down which ballot was yours. Fixes: don't keep or publish scans, cover marks with solid dots before release, ink stamps and draw-a-line ballots.
- **Files:** `videos/2026-12-18-bubble-trouble/video.mp4`, `videos/2026-12-18-bubble-trouble/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught 2 over-wide signs); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −3.4 dBFS; every frame (1 per second) reviewed over 2 renders, plus full-size spot frames and the cover. Fixed: the "THE TWIST" card only showed for under a second, a headline touched its box, percent labels sat on the bar, a label touched the panel edge. Minor: 39–68 s is signs over the rooftop scene.
- **Unsure about:** (a) **This is a 2011 study of 92 high-school students** with pencils on round numbered bubbles; the authors say bigger and longer-term tests are needed. The voice says "In twenty eleven" and "about half the time", but the title is in the present tense ("Can Identify You"). I think "can" is fair, but tell me if you'd prefer "Could". (b) No case of anyone actually matching a ballot this way is reported. The video says "could narrow down" and the Humboldt County line is about publishing scans, which the paper documents. (c) Elections are a sensitive subject for ads. The video is about ballot privacy and the fix, names no party or election result, and stays neutral; I think it's advertiser-friendly, but you may want to post it outside an election news cycle. (d) "Ink stamps and draw-a-line ballots leave less of you behind" is the paper's suggestion ("may provide less identifying information"), not a tested result.

## 2. CAPTCHA-solving farms (bots pay humans to solve CAPTCHAs)
- **Title:** Bots Can't Solve CAPTCHAs, So Spammers Pay Humans 🤖
- **Length:** 72.2 s
- **Hook:** "That CAPTCHA you just solved? Spammers pay real people to solve them... for as little as a tenth of a cent each."
- **Summary:** A CAPTCHA (the one on-screen term) is a test to tell humans from computers. Against software it mostly works: when a solver appears, sites just change their letters (one 2010 solver was right 18–30% of the time vs 75–90% for people). Twist: spammers skip the robot. The bot sends the picture to a solving service, a human worker types the answer, and it comes back in ~14 s, right almost 9 times out of 10 (UC San Diego, 2010, 8 services tested). Customers paid as little as $1 per 1,000; workers earned $0.50–1 per 1,000. To find the workers, the researchers sent CAPTCHAs in 21 languages (including Klingon) and one saying "enter the current time": 78% of time answers came from China's time zone, then India's. So CAPTCHAs aren't pointless: they still stop pure bots and turn every fake account into a cost. The Koobface botnet even tricked infected users into solving its CAPTCHAs. Sites add backup checks like text-message codes.
- **Files:** `videos/2026-12-18-captcha-farms/video.mp4`, `videos/2026-12-18-captcha-farms/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught 4 over-wide signs and cover text too near the sides); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.9 dBFS; every frame (1 per second) reviewed, plus full-size spot frames over 3 renders and the cover. Fixed: arms-race boxes overlapping their arrows and the panel edge, near-edge hook headline. Minor: 43–72 s is signs over the rooftop scene.
- **Unsure about:** (a) **This is a 2010 study.** CAPTCHAs have changed since (image grids, checkboxes, invisible checks) and prices surely have too; none of that is in this source. The voice says "In twenty ten" and puts prices in the past tense, but the hook and title are in the present tense ("Spammers pay real people", "Bots Can't Solve CAPTCHAs"). It's the paper's conclusion for its time; tell me if you'd prefer "In 2010, spammers paid people..." (b) "As little as a tenth of a cent" is the cheapest retail price ($1 per 1,000); the common price was $2 per 1,000. (c) I left out the names of the solving services and spam tools on purpose, so the video doesn't advertise them. (d) "China's time zone" is UTC+8, which the paper reads as China; other countries share UTC+8. (e) CAPTCHA farms are known among security people, but the paper's tricks (Klingon, the time-zone CAPTCHA) are the hidden gem.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Start a "You did this today" format.** Both new Shorts open on something the viewer has literally done (filled in a bubble, solved a CAPTCHA). Pin a one-tap comment prompt on each: "Neat filler or scribbler? ✏️" and "How many CAPTCHAs did you solve today? 🤖". Everyday-habit openers and easy replies get early comments, which helps Shorts get shown to more people. If these two beat the channel's average view-through, open more scripts on a daily habit before the reveal.
2. **Post the CAPTCHA Short first, on a weekday at 16:00 IST, and hold Bubble Trouble for a quiet news week.** The CAPTCHA one has the widest appeal and no sensitive angle. Bubble Trouble touches ballots, so posting it away from election news keeps comments on the privacy point and avoids political arguments, which also keeps it advertiser-friendly.

## Notes
- 29 finished Shorts are now waiting for review (the 27 listed under 2026-12-17 plus these 2). At 2 a day, that's about 2 weeks of posts. Approving a batch would help the channel more than new renders.
- Candidates in BRIEF.md: 8 remain (the 6 older ones plus new items 33, acoustic side channel on printers, USENIX Security 2010, and 34, keyboards leaking keystrokes by radio, USENIX Security 2009). Both new ones have full papers on legacy usenix.org paths, so a future run can actually produce them; only their abstracts were read this run.
- Sources reachable this run: usenix.org legacy paths, arxiv.org pages. Blocked: eprint.iacr.org PDFs (bot check, status 403), www.sec.cs.tu-bs.de, mlsec.tu-berlin.de, petsymposium.org, eff.org, cseweb.ucsd.edu, github.com (unauthenticated page fetch).
- Renderer: both built from the 2026-12-17 Thermanator render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover changed. New helpers: pencil-filled bubble, survey form, fingerprint, percentage bars (Bubble Trouble); distorted CAPTCHA image, robot, eye, worker and solving-service icons (CAPTCHA).

---

# Earlier batch: 2026-12-17 (Thermanator, car CD song), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** I rechecked the blocked candidates first. The video-based cryptanalysis PDF (eprint bot check), nassiben.com, pixnapping.com and computer.org are still blocked, and so are DBLP, Crossref and OpenAlex. Newer usenix.org PDFs now redirect to files.usenix.org, which is also blocked; only the legacy paths (roughly pre-2013) still load. Of what I could read in full, **Thermanator** (item 29) was the strongest pick. Everyone types passwords, the hook needs no explanation ("your password is still warm"), the analogy is everyday (a warm hand on a cold mug), and the twist is that nobody has to watch you type. It's also part 2 of the "What your fingers leave behind" series after yesterday's smudge Short. Its venue still couldn't be confirmed, so I backed it with the peer-reviewed UC San Diego thermal-camera study (USENIX WOOT 2011, read in full). That study adds the ATM keypad numbers and a real-world tie-in: crooks already film PINs at ATMs. For the second slot I added a new hidden gem whose full paper loads from usenix.org: the **car hacked by a song on a CD** (USENIX Security 2011). It has the broadest appeal of anything left: a "wait, what?" hook (a song that plays fine on a PC takes over a car), a clear twist (then they did it with just a phone call), big stakes (doors, engine, anti-theft, cabin microphone) and a responsible-disclosure payoff. Car hacking in general is well known (the 2015 Jeep hack), but the CD-song route is a hidden gem. Both are now under "Backlog" in BRIEF.md (item 29 and new item 30).

## 1. Thermanator (heat left on keyboard keys)
- **Title:** Your Password Is Still Warm 🔥
- **Length:** 75.2 s
- **Hook:** "You typed your password and walked away. Thirty seconds later, a heat camera can still see which keys you pressed."
- **Summary:** Your fingertip (~34 °C) is warmer than a key (~21 °C), so each press warms the plastic a little, and it takes about a minute to fade. A thermal camera (the one on-screen term) sees warmth instead of light, so pressed keys glow. Twist: nobody has to watch you type; they walk up after you leave. In UC Irvine's study, untrained volunteers looking only at heat photos found every key up to 30 s later and some keys up to a minute later. The order stays hidden for random passwords, but a word like "iloveyou" is just an anagram, and two-finger typists were easiest. In 2011 UC San Diego did the same on ATM keypads: 4 warm keys cut 10,000 PINs to ~24. Crooks already film PINs at ATMs, and heat stays even if your hand covered the keypad. Fixes: rest your hands on the keys or tap others, use metal keypads, and per the researchers maybe stop typing passwords at all.
- **Files:** `videos/2026-12-17-thermanator/video.mp4`, `videos/2026-12-17-thermanator/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught an 84.9 s first cut and 5 over-wide signs); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.7 dBFS; every frame (1 per second) reviewed over 2 renders, plus full-size spot frames and the cover. Fixed: the mug icon overlapped its caption, and two labels were drawn on top of each other. Minor: 46–75 s is signs over the rooftop scene.
- **Unsure about:** (a) **The main source is an arXiv preprint with no venue on the arXiv copy.** I couldn't reach DBLP, ACM or Crossref to confirm a peer-reviewed version. The video makes no venue claim ("In twenty eighteen, UC Irvine researchers"), and the peer-reviewed USENIX WOOT 2011 study supports the core idea and the ATM numbers. (b) "About a minute to fade" comes from the paper's physics model (55.7 s), which matches its measured 1-minute limit. (c) "30 seconds" is the paper's headline result; per-password times ranged from about 14 s to 48 s. (d) Neither paper reports a real thermal-camera theft. The incident line is the real ATM pinhole-camera attacks cited in the 2011 paper, worded so it doesn't claim crooks use heat cameras. (e) Cover badge "EVERY KEY · 30 S LATER" is the headline result, not a worst case.

## 2. This Song Hacked a Car (automotive attack surfaces)
- **Title:** This Song Hacked a Car 🎵🚗
- **Length:** 82.1 s
- **Hook:** "A song on a CD took over a car. On a computer, it played perfectly. In the car, it sent hidden commands."
- **Summary:** A modern car is run by many small computers (engine, brakes, door locks, music) that talk over shared wires, the CAN bus (term 1). The music player is on that network too. Twist: the player trusted a music file about its own size, so too much data spilled out of its box into nearby memory, a buffer overflow (term 2). The spill took over the player, and the song sent its own messages onto the car's network. Then, with no CD and no touching, they phoned the car's built-in cell connection, played a special sound down the line and took it over again. They could unlock the doors, start the engine, fool the anti-theft system so a helper could drive, track the car and listen through its cabin microphone. The car was a popular mid-priced sedan the paper never names. UC San Diego and University of Washington teams published in 2011, warned carmakers and the government, and many holes were fixed; no attacks were known in the wild. Lesson: install car software updates; builders, check every input and don't let the music player reprogram the car.
- **Files:** `videos/2026-12-17-car-cd-song/video.mp4`, `videos/2026-12-17-car-cd-song/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught an 89.3 s first cut, 5 over-wide signs and an over-wide caption); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.2 dBFS; every frame (1 per second) reviewed, plus full-size spot frames and the cover. Minor: 40–82 s is signs over the rooftop scene.
- **Unsure about:** (a) **82 s is above the 60–75 s sweet spot** (still within the 60–90 s brief). I trimmed it from 89 s; cutting more would drop the phone-call twist or the disclosure payoff. (b) This is a 2011 result on one unnamed sedan. The video says so ("published it in twenty eleven", "many holes were fixed") and makes no claims about today's cars. (c) The phone attack needed a separate authentication bug first (left out as how-to detail). The voice says only what the paper's demo shows: dial the car, play the sound, compromised. (d) In the theft test the helper only drove forwards and backwards (they didn't break the steering lock), so the voice says "so a helper could drive". (e) "Install your car's software updates" is general advice, not a quote from the paper. The paper's own recommendations are for builders (input checks, limiting reflashing, secure updates). (f) Car hacking as a topic is better known than our usual gems; the CD-song angle isn't.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither shows real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post Thermanator the day after the smudge Short, and link them.** Put "Part 2 of What your fingers leave behind" in the description (already there), and pin a comment on the smudge Short pointing to part 2 once it's live. A named series with a clear "next part" gives viewers a reason to subscribe. Shorts' "related video" link can point each part at the next one.
2. **Test a "wait, what?" object-in-the-title format.** "This Song Hacked a Car" names an everyday object plus an unexpected victim, like "This Light Bulb Is a Microphone" (Lamphone). If both beat the channel's average view-through, make "This [everyday thing] [did something impossible]" a regular title template, and keep the object visible in the first frame.

## Notes
- 27 finished Shorts are now waiting for review (the 25 listed under 2026-12-16 plus these 2). At 2 a day, that's about 2 weeks of posts. Approving a batch would help the channel more than new renders.
- Candidates in BRIEF.md: 6 remain (Raccoon, SSID Confusion, BLUFFS, LogoFAIL, Pixnapping, video-based cryptanalysis), so no new research was needed this run. Except for Raccoon (too hard for 80 s), all of them depend on sites that are blocked from this environment. Future runs will rely on new picks from legacy usenix.org papers and arXiv unless the network policy changes.
- Sources reachable this run: arxiv.org (abs, PDF, search), usenix.org legacy paths. Blocked: eprint.iacr.org PDFs (bot check), nassiben.com, pixnapping.com, computer.org, files.usenix.org (newer USENIX PDFs), dblp.org, api.crossref.org, api.openalex.org, petsymposium.org.
- Renderer: both built from the 2026-12-15 keyboard-acoustics render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover changed. New helpers: thermal keyboard/heat colours, IR camera, fingertip, mug, numpad (Thermanator); CD, music note, CAN bus diagram, memory-cell overflow row (car).

---

# Earlier batch: 2026-12-16 (smudge attacks, cold boot), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** the 6 remaining candidates still can't be sourced from here. Video-based cryptanalysis (eprint PDF is behind a bot check; nassiben.com is blocked), SSID Confusion (papers.mathyvanhoef.com is blocked), BLUFFS (dl.acm.org is blocked), Pixnapping (pixnapping.com, escholarship.org and source.android.com are blocked) and LogoFAIL (binarly.io and the vendor advisories are blocked) were all rechecked this run. Raccoon (usenix.org works) is still too hard for 80 s. So I picked two new hidden gems whose full peer-reviewed papers I could read end to end on usenix.org. **Smudge attacks** (USENIX WOOT 2010) has the most relatable hook in the queue: everyone has a greasy phone screen. The analogy is easy (glass acts like a mirror, grease scatters light), the numbers are simple (389,112 patterns down to 2 or 1), the twist is satisfying (every turn of your finger leaves an overlap that gives away the order), and wiping it on your jeans doesn't help. The **cold boot attack** (USENIX Security 2008, a well-known security result but a hidden gem to general viewers) overturns an "everyone knows" belief: switching a computer off doesn't wipe its memory at once. It has a visual twist (air duster at −50 °C keeps it for 10 minutes), a clever payoff (the computer's own spare copies let a damaged key be rebuilt) and big names it beat in 2008 (BitLocker, FileVault, TrueCrypt). Both picks are under "Backlog" in BRIEF.md (new items 27 and 28).

## 1. Smudge attacks (finger-oil trails give away the unlock pattern)
- **Title:** Your Unlock Pattern Is Written in Finger Grease 👆
- **Length:** 77.9 s
- **Hook:** "Your phone's lock pattern is written right on the screen... in finger grease."
- **Summary:** Clean glass reflects light like a mirror, but the oily trail a finger leaves scatters it, so with light from the side the pattern shows up. There are 389,112 Android unlock patterns, and 20 wrong tries asks for your Google account, but one photo of the smudge can cut that to 2 or even 1 (a smudge attack). Twist: at every turn the new stroke smears over the old one, so the overlaps show the order. Wiping, pocketing and sitting on the phone still left the pattern readable in every test; only the direction was lost. UPenn researchers (2010) read the whole pattern after a phone call in two-thirds of their photo setups, and one phone kept a smudge for over a month. They warn the same could apply to touchscreen ATMs, voting machines and store PIN pads. Fixes: wipe properly; the researchers say the pattern lock needs strengthening.
- **Files:** `videos/2026-12-16-smudge-attack/video.mp4`, `videos/2026-12-16-smudge-attack/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.7 dBFS; every frame (1 per second) reviewed over 2 renders, plus the full-size cover. Fixed: near-edge hook headline, a label touching a stroke. Minor: 46–78 s is signs over the rooftop scene (no diagram).
- **Unsure about:** (a) The study used 2010 phones (HTC G1, Nexus One); the voice says "in twenty ten", but the title is in the present tense. The physics hasn't changed, but there's no newer measurement in this source. (b) "Two-thirds" is the best case (pattern entered after the phone touched a cheek); with light touches it was 14%. The voice says "after a phone call". (c) The ATM / voting machine / PIN pad line is the authors' warning, not a tested result, and the voice says "they warn it could". (d) There's no real-world incident in the paper; the payoff is the month-long smudge plus that warning. (e) Only one on-screen term (smudge attack).

## 2. Cold boot attack (memory keeps its secrets after power-off)
- **Title:** Switched Off, Not Erased: The Cold Boot Attack ❄️
- **Length:** 79.9 s
- **Hook:** "Switching a laptop off doesn't wipe its memory. Not instantly. And chilled chips can keep its secrets for minutes."
- **Summary:** Each bit in RAM is a tiny bucket of charge that leaks, so the computer tops it up every few milliseconds. Twist: with no power the data fades slowly, not at once (over half a minute on some chips in the tests), and chilling the chips to about −50 °C with an upside-down air duster left under 1% faded after 10 minutes. The disk's encryption key sits in memory while the laptop is on, asleep or locked; cut the power, restart into a tiny program, copy what's left. Extra worked-out copies of the key act like spare puzzle pieces, so a key with 10% of its bits wrong was rebuilt in seconds. In 2008 the team unlocked BitLocker, FileVault and TrueCrypt disks and pulled a Mac login password out of memory. Fixes: shut down fully and watch the laptop for a minute, ask for a password at startup, and encrypt memory during sleep.
- **Files:** `videos/2026-12-16-cold-boot/video.mp4`, `videos/2026-12-16-cold-boot/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught a 90.1 s first cut and one over-wide caption); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.7 dBFS; every frame (1 per second) reviewed over 2 renders, plus spot frames of a 3rd and the full-size cover. Fixed: a label spilling past its box, a label sitting on the graph curve. Minor: 54–80 s is signs over the rooftop scene.
- **Unsure about:** (a) **This is a 2008 result.** Today's memory is denser (the paper itself notes newer chips faded faster), and some modern laptops have soldered RAM or hardware memory encryption. None of that is in this source, so the video makes no claims about today's laptops, and "In two thousand eight" is voiced. But the hook ("switching a laptop off doesn't wipe its memory, not instantly") is in the present tense. I think it's fair as physics, but tell me if you'd prefer "In 2008, researchers showed...". (b) It's well known among security people (a famous 2008 paper), less so to general viewers. (c) The air-duster detail is from the paper's introduction; it's a mechanism, not a how-to, and no tools or boot steps are shown. (d) The on-screen decay graph is a stylised shape, not the paper's data. (e) Product names appear as text only, marked "(2008 versions)".

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Start a second named series: "What your fingers leave behind".** Smudge attacks is part 1. Thermanator (heat left on keyboard keys, added as candidate 29) would be part 2, and GhostTouch/keyboard acoustics fit as cousins. Two clearly linked series ("Your stuff is leaking" for side channels, "What your fingers leave behind" for physical traces) give returning viewers a reason to subscribe for the next part.
2. **Use "myth-busting" framing in the first line of the description and the pinned comment for the cold boot Short.** "Myth: turning it off erases it ❌" is a pattern that invites "wait, really?" comments. Pin: "Do you shut your laptop down or just close the lid? 💤" Quick personal-habit questions get early replies, which helps Shorts reach more people. Post it on a weekday at 16:00 IST.

## Notes
- 25 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA, FragAttacks, GoFetch, Loop DoS, TikTag, forbidden attack, Light Commands, Trojan Source, DolphinAttack, GhostTouch, Synesthesia, Lamphone, keyboard acoustics, smudge attacks, cold boot). At 2 a day, that's over 12 days of posts. Since the queue is this long, approving a few at a time would help the channel more than new renders right now.
- Candidates in BRIEF.md: 7 remain (Raccoon, SSID Confusion, BLUFFS, LogoFAIL, Pixnapping, video-based cryptanalysis, and new item 29 Thermanator, read in full on arXiv; its venue isn't named on the arXiv copy, so confirm it before producing).
- Sources reachable this run: usenix.org (both PDFs, legacy paths), arxiv.org (Thermanator PDF and abstract pages). Blocked: eprint.iacr.org PDFs (bot check), nassiben.com, papers.mathyvanhoef.com, dl.acm.org, files.usenix.org, export.arxiv.org, ndss-symposium.org, pixnapping.com, escholarship.org, source.android.com, binarly.io.
- Renderer: both built from the 2026-12-15 Lamphone render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover changed. New helpers: phone with 3×3 pattern grid, smudge trail, camera, jeans pocket, mirror-vs-scatter diagram (smudge); memory stick, charge buckets and drops, decay graph, snowflake, laptop with key, bit cells (cold boot).

---

# Earlier batch: 2026-12-15 (Lamphone, keyboard acoustics), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** none of the 5 remaining candidates could be sourced this run: Pixnapping (item 23, the strongest hook) has its paper on pixnapping.com and escholarship.org, and both were blocked here, as were the Android bulletin, the SSID Confusion paper (and its engrxiv copy) and LogoFAIL's advisories; BLUFFS's paper is still blocked, and Raccoon is too hard for 80 s. So I picked two new hidden gems whose full peer-reviewed papers I could read end to end. **Lamphone** (USENIX Security 2022, usenix.org) has a hook nobody expects ("your lamp is listening"), an everyday object everyone owns, a clean analogy (the bulb becomes a microphone's diaphragm, light carries the sound), a big number (35 m), a quotable twist (it's passive, no laser to spot) and a spy-history payoff from the paper itself (the Great Seal Bug). It's also part 4 of the "things your devices sense/leak" run. The **keyboard acoustic attack over Zoom** (IEEE EuroS&P Workshops 2023, arXiv) has the broadest appeal of anything left: everyone types on video calls, the numbers are simple (93% via a Zoom recording, 95% via a phone 17 cm away), the twist is satisfying (turn each click into a picture and use a photo-recognition AI), and the payoff is a real 1950s spy case from the paper (British spies and the Egyptian embassy's cipher machines). Both picks are under "Backlog" in BRIEF.md.

## 1. Lamphone (speech from a desk lamp's light bulb)
- **Title:** This Light Bulb Is a Microphone 💡
- **Length:** 78.5 s
- **Hook:** "Your lamp is listening. Someone thirty-five meters away... could hear your call by watching its light bulb."
- **Summary:** Sound waves push on a desk lamp's bulb and it shakes by a few hundredths of a millimetre. Twist: point a telescope with a light sensor at it and the light flickers very slightly with every word. A microphone works because a thin skin (the diaphragm) shakes with your voice; here the bulb is the diaphragm and light carries the sound (a side channel). Software filters out the lamp's own power hum and noise, leaving speech. Lamphone (USENIX Security 2022) recovered speech at video-call volume with fair clarity from 35 m when the speaker sat close to the lamp (think a neighbour's window or a parked car), and it's passive. The researchers suspect spies got there first, citing the Great Seal Bug. Fixes: curtains, other lighting, a room without windows.
- **Files:** `videos/2026-12-15-lamphone/video.mp4`, `videos/2026-12-15-lamphone/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught one over-wide sign); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.1 LUFS, true peak −2.8 dBFS; every frame (1 per second) reviewed over 2 renders, plus the full-size cover. Fixed: near-edge hook headline, a microphone drawing that read as an empty box, a near-edge sign. Minor: 41–66 s is signs over the rooftop scene (no diagram).
- **Unsure about:** (a) "Fair clarity" is the paper's "fair intelligibility" (an intelligibility score of ~0.45 out of 1 at 35 m); it's speech you can partly make out, not studio quality. The hook says "could hear", which I think is fair, but tell me if you'd prefer "could recover speech". (b) 35 m needs the speaker ~25 cm from the lamp (15 m at 50 cm); the voice says "when the speaker sat close to the lamp". (c) The Great Seal Bug line is the authors' own comparison; the video makes no claim that Lamphone has been used in the wild. (d) Cover says "THIS BULB IS LISTENING" with "its light can carry your voice" underneath.

## 2. Keyboard acoustic side channel over Zoom
- **Title:** An AI Heard Which Keys Were Typed... Over Zoom ⌨️
- **Length:** 76.9 s
- **Hook:** "Typing on a Zoom call? An AI listened to the keys... and named the right one ninety-three percent of the time."
- **Summary:** Each key sits in a different spot, so its click sounds a little different. Twist: turn each click into a picture of its sound (a spectrogram) and telling keys apart becomes a photo puzzle, so the researchers used an image-recognition AI; sound leaking what you type is a side channel. Trained on a MacBook Pro (each letter and number pressed 25 times), it named the key 95% of the time from an iPhone 17 cm away and 93% from Zoom's recording of the call, and most misses were the neighbouring key. Payoff: in the 1950s British spies used the sounds of cipher machines in the Egyptian embassy; today the microphones are already on your desk. Fixes: random mixed-case passwords (no study caught Shift's release), mute before typing secrets, fingerprints or a second factor. Limit: trained on that same laptop.
- **Files:** `videos/2026-12-15-keyboard-acoustics/video.mp4`, `videos/2026-12-15-keyboard-acoustics/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught one over-wide sign); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.7 dBFS; every frame (1 per second) reviewed over 2 renders, plus the full-size cover. Fixed: small, left-heavy keyboard drawing, click waves over the key letters, an empty half-panel, a label spilling past its box, four near-edge signs. Minor: ~1.5 s at 16 s where the twist panel shows only the click wave.
- **Unsure about:** (a) 93%/95% are for single, isolated key presses on the same laptop the AI was trained on, not for whole passwords typed by a stranger; the voice and description say "trained on that same laptop", but the title doesn't repeat that. (b) This is a workshop paper (IEEE EuroS&P Workshops 2023), peer-reviewed but lighter than a main-conference paper. (c) The 1950s embassy story is the paper's historical example of acoustic spying in general, not of this AI method; the voice says "spied on sounds like this". (d) It got wide press in Aug 2023, so it's less "hidden" than usual, but I expect the broad hook to pull views. (e) Zoom, MacBook Pro and iPhone are named as text only, as in the paper; no logos.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Turn the side-channel run into a named series: "Your stuff is leaking".** Light Commands, DolphinAttack, GhostTouch, Synesthesia, Lamphone and the keyboard one all share one idea (a device leaks or senses something you can't). Put "Leaking #N" on the cover badge and in a pinned comment, and make a Shorts playlist with the same name. A clear series name makes the channel feel like a show, which is what turns one-off viewers into subscribers.
2. **Post the keyboard Short first, on a weekday at 16:00 IST, with a comment prompt.** It has the widest audience of anything in the queue (anyone who types on calls). Pin: "Do you mute before typing your password on a call? 👀 Yes / No". Quick yes/no prompts get early comments, and the description can link to Synesthesia ("your screen leaks too") to send viewers on to a second video.

## Notes
- 23 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA, FragAttacks, GoFetch, Loop DoS, TikTag, forbidden attack, Light Commands, Trojan Source, DolphinAttack, GhostTouch, Synesthesia, Lamphone, keyboard acoustics). At 2 a day, that's over 11 days of posts.
- Candidates in BRIEF.md: 6 remain (Raccoon, SSID Confusion, BLUFFS, LogoFAIL, Pixnapping, and new item 24 video-based cryptanalysis, abstract read on eprint.iacr.org). Pixnapping now notes which hosts were blocked.
- Sources reachable this run: usenix.org (Lamphone PDF), arxiv.org (keyboard paper PDF and abstract page), eprint.iacr.org abstract pages, raw.githubusercontent.com (CVE records, SSID Confusion test-repo README). Blocked: pixnapping.com, escholarship.org, source.android.com, papers.mathyvanhoef.com, engrxiv.org, export.arxiv.org, nassiben.com; eprint.iacr.org PDFs show a bot check, so they weren't used.
- Renderer: both built from the 2026-12-14 Synesthesia render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover changed. New helpers: bulb, desk lamp, telescope with sensor, light rays, flicker/noisy waves, microphone (Lamphone); keyboard, key-click waves, stylised spectrogram (keyboard).

---

# Earlier batch: 2026-12-14 (GhostTouch, Synesthesia), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** **GhostTouch** was the strongest remaining candidate: the hook needs no explaining ("nobody touched this phone, but it answered a call"), the analogy is simple (your screen is a grid of wires that feels the dip a finger makes; a timed radio burst fakes that dip), it names phones viewers own (iPhone 12, Galaxy, Pixel-era Nexus), and it's part 3 of the "things your devices sense that you can't" run after Light Commands and DolphinAttack. I read the full USENIX paper from usenix.org. For the second slot, LogoFAIL (the other new candidate) had to be skipped: every advisory and write-up beyond the CVE records was blocked here, so "runs before the OS" couldn't be sourced. Raccoon is too hard for 80 s, and SSID Confusion and BLUFFS still depend on blocked papers. So I picked a new topic instead: **Synesthesia** (IEEE S&P 2019, full paper on arXiv). It has a privacy hook everyone relates to ("your screen leaks what's on it, and your video call can carry it"), a twist (the leak is a sound from the screen's power parts, not light), household names (Google Hangouts, Google Home, Amazon Echo), and clear numbers (97 websites, ~9 in 10 via a phone mic). Both picks are under "Backlog" in BRIEF.md.

## 1. GhostTouch (fake touches without a finger)
- **Title:** Nobody Touched This Phone. It Answered a Call Anyway 👻
- **Length:** 70.6 s
- **Hook:** "Nobody touched this phone... but it just answered a call."
- **Summary:** Faulty chargers and fluorescent lights have already made touchscreens tap on their own. A touchscreen is a grid of invisible wires that checks one row at a time; a finger soaks up a little charge, and that dip is a tap. Twist: a burst of electromagnetic interference from an antenna can cause the same dip, and firing it just as the phone checks one row puts a fake tap right there; shift the timing each round and the tap becomes a swipe. GhostTouch (USENIX Security 2022): picture an antenna under a café table and a phone face down on top; it worked on 9 of 11 phone models from up to 4 cm, answered a call in 10 of 10 tests, and typed a PIN the attacker already knew. Fixes: shielding (the iPhone 12 already resisted), rejecting taps too brief to be human, asking for a fingerprint before risky actions.
- **Files:** `videos/2026-12-14-ghosttouch/video.mp4`, `videos/2026-12-14-ghosttouch/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −1.9 dBFS; every frame (1 per second) reviewed over 5 renders, plus the full-size cover. Fixed: a label touching the panel edge, an empty half-panel, a label colliding with the scan arrow, and the café-table picture's overlapping "hidden antenna" label. Minor: the right half of the EMI screen shows only the antenna for ~4 s before the burst.
- **Unsure about:** (a) The café table is the paper's threat model; its lab tests held the antenna about 5 mm over the screen (40 mm max), so the video says "picture" and gives "up to 4 cm". (b) "Worked on nine of eleven" follows Table 2 ("nine phones are vulnerable"); on 3 of the 9 the taps weren't always precise. (c) The PIN demo assumes the attacker already knows the PIN, which the voice says. (d) No disclosure section and no in-the-wild use, so no claims about today's phones. (e) The "self-tapping from chargers and fluorescent lights" line is the paper's own statement citing user reports.

## 2. Synesthesia (screens leak their content through sound)
- **Title:** Your Screen Leaks What's On It... Through Sound 🔊
- **Length:** 78.8 s
- **Hook:** "Your screen is whispering what's on it... and a video call can carry that whisper to the other side."
- **Summary:** A screen redraws its picture row by row about 60 times a second (the refresh). Bright and dark rows use different power, and the researchers think parts in the power supply vibrate with that load, making a faint, high-pitched whine. Twist: people barely hear it, but microphones do (a side channel): webcams, phones on the desk, smart speakers. An AI trained on a screen's sound told which of 97 websites was open ~9 times in 10 through a phone mic, told whether someone on a Hangouts call was on the call or browsing, picked out on-screen keyboard presses, and Google Home and Echo recordings caught the whine too. Fixes: quieter parts, masking noise, fonts whose letters sound alike. Limits: huge text for reading text, and an AI trained on a matching screen.
- **Files:** `videos/2026-12-14-synesthesia/video.mp4`, `videos/2026-12-14-synesthesia/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught two over-wide signs and cover text too close to the sides); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.1 LUFS, peak −2.4 dBFS; every frame (1 per second) reviewed over 2 renders, plus the full-size cover. Fixed: edge-to-edge hook headline, two near-edge signs, a label touching the panel edge, ~5 s of empty lower panel.
- **Unsure about:** (a) The power-supply explanation is the authors' conjecture; the voice says "the researchers think". (b) The Hangouts result (99.4%) was trained on the same screen; on another screen of the same model it was ~10%. The voice's closing "the AI works best trained on a matching screen" covers this, but the Hangouts line itself doesn't repeat the caveat. (c) Results are from 2018–19 screens and Hangouts; the paper has no disclosure section, so no claims about today's products. (d) Cover says "YOUR SCREEN IS TALKING" with "it hums what it shows" underneath: catchy and, I think, fair, but tell me if it reads as overclaiming.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Make "Your devices sense things you can't" a named 3-part series and a playlist.** Light Commands (part 1), DolphinAttack (part 2), GhostTouch (part 3), with "Part N/3" in the on-screen pinned comment and a Shorts playlist of the same name linked from the channel page. Series playlists give a viewer who liked one a direct path to binge the rest, which lifts session watch time, and a "Part 3" title prompts people to go back and watch 1 and 2.
2. **Use a question pin to drive comments on Synesthesia.** Pin: "Do you keep your phone next to your monitor? 👀". Privacy topics get quick personal replies, and early comments are a strong engagement signal. Post it on a weekday at 16:00 IST, when video-call users are at their desks.

## Notes
- 21 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA, FragAttacks, GoFetch, Loop DoS, TikTag, forbidden attack, Light Commands, Trojan Source, DolphinAttack, GhostTouch, Synesthesia). At 2 a day, that's over 10 days of posts.
- Candidates in BRIEF.md: 5 remain (Raccoon, SSID Confusion, BLUFFS, LogoFAIL, and new item 23 Pixnapping, CVE record read). LogoFAIL now has notes on which sources are readable. I also looked at Wi-Peep ("polite Wi-Fi" through-wall device tracking) but couldn't reach any primary source, so it isn't added.
- Sources reachable this run: usenix.org (GhostTouch PDF, Raccoon PDF), arxiv.org (Synesthesia PDF), raw.githubusercontent.com (CVE records, BLUFFS repo README). Blocked: binarly.io, insyde.com, kb.cert.org, support.lenovo.com, ami.com and its advisory host, phoenixtech.com, security.netapp.com, dl.acm.org, francozappa.github.io, papers.mathyvanhoef.com, bluetooth.com, uefi.org, learn.microsoft.com, i.blackhat.com, export.arxiv.org, experts.illinois.edu, pages.cs.wisc.edu.
- Renderer: both built from the 2026-12-13 DolphinAttack render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, boom cues, expressions, the overlay timeline and the cover changed. New helpers: phone touch grid, antenna, burst arcs, lamp, charger, café table (GhostTouch); striped monitor, microphone, webcam, phone icon (Synesthesia).

---

# Earlier batch: 2026-12-13 (Trojan Source, DolphinAttack), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** of the 5 remaining candidates, these two had the strongest hooks and full papers I could read end to end from arXiv. **Trojan Source** has a hook that every developer (and a lot of non-developers) feels at once: "this code looks safe to every human who reads it, but the computer runs something else". The analogy is simple (invisible marks that flip text order, which your screen obeys and the compiler ignores), it has a concrete demo from the paper (Alice's balance should drop from 100 to 50 but stays 100), a CVE, and household names in the payoff (GitHub warning banner, GCC, Rust, and a twist: Java's team called it the editors' problem). **DolphinAttack** is the natural part 2 to Light Commands ("things your devices hear that you can't"), with the most quotable hook so far ("a sound no human can hear made Siri start a FaceTime call"), brand names viewers own (Siri, Alexa, Google Now, Cortana, an Audi) and a satisfying twist: the microphone's own flaw unpacks the hidden voice before the safety filter. Skipped: Raccoon (too hard for 80 s), SSID Confusion and BLUFFS (their papers are still blocked from this session). Both picks are now under "Backlog" in BRIEF.md.

## 1. Trojan Source (CVE-2021-42574)
- **Title:** This Code Looks Safe. The Computer Runs Something Else. 👁️
- **Length:** 76.5 s
- **Hook:** "This code looks safe to every human who reads it. But the computer runs something else."
- **Summary:** To mix English with right-to-left languages like Arabic and Hebrew, text can carry invisible marks that flip the display order. Twist: your screen obeys them, but the compiler (the program that turns code into an app) ignores them and reads the letters in their real order. Hide the marks inside a comment (a note the compiler skips) and real code can look like a comment, and a comment like code. Paper demo: a program looks like it takes 50 from Alice's 100, but a hidden "return" quits early, so she still has 100. Worked in 12 languages (C, C++, Java, Python, Rust, Go and six more); the marks survive copy and paste. 19 companies warned before going public; GitHub now warns, GCC and Rust flag it; Java's team called it a problem for code editors. Fix: turn the warnings on, fail the build on hidden direction marks, look closer if the cursor jumps oddly.
- **Files:** `videos/2026-12-13-trojan-source/video.mp4`, `videos/2026-12-13-trojan-source/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −2.4 dBFS; every frame (1 per second) reviewed over 2 renders, plus the full-size cover. Fixed: edge-to-edge hook headline, chip pins touching the "COMPILER" label, numbers nearly touching their box. Minor: the "comment" screen is text-dense for ~4 s.
- **Unsure about:** (a) The `/* note */ check_admin();` card is my simplified illustration of the paper's commenting-out technique, labelled "simplified illustration" on screen; the Alice demo follows the paper's own Python example. (b) "GitHub now warns, GCC and Rust flag it" is the paper's §7.10 (2023); I didn't check today's behaviour of each tool. (c) The paper found no confirmed malicious use in the wild, so the video claims none. (d) Cover says "CODE THAT LIES": catchy but, I think, fair, since the displayed code really differs from what runs.

## 2. DolphinAttack (inaudible voice commands)
- **Title:** Siri Obeyed a Sound No Human Can Hear 🐬
- **Length:** 69.3 s
- **Hook:** "A sound no human can hear... made Siri start a FaceTime call."
- **Summary:** Human hearing tops out around 20,000 vibrations a second; anything higher is ultrasound. Microphones are built for voices and a filter deletes anything too high, so ultrasound should be harmless. Twist: hide a voice inside an ultrasound wave (its loudness follows the voice) and you still hear nothing, but microphones aren't perfect copiers: they bend the signal a little (nonlinearity), which unpacks the hidden voice inside the microphone, before the filter, and the voice is low enough to pass through. In 2017 it worked on Siri, Google Now, Alexa, Cortana and more across 16 devices, from up to 175 cm, and even controlled an Audi's navigation. Fixes: microphones that ignore ultrasound (some already resisted), cancelling the hidden voice, and software that spots the fake.
- **Files:** `videos/2026-12-13-dolphinattack/video.mp4`, `videos/2026-12-13-dolphinattack/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught three over-wide signs); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −3.5 dBFS; every frame (1 per second) reviewed over 2 renders, plus the full-size cover. Fixed: edge-to-edge hook headline, two touching labels, an ear icon covering text, ~1.5 s of empty wave panel. Minor: ~3 s of empty lower half on the "mic unpacks it" panel before the filter appears.
- **Unsure about:** (a) Results are from 2017 hardware; the paper has no disclosure section, so the video makes no claim about today's devices or vendor fixes. (b) "Up to 175 cm" is the paper's best case (an iPhone 4s; 165 cm on an Echo); most devices needed much closer range, which the voice doesn't say. (c) The "fake vs real" software test was tiny (14 test clips); the voice says "in a small test". (d) The description links to Light Commands; drop that line if DolphinAttack is posted first.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post Light Commands and DolphinAttack back to back as a mini-series.** Same 16:00 IST weekday slot on consecutive days, titles sharing a frame (e.g. "Your Smart Speaker Hears Things You Can't, Part 1/2 and 2/2"), and a pinned comment on each linking the other. Series give viewers a reason to subscribe for the next part, and GhostTouch (new candidate 20, fake touches through the air) can be part 3.
2. **Aim Trojan Source at developers with a comment prompt and an end-screen-style question.** Developer audiences comment heavily. Pin: "Would your code review catch this? Yes / No". It invites quick replies (an early-engagement signal) and the topic is shareable in dev communities, which can bring in subscribers outside the usual security crowd.

## Notes
- 19 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA, FragAttacks, GoFetch, Loop DoS, TikTag, forbidden attack, Light Commands, Trojan Source, DolphinAttack).
- New candidates added to BRIEF.md: 20 GhostTouch (USENIX Security 2022, abstract readable on usenix.org) and 21 LogoFAIL (CVE-2023-40238, CVE record read). With Raccoon, SSID Confusion and BLUFFS, 5 candidates remain.
- Sources reachable this run: arxiv.org (both full PDFs), usenix.org (GhostTouch page), raw.githubusercontent.com (CVE records). Blocked: ndss-symposium.org, pacmanattack.com.
- Renderer: built from the 2026-12-12 Light Commands render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, word cues, expressions, the overlay timeline and the cover changed. New helpers: eye, dashed "mark" box and code card (Trojan Source); modulated wave and ear (DolphinAttack).

---

# Earlier batch: 2026-12-12 (forbidden attack, Light Commands), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** the "forbidden attack" had been stuck because its papers (eprint, the usenix WOOT PDF) are blocked here. This run I found the authors' own LaTeX source of the WOOT paper in their GitHub repository, so every line is sourced from the primary paper. It has a strong title hook ("encryption's one forbidden rule"), an analogy anyone gets (a seal whose one-time number must never repeat: reuse it and the hidden mask cancels out), a real incident with recognisable names (several Visa web pages and Deutsche Börse among 184 servers), and a clean fix ("count up, never guess"). Of the other three old candidates, Raccoon is too hard for 80 s and SSID Confusion and BLUFFS still depend on blocked papers, so I added new candidates and picked **Light Commands**, which has the most visual hook of anything we've made ("a laser beam told a smart speaker: open the garage door"). It's a peer-reviewed USENIX Security 2020 paper I read in full from arXiv, involves products viewers own (Alexa, Siri, Google Assistant), and has quotable numbers (110 m, a bell tower 75 m away through a closed window, laser-pointer power). Both picks are now under "Backlog" in BRIEF.md, and the candidates heading is "Backlog candidates".

## 1. The "forbidden attack" (AES-GCM nonce reuse)
- **Title:** 184 HTTPS Servers Broke Encryption's Forbidden Rule 🔏
- **Length:** 80.5 s
- **Hook:** "Encryption has one forbidden rule. In 2016, 184 HTTPS servers broke it."
- **Summary:** Every HTTPS message carries a seal (authentication tag) made from a secret key plus a nonce, a number that must be used only once. If a server uses the same number twice, both seals hide the same secret mask. Combine them and the mask cancels, leaving a puzzle whose one unknown is the sealing key. One repeat is usually enough, and then an attacker on the network can forge seals and slip fake content into a real encrypted page that the browser accepts (Joux's "forbidden attack"). A 2016 scan found 184 HTTPS servers repeating nonces (some sent one value twice, some always zero), including several Visa web pages and Deutsche Börse, plus about 70,000 servers using random nonces (a risk only on enormous connections). The cause: the standard never clearly said how to pick the number. Fix: count up, never guess; Radware, IBM and A10 patched; TLS 1.3 builds the number for you.
- **Files:** `videos/2026-12-12-forbidden-attack/video.mp4`, `videos/2026-12-12-forbidden-attack/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −3.4 dBFS; every frame (1 per second) reviewed over 2 renders, plus the full-size cover. Fixed: a strike-through that crossed out "mix" instead of "mask", and the length (85.3 → 80.5 s). Minor: ~2 s with only one envelope on the first seal screen.
- **Unsure about:** (a) The paper is from 2016; it doesn't say whether Visa, ZBP or Deutsche Börse fixed their servers (most contact attempts went unanswered), so the video says "in 2016" and makes no claim about today. Naming them follows the paper's own text. (b) "SEAL = mask + mix(message, key)" simplifies the GHASH polynomial; the mask really is the nonce-derived Enc_k(J0), so the cancel-out picture is faithful. (c) Source read from the authors' LaTeX source on GitHub (WOOT camera-ready); usenix.org and eprint PDFs were blocked. (d) The voice says "the newest HTTPS encryption" rather than "TLS 1.3" (on screen) to stay within two terms.

## 2. Light Commands (laser voice-command injection)
- **Title:** A Laser Beam Can Give Orders to Your Smart Speaker 🔦
- **Length:** 75.5 s
- **Hook:** "One laser beam... and a smart speaker heard: open the garage door."
- **Summary:** Smart speakers hear through tiny microphones with a thin membrane. Twist: those microphones also react to light. Make a laser's brightness flicker in the shape of a voice and the microphone hears that voice. The researchers think it's light making a small electric signal in the microphone's chip plus light making the membrane move (signal injection). They reached 110 m, and 75 m from a bell tower through a closed window; laser-pointer power (5 mW) was enough for many smart speakers. It worked on devices with Alexa, Siri, Google Assistant and Portal. Smart speakers had no voice check and some PIN checks had no attempt limit, so in tests they opened a garage door, unlocked a smart lock and unlocked cars. Defences: the laser needs a clear view, devices can compare their microphones (sound reaches all, a laser only one), light-blocking covers, a quick question before risky commands.
- **Files:** `videos/2026-12-12-light-commands/video.mp4`, `videos/2026-12-12-light-commands/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught one over-wide sign); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −1.1 dBFS; every frame (1 per second) reviewed over 2 renders, plus the full-size cover. Fixed: a chip box that vanished mid-scene, a label touching its box. Minor: the microphone drawings are small at phone size.
- **Unsure about:** (a) The research is from 2019/2020; the video describes the results then ("had no voice check") and makes no claim about today's devices. (b) The cars could be unlocked (and the Ford started) but not driven away; the voice says only "unlocked cars", the description adds the caveat. The Tesla link was via a third-party Google Assistant integration ("EV Car"). (c) "Opened a garage door" follows the paper's abstract and §6.2 (garage-door commands needed no authentication). (d) No equipment details are given, for laser safety and advertiser-friendliness. (e) Assistant names are text only, no logos.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Start a named series for the physical-world hacks.** Light Commands is the first video where the attack is something you could picture in your own living room. If it does well, the new candidate DolphinAttack (commands hidden in ultrasound) is a natural part 2. Titling them "Your Smart Home Can Hear Things You Can't (Part 1/2)" style, and pinning a comment linking the other, gives viewers a reason to watch the next one and to subscribe.
2. **Pin a one-question comment that invites answers.** Shorts that get early comments are shown to more people. For these two: "Do you keep a smart speaker near a window?" (Light Commands) and "Did you know HTTPS can be broken by reusing ONE number?" (forbidden attack). Short yes/no prompts get far more replies than open questions.

## Notes
- 17 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA, FragAttacks, GoFetch, Loop DoS, TikTag, forbidden attack, Light Commands).
- New candidates added to BRIEF.md: 18 Trojan Source (USENIX Security 2023, full arXiv PDF readable) and 19 DolphinAttack (CCS 2017, arXiv abstract page readable; read the full paper before producing). With Raccoon, SSID Confusion and BLUFFS, 5 candidates remain.
- Sources reachable this run: github.com and raw.githubusercontent.com (nonce-disrespect repository), arxiv.org (Light Commands, Trojan Source PDFs), usenix.org (programme pages, Raccoon PDF). Blocked: eprint.iacr.org, files.usenix.org, export.arxiv.org, raccoon-attack.com.
- Renderer: built from the 2026-12-11 Loop DoS render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, word cues, expressions, the overlay timeline and the cover changed. New helpers: sealed envelope and browser window (forbidden attack); speaker, microphone cut-away, laser, voice wave and sparkle (Light Commands).

---

# Earlier batch: 2026-12-11 (Loop DoS, TikTag), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** of the 6 remaining candidates, these two have the strongest hooks and the clearest everyday analogies, and both rest on full papers I could read end to end from official copies. Loop DoS has the simplest picture of anything in the backlog: two robots that answer every message they can't read with "Error", set off by one fake note, arguing forever while the attacker walks away. It has big, quotable numbers (about 296,000 servers, billions of pairs), household-name vendors (Microsoft, Broadcom, MikroTik) and a strong twist (the standards already said "never answer an error with an error"). The paper turned out to be on usenix.org (USENIX Security 2024), so it no longer depends on the blocked CERT/CC note. TikTag has a brand hook (Google's Pixel 8, Chrome), a hard number ("leaked in under four seconds"), an analogy anyone gets (a hotel where key cards must match the colour of the lock, and wrong guesses set off the alarm), and a payoff line straight from the paper: Google's own Project Zero had looked for this leak and found nothing. Skipped: BLUFFS (its paper, on dl.acm.org and the author's site, is blocked here), SSID Confusion (paper blocked), the "forbidden attack" (eprint and the WOOT PDF blocked) and Raccoon (too hard for 80 s). Both picks moved into "Backlog" in BRIEF.md; 4 candidates remain, so no new research was needed this run.

## 1. Loop DoS (CVE-2024-2169)
- **Title:** One Fake Message. Two Servers. An Endless Argument. ♾️
- **Length:** 78.1 s
- **Hook:** "One fake message... and two servers start arguing. Forever."
- **Summary:** Some servers answer any message they can't read with an error. An attacker sends server A one garbled packet with a fake return address, server B's (a spoofed packet). A replies "error" to B, B replies "error" to A, and back and forth forever. The internet's hop counter stops router loops but never notices this one, because it lives in the servers' own replies. One packet and the attacker can walk away while the servers burn their bandwidth and their networks', and loops can run in parallel: a denial of service. About 296,000 servers (name, time, file and legacy servers), billions of possible pairs; Microsoft, Broadcom, MikroTik and others confirmed affected products; ntpd had the same error loop in 2009. Twist and fix: the standards already said never answer an error with an error. Stay silent on errors and garbage, and update.
- **Files:** `videos/2026-12-11-loop-dos/video.mp4`, `videos/2026-12-11-loop-dos/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS on the first render; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.2 dBFS; every frame (1 per second) reviewed, plus full-size checks of the hook, a sign and the cover. No fixes needed. Minor: the hook line runs close to the edges (inside the safe zone), and ~2 s of empty lower half on the ping-pong screen.
- **Unsure about:** (a) "296,000" is the paper's headline count of vulnerable IPv4 servers; "billions of possible pairs" are potential pairs, of which the researchers confirmed samples (e.g. 95% of sampled NTP pairs looped). (b) The vendor list is the paper's (as of Feb 2024); the CERT/CC note VU#417980 and CISPA's page were blocked, so no per-vendor patch details. (c) No claim of attacks in the wild. (d) "Doesn't the internet stop loops?" / "the hop counter never notices" rests on the paper's "Such loops remain unnoticed by IP's TTL mechanism".

## 2. TikTag (ARM Memory Tagging Extension)
- **Title:** The Pixel 8's New Memory Lock Leaked in Under 4 Seconds 🔐
- **Length:** 79.4 s
- **Hook:** "A new memory lock on Google's Pixel 8... researchers leaked its secret in under four seconds."
- **Summary:** Memory tagging works like a hotel where every room has a coloured lock and every key card a coloured tag, 16 colours: match and the door opens, no match and the alarm goes off. A hacker abusing a memory bug must guess the colour, and 15 times in 16 the program crashes and defenders are warned. Twist: chips work ahead (speculative execution), running the next steps early and throwing the work away if they guessed wrong. In that practice run a wrong colour sets off no alarm, but a right colour leaves a footprint in the chip's fast memory that can be timed. So the attacker learns the colour first, then uses the bug. On a Pixel 8 a tag leaked over 95% of the time in under four seconds; in the lab it beat this protection in Chrome and the Linux kernel. Google's Project Zero had looked for this leak and found nothing. Arm confirmed it, and Android's team said it would fix its defence; the fix is barriers that stop the chip running ahead at the risky spots.
- **Files:** `videos/2026-12-11-tiktag/video.mp4`, `videos/2026-12-11-tiktag/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −3.0 dBFS; every frame (1 per second) reviewed over 2 renders, plus full-size checks. Fixed: cover badge text overflowing its box, a crowded "no match" label, a half-empty hotel screen, a label touching its box, and a cross hiding the step labels. Minor: ~2 s of empty lower half on two screens.
- **Unsure about:** (a) Chrome's MTE defence is off by default and the researchers switched it on for the test; the screen says "Chrome (protection on)" and the description says so, but the voice only says "in the lab". The Chrome team chose not to fix it. (b) The kernel experiment needed some gadget code adjustments (paper Fig. 10); the voice says "in the lab" only. (c) The source is the arXiv preprint (v1); the paper doesn't name a final venue in this copy, so the screen says "Kim et al., 2024". (d) "Arm confirmed" and "Android's team said it would fix its defence" come from the paper's disclosure section; Arm's own notice wasn't fetched. (e) The 15-in-16 detection rate is MTE's maximum with random tags, per the paper. (f) No Google, Pixel, Chrome or Arm logos; names are in text only.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post Loop DoS with a loop-friendly ending.** Shorts replay automatically, and "two servers arguing forever" is about loops. If the last frame cuts back cleanly into the first line ("One fake message..."), many viewers watch twice, which raises average view duration (one of the strongest Shorts signals). It costs one change to the end card (cut right after "hidden gems", no 1.4 s tail), so if you like it I'll make it the default for future videos too.
2. **Lead with brands in the first two words when the topic has them.** The strongest titles so far name something viewers own (Wi-Fi, Mac, PC master key, Pixel 8). For the 15 waiting Shorts, schedule the brand-led ones (GoFetch, PKfail, FragAttacks, TikTag) in the 16:00 IST weekday slot, which Metricool shows is the strongest, and the more abstract ones at 10:00. That puts the most clickable titles where the audience is largest while the channel still has few subscribers.

## Notes
- 15 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA, FragAttacks, GoFetch, Loop DoS, TikTag). At 2 a day (10:00 and 16:00 IST, weekdays), that's over 1.5 weeks of uploads already made.
- 4 candidates remain (forbidden attack, Raccoon, SSID Confusion, BLUFFS), but 3 of them depend on sources blocked from this session. If the next run can't reach them, it should research new candidates with readable sources (usenix.org and arxiv.org have worked reliably).
- Sources reachable this run: usenix.org (Loop DoS paper PDF), arxiv.org (TikTag PDF), the CVE Program records on GitHub. Blocked: kb.cert.org, cispa.de, dl.acm.org, francozappa.github.io, bluetooth.com, papers.mathyvanhoef.com, files.usenix.org (WOOT'16), eprint.iacr.org.
- Renderer: built from the 2026-12-10 GoFetch render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, the overlay timeline, word cues, expressions and the cover changed. Loop DoS adds a small "robot" (labelled server) helper; TikTag adds key card, room and tick helpers. Rendered with `python3` (3.13).

---

# Earlier batch: 2026-12-10 (FragAttacks, GoFetch), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** of the 5 remaining candidates, these two have the broadest audience and both rest on full peer-reviewed USENIX papers I could read end to end. FragAttacks is about Wi-Fi, which every viewer uses, and its hook is quotable straight from the paper: flaws in Wi-Fi "since its release in 1997", affecting everything up to WPA3, with every tested device vulnerable to at least one. It has a clean everyday analogy (a sealed envelope whose "one letter or a bundle?" sticker isn't sealed) and a strong twist (the standard already had an optional fix that no tested device used). GoFetch is about Apple's M-series chips, a brand viewers care about, with a counter-intuitive hook ("a helper so eager to save time it handed researchers secret keys"), an analogy anyone gets (an over-eager assistant who fetches anything that looks like a shelf number), and concrete numbers (an RSA key in under an hour). Skipped: Raccoon (mechanism too hard for 80 s), the "forbidden attack" (primary sources still blocked), SSID Confusion (paper still blocked). Both picks moved into "Backlog" in BRIEF.md. Only 3 candidates were left after that, so I added 3 new ones (Loop DoS, BLUFFS, TikTag); see Notes.

## 1. FragAttacks (CVE-2020-24588)
- **Title:** Wi-Fi Hid These Flaws Since 1997. Even WPA3. 📶
- **Length:** 82.8 s
- **Hook:** "Researchers found flaws hiding in Wi-Fi itself... some since 1997. Every device they tested fell for at least one."
- **Summary:** Wi-Fi can pack several small packets into one encrypted "envelope" (frame aggregation), and a flag on the outside says "one packet or a bundle". The seal protects the contents but not that flag. An attacker in radio range, sitting between you and your router, flips the flag on a packet you loaded from their server; read as a bundle, it hides a second packet they wrote, telling your device to use their DNS server (the internet's phone book), so they decide where your traffic goes. Windows, Linux, Android, macOS, iOS and every router tested fell for it. Twist: an optional sealed version of the flag already existed, and none of the tested devices used it. Public since May 2021; fixed through vendor updates.
- **Files:** `videos/2026-12-10-fragattacks/video.mp4`, `videos/2026-12-10-fragattacks/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught an over-wide name sign and a cover line too close to the edges); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −2.8 dBFS; every frame (1 per second) reviewed over 2 renders, plus full-size spot checks. Fixed: an empty box on the DNS screen (~2 s), labels touching their boxes, a seal icon under a label, and a late twist sign.
- **Unsure about:** (a) "Since 1997" is the paper's claim for the set of flaws (it holds because even WEP is affected); the aggregation flaw the video explains came with 802.11n. The hook says "flaws... some since 1997" and then "here's the simplest one", so it doesn't pin 1997 on this flaw, but the title "Wi-Fi Hid These Flaws Since 1997" leans on the set. (b) "Every router they tested": the paper says "All APs we tested were also vulnerable, including home routers and professional APs". (c) The fix line ("updates from device and router makers") rests on the vendor advisories listed in the CVE record (Intel, Cisco, Debian, Siemens, Arista); I didn't open them. (d) The name "FragAttacks" comes from the researchers' site and repository linked from the CVE record, not the paper. (e) No claim about HTTPS: the video says the attacker "decides where your traffic goes", matching the paper's "redirect all traffic".

## 2. GoFetch (Apple M-series prefetcher)
- **Title:** This Mac Chip Feature Can Leak Secret Keys 🔑
- **Length:** 82.5 s
- **Hook:** "Apple's M1 chip has a helper so eager to save time... it handed researchers secret encryption keys."
- **Summary:** A prefetcher is a hardware helper that fills the processor's fast shelf (cache) before you ask. Apple's goes further: anything in your data that looks like a memory address, it fetches, even if the program never asked. Encryption code follows one rule (constant-time code: a secret never decides what memory is touched), and the helper breaks it for you. An ordinary app on the same Mac, no admin rights, sends chosen input so the mix of input and secret looks like an address only if its guess is right, then watches whether the shelf changed. Repeat until the whole key is out. In the lab: full keys from OpenSSL, Go and post-quantum encryption, one RSA key in under an hour. M2 and M3 have the same helper; you can't patch a chip; M3 has a setting (DIT) that switches it off for crypto; on older chips, crypto code must mask its secrets.
- **Files:** `videos/2026-12-10-gofetch/video.mp4`, `videos/2026-12-10-gofetch/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught a 90.8 s first draft, now 82.5 s); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −3.0 dBFS; every frame (1 per second) reviewed over 2 renders. Fixed: length, overflowing shelf labels, a half-empty "golden rule" screen, a key icon touching its label. Remaining: ~2–3 s of empty space at the bottom of two screens before the next row is spoken.
- **Unsure about:** (a) The only source is the USENIX paper; there's no CVE, and Apple's own developer note on DIT wasn't fetched, so "the M3 has a setting that switches it off for crypto" rests on the paper's footnote 22. (b) "M2 and M3 have the same helper": the paper says DMPs "also exist on the Apple M2/M3" and the M2/M3 activates on all tested patterns, but the end-to-end key attacks were run on M1. (c) "One RSA key took under an hour": Go RSA-2048, 49 minutes on average (Table 1); the other keys took longer (DH about 2.3 h; Kyber and Dilithium also need ~5 h offline). (d) The title says "Can Leak"; the voice says "in the lab" and "handed researchers", and makes no claim of attacks in the wild. (e) No Apple logos or product images; Apple is named in text only.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Post GoFetch with a comment question that splits the audience: "Which chip are you on: M1, M2 or M3?"** It's a one-word answer anyone with a Mac can give, which is the easiest kind of comment to earn, and the replies naturally lead to "M3 has a fix, older chips rely on the software", which keeps the thread going. Early comment volume is a strong Shorts signal, and an Apple-branded topic should travel beyond security viewers.
2. **Use a fixed on-screen series tag in the first second, e.g. "HIDDEN GEM #N", next to the hook.** With 13 Shorts now waiting, a numbered series makes binge-watching feel like progress, gives returning viewers instant recognition in the feed, and turns "Follow 0xLore for more hidden gems" into a concrete promise. It costs nothing in the renderer (one small label in the hook overlay) and can be added at approval time if you like the idea.

## Notes
- 13 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA, FragAttacks, GoFetch). At 2 a day (10:00 and 16:00 IST, weekdays), that's well over a week of uploads already made.
- New candidates added to BRIEF.md (3 were left, below the 4 minimum): 14 Loop DoS (CVE-2024-2169; only the CVE record was read, so it needs the CERT/CC note and the researchers' write-up before producing), 15 BLUFFS (CVE-2023-24023, Bluetooth; CVE record and paper title checked), 16 TikTag (arXiv 2406.08719, ARM memory tagging; abstract read). 6 candidates remain.
- Sources reachable this run: usenix.org (both papers, read in full via their PDFs), the CVE Program records on GitHub, arxiv.org. Blocked: export.arxiv.org. Not attempted: fragattacks.com, vendor advisories, Apple developer docs.
- Renderer: built from the 2026-12-09 PKfail render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, pronunciations, the overlay timeline, word cues, expressions and the cover changed. FragAttacks adds two small drawing helpers (big envelope, packet pills); GoFetch adds two (chip, shelf). Rendered with `python3`.

---

# Earlier batch: 2026-12-09 (PKfail, ALPACA), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** of the 4 remaining candidates, PKfail has the strongest curiosity hook of anything we've made: the master key guarding a PC's startup was literally named "DO NOT TRUST". That's a real, quotable fact (the certificate name in Binarly's advisory), and it comes with a real incident (the secret half leaked in a data breach) plus brands everyone knows (Dell, Acer, Lenovo, Gigabyte, Supermicro). It was skipped last run because binarly.io was blocked; this time I found Binarly's full advisory in their own GitHub repository, so every line is sourced. ALPACA targets the most familiar security symbol there is, the browser padlock ("the padlock was real, the server was wrong"), with an everyday analogy (one ID badge for a whole company that says which company, not which job) and a full peer-reviewed USENIX paper I could read end to end. Raccoon was skipped because its mechanism (timing of leading zero bytes plus the Hidden Number Problem) is hard to make beginner-friendly in 80 s, and the "forbidden attack" because its primary sources (eprint, the WOOT PDF) are still blocked. Both picks moved into "Backlog" in BRIEF.md. Only 2 candidates were left after that, so I researched and added 3 new ones (FragAttacks, SSID Confusion, GoFetch), each with a primary source.

## 1. PKfail (CVE-2024-8105)
- **Title:** Hundreds of Devices Trusted a Key Named "DO NOT TRUST" 🔑
- **Length:** 80.0 s
- **Hook:** "DO NOT TRUST. That was the real name on a master key... guarding the startup of hundreds of devices."
- **Summary:** Secure Boot works like a bouncer: startup code only runs if it's signed by someone on the guest list. At the top sits one master key, the Platform Key; whoever holds its secret half can rewrite the list. AMI made test keys for developers, named "DO NOT TRUST - AMI Test PK", and device makers shipped them as the real key. Binarly found the secret half of one in a leaked data breach, so an attacker who already has admin rights can add their own key, sign any startup code, and it runs with Secure Boot still on. Found in firmware from Acer, Dell, Gigabyte, Lenovo, Supermicro and more; public since July 2024. Fix: a firmware update that replaces the master key. Quick check: a Platform Key named DO NOT TRUST means the device is affected.
- **Files:** `videos/2026-12-09-pkfail/video.mp4`, `videos/2026-12-09-pkfail/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −2.4 dBFS; every frame (1 per second) reviewed over 2 renders. Fixed: four diagram screens that sat half-empty for 3–4 s, and a cover line made more exact ("was the name of a real PC master key"). Remaining: ~2 s of dim placeholder on two screens.
- **Unsure about:** (a) "Through your device maker's firmware update": Binarly's fix is "rekeying the Platform Key with a new trusted key"; that this comes as a firmware update is my reading of the vendor advisories linked from the advisory and CVE (Intel, Supermicro, Dell, Fujitsu, Gigabyte), which were blocked here. (b) "Hundreds of devices" is Binarly's wording; its table lists 822 firmware images (648 of them Gigabyte), released 2012–2024. The list is "potentially vulnerable" firmware, not confirmed attacks. (c) The video stresses the attacker needs admin rights first (CVSS PR:H), and makes no claim of use in the wild. (d) The Platform Key → KEK → db chain is simplified to "master key → guest list"; the description names KEK and db.

## 2. ALPACA (CVE-2021-3618)
- **Title:** The Padlock Was Real. The Server Was Wrong. 🔒
- **Length:** 79.9 s
- **Hook:** "The padlock was real... but your browser was talking to the wrong server."
- **Summary:** The padlock checks a server's ID badge (its certificate). Many companies use one badge for every server (*.bank.com), and the badge says which company, not which job. So with a web page the attacker controls and a position on your network, a request meant for the bank's website is rerouted to the bank's file server; the badge matches and the padlock stays on. A lenient file server skips the web lines it doesn't understand and obeys hidden commands like "save this as a file", and that file holds your login cookie, so the attacker can act as you. 1.4 million web servers were exposed to this mix-up; in the lab, 13 of 25 popular mail and file servers could be abused. Fix: browsers already say which protocol they want (ALPN); servers should hang up when it isn't theirs.
- **Files:** `videos/2026-12-09-alpaca/video.mp4`, `videos/2026-12-09-alpaca/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught an over-wide header and a cover line too close to the edge); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, peak −2.9 dBFS; every frame (1 per second) reviewed over 2 renders plus full-size spot checks. Fixed: two half-empty screens, an arrow crossing a label, and a box touching a label.
- **Unsure about:** (a) The FTP "upload attack" really takes two requests and a guessed data port; the video simplifies it to "save this as a file". (b) The paper gives two different counts for actually exploitable web servers (114k in the abstract, 119k in the introduction), so the video uses only the 1.4M "mix-up was possible" figure. (c) The paper itself says real-world impact "is limited and difficult to assess from lab experiments alone"; the video says "where this mix-up was possible" and "in their lab", and claims no attacks in the wild. (d) alpaca-attack.com and the Red Hat/Debian links in the CVE record were blocked; everything comes from the USENIX paper and the CVE record.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Make PKfail the next upload, and use its built-in call to action.** "Check if your PC's master key says DO NOT TRUST" is something viewers can actually do, which drives comments ("mine says…"). Pin a comment like "Did you check yours? If your Platform Key is named DO NOT TRUST, look for a firmware update." (Binarly's advisory also gives a one-line check for Linux and Windows, which could go in the pinned comment.) Comment activity in the first hour is one of the strongest Shorts distribution signals.
2. **A recurring "Trust Issues" series for the padlock / certificate / key stories.** PKfail, ALPACA, Psychic Signatures, Terrapin and BlastRADIUS are all "the thing you trust didn't check what you think". A consistent title prefix ("Trust Issues #1: …") or end-card line, plus a playlist, gives binge-watchers an obvious next video and makes the channel's theme clear to new viewers deciding whether to subscribe. Pair it with the earlier "Broken Seals" idea, or pick one of the two names.

## Notes
- 11 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling, PKfail, ALPACA). At 2 a day (10:00 and 16:00 IST, weekdays), that's over a week of uploads already made.
- New candidates added to BRIEF.md: 11 FragAttacks (USENIX Security 2021, readable), 12 SSID Confusion (CVE record only; the WiSec paper and the Top10VPN write-up were blocked), 13 GoFetch (USENIX Security 2024, readable). 5 candidates remain.
- Sources blocked or unreachable this run: binarly.io, kb.cert.org, supermicro.com, intel.com, gigabyte.com, uefi.org, security.ts.fujitsu.com, alpaca-attack.com, raccoon-attack.com, eprint.iacr.org, the WOOT'16 PDF, papers.mathyvanhoef.com, top10vpn.com. Reachable: usenix.org, the CVE Program records on GitHub, Binarly's GitHub advisory repository.
- Renderer: built from the 2026-12-08 BlastRADIUS render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only the docstring, LINES, the overlay timeline, word cues, expressions and the cover changed, and the cover check also flags text too close to the sides. As before, the render used `python3.13`.

---

# Earlier batch: 2026-12-08 (BlastRADIUS, SMTP smuggling), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** of the 6 remaining candidates, these have the broadest everyday hooks. SMTP smuggling is about email, which every viewer uses: "a fake email hidden inside a real one that still passes the sender check", with a "THE END card" analogy and a strong twist (the 2008 email standard already said the sloppy ending must NOT count). BlastRADIUS has the clearest stakes of any candidate ("a login server said NO, the attacker turned it into YES, no password"), a wax-seal analogy, and a payoff with recognisable names (Okta with two-factor on, a Cisco firewall). BlastRADIUS also has a full peer-reviewed USENIX paper I could read end to end; SMTP smuggling rests on the two CVE records, Exim's own advisory and the RFCs, which together cover the whole mechanism. PKfail and the AES-GCM "forbidden attack" were skipped because their primary write-ups (binarly.io, kb.cert.org, eprint, the WOOT PDF) are blocked from this session. Both moved into "Backlog" in BRIEF.md; 4 candidates remain (forbidden attack, Raccoon, ALPACA, PKfail), so no new research was needed this run.

## 1. BlastRADIUS (CVE-2024-3596)
- **Title:** A Login Server Said "NO". An Attacker Made It "YES" 🔓
- **Length:** 80.7 s
- **Hook:** "A login server said NO... and an attacker turned it into a YES. Without the password."
- **Summary:** Routers, firewalls and VPNs ask a central RADIUS server (from 1991) "let this person in?". Each yes/no carries a seal: an MD5 fingerprint of the reply plus a shared secret. MD5 has been broken for two decades, so an attacker in the middle can make two different messages share one fingerprint. Requests can carry a note the server must copy back unchanged; the attacker fills it with computed gibberish so the server's real NO and a fake YES share one fingerprint. The seal on the NO fits the YES, so the attacker swaps them and gets in, with no password and no secret. In the researchers' tests it beat an Okta login with two-factor on and a Cisco firewall. Public since July 2024. Fix: require the Message-Authenticator (a second, unforgeable seal) on every message, on both ends; long term, RADIUS only inside TLS.
- **Files:** `videos/2026-12-08-blastradius/video.mp4`, `videos/2026-12-08-blastradius/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.1 LUFS, peak −2.5 dBFS; every frame (1 per second) reviewed over 2 rounds plus full-size spot checks. Fixed: length (89.5 → 80.7 s), an overflowing cover badge, a cover line that overclaimed ("even with 2FA" → "shown in lab tests"), pills touching seal icons, an edge-to-edge header, and three late-filling rows. Remaining: ~3 s of dim placeholder rows on the RADIUS screen.
- **Unsure about:** (a) The name "BlastRADIUS" comes from the researchers' site (blastradius.fail), which the CVE record links to; the paper itself doesn't use the name, and the site is blocked here. (b) The attack only works if the device waits long enough: the researchers needed about 5 minutes (under 10 for Okta) and set long timeouts in their lab, while common defaults are 30–60 s. The paper says a well-funded attacker would be tens to hundreds of times faster, and it rejects shorter timeouts as a fix. The video makes no speed claim and says "in the researchers' tests". (c) Most enterprise Wi-Fi uses EAP, which the paper calls "less practically exploitable", so the video says "routers, firewalls and VPNs", not Wi-Fi. (d) First draft was 89.5 s; I trimmed it to 80.7 s and cut "86 vendors notified" for length.

## 2. SMTP smuggling (CVE-2023-51764 Postfix / CVE-2023-51766 Exim)
- **Title:** A Fake Email Was Hiding Inside a Real One 📨
- **Length:** 79.7 s
- **Hook:** "A fake email can hide inside a real one... and still pass the sender check."
- **Summary:** Mail servers end each email with a line holding a single dot between two proper line breaks. Postfix and Exim also accepted a "sloppy" half line break (`<LF>.<CR><LF>`) that some other popular servers don't treat as the end. So an attacker writes one email with a fake ending and then a whole second email from someone else's address. Their own mail server passes it along as one email; the receiving server sees an end and reads the rest as a brand-new email. Because it really arrived from a real mail server, SPF (the list of servers allowed to send a domain's email) passes if that server is on the faked domain's list. RFC 5321 already said a bare-line-feed dot line must NOT end an email. Public December 2023; Postfix and Exim shipped fixes (Postfix `smtpd_forbid_bare_newline=yes`, Exim 4.97.1).
- **Files:** `videos/2026-12-08-smtp-smuggling/video.mp4`, `videos/2026-12-08-smtp-smuggling/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught two over-wide titles); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.1 LUFS, peak −3.7 dBFS; every frame (1 per second) reviewed over 2 rounds plus full-size spot checks. Fixed: two over-wide titles, a half-empty SPF screen (now shows an example allowed-list and the PASS result), a late SMTP term card, and edge-to-edge cover lines. Remaining: ~2 s of dim placeholder rows on the "two readings" screen.
- **Unsure about:** (a) The CVE records say smuggling allows "bypass of an SPF protection mechanism"; the condition "if that server may send for the faked address" is my reading of how SPF works (RFC 7208), shown on screen as an example list. SEC Consult's write-up, which explains the SPF part in detail, was blocked. (b) No outbound mail provider is named, because I couldn't read the researchers' write-up. (c) "Went public in December 2023" uses the CVE publication date (24 Dec 2023). (d) The video only talks about SPF; DKIM/DMARC aren't covered by the sources I read, so they're left out.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Lead the queue with SMTP smuggling on a weekday 16:00 IST slot.** It's the most mainstream hook so far (everyone has email, and "fake email that passes the check" connects to phishing awareness without being a phishing video). Use its pinned comment to ask "Would your company's mail server have caught this?" to pull early comments, which help Shorts distribution.
2. **A "Broken Seals" mini-series.** BlastRADIUS, Invisible Salamanders, Psychic Signatures and Terrapin are all "the seal/checksum that should have caught it, didn't" stories. Put them in one playlist titled "Broken Seals" and add "Broken Seals #N" to the end card or the first description line. Viewers who finish one have an obvious next video, which lifts session time and subscriber conversion.

## Notes
- Sources blocked or unreachable this run: blastradius.fail, sec-consult.com, postfix.org, binarly.io, kb.cert.org, lwn.net, openwall.com, fahrplan.events.ccc.de. Reachable: usenix.org (BlastRADIUS paper), the CVE Program records on GitHub, the Exim advisory in the Exim GitHub repository, rfc-editor.org.
- Renderer: built from the 2026-12-07 Terrapin render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only LINES, the overlay timeline, word cues and the cover changed. As before, the render used `python3.13`.
- 9 finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin, BlastRADIUS, SMTP smuggling).

---

# Earlier batch: 2026-12-07 (Hertzbleed, Terrapin), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** both have a full peer-reviewed USENIX paper that I could read end to end from usenix.org, so every line is sourced from the primary paper (most other candidates' primary write-ups are blocked from this session). Hertzbleed has the broadest hook of the remaining candidates ("your CPU's speed can leak a secret key", and every viewer owns a CPU), an everyday analogy (a runner slowing down on a hot day) and a strong twist (even "constant-time" crypto code leaks). Terrapin has a very clear "how is that even possible?" hook (a message deleted from an encrypted connection with no alarm), a perfect analogy (page numbers in a letter: slip in an extra page, tear out a real one, the count still matches) and a big real-world number (71.6% of SSH servers supported an affected mode). Both moved into "Backlog" in BRIEF.md; 6 candidates remain, so no new research was needed this run.

## 1. Hertzbleed (CVE-2022-24436 / CVE-2022-23823)
- **Title:** Your CPU's Speed Can Leak a Secret Key 🔥
- **Length:** 82.7 s
- **Hook:** "Your CPU's speed... can give away a secret key. Over the network."
- **Summary:** Modern Intel and AMD chips lower their clock speed when they draw too much power, and the power they draw depends on the data they're processing. Different speed means a different finish time, so a secret leaks into reply times, even in "constant-time" code. The researchers sent booby-trapped messages to SIKE (a post-quantum scheme) that make the math get stuck on zeros only when a key-bit guess is right; zeros draw less power, the chip speeds up, and the reply comes sooner. Bit by bit, over the network in their lab, they recovered the full key from Cloudflare's CIRCL (36 h) and Microsoft's PQCrypto-SIDH (89 h). Public June 2022. Fix: the libraries now reject trap messages; turning off Turbo Boost also stops it but costs a lot of performance.
- **Files:** `videos/2026-12-07-hertzbleed/video.mp4`, `videos/2026-12-07-hertzbleed/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −2.3 dBFS; every frame (1 per second) reviewed over 2 rounds plus spot checks. Fixed: an empty runner screen, a definition overflowing its box, two labels touching their boxes, and rows appearing late. Trimmed from 84.9 s to 82.7 s.
- **Unsure about:** (a) 82.7 s is above the 60–75 s sweet spot (inside the brief's 60–90 s). If you want it shorter, line 8 ("But crypto code takes the same time…") and its answer could go, but they carry the twist. (b) "Turning off turbo mode also blocks it": the paper says this prevented the leak in their tests with standard settings, and adds it "may not be sufficient" with custom power limits. (c) The title says "can leak a secret key": shown on a real library in a lab, not an attack seen in the wild; the cover says "in a lab test". (d) The intel.com and amd.com advisories linked from the CVEs weren't checked (vendor sites have been blocked in earlier runs); everything comes from the paper and the CVE records.

## 2. Terrapin (CVE-2023-48795)
- **Title:** Someone Can Delete an Encrypted Message… Unnoticed 🐢
- **Length:** 77.2 s
- **Hook:** "Someone can delete a message from your encrypted connection... and neither side notices."
- **Summary:** SSH gives every message a hidden sequence number that goes into its integrity check, so deleting one should be caught. But the unencrypted hello isn't fully authenticated: an attacker in the middle slips in one "ignore me" message, which your laptop ignores but still counts, so its count is one ahead. The counts aren't reset when encryption starts, so the attacker deletes the server's first encrypted message and the counts line up again, with no alarm. That message is often the list of extra security features (e.g. OpenSSH 9.5's keystroke-timing defense stays off). 71.6% of SSH servers supported an affected mode in the researchers' Oct 2023 scan; public on 18 Dec 2023. Fix: "strict kex" (reset the count, hang up on unexpected hello messages) on both client and server.
- **Files:** `videos/2026-12-07-terrapin/video.mp4`, `videos/2026-12-07-terrapin/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS (after the renderer caught one sign outside the safe zone); 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS, true peak −3.8 dBFS; every frame (1 per second) reviewed, then fixed frames re-checked over 2 more renders. Fixed: an off-safe-zone sign, an edge-to-edge hook title and cover line, and an arrow crossing the "ignore me" label.
- **Unsure about:** (a) The title says "Someone Can Delete an Encrypted Message": true for the first message(s) of the connection only, which the video explains; the attacker also has to be in the middle of the connection. (b) The video doesn't name the affected encryption modes in the voice (ChaCha20-Poly1305, CBC-EtM); they're in the description. (c) terrapin-attack.com and vendor advisories were blocked; everything comes from the USENIX paper and the CVE record.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Batch is piling up: publish the backlog.** Seven finished Shorts are now waiting for review (WorstFit, Psychic Signatures, Dotless i, KeyTrap, TunnelVision, Hertzbleed, Terrapin). Shorts reach and subscriber growth reward a steady cadence; approving them in one go and scheduling 2 a day (10:00 and 16:00 IST, weekdays) would fill the next 3–4 weekdays without any new production.
2. **A "Hidden Gems" playlist plus end-screen loop.** Put every Short in one playlist and, in each pinned comment, point to the most related video (Hertzbleed ↔ KeyTrap: "how one tiny detail freezes or leaks a server"; Terrapin ↔ TunnelVision: "your secure connection isn't as sealed as you think"). Related-video chains raise session time, which helps the 10M Shorts-views path and converts binge-watchers to subscribers.

## Notes
- Sources blocked or unreachable from this session this run: hertzbleed.com, terrapin-attack.com, blastradius.fail, sec-consult.com, postfix.org, binarly.io, kb.cert.org, exim.org, eprint.iacr.org, the WOOT'16 PDF on usenix.org.
- Renderer: built from the 2026-12-06 KeyTrap render.py (itself from the Partitioning Oracle template) with all QA checks unchanged; only LINES, the overlay timeline, expressions and the cover changed. As before, the render used `python3.13`.

---

# Earlier batch: 2026-12-06 (KeyTrap, TunnelVision), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

**Why these two:** per the updated routine I picked topics myself from the 10 candidates. TunnelVision has the broadest appeal of any candidate (almost everyone has used a VPN on café Wi-Fi), an instantly clear hook ("your VPN is on, your traffic isn't in it") and a twist that the 2002 spec already warned about it. KeyTrap has the strongest number hook ("1 packet → 16 hours"), an easy analogy (a guard forced to try every key on every seal), a peer-reviewed paper I could read in full, and a payoff with household names (Google, Cloudflare). Both moved into "Backlog" in BRIEF.md; 8 candidates remain, so no new research was needed this run.

## 1. TunnelVision (CVE-2024-3661)
- **Title:** Your VPN Is On… But Your Traffic Isn't In It 😳
- **Length:** 79.4 s
- **Hook:** "Your VPN is on... but your traffic just walked around it."
- **Summary:** When you join a network, its DHCP server hands your laptop its settings. Since 2002, DHCP option 121 also lets the network add routes. A route-based VPN sends "everything" into its tunnel with a route, but the more specific route always wins, so a fake DHCP server on the same network can push "these exact addresses → Wi-Fi" routes. That traffic skips the tunnel, and the attacker can read, block or possibly change it, while the VPN stays on. The specs themselves warned about this (RFC 2131: rogue DHCP servers "may be easily set up"; RFC 3442: option 121 "can be used to misdirect network traffic"). The CVE was published in May 2024.
- **Files:** `videos/2026-12-06-tunnelvision/video.mp4`, `videos/2026-12-06-tunnelvision/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS; every frame (1 per second) reviewed over 3 rounds. Fixed: an over-wide sign (caught by the renderer), "VPN server" overflowing its box, RFC quotes touching box edges, a half-empty screen, and the cover now says "TRAFFIC: LEAKS" instead of "OUT" (not all traffic leaks).
- **Unsure about:** (a) The researchers' write-up (Leviathan Security) and every vendor advisory linked from the CVE were blocked from this session, so the video rests on the CVE record and the RFCs only, and names no affected or unaffected products. (b) The fix line ("a VPN shouldn't trust routes alone, it should block anything leaving outside the tunnel") is my inference from the CVE's wording ("solutions that rely on routes"); no source I could read states it as a mitigation. Cut it if you'd rather be strict. (c) "And the VPN is still on" is implied by the CVE (the VPN leaks traffic, it isn't disconnected) rather than stated.

## 2. KeyTrap (CVE-2023-50387)
- **Title:** One DNS Packet Froze a Server for 16 Hours 🧊
- **Length:** 77.2 s
- **Hook:** "One single packet... could freeze a key internet server for 16 hours."
- **Summary:** DNSSEC signs DNS answers, and to stay forgiving the standards tell resolvers to try every matching key on every signature. Keys are matched by a short 16-bit tag that can repeat. The researchers' trap domain had 582 keys sharing one tag and 340 signatures that never match, so one lookup forces about 200,000 checks, and the resolver stops answering everyone else: 1,014 s (≈17 min) for Unbound and 58,632 s (≈16 h) for BIND in their lab. Google and Cloudflare were confirmed affected and patched before it went public in February 2024. The fix caps the number of checks, deliberately bending the standard.
- **Files:** `videos/2026-12-06-keytrap/video.mp4`, `videos/2026-12-06-keytrap/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS; every frame (1 per second) reviewed over 2 rounds. Fixed: the DNSSEC term card overlapped its definition, a key icon overlapped its label, and two half-empty screens now fill in earlier.
- **Unsure about:** (a) "16 hours" is the paper's lab result for BIND9 (58,632 s), not a real outage; the hook says "could freeze", the cover says "in a lab test", and the title says a server froze (it did, in the lab). (b) athene-center.de and the vendor advisories (ISC, NLnet Labs, PowerDNS, Microsoft, Red Hat) were blocked, so everything comes from the arXiv paper and the CVE record. (c) The "worst attack on DNS ever discovered" vendor quote is left out because I couldn't read the vendor statements.

## AI-content disclosure
Both videos use synthetic narration (Kokoro TTS) and code-generated cartoon visuals. Neither depicts real people or real footage, so YouTube's altered-content label isn't strictly required, but I recommend ticking **"Altered or synthetic content: Yes"** at upload to be safe. This is noted in each script.md.

## Growth ideas
1. **Series naming:** both new Shorts are "the rule that backfired" stories (DNSSEC's "be forgiving", DHCP's "let the network set routes"). Consider a recurring title tag such as "Spec Fail #1/#2", plus a matching playlist. Series help Shorts viewers binge, which lifts subscriber conversion.
2. **Pin a comment with a question** on each upload ("Did you know your café Wi-Fi could add routes to your laptop?"). Early comments lift Shorts distribution, and pinned questions are an easy way to get them. Post TunnelVision first, in a weekday 16:00 IST slot: its hook has the widest appeal.

## Notes
- The routine now pushes to `main`. Earlier runs on 2026-12-04 and 2026-12-05 were only on branch `claude/kind-shannon-a9ahd1`; this push brings them to main too (fast-forward).
- Sources blocked from this session: leviathansecurity.com, tunnelvisionbug.com, mullvad.net, all vendor PSIRT pages, athene-center.de, kb.isc.org, nlnetlabs.nl, docs.powerdns.com, msrc.microsoft.com, access.redhat.com, openwall.com.

---

# Earlier run: 2026-12-05

**No new Shorts this run, and no new candidates.** Nothing is published or scheduled.

Why: same as 2026-12-04. The BRIEF.md backlog is still empty and none of the 10 candidates (items 1–10 under "Backlog candidates (needs owner OK)") has been approved yet, so there was nothing I'm allowed to produce. I checked main and all branches for an approval before stopping.

To unblock the next run, reply in Claude with 2+ candidate numbers (e.g. "approve 1, 7"), or move them into "Backlog" in BRIEF.md. WorstFit, Psychic Signatures and Dotless i are also still awaiting your review.

---

# Earlier run: 2026-12-04

**No new Shorts this run, and no new candidates.** Nothing is published or scheduled.

Why: the BRIEF.md backlog is still empty, and all 10 researched candidates (items 1–10 under "Backlog candidates (needs owner OK)", added 2026-11-30 and 2026-12-03) are still waiting for your OK. Videos are only made from approved backlog topics. I didn't add a third set of 5 because 10 unreviewed candidates are already waiting; more wouldn't unblock anything.

To unblock the next run, reply in Claude with 2+ candidate numbers to approve (e.g. "approve 1, 7"), or move them into "Backlog" in BRIEF.md. Also still awaiting review: WorstFit, Psychic Signatures and Dotless i (see below).

---

# Earlier run: 2026-12-03

**No new Shorts this run.** Nothing is published or scheduled.

Why: the BRIEF.md backlog is empty, and the 5 candidates added on 2026-11-30 (Terrapin, BlastRADIUS, TunnelVision, AES-GCM "forbidden attack", Hertzbleed) are still waiting for your OK. The routine only produces videos from backlog topics, so I didn't make videos from unapproved candidates.

What I did instead: researched 5 more hidden-gem candidates from primary sources and added them to BRIEF.md under "Backlog candidates (needs owner OK)" (items 6–10):
- **Raccoon attack** (CVE-2020-1968): a timing leak in TLS-DH(E) up to 1.2; USENIX Security 2021 paper.
- **ALPACA** (CVE-2021-3618): HTTPS redirected to FTP/mail servers that share a wildcard certificate; USENIX Security 2021 paper.
- **KeyTrap** (CVE-2023-50387): one DNSSEC packet stalls resolvers for up to 16 hours; arXiv paper by the ATHENE authors.
- **PKfail** (CVE-2024-8105): hard-coded Secure Boot Platform Key; CVE record and vendor advisories.
- **SMTP smuggling** (CVE-2023-51764 / CVE-2023-51766): spoofed emails that pass SPF, hidden inside another email; CVE records.

To unblock the next run, move any 2+ candidates (from either set) into "Backlog" in BRIEF.md, or reply in Claude with the ones you approve.

**Unsure about:** several primary sites were unreachable from this session (athene-center.de, binarly.io, kb.cert.org, openssl.org, postfix.org, raccoon-attack.com, alpaca-attack.com, saddns.net). The pitches only use what I could read: the USENIX abstracts, the arXiv abstract and the CVE Program records. I dropped SAD DNS as a candidate because I couldn't reach the paper.

---

# Earlier batch: 2026-11-30 (run 2), still awaiting review

**One** new Short is rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

Why only one: the backlog had a single topic left (Unicode case-mapping collisions). Per the routine, I added 5 researched candidates to BRIEF.md under "Backlog candidates (needs owner OK)" instead of making videos from topics you haven't approved: Terrapin (SSH), BlastRADIUS, TunnelVision, the AES-GCM "forbidden attack", and Hertzbleed. Approve any of them and the next run can produce them.

## 1. Dotless i: Unicode case-mapping collision (Django CVE-2019-19844)
- **Title:** One Missing Dot Could Hijack Your Password Reset 🔓
- **Length:** 64.4 s
- **Summary:** Django's password-reset form matched accounts while ignoring capitals, then emailed the reset link to the address the requester typed. The Turkish dotless ı uppercases to a plain "I", so `mıke@example.org` and `mike@example.org` both become `MIKE@EXAMPLE.ORG`. An attacker who submits the look-alike address gets Mike's reset link sent to an address they control, which means account takeover. Django fixed it on 18 Dec 2019 (3.0.1 / 2.2.9 / 1.11.27): reset links now go only to the email on file, and matches are re-checked with Unicode's stricter comparison (TR36: NFKC + casefold). Django's own regression tests use exactly `mike` vs `mıke`.
- **Files:** `videos/2026-11-30-dotless-i/video.mp4`, `videos/2026-11-30-dotless-i/cover.jpg` (script, sources and metadata in `script.md`)
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS; every frame (1 per second) reviewed over 3 rounds. Fixes applied: half-empty diagram screens now use dim placeholder rows, an overlapping "ı → I" badge was moved, a label that touched its box got a smaller font, and an off-by-one highlight on the cover and the term card was fixed.
- **Unsure about:** (a) Django's notes say the addresses matched "when lower-cased"; the dotless-i collision actually happens when uppercasing, so the video says "compare in capitals" and makes no claim about specific databases. (b) The video doesn't explain how the attacker gets a mailbox at the look-alike address (e.g. a look-alike domain); it only says "an address they control". (c) There's no in-the-wild claim, and the often-cited 2019 GitHub case is left out because I found no primary source for it. (d) Under 1 s around 0:25, the diagram screen rises while the previous "DOTLESS ı" card is still showing.

## Notes
- Sources not reachable from this session (proxy-blocked): djangoproject.com, unicode.org, nvd.nist.gov. I used Django's own docs and fix commit from its GitHub repo, the CVE Program record, and the official Unicode data files mirrored in unicode-org/icu.
- Environment note: in this container, `python3` (3.11) can't load the pip-installed Pillow; the render used `python3.13`.

---

# Earlier batch: 2026-11-30 (WorstFit, Psychic Signatures), still awaiting review

Two new Shorts are rendered and QA-checked. Nothing is published or scheduled. Reply in Claude to approve.

## 1. WorstFit (CVE-2024-4577)
- **Title:** One Fake Dash Bypassed a 12-Year-Old PHP Fix 🪤
- **Length:** 74.0 s
- **Summary:** In 2012, PHP blocked web requests starting with a dash, so attackers couldn't pass it command options. On Windows set to Chinese or Japanese, Windows' "Best-Fit" conversion turns a soft hyphen (`%AD`) into a real dash after that guard has checked it. PHP then sees an option again, and attackers can run code. Found by Orange Tsai (DEVCORE) and fixed in PHP 8.3.8/8.2.20/8.1.29 on 2024-06-06. CISA listed it as actively exploited on 2024-06-12.
- **Files:** `videos/2026-11-30-worstfit/video.mp4`, `videos/2026-11-30-worstfit/cover.jpg`
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.1 LUFS; every frame (1 per second) reviewed. One fix applied: the Best-Fit examples appear earlier, so the screen isn't half-empty.
- **Unsure about:** (a) I couldn't reach unicode.org to verify that the soft hyphen is normally invisible, so the video says "fake dash" / "a different character" instead. (b) "Six days later" compares the PHP release (June 6) with the CISA KEV entry (June 12). Both dates are sourced. (c) The cover says "BEAT", the title says "Bypassed". Both mean bypassing the 2012 patch, and the video says this only applies to Chinese/Japanese Windows.

## 2. Psychic Signatures (CVE-2022-21449)
- **Title:** Java Accepted a Blank Signature as Valid 😳
- **Length:** 82.6 s
- **Summary:** An ECDSA signature is two numbers, r and s. If both are zero, the verification equation becomes "0 = 0 × anything", which is always true. That's why the first rule is that r and s must be ≥ 1. Java 15's rewrite of the EC code skipped that check, so Java 15–18 accepted an all-zero signature for any message and any key. On apps using ECDSA, that meant forged login tokens, SSO messages and security-key logins. Neil Madden reported it in Nov 2021, Oracle fixed it in April 2022, and Wycheproof flags it immediately.
- **Files:** `videos/2026-11-30-psychic-signatures/video.mp4`, `videos/2026-11-30-psychic-signatures/cover.jpg`
- **QA:** pre-render checks PASS; 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p, AAC 48 kHz stereo; −14.2 LUFS; every frame reviewed. Fixes applied: the cover now says "VALID IN JAVA 15–18" (it overclaimed before), and the "forged" section got a header.
- **Unsure about:** (a) The on-screen equation "r = r × [message · key · s]" simplifies the source's description; it isn't the literal ECDSA formula. (b) This topic is better known among appsec people than our usual hidden gems, but it was in the backlog. (c) There's no in-the-wild claim: CISA's record says exploitation "none".

## Notes
- The backlog now has only one topic left (Unicode case-mapping collisions). The next run will need to research new candidates for your OK.
- Sources not reachable from this session (proxy-blocked): blog.orange.tw, cisa.gov, openjdk.org, unicode.org. I used the official PHP advisory, the CVE Program records (which include CISA's KEV data) and the researchers' own write-ups instead.
