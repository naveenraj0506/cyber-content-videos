# ALPACA (TLS cross-protocol confusion, CVE-2021-3618): v1 (for owner review)

## Mechanism summary (every scene must match this)
TLS (the browser padlock) authenticates a server by checking that the
hostname matches the server's certificate, but it does not bind the
connection to the application protocol the client meant to speak (or to the
IP address/port). If several subdomains share a compatible certificate, for
example a wildcard certificate for *.bank.com, an attacker who is a
man-in-the-middle and also runs JavaScript on a page the victim visits can
make the browser send a cross-origin HTTPS request to www.bank.com with FTP
commands in the body, and redirect that connection to ftp.bank.com. The TLS
handshake succeeds because the certificate matches. An error-tolerant FTP
server ignores the HTTP lines it doesn't understand and executes the valid
commands. In the "upload attack", the whole HTTP request, including the
session cookie, ends up stored on the FTP server, where the attacker can read
it (the "download" and "reflection" variants instead run attacker
JavaScript in the bank's context). The researchers found 1.4M web servers
with a compatible certificate on an application server, and 13 of 25 popular
SMTP/IMAP/POP3/FTP servers were exploitable with at least one method in at
least one browser in their lab. Fix: strict ALPN (browsers already send it;
a server that doesn't speak the requested protocol closes the connection),
plus strict SNI; separate certificates only as a long-term measure.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | The padlock was real... but your browser was talking to the wrong server. | [1] Abstract "an attacker can redirect traffic from one subdomain to another, resulting in a valid TLS session. This breaks the authentication of TLS" |
| 2 | Rio | Wait. Isn't the padlock supposed to stop that? | — |
| 3 | Mina | The padlock checks the server's ID badge, its certificate: yes, this really is bank dot com. | [1] §1 "the TLS server authenticates to the client by presenting an X.509 certificate … the client confirms that the destination of the request matches the CN or SAN of the certificate" (padlock = TLS, ID badge = analogy for the certificate) |
| 4 | Mina | But companies often use one badge for many servers: star dot bank dot com. The website, the mail server, the file server... all match. | [1] §1 "wildcard patterns (e.g., *.bank.com)"; Abstract "if subdomains share a wildcard certificate"; §9 "the very common use of wildcard certificates in practice"; Fig. 1 www.bank.com and ftp.bank.com under *.bank.com |
| 5 | Rio | Same company. So what's the harm? | — |
| 6 | Mina | Here's the twist. The badge says which company... not which job. The padlock never checks what kind of server answered. | [1] Abstract "TLS does not bind a TCP connection to the intended application layer protocol"; §9 X.509 extended key usage "does not provide a mechanism to authenticate the application protocol on top of TLS" |
| 7 | Mina | So a web page the attacker controls makes your browser send a request to the bank. An attacker on your network reroutes it... to the bank's file server. The badge matches. The padlock stays on. | [1] §1/Fig. 1 "A MitM attacker leads the victim to an attacker-controlled website that triggers a cross-origin HTTPS request … then redirects the request to an FTP server that has a certificate compatible with the web server"; "The browser completes the TLS handshake with the FTP server" |
| 8 | Rio | But a file server can't read a web request. | — |
| 9 | Mina | It doesn't need to. It skips the lines it doesn't understand, and obeys the ones it does. The attacker hid file commands in the request, like: save this as a file. | [1] §1 "If the FTP server is error-tolerant, it may ignore invalid data such as the HTTP header and execute the valid FTP commands in the HTTP body"; §4.1 upload attack "the server interprets the request as a file upload" |
| 10 | Mina | That file now holds your login cookie, the pass that keeps you signed in. The attacker downloads it... and can act as you. | [1] §4.1 "For an upload attack, the full HTTP request, including any secret cookies in the header, is stored on the FTP server, where the attacker has read access"; "retrieves the HTTPS session cookie"; Abstract "extract session cookies"; §4 target is a user "logged into an account" |
| 11 | Rio | How many servers were exposed? | — |
| 12 | Mina | Researchers found 1.4 million web servers where this mix-up was possible. In their lab, thirteen of twenty-five popular mail and file servers could be abused. | [1] Abstract "We find that 1.4M web servers are generally vulnerable to cross-protocol attacks, i.e., TLS application data confusion is possible"; §6.3 "In total, 13 of 25 evaluated application servers can be exploited with at least one attack method in at least one browser" |
| 13 | Mina | It's called ALPACA, from USENIX Security 2021. | [1] title and venue (30th USENIX Security Symposium, 2021); [2] CVE-2021-3618 "ALPACA is an application layer protocol content confusion attack" |
| 14 | Mina | The fix? Your browser already says which job it wants: web. Servers should hang up when that's not their job. | [1] §9 "For HTTPS, all major clients already implement ALPN"; "the standard requires that the connection is closed if no common protocol can be negotiated. This strict implementation mitigates all cross-protocol attacks"; "deploying ALPN in exploitable application servers will prevent our attacks on HTTPS" |
| 15 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **Certificate** = "a server's ID badge"; **Login cookie** = "the pass that keeps you signed in".
On-screen illustrations (not real servers): bank.com, *.bank.com, www/mail/ftp.bank.com follow the paper's own Figure 1 example. The request lines ("POST / HTTP/1.1", "Host: bank.com", "Cookie: ●●●●●●") are simplified; "save this as a file" stands in for the FTP upload commands.

## What I left out, and why
- The attacker needs two things at once: to be on the victim's network path (man-in-the-middle) and to get the victim's browser to load a page they control. Both are in the voice ("an attacker on your network", "a web page the attacker controls").
- The FTP upload attack really needs two requests (one to open a data port, which the attacker has to guess, and one that gets stored). Simplified to "save this as a file".
- The download and reflection variants (running attacker JavaScript in the bank's context, which bypasses defenses like CSP): too much for one Short; in the description.
- The paper's "exploitable" web-server count (the abstract says 114k, the introduction says 119k): left out because the two numbers disagree. The video uses only 1.4M ("where the mix-up was possible") and makes clear it is about potential, not attacks seen in the wild.
- Which browsers (Internet Explorer / Edge Legacy did content sniffing, the others still allowed FTP upload and download attacks) and which servers (e.g. vsftpd, Sendmail, Cyrus, Courier): extra detail.
- ALPN and SNI by name: described as "your browser already says which job it wants … servers should hang up"; named in the description. Strict SNI and separate certificates left out for length.
- The paper's own caveat ("the impact is limited and difficult to assess from lab experiments alone"): the video says "where this mix-up was possible" and "in their lab", and makes no claim of real-world exploitation.

## Sources
1. Marcus Brinkmann, Christian Dresen, Robert Merget, Damian Poddebniak, Jens Müller, Juraj Somorovsky, Jörg Schwenk, Sebastian Schinzel, "ALPACA: Application Layer Protocol Confusion - Analyzing and Mitigating Cracks in TLS Authentication", 30th USENIX Security Symposium, 2021. https://www.usenix.org/conference/usenixsecurity21/presentation/brinkmann (PDF: https://www.usenix.org/system/files/sec21-brinkmann.pdf)
2. CVE-2021-3618 record (CVE Program). https://github.com/CVEProject/cvelistV5/blob/main/cves/2021/3xxx/CVE-2021-3618.json

## AI-content disclosure
The narration is synthetic (Kokoro TTS voices) and the visuals are generated in code. Nothing depicts a real person or real event footage, so YouTube's "altered or synthetic content" label isn't strictly required, but set **"Altered content: Yes"** at upload anyway to be safe, since both voices are AI. Music and sound effects are generated in code.

## QA results (v1)
- Pre-render checks (render.py): PASS on the second attempt (the first caught an over-wide "ONE BADGE, MANY SERVERS" header and a cover line too close to the edges; both fixed). Safe zone, captions fit, no flicker, no empty screens, hook word "padlock" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 79.9 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.7 LU, peak −2.9 dBFS.
- Cover: 1080×1920; text inside the centre 4:5 crop and away from the sides (checked by render.py).
- Reviewed one frame per second over 2 full renders, plus full-size spot checks of the badge and detour screens. Fixes applied in v2: (1) the certificate and "one badge" screens showed 3–4 s of empty placeholder boxes; their diagrams now appear earlier; (2) the red "reroute" arrow crossed the "your browser" label (moved); (3) the "attacker downloads it" box touched the "saved file" label (moved right); (4) the skip/obey rows now appear sooner.
- Remaining minor points: ~1.5 s of dim placeholder on the "skip & obey" screen; the twist sign from the line before stays visible for ~0.25 s as the diagram screen fades in (same as earlier videos).

## YouTube metadata
- **Title:** The Padlock Was Real. The Server Was Wrong. 🔒
- **Description:**
  Your browser showed the padlock, the certificate checked out, and it was still talking to the wrong server. 🔒

  The padlock (TLS) checks that a server's certificate matches the name you asked for, but not what kind of server answers. With one wildcard certificate (*.bank.com) shared by the website, mail and file servers, an attacker on your network can reroute a web request to the file server. ALPACA (CVE-2021-3618): a lenient FTP server skips the web lines it doesn't understand, obeys hidden commands, and can save your whole request, login cookie included, where the attacker can read it. Other variants run the attacker's JavaScript as if it came from the bank. The researchers found 1.4 million web servers where this mix-up was possible. Fix: strict ALPN, so servers hang up when the browser asks for a protocol they don't speak (plus strict SNI).

  📄 Sources
  • Brinkmann, Dresen, Merget, Poddebniak, Müller, Somorovsky, Schwenk, Schinzel, "ALPACA: Application Layer Protocol Confusion" (USENIX Security 2021)
  • CVE-2021-3618 (CVE Program)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #https #tls #shorts
- **Tags:** cybersecurity, ALPACA, TLS, HTTPS, padlock, certificate, wildcard certificate, cross-protocol attack, ALPN, CVE-2021-3618, infosec, hacking explained, 0xLore
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg, altered/synthetic content = yes (AI voice)
