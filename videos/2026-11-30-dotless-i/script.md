# Dotless i (Unicode case-mapping collision, Django CVE-2019-19844): v1 (for owner review)

## Mechanism summary (every scene must match this)
Django's password-reset form looked up accounts with a case-insensitive match
on the email address (`email__iexact`) and then sent the reset email to the
address the requester **typed**, not the one stored on the account. Unicode
case mapping lets two different strings become equal after a case
transformation. U+0131 LATIN SMALL LETTER DOTLESS I (a letter of the Turkish
and Azeri alphabets) uppercases to a plain U+0049 "I". So `mıke@example.org`
and `mike@example.org` are different addresses, but both become
`MIKE@EXAMPLE.ORG`. An attacker who submits the look-alike address gets Mike's
reset token sent to the attacker's own address: account takeover. Django fixed
it on 2019-12-18 in 3.0.1, 2.2.9 and 1.11.27. Matches are now re-checked with
the stricter comparison from Unicode TR36 §2.11.2(B)(2) (NFKC + casefold, under
which the two addresses differ), and the email goes to the address on record.

## Lines
| # | Who | Line | Source |
|---|-----|------|--------|
| 1 | Mina | One missing dot... and your password reset link goes to a stranger. | [1] "an attacker could be sent a password reset token for the matched account"; [3] dotless i |
| 2 | Rio | A dot? How can a dot do that? | — |
| 3 | Mina | Picture a website. You forgot your password, so you type your email. The site looks you up, then emails you a secret reset link. | [4] `get_users()` looks up users by the submitted email, `save()` sends the reset email |
| 4 | Mina | And to be friendly, it ignores capitals. Big MIKE, small mike, same account. That's called case-insensitive matching. | [4] `'%s__iexact' % email_field_name` (case-insensitive exact match); [1] "case-insensitive comparison" |
| 5 | Rio | Sounds harmless. | — |
| 6 | Mina | Now the twist. Turkish has a letter that looks like an i, but with no dot. The dotless i. | [3] UnicodeData `0131;LATIN SMALL LETTER DOTLESS I`; SpecialCasing "I and i-dotless … are case pairs in Turkish and Azeri" |
| 7 | Mina | In small letters, it's a different letter. So it's a different email. But compare in capitals, and it turns into a plain capital I. | [3] UnicodeData 0131 uppercase mapping = 0049; verified in Python 3.11 (Unicode 14): `'mıke@example.org'.upper() == 'mike@example.org'.upper()` → True |
| 8 | Rio | Wait. So two different emails... become the same? | — |
| 9 | Mina | Exactly. The attacker types Mike, with a dotless i. The site finds the real Mike's account... then sends the reset link to the address the attacker typed. An address they control. One click, a new password, and the account is theirs. | [2] "A suitably crafted email address (that is equal to an existing user's email address after case transformation of Unicode characters) would allow an attacker to be sent a password reset token… allows account takeover"; [4] old code passed the submitted `email` to `send_mail`, fix uses `user_email` |
| 10 | Rio | Did that really happen? | — |
| 11 | Mina | In December 2019, the Django web framework fixed exactly this bug. Its own tests use Mike, with a dotless i. | [1] dated December 18, 2019, "CVE-2019-19844: Potential account hijack via password reset form"; [4] tests `test_user_email_unicode_collision` use `mike@example.org` / `mıke@example.org` |
| 12 | Mina | The fix: send the link only to the email on file. And compare text the strict Unicode way. | [1] "compare the submitted email using the stricter, recommended algorithm … Unicode Technical Report 36, section 2.11.2(B)(2) … sent to the email address on record rather than the submitted address"; [4] `_unicode_ci_compare` = NFKC + casefold |
| 13 | Rio | Follow 0xLore for more hidden gems. | — |

On-screen definitions (2 terms): **case-insensitive** = "capitals and small letters count as the same"; **dotless ı** = "an i with no dot".
On-screen quote "Potential account hijack via password reset form" is the exact heading of [1].

