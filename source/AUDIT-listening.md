# Listening audit (finished 2026-12-11)

Standard set by the user: every recording is the Sparkles book's own printed
script read aloud. Nothing invented, nothing from another publisher. Where a
lesson's book prints no listening script, the site says so and there is no
recording.

## Result

Nine recordings, one per lesson that has a listening part in the book. Every
passage on the site was checked sentence by sentence against the printed pages
and every sentence is there. Two files were changed:

- l4: the old recording read more than the printed passage (112.9 s against the
  passage's 109.4 s). Replaced with a reading of the passage exactly as printed.
- l1: re-rendered during the audit (74.6 s to 74.7 s). Same text, same voice.

The other seven were already reading the printed text and were left untouched.

## How it was checked

For each lesson, the passage shown on the site's listening page was compared,
sentence by sentence, with the text of the printed pages it comes from
(pdftotext -layout of the Sparkles PDFs). Any sentence not found on those pages
would have been rebuilt from the page.

| Lesson | Recording | Printed source | Result |
|---|---|---|---|
| 1 | l1_listening.mp3, 74.7 s | Exam Questions Book pp2-3 | all sentences printed |
| 2 | none | book prints no listening part | closed |
| 3 | none | book prints no listening part | closed |
| 4 | l4_listening.mp3, 109.4 s | Exam Questions Book pp21-23 | all sentences printed; audio replaced |
| 5 | l5_listening.mp3, 152.6 s | Explanation Book pp115, 124-126 | all sentences printed |
| 6, 7, 8 | none | - | no recording yet |
| 9 | l9_listening.mp3, 100.4 s | Explanation Book pp191-192, 203-204 | all sentences printed |
| 10, 11 | none | - | no recording yet |
| 12 | l12_listening.mp3, 104.1 s | Explanation Book pp240-242, 253-254 | all sentences printed |
| 13, 14 | none | - | no recording yet |
| 15 | l15_listening.mp3, 130.5 s | Explanation Book pp296-298, 307-309 | all sentences printed |
| 16, 17 | none | - | no recording yet |
| 18 | l18_listening.mp3, 165.4 s | Explanation Book pp354-355, 366-367 | all sentences printed |
| 19 | l19_listening.mp3, 96.0 s | Explanation Book pp371-372, 381-382 | all sentences printed |
| 20 | l20_listening.mp3, 89.4 s | Explanation Book pp386-387, 396 | all sentences printed |

Page labels on the listening pages were corrected in the same pass: l4 had no
page cite at all, l5's passage is printed on p115 (its questions on pp124-126),
and l9's text runs to p192.

## Regenerating a recording

`python3 tts-printed.py l4` reads the passage the listening page shows (heading
line and vocabulary table dropped, nothing added) and writes the lesson's mp3 in
place, mono 22 kHz 32 kbps. Use it whenever a listening page's text changes, and
replace the file rather than adding a second one.

## Lessons with no recording yet

6, 7, 8, 10, 11, 13, 14, 16, 17. Before recording any of them, check that the
book prints a listening script for that lesson. If it does not, the page says so
and no audio ships.
