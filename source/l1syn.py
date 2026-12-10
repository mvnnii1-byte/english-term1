# -*- coding: utf-8 -*-
"""l1/vocab: the Synonyms and antonyms table, one printed row per word.

The extractor glued eight words into one row ("highlight-reel effect intensifier
neutral ..."), split the wrapped cells of absolute / evaluative / hedging into
extra rows, and stopped after "reveal", so the header row and five printed rows
were lost. The rows below are the book's own cells, printed page 11 (rows to
"insecure") and page 12 (from "confident" to "criticise"), read from the
Explanation Book. Wording is the book's; nothing is added.
"""
import os
import re
from html import escape as E

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
PAGE = os.path.join(OUT, "l1", "vocab.html")

ROWS = [
    ("absolute", "certainty, categorical term, unconditional statement", "hedging, cautious, uncertain"),
    ("bias", "prejudice, partiality, one-sidedness", "fairness, neutrality, objectivity"),
    ("biased", "prejudiced, partial, one-sided", "neutral, objective, balanced, fair"),
    ("evaluative", "judgmental, opinion-based, assessment-based", "factual, neutral, descriptive"),
    ("hedging", "cautious language, softening language, qualifying expression", "absolute, definite, confident"),
    ("highlight-reel effect", "selective presentation, curated reality, idealized snapshot", "full reality, complete picture, honest presentation"),
    ("intensifier", "emphasis word, strengthening word, amplifier", "softener, down-toner, weakener"),
    ("neutral", "objective, unbiased, balanced", "biased, emotional, subjective"),
    ("rhetorical question", "figurative question, effect question", "direct question, information question, real question"),
    ("influence", "effect, impact, power, sway", "nothing, irrelevance"),
    ("realistic", "practical, true to life, believable", "unrealistic, fantasy, idealised"),
    ("unrealistic", "idealised, impractical, fantastic", "realistic, practical, achievable"),
    ("comparison", "contrast, similarity check, benchmarking", "difference, distinction"),
    ("pressure", "stress, strain, demand", "relief, ease, freedom"),
    ("insecure", "anxious, unsure, self-doubting", "confident, secure, self-assured"),
    ("confident", "self-assured, sure, positive", "insecure, doubtful, shy"),
    ("perfect", "flawless, ideal, faultless", "imperfect, flawed, faulty"),
    ("obsessed", "fixated, preoccupied, consumed", "indifferent, uninterested, detached"),
    ("share", "post, publish, upload", "hide, delete, keep private"),
    ("reveal", "show, expose, disclose", "hide, conceal, cover"),
    ("genuine", "real, authentic, sincere", "fake, false, artificial"),
    ("curated", "selected, chosen, carefully arranged", "random, unselected, raw"),
    ("exaggerate", "overstate, inflate, magnify", "understate, minimise, play down"),
    ("harmful", "damaging, dangerous, negative", "harmless, beneficial, helpful"),
    ("beneficial", "helpful, useful, positive", "harmful, damaging, useless"),
    ("persuade", "convince, win over, influence", "dissuade, discourage, put off"),
    ("trend", "fashion, craze, tendency", "tradition, classic, habit"),
    ("public", "open, shared, visible", "private, personal, hidden"),
    ("constant", "continuous, endless, steady", "occasional, rare, temporary"),
    ("isolate", "separate, cut off, detach", "connect, join, include"),
    ("ignore", "overlook, disregard, neglect", "notice, attend to, observe"),
    ("esteem", "respect, regard, worth", "contempt, disrespect, shame"),
    ("criticise", "condemn, blame, find fault with", "praise, compliment, applaud"),
]


def table_html():
    out = ['<div class="tblwrap"><table class="tbl" dir="ltr"><thead><tr>'
           '<th>Word</th><th>Synonyms</th><th>Antonyms</th></tr></thead><tbody>']
    for w, syn, ant in ROWS:
        out.append('<tr><td data-l="Word">%s</td><td data-l="Synonyms">%s</td>'
                   '<td data-l="Antonyms">%s</td></tr>' % (E(w), E(syn), E(ant)))
    out.append("</tbody></table></div>")
    return "".join(out)


def main():
    s = open(PAGE, encoding="utf-8").read()
    m = re.search(r'<span class="ins" dir="ltr">Synonyms and antonyms</span>'
                  r'(<span class="ins">[^<]*</span>)', s)
    if not m:
        print("l1syn: section not found")
        return
    start = m.end()
    tw = s.find('<div class="tblwrap">', start)
    end = s.find("</table></div>", tw)
    if tw < 0 or end < 0:
        print("l1syn: table not found")
        return
    end += len("</table></div>")
    s2 = (s[:m.start(1)] + '<span class="ins">Explanation Book · pp11-12</span>' + s[m.end(1):tw]
          + table_html() + s[end:])
    open(PAGE, "w", encoding="utf-8").write(s2)
    print("l1syn: table rebuilt, %d printed rows" % len(ROWS))


if __name__ == "__main__":
    main()
