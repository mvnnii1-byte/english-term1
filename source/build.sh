#!/bin/sh
# Full build in the one order that works: the lesson pages first, then the
# assessment pages from their override maps, then every post pass, then counters.
set -e
cd "$(dirname "$0")"
sh make.sh
python3 make_assess.py
python3 assessbuild.py
python3 ansfix.py           # exam answers that came out as a stray punctuation mark
python3 cards_all.py
python3 titlefix.py
python3 cleanans.py
python3 vsrc.py
python3 dropextra.py
python3 notesfix.py
python3 ansstrip.py
python3 ansfill.py
python3 vocabfix.py      # the one antonym item we fill ourselves
python3 l5listen.py       # l5: the recording the listening page plays
python3 l9listen.py       # l9: the recording and the pp191/203-204 label
python3 l12listen.py      # l12: the recording and the pp240-242/253-254 label
python3 l15listen.py      # l15: the recording and the pp296-298/307-309 label
python3 l18listen.py      # l18: the recording and the pp354-355/366-367 label
python3 l19listen.py      # l19: the recording and the pp371-372/381-382 label
python3 l20listen.py      # l20: the recording and the pp386-387/396 label
python3 wordsearch.py
python3 wave6.py           # grammar summary, weekly plan, printable word sheet, home links
python3 gnotes.py          # our example + the difference from the rule above
python3 resurface.py       # words from earlier lessons that come back in this lesson
python3 fixit.py           # fix the sentence + five common mistakes, the book's own pairs       # words from earlier lessons that come back in this lesson          # our example + the difference from the rule above           # grammar summary, weekly plan, printable word sheet, home links
python3 wave2.py         # print button, word count, your answer
python3 counters.py
python3 pagemap.py       # Explanation Book page labels, 402 edition
python3 pagefix.py       # l1/grammar block labels straight from the 402 book
python3 l3label.py       # l3/grammar block label: printed pp76-77
python3 zeroq.py         # a section the book prints without questions says so
python3 vocabfix2.py       # duplicate cards, missing Arabic, source tag, wrong page numbers
python3 l15quiz.py             # L15 vocabulary quiz: Extra, from the book's pp299-301 word tables
python3 l15extras.py           # L15: the three p302 tables, Extra, plus the p301 citation
python3 addwords.py            # L8: the two book words the page was missing
python3 faviconfix.py     # an icon that exists on every page
python3 nolist.py           # l2/l3 print no listening part in the book
python3 l1l4listen.py          # l1/l4 listening title and the book page the text is printed on
python3 ans17.py             # the seventeen exam answers that print one punctuation mark
python3 collnote.py            # collocation cards: the book prints no Arabic for them
python3 audiofix.py            # every page with a word-audio button loads the script that plays it
python3 a5143.py              # A5-14-3: the options the book prints only in Arabic
python3 ar2.py                 # take up / overcome: the Arabic the book prints
python3 artrans.py             # items whose options are printed only in Arabic
python3 artrans2.py            # the four translation items as real multiple choice
python3 fixwave.py             # A5-7-3 answer, the orphan page, one Arabic font
rm -f out/lesson1.html
python3 vocabsec.py            # the two vocab sections the nav promised
rm -f out/lesson1.html
python3 finalfix.py            # Final Review order, p259 set, our story questions labelled
rm -f out/lesson1.html
python3 p250fix.py              # the two p250 exercise headings, reading task back to 3
rm -f out/lesson1.html
python3 wfcheck.py               # a row without every printed column fails the build
python3 wfsections.py           # synonyms/antonyms and word-family tables, all 20 lessons
rm -f out/lesson1.html
python3 vlayout.py               # the word card: Arabic on its own line
rm -f out/lesson1.html
python3 reffix.py                # grammar page references back on their printed pages
rm -f out/lesson1.html
python3 grammar1.py              # L17 rules 4-5, L19 page refs, L16 form ref
rm -f out/lesson1.html
python3 l2review.py              # L2 review: participial phrases and relative clauses (p57)
rm -f out/lesson1.html
python3 l8grammar.py             # L8: the p185-186 grammar its questions test
rm -f out/lesson1.html
python3 exammap.py               # ministry exercises reachable from each lesson
rm -f out/lesson1.html
python3 blanks.py                # drop the "Blank (N)" placeholder rows
rm -f out/lesson1.html
python3 unit5form.py             # unit 5: the ministry exercises back in their form
rm -f out/lesson1.html
python3 unit5match.py            # unit 5: the vocabulary match restored
rm -f out/lesson1.html
python3 drilllabel.py              # 67 site-authored practice sentences labelled
rm -f out/lesson1.html
python3 unit1assess.py            # unit 1 assessments: five-blank answer
rm -f out/lesson1.html
python3 checklist.py               # book checklists rendered as real checklists
rm -f out/lesson1.html
python3 ministryblocks.py          # ministry presentation and writing blocks (p26, p46, p93, p116)
rm -f out/lesson1.html
python3 unit1grammar.py             # unit 1 grammar practice page
rm -f out/lesson1.html
python3 arbook.py                  # the book's own Arabic from its word tables
python3 armissing.py                # Arabic for the rows the book leaves blank
rm -f out/lesson1.html
python3 grammarfix2.py              # p57 label + L19 counter
rm -f out/lesson1.html
python3 grammarfix3.py              # L17 rule 3 table back
rm -f out/lesson1.html
python3 grammarfix4.py              # L17 Arabic note + L19 section 7
rm -f out/lesson1.html
python3 grammarfix5.py              # L19 section 7 sentence, note, corrections
python3 audbtn.py                   # a play button on every word card
rm -f out/lesson1.html
python3 ministryblocks2.py          # L1 p17/p18 and L2 p24 ministry work
python3 l2match.py             # L2 p24 seven-word match as tappable questions
python3 l15printed.py          # L15: original Questions Book vocabulary exercises
python3 openconvert.py         # restore reviewed items to the book's open-ended form
python3 l15lesson.py           # L15 verified bilingual, non-audio lesson tasks
python3 l15review.py           # preserve the printed review guide and word-count task
python3 l15reading.py         # reading passage Arabic support
python3 unit1vocab.py          # restore the printed L1 and L2 Questions Book vocabulary
python3 vocab-support.py       # Arabic and meanings for direct Sparkles vocabulary prompts
python3 context-support.py      # book Arabic and definition on fill-in-the-blank vocabulary
python3 writtenq.py            # written answers count as questions, never scored
python3 card-support.py        # individually checked Arabic prompts and why lines
python3 vocab-why.py            # the book's word and a why line on vocabulary questions the word table covers
python3 family-support.py       # one printed rule line per grammar family, shared by its cards
python3 skills-support.py       # the book's rule box on the writing and speaking questions
python3 final-sweep.py          # the last cards: our Arabic on words the table misses, and the open ones
python3 staticquiz.py          # list-first vocabulary pages need their own question bindings
rm -f out/lesson1.html
python3 grammarfix6.py              # L17/L19 block order
rm -f out/lesson1.html
python3 counters.py            # final pass: every count reads the finished pages
python3 l3-reading.py         # lesson 3: the eight comprehension questions the book prints
python3 missing-cards.py       # printed questions the twenty-lesson check found absent
python3 l7-listening.py        # lesson 7: the book's listening text, printed as its reading passage
python3 full-passages.py       # the whole printed passage where a page carried a fragment
python3 reading-audio.py       # a recording for every lesson that prints a text
#!/bin/sh

python3 tts-printed.py l7      # lesson 7: the recording, read from the printed text
python3 nav-listening.py       # link each lesson's listening page from its section list
python3 passage-fix.py l7 l8 l9 l3 l4 l18  # passages rebuilt or repaired from the printed page
python3 listen-sup.py l4 l2 l3 l6 l13 l17  # printed footnote markers on the listening pages
python3 site-fixes.py          # wrapping headers, dead play buttons, reveal guards
python3 cite-fix.py  # point each reading page at the pages the passage is printed on
python3 vocab-player.py      # the hands-free vocabulary player: script, recordings, cue blocks
python3 ui-fix.py            # emoji-proof control glyphs, text-size control, Words row in the menu
python3 strip-q-extras.py    # questions carry only the question, its options and the book answer
python3 vocab-line.py        # the book syn / ant / word family on each word card
python3 secmap.py             # every lesson count and the progress map read the built pages
python3 groupcounts.py        # separate printed prompts from the online answer boxes
echo BUILD_OK
