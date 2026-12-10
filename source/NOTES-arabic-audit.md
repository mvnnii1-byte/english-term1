# Arabic audit: the 307 unverified vocab rows

Standing rules (parent, 17:43):
- The book's printed Arabic is the original. Never replace it with our own wording.
- Never publish truncated Arabic (a cell that wraps over 2-3 lines must be cut on the full cell).
- Arabic we wrote ourselves must be labelled "Our Arabic"; the book's keeps "From the book".
- One line under the table explains the mark.
- Batch report: rows checked, how many became "Our Arabic", how many stayed "From the book".

State as of 9 Dec 18:03:
- 2125 vocab rows in the build, all labelled "From the book".
- 1818 verified against the Explanation Book PDF cells.
- 307 could not be verified: the PDFs' Arabic text layer is scrambled (letters reordered, lam-alef
  ligature glued), so automatic matching proves absence only for plain tokens.
- The 307-row list was held in /tmp/nv.json in the ephemeral box and is GONE. Regenerate it before
  starting the batches (see "How to regenerate").

How to regenerate the 307:
- Build vocab data: `sh make.sh` in /downloads/english/page, then read out/qbank.json (words[] with
  the page/lesson of each row) and the printed page label of each row.
- Book cells: extract text per printed page from
  /downloads/Sparkles_Explanation_Book_Term1-9ccf00cf.pdf with pymupdf by glyph positions
  (printed page = PDF page - 2). Arabic marks bind to the letter whose centre they share.
- Unverified = a row whose Arabic does not appear in the extracted Arabic of its page.

Per-row procedure (do not skip):
1. Render the printed page: `tools read --file-path <pdf> --pages <pdf page>` (max 5 pages a call).
2. Read the cell by eye. If the printed Arabic matches the row, keep "From the book".
3. If the book is silent for that word, change the label to "Our Arabic" and add the row to the
   batch count for "became Our Arabic".
4. Never shorten the book's Arabic to make it fit; cut on the full cell.

Where the labels live in the build: build5.py `arline()` ("من الكتاب") and `card()`; the label text
is produced there, so a per-row change must be a wired build step (a new script that runs last in
make.sh, like pageshift.py) or it is wiped by the next `sh make.sh`.

- l4: 94 checked, 0 Our Arabic, 23 repairs (printed 80-88). Deployed, live SAME.
- l6: 69 checked, 0 Our Arabic, 25 repairs (printed 123-128). Deployed, live SAME.
- l7: 66 checked, 0 Our Arabic, 16 repairs (printed 140-145). Deployed, live SAME.
- l8: 65 checked, 0 Our Arabic, 21 repairs (printed 155-160). Deployed, live SAME.
- l10: 55 checked, 0 Our Arabic, 20 repairs (printed 195-200). Deployed, live SAME.
- l11: 52 checked, 0 Our Arabic, 18 repairs (printed 211-216). Deployed, live SAME.
- l12 (printed 225-230): 62 checked, 0 Our Arabic, 24 cells repaired (fragile, alongside, community, consider, creator, document, enigmatic, expire, gatekeeper, manage, moderation, news outlets, occurrence, remove, scholar, sealed, uncover, hashtag + reversed pattern cells analyze/share/document/verify/leave/trace). Deploy64 SAME.
- l14 (printed 258-264): 82 checked, 0 Our Arabic, 11 cells repaired (actual, consistently, feature, heavily, influence, raise, survive, unbranded, trend, loyal, spend ... on). Collocations table (printed 263) has no Arabic column, so its 10 cards stay Arabic-free. Deploy65 SAME after Pages lag re-check.
- l18 (printed 328-334): 94 checked, 0 Our Arabic, 7 cells repaired (advocate, consistent, emission, flagship, lifetime, offshore, transition). Collocations table has no Arabic column (8 cards stay Arabic-free). Deploy66 SAME first try.
- بند 4 مقفول: 2125 خلية عربية اتفحصت بالعين، 6 Our Arabic، 2119 From the book، 275 خلية اتصلحت. سطر الشرح تحت جدول كل درس: arours.py بقى يحطه مرة واحدة لو مش موجود — ظاهر لايف في 20/20 درس. Deploy68 SAME.
