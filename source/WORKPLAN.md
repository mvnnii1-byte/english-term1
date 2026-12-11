# Coverage workplan (updated 2026-12-11)

Live: 3,386 of 3,776 cards supported, 271 pending. Commit 334298c.

## How to work it now (main, 8:44 AM)

Batch by family, not by group. For one family: write the Arabic and the why
line for every card in it in a single pass, then build, publish and verify that
page once. Then the next family. A family that is one card waits for the final
sweep.

## Families left, biggest first

| Family | Cards | Where |
|---|---|---|
| L4 vocabulary in context | 22 | out/l4/vocab.html |
| L1 Unit 5 hedging / intensifiers | 23 + 6 | out/l1/skills.html (needs a cross-lesson lookup to the Unit 5 rule boxes) |
| L3 | 23 | check split first |
| L4 grammar leftovers | 13 | inversion rewrites, unless / in case |
| L13, L16, L19, L18, L20, L17, L10, L14, L11, L12 | 12-18 each | check split first |
| L5, L6, L9 | 4 each | final sweep |
| L7, L8 | 3, 2 | final sweep |

## What is already wired

- `family-support.py`: rule box per grammar family, per-card routing for mixed
  groups (L1, L2, L4), and `OUR_AR` for rules the book prints in English only.
  The Arabic it adds is labelled "Our Arabic · the book prints this rule in
  English only".
- `context-support.py`: the book's Arabic and definition on fill-in-the-blank
  vocabulary, matched against the lesson's own word table.
- `coverage.py`: a card counts as supported with `lang="ar"` plus either
  "Our note · Why" or a rule box.

## Traps found the hard way

- A rule section that opens with an `<h4>` is not an empty rule box.
- Groups whose header prints no question count must still be processed.
- Running family-support twice over the same build feeds its own inserted lines
  back into the block parser and changes the picks: always rebuild first.
