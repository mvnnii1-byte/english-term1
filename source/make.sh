#!/bin/sh
# Full rebuild of out/. Order matters: the l1 passes run after l1list and
# before links, which is the last thing that touches every page.
set -e
cd "$(dirname "$0")"
python3 lessons.py         # the 20 lesson titles the menus list
python3 buildall.py
python3 l1list.py
python3 l1patch.py      # book stems / answers / options for lesson 1
python3 l1fix.py        # printed page numbers + JRE blocks out of the passage
python3 multi.py 2 3 4 5
python3 glossfix.py     # Arabic gloss corrections (after multi rebuilds l5-l20)
python3 gramextract.py  # read-only parse of the fresh pages, feeds the next two steps
python3 rewrite.py      # l6-l20: printed rewrite questions become answerable
python3 printed_convert.py  # printed blocks outside l6-l20: rewrite answerable, duplicates dropped
python3 l2fix.py         # l2/grammar: the three printed blocks, corrected
python3 blocksfix.py     # printed blocks rebuilt from the extraction file (l1, l4, l13, l19)
python3 l18note.py      # l18/grammar: the printed Arabic rule, back in Arabic
python3 fixrtl.py       # scrambled RTL runs and flattened tables, back to the book
python3 l13table.py     # l13/grammar: the two fronting tables, rows back inside the tables
python3 fillsall.py     # every printed fill question gets its options
python3 dedupe.py       # no printed copy of a question that is already answerable
python3 dedupe.py       # second pass: a straggler linked on the first pass frees its twin
python3 trim.py         # printed paragraph whose text is already an answerable question
python3 lastresort.py    # the two printed items the options pass cannot reach
python3 unitgram.py
python3 summative1.py    # unit 1 summative page from summative1.json
python3 -c "import story,os; story.run(os.path.join(os.getcwd(),'out'))"
python3 -c "import book_imgs,os; book_imgs.run(os.path.join(os.getcwd(),'out'))"
python3 home.py
python3 links.py
python3 -c "import figs,os; figs.run(os.path.join(os.getcwd(),'out'))"
python3 l19grammar.py    # l19: adverb tables + exercise on grammar, flat dump off skills
python3 wgfix.py           # writing-guide tables from the book, not flattened runs
python3 navfix.py          # the drawer's lesson-page link stays in the lesson folder
python3 qids.py          # no page carries the same question id twice
python3 vsrc.py            # vocab cards: book table / lesson text / ours
python3 dropextra.py        # one copy only of a JRE question we made twice
python3 counters.py      # every counter reads the built pages, not the lesson data
python3 features.py      # wave 1: today, mistakes, quiz, streak
#python3 sentlink.py link    # wave 2: tap a sentence to hear it (reading + grammar)
python3 audiolink.py     # wave 2: tap to hear words and example sentences
python3 anslabel.py       # answer bars say the book answer, not "correct"; quotes in data-ans escaped
python3 arplural.py       # Arabic counted nouns, last: every counter is already written
python3 qbank.py         # the bank the site reads at runtime
python3 pdatafix.py      # every page's qsec/tot uses the ids the pages actually write
python3 preview.py       # dashboard-style home preview at /preview/ (live home untouched)
python3 secdone.py
python3 enfy.py          # English UI on every page; Arabic stays only as study translations

python3 arfix.py           # Arabic broken by the PDF extraction (lam-alef), after every text pass
python3 qcount.py          # each group counter = the questions actually in it
python3 pagelabel.py      # every block label = the printed page its own text is on
python3 anslabel.py        # again, after the last pass that rewrites page text
python3 qbank.py          # rebuild the bank after the last text passes
python3 qanchor.py        # every question card gets id=q<id> so a link can open one question
python3 rtlfix.py          # last: mixed Arabic/Latin lines get dir=rtl and <bdi> around the Latin runs
python3 pageshift.py       # printed-page labels the review found one page short
python3 clean3.py        # book debris out of story stems and reading passages
python3 l1syn.py         # l1/vocab: the synonyms table, one printed row per word
python3 label3.py         # story and converted reading answers say they are ours
python3 arlabel4.py       # Arabic we wrote ourselves is tagged "Our Arabic"
python3 arours.py         # a vocab card says "From the book" only when the book prints it
python3 listenfix.py       # listening recordings = the printed listening text, nothing else
python3 r4.py            # review 4: grades, section/lesson links, contrast and mobile type
python3 r5.py            # review 4: a finished section belongs to one lesson, not all of them
python3 revbuild.py       # unit pages from the Revision Book and the Exam Questions Book
python3 exambuild.py      # unit pages from the Exam Questions Book
python3 assessbuild.py     # assessment blocks from the Exam Questions Book
python3 cards_all.py       # every unit page links its own revision and exam page

python3 titlefix.py   # truncated section headings get the rest of the printed title

python3 cleanans.py    # WRITE HERE page header out of the answers
python3 ansfill.py    # no answer bar is left empty
python3 notesfix.py    # printed margin label NOTES out of the text
python3 ansstrip.py    # answer bar shows the answer only, not the prompt with its blanks