## What I left out, and why
- Exactly which transformation each database uses. Django's notes say "lower-cased for comparison"; the CVE record says "after case transformation of Unicode characters". The dotless-i collision happens when uppercasing (ı → I; lowercasing leaves ı unchanged), so the video says "compare in capitals" rather than claiming what any specific database does.
- How the attacker receives mail at the look-alike address (e.g. owning a look-alike domain such as `ıxample.org`, which Django's tests also cover). The video only says "an address they control", which the CVE text implies.
- Other collisions (ß → SS, ſ → S, the Kelvin sign K → k). True, but one example is clearer in a Short.
- The widely shared 2019 GitHub password-reset report. I found no vendor/primary source for it, so it's left out.
- Any in-the-wild exploitation of the Django bug. No primary source claims it, so the video doesn't either.

## Sources
1. Django 3.0.1 release notes, "CVE-2019-19844: Potential account hijack via password reset form", December 18, 2019 (django/django `docs/releases/3.0.1.txt`). https://github.com/django/django/blob/main/docs/releases/3.0.1.txt · https://docs.djangoproject.com/en/dev/releases/3.0.1/
2. CVE-2019-19844 record (CVE Program). https://github.com/CVEProject/cvelistV5/blob/main/cves/2019/19xxx/CVE-2019-19844.json
3. Unicode Character Database, `UnicodeData.txt` (line 0131) and `SpecialCasing.txt` ("Turkish and Azeri" section), official copies in unicode-org/icu. https://github.com/unicode-org/icu/blob/main/icu4c/source/data/unidata/UnicodeData.txt · https://github.com/unicode-org/icu/blob/main/icu4c/source/data/unidata/SpecialCasing.txt
4. Django fix commit 302a4ff1e8b1c798aab97673909c7a3dfda42c26 (3.0 branch): `django/contrib/auth/forms.py` and `tests/auth_tests/test_forms.py`, compared with its parent. https://github.com/django/django/commit/302a4ff1e8b1c798aab97673909c7a3dfda42c26

## QA results (v1)
- Pre-render checks (render.py): PASS. Safe zone, captions fit, no flicker, no empty screens, hook word "missing" within 1.5 s, end tail 1.4 s, under 90 s.
- ffprobe: 1080×1920, SAR 1:1, 30 fps, H.264 High yuv420p; AAC LC 48 kHz stereo; 64.4 s.
- Loudness (ffmpeg ebur128): −14.2 LUFS integrated, LRA 2.7 LU, sample peak −2.4 dBFS.
- Cover: 1080×1920; text sits in the centre 4:5 crop (checked by render.py).
- Reviewed one frame per second (65 frames), 3 review rounds. Fixes applied: (1) the form, attack, small-letters and real-world screens were half-empty for 3–5 s, so dim placeholder rows now show where each step will appear and light up as it's narrated, and the text is larger; (2) the "ı → I" badge overlapped "different emails", so it moved below the capitals box; (3) "new password → account taken" touched its box edges, so it's in a smaller font now; (4) the cover and the dotless-i card highlighted the wrong character (off by one), so the ı is now the yellow one.
- Remaining minor point: around 25 s, the diagram screen rises while the "DOTLESS ı" card from the previous line is still showing, for under a second.
- Overclaim check: the title and cover say a missing dot "could hijack a password reset". That matches Django's own heading ("Potential account hijack via password reset form") and the CVE ("allows account takeover"). The video names Django as the real case and makes no claim of in-the-wild exploitation.

## YouTube metadata
- **Title:** One Missing Dot Could Hijack Your Password Reset 🔓
- **Description:**
  mike@example.org and mıke@example.org are different emails… until a website compares them in capitals. 😳

  The Turkish dotless ı becomes a plain "I" when uppercased, so both addresses turn into MIKE@EXAMPLE.ORG. Django's password-reset form matched the account this way, then sent the reset link to the address the attacker typed. That's CVE-2019-19844, fixed in December 2019: reset links now go only to the email on file, and emails are compared the strict Unicode way.

  📄 Sources
  • Django 3.0.1 release notes: CVE-2019-19844
  • CVE-2019-19844 (CVE Program)
  • Unicode Character Database (UnicodeData.txt, SpecialCasing.txt)

  Follow 0xLore for more hidden gems of cybersecurity.
  #cybersecurity #infosec #unicode #django #shorts
- **Tags:** cybersecurity, unicode, dotless i, case mapping, Django, CVE-2019-19844, password reset, account takeover, infosec, hacking explained
- **Settings:** type short, madeForKids false, category SCIENCE_TECHNOLOGY, cover = cover.jpg
