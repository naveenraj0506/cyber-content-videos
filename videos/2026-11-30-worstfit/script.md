# WorstFit (CVE-2024-4577): v1 (for owner review)

## Mechanism summary (every scene must match this)
In 2012 (CVE-2012-1823), Apache running PHP-CGI treated the query string (the
end of a web address) as a command-line argument to PHP. Sending `?-s` leaked a
page's source code, and the same trick could lead to remote code execution.
PHP's fix: if the decoded query string starts with a dash, stop parsing
options. Nobody broke it for 12 years. On Windows using the Chinese (936, 950)
or Japanese (932) code pages, Windows' "Best-Fit" conversion to the older ANSI
code page maps the soft hyphen U+00AD (sent as `%AD`) to a normal dash 0x2D.
The guard sees 0xAD, which isn't a dash, so it lets it through. PHP then gets
a real dash and parses the attacker's options again, which can reveal source
code or run arbitrary PHP code. DEVCORE (Orange Tsai) reported it on
2024-05-07. It was fixed in PHP 8.3.8, 8.2.20 and 8.1.29 on 2024-06-06, and
CISA added it to the Known Exploited Vulnerabilities catalog on 2024-06-12.
DEVCORE later called it "the first ever WorstFit attack".

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | One fake dash... broke a security fix that held for 12 years. | [3] "The patch worked well, and no one broke it for the past 12 years"; [1] |
| 2 | Rio | A fake dash? What's a fake dash? | — |
| 3 | Mina | Rewind to 2012. Some servers passed the end of a web address straight to PHP as command options. Add dash-s, and PHP showed its source code. Worse, attackers could run their own code. | [3] "Apache automatically treating the query string as the first argument for the CGI program… By appending ?-s… leak the page's source code… also possible to achieve RCE"; [1] |
| 4 | Rio | So they banned the dash? | — |
| 5 | Mina | Exactly. PHP added a guard: if it starts with a dash, ignore it. And nobody broke that guard for 12 years. | [3] "stop parsing arguments if the query string starts with a dash" (cgi_main.c `skip_getopt`); [1] |
| 6 | Mina | Now the twist. There's a character called a soft hyphen. It's a different character from a normal dash. So the guard lets it through. | [1] soft hyphen 0xAD vs hyphen 0x2D; the check is `*p == '-'` |
| 7 | Rio | Then why does it matter? | — |
| 8 | Mina | Because Windows has a feature called Best-Fit. When it converts text to an older character set, it swaps characters that don't exist there for a lookalike. On Chinese or Japanese Windows, the soft hyphen becomes a real dash. After the guard checked. | [1] "best-fit replacement of the code point 0xAD (soft-hyphen) is the normal hyphen 0x2D" (code pages 932, 936, 950); [3] Best-Fit and ANSI code pages; [2] |
| 9 | Mina | So the guard sees a harmless character, PHP gets a dash, and the attacker's options are back. Including running code on the server. | [2] "PHP CGI module may misinterpret those characters as PHP options… run arbitrary PHP code on the server" |
| 10 | Rio | Did anyone actually use it? | — |
| 11 | Mina | DEVCORE's Orange Tsai reported it to PHP, and fixes shipped in June 2024. Six days later, the US agency CISA listed it as actively exploited. | [1] credit Orange Tsai, DEVCORE; [4] timeline (reported 2024-05-07, released 2024-06-06); [2] CISA ADP: KEV dateAdded 2024-06-12, SSVC Exploitation "active" |
| 12 | Mina | The fix: update PHP. The researchers later named this whole bug family WorstFit. | [1] patched 8.3.8 / 8.2.20 / 8.1.29; [3] "The first ever WorstFit attack is CVE-2024-4577" |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **soft hyphen** = "a different character from a dash"; **Best-Fit** = "Windows swaps a character for the closest lookalike". The Best-Fit examples on screen (√ → v, π → p) come from [3] (`√π⁷≤∞` → `vp7=8`).

## What I left out, and why
- That the soft hyphen is normally invisible. It's true, but I couldn't reach unicode.org from this session to check it, so the video calls it a "fake dash" and "a different character" (both sourced).
- XAMPP on Windows being vulnerable by default ([4]). Accurate, but it needs locale caveats and the video was already 74 s.
- The other WorstFit attacks (Yen/Won sign → backslash, full-width quotes, filename smuggling) from [3]. Each would need its own video. A good candidate for a follow-up.
- Exactly how the bytes flow (getenv vs CreateProcess, ANSI vs Wide APIs). Too deep for a Short; "converts text to an older character set" is the faithful simplification.
- Which groups exploited it. No primary source checked, so it's left out.

## Sources
1. PHP security advisory GHSA-3qgc-jrrr-25jv (php-src, GitHub). https://github.com/php/php-src/security/advisories/GHSA-3qgc-jrrr-25jv
2. CVE-2024-4577 record (CVE Program, with CISA ADP vulnrichment: KEV dateAdded 2024-06-12). https://github.com/CVEProject/cvelistV5/blob/main/cves/2024/4xxx/CVE-2024-4577.json · https://nvd.nist.gov/vuln/detail/CVE-2024-4577
3. Orange Tsai & Splitline (DEVCORE), "WorstFit: Unveiling Hidden Transformers in Windows ANSI!", 2025-01-09. https://devco.re/blog/2025/01/09/worstfit-unveiling-hidden-transformers-in-windows-ansi/
4. DEVCORE, "Security Alert: CVE-2024-4577 PHP CGI Argument Injection Vulnerability", 2024-06-06. https://devco.re/blog/2024/06/06/security-alert-cve-2024-4577-php-cgi-argument-injection-vulnerability-en/

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "fake" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, DAR 9:16, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 74.0 s.
- Loudness (ffmpeg ebur128): −14.1 LUFS integrated, LRA 2.4 LU.
- Cover: 1080×1920; text sits in the centre 4:5 crop (checked by render.py).
- Reviewed one frame per second (74 frames): no overlaps, clipping or text outside the safe zone; captions readable. Fix applied: the Best-Fit examples now appear at "converts" instead of "lookalike", so the screen isn't half-empty for ~4 s. Remaining minor point: the screen shows only the "BEST-FIT" header for ~2 s at the start of line 8.
- Overclaim check: the title and cover say a fake dash "beat"/"bypassed" a 12-year-old fix. That's accurate (bypass of the CVE-2012-1823 patch). The video says it applies to Chinese/Japanese Windows.

## YouTube metadata
- **Title:** One Fake Dash Bypassed a 12-Year-Old PHP Fix 🪤
- **Description:**
  A security guard that worked for 12 years… beaten by a character that isn't a dash. 🤯

  In 2012, PHP blocked web requests starting with "-" so attackers couldn't sneak in command options. But on Windows set to Chinese or Japanese, a feature called Best-Fit quietly turns a soft hyphen into a real dash, after the check. That's CVE-2024-4577: attackers can run code on PHP-CGI servers. Fixed in June 2024; CISA listed it as actively exploited six days later.

  📄 Sources
  • PHP advisory GHSA-3qgc-jrrr-25jv
  • CVE-2024-4577 (CVE Program / CISA KEV)
  • DEVCORE, "WorstFit: Unveiling Hidden Transformers in Windows ANSI" (2025)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #php #windows #shorts
- **Tags:** cybersecurity, WorstFit, CVE-2024-4577, PHP, Best-Fit, soft hyphen, Windows, argument injection, infosec, hacking explained
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg
