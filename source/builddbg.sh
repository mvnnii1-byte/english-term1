#!/bin/sh
# Full build in the one order that works: the lesson pages first, then the
# assessment pages from their override maps, then every post pass, then counters.
set -e
cd "$(dirname "$0")"
sh make.sh
python3 make_assess.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "make_assess.py"
python3 assessbuild.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "assessbuild.py"
python3 ansfix.py           # exam answers that came out as a stray punctuation mark
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "ansfix.py"
python3 cards_all.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "cards_all.py"
python3 titlefix.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "titlefix.py"
python3 cleanans.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "cleanans.py"
python3 vsrc.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "vsrc.py"
python3 dropextra.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "dropextra.py"
python3 notesfix.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "notesfix.py"
python3 ansstrip.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "ansstrip.py"
python3 ansfill.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "ansfill.py"
python3 vocabfix.py      # the one antonym item we fill ourselves
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "vocabfix.py"
python3 l5listen.py       # l5: the recording the listening page plays
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l5listen.py"
python3 l9listen.py       # l9: the recording and the pp191/203-204 label
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l9listen.py"
python3 l12listen.py      # l12: the recording and the pp240-242/253-254 label
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l12listen.py"
python3 l15listen.py      # l15: the recording and the pp296-298/307-309 label
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l15listen.py"
python3 l18listen.py      # l18: the recording and the pp354-355/366-367 label
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l18listen.py"
python3 l19listen.py      # l19: the recording and the pp371-372/381-382 label
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l19listen.py"
python3 l20listen.py      # l20: the recording and the pp386-387/396 label
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l20listen.py"
python3 wordsearch.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "wordsearch.py"
python3 wave6.py           # grammar summary, weekly plan, printable word sheet, home links
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "wave6.py"
python3 gnotes.py          # our example + the difference from the rule above
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "gnotes.py"
python3 resurface.py       # words from earlier lessons that come back in this lesson
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "resurface.py"
python3 fixit.py           # fix the sentence + five common mistakes, the book's own pairs       # words from earlier lessons that come back in this lesson          # our example + the difference from the rule above           # grammar summary, weekly plan, printable word sheet, home links
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "fixit.py"
python3 wave2.py         # print button, word count, your answer
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "wave2.py"
python3 counters.py
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "counters.py"
python3 pagemap.py       # Explanation Book page labels, 402 edition
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "pagemap.py"
python3 pagefix.py       # l1/grammar block labels straight from the 402 book
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "pagefix.py"
python3 l3label.py       # l3/grammar block label: printed pp76-77
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l3label.py"
python3 zeroq.py         # a section the book prints without questions says so
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "zeroq.py"
python3 vocabfix2.py       # duplicate cards, missing Arabic, source tag, wrong page numbers
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "vocabfix2.py"
python3 l15quiz.py             # L15 vocabulary quiz: Extra, from the book's pp299-301 word tables
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l15quiz.py"
python3 faviconfix.py     # an icon that exists on every page
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "faviconfix.py"
python3 nolist.py           # l2/l3 print no listening part in the book
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "nolist.py"
python3 l1l4listen.py          # l1/l4 listening title and the book page the text is printed on
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l1l4listen.py"
python3 ans17.py             # the seventeen exam answers that print one punctuation mark
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "ans17.py"
python3 collnote.py            # collocation cards: the book prints no Arabic for them
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "collnote.py"
python3 audiofix.py            # every page with a word-audio button loads the script that plays it
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "audiofix.py"
python3 a5143.py              # A5-14-3: the options the book prints only in Arabic
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "a5143.py"
python3 ar2.py                 # take up / overcome: the Arabic the book prints
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "ar2.py"
python3 artrans.py             # items whose options are printed only in Arabic
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "artrans.py"
python3 artrans2.py            # the four translation items as real multiple choice
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "artrans2.py"
python3 fixwave.py             # A5-7-3 answer, the orphan page, one Arabic font
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "fixwave.py"
rm -f out/lesson1.html
python3 vocabsec.py            # the two vocab sections the nav promised
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "vocabsec.py"
rm -f out/lesson1.html
python3 finalfix.py            # Final Review order, p259 set, our story questions labelled
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "finalfix.py"
rm -f out/lesson1.html
python3 p250fix.py              # the two p250 exercise headings, reading task back to 3
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "p250fix.py"
rm -f out/lesson1.html
python3 wfcheck.py               # a row without every printed column fails the build
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "wfcheck.py"
python3 wfsections.py           # synonyms/antonyms and word-family tables, all 20 lessons
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "wfsections.py"
rm -f out/lesson1.html
python3 vlayout.py               # the word card: Arabic on its own line
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "vlayout.py"
rm -f out/lesson1.html
python3 reffix.py                # grammar page references back on their printed pages
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "reffix.py"
rm -f out/lesson1.html
python3 grammar1.py              # L17 rules 4-5, L19 page refs, L16 form ref
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "grammar1.py"
rm -f out/lesson1.html
python3 l2review.py              # L2 review: participial phrases and relative clauses (p57)
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l2review.py"
rm -f out/lesson1.html
python3 l8grammar.py             # L8: the p185-186 grammar its questions test
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "l8grammar.py"
rm -f out/lesson1.html
python3 exammap.py               # ministry exercises reachable from each lesson
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "exammap.py"
rm -f out/lesson1.html
python3 blanks.py                # drop the "Blank (N)" placeholder rows
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "blanks.py"
rm -f out/lesson1.html
python3 unit5form.py             # unit 5: the ministry exercises back in their form
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "unit5form.py"
rm -f out/lesson1.html
python3 unit5match.py            # unit 5: the vocabulary match restored
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "unit5match.py"
rm -f out/lesson1.html
python3 drilllabel.py              # 67 site-authored practice sentences labelled
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "drilllabel.py"
rm -f out/lesson1.html
python3 unit1assess.py            # unit 1 assessments: five-blank answer
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "unit1assess.py"
rm -f out/lesson1.html
python3 checklist.py               # book checklists rendered as real checklists
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "checklist.py"
rm -f out/lesson1.html
python3 ministryblocks.py          # ministry presentation and writing blocks (p26, p46, p93, p116)
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "ministryblocks.py"
rm -f out/lesson1.html
python3 unit1grammar.py             # unit 1 grammar practice page
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "unit1grammar.py"
rm -f out/lesson1.html
python3 arbook.py                  # the book's own Arabic from its word tables
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "arbook.py"
python3 armissing.py                # Arabic for the rows the book leaves blank
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "armissing.py"
rm -f out/lesson1.html
python3 grammarfix2.py              # p57 label + L19 counter
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "grammarfix2.py"
rm -f out/lesson1.html
python3 grammarfix3.py              # L17 rule 3 table back
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "grammarfix3.py"
rm -f out/lesson1.html
python3 grammarfix4.py              # L17 Arabic note + L19 section 7
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "grammarfix4.py"
rm -f out/lesson1.html
python3 grammarfix5.py              # L19 section 7 sentence, note, corrections
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "grammarfix5.py"
python3 audbtn.py                   # a play button on every word card
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "audbtn.py"
rm -f out/lesson1.html
python3 ministryblocks2.py          # L1 p17/p18 and L2 p24 ministry work
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "ministryblocks2.py"
rm -f out/lesson1.html
python3 grammarfix6.py              # L17/L19 block order
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "grammarfix6.py"
rm -f out/lesson1.html
python3 counters.py            # final pass: every count reads the finished pages
printf "%s quiz=%s after %s\n" "$(md5sum out/l15/vocab.html | cut -c1-8)" "$(grep -c data-l15quiz out/l15/vocab.html || true)" "counters.py"
echo BUILD_OK
