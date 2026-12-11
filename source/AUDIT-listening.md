# Listening audit (started 2026-12-11)

Standard set by the user: every recording is the Sparkles book's own printed
script read aloud. Nothing invented, nothing from another publisher. Where a
lesson's book prints no listening script, the site says so and there is no
recording.

## Status per lesson

| Lesson | Recording | Script source | Audit |
|---|---|---|---|
| 1 | v3/l1/l1_listening.mp3 | Exam Questions Book printed p3 (pdf p5); Explanation Book p6 names it "Listening text: The Impossible Standard" (see l1l4listen.py) | not yet |
| 2 | removed 2026-12-11 (commit 464ba18) | book prints no listening part (nolist.py) | closed |
| 3 | removed 2026-12-11 (commit 464ba18) | book prints no listening part (nolist.py) | closed |
| 4 | v3/l4/l4_listening.mp3 | Exam Questions Book printed p21 (pdf p23, "Lesson 4 · Living Under Pressure") | not yet |
| 5 | v3/l5/l5_listening.mp3 | Explanation Book printed pp124-125, model answers p128 (l5listen.py) | not yet |
| 6,7,8 | none | - | no recording yet |
| 9 | v3/l9/l9_listening.mp3 | Explanation Book pp191, 203-204; script l9_listening_text.txt | 11/13 sentences verbatim |
| 10,11 | none | - | no recording yet |
| 12 | v3/l12/l12_listening.mp3 | Explanation Book pp240-242, 253-254; script l12_listening_text.txt | 10/13 |
| 13,14 | none | - | no recording yet |
| 15 | v3/l15/l15_listening.mp3 | Explanation Book pp296-298, 307-309; script l15_listening_text.txt | 14/22 |
| 16,17 | none | - | no recording yet |
| 18 | v3/l18/l18_listening.mp3 | Explanation Book pp354-355, 366-367; script l18_listening_text.txt | 22/28 |
| 19 | v3/l19/l19_listening.mp3 | Explanation Book pp371-372, 381-382; script l19_listening_text.txt | 10/14 |
| 20 | v3/l20/l20_listening.mp3 | Explanation Book pp386-387, 396; script l20_listening_text.txt | 11/13 |

"verbatim" = the sentence, normalised, is found in /tmp/expl_full.txt or
/tmp/questions-all-open.txt. Some misses are only read-aloud normalisation
(134 -> "one hundred and thirty-four", 90% -> "ninety percent"). The rest are
sentences that are not in the books' extracted text and must be checked against
the page image before they are kept.

## Rules for this work

- Rebuild the script from the printed page, then replace the existing mp3 in
  place. Never add a second file beside it.
- Report which lessons changed.
- If a lesson's book prints no script, say so on the page and ship no audio.
- Keep the audio the same format as the rest: mono, 22 kHz, 32 kbps mp3.

## Known suspects (sentences not found in the extracted books)

- l15: "Your time and attention are not free; they are being bought and sold."
- l12: "Knowledge of the past was carefully managed, moving through official
  channels before it reached ordinary people."
- l18: "And the cost of solar panels has fallen by nearly ninety percent in the
  last decade." (likely digit normalisation - check the page)
