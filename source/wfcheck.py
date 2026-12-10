# -*- coding: utf-8 -*-
"""Fail the build when a row of either printed table lost one of its columns.

Every row of "Synonyms and antonyms" must carry a word, a synonyms cell and an
antonyms cell; every row of "Word families" must carry a base word, a noun, an
adjective and an adverb (the book writes a dash where a form does not exist, so
a dash is content, an empty cell is not).
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "wftables.json")))
bad = []
for n in sorted(T, key=int):
    for r in T[n]["syn"]:
        if len(r) < 3 or not r[0].strip() or not r[1].strip() or not r[2].strip():
            bad.append(("L%s synonyms and antonyms (p%s)" % (n, T[n]["syn_page"]), r))
    for r in T[n]["wf"]:
        if len(r) < 4 or any(not c.strip() for c in r[:4]):
            bad.append(("L%s word families (p%s)" % (n, T[n]["wf_page"]), r))

syn = sum(len(T[n]["syn"]) for n in T)
wf = sum(len(T[n]["wf"]) for n in T)
print("wfcheck: %d synonyms rows, %d word-family rows" % (syn, wf))
for where, r in bad:
    print("wfcheck: MISSING COLUMN - %s - %r" % (where, r))
if bad:
    print("wfcheck: FAILED - %d row(s) lost a column" % len(bad))
    sys.exit(1)
print("wfcheck: every row carries every column the book prints")
