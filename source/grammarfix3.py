# -*- coding: utf-8 -*-
"""L17 rule 3 lost its table when rules 4 and 5 were added (50457f3).

The heading stayed and the questions started straight after it. This puts the
book's four-row table from p345 back under the heading, with the book's own
examples, plus its warning note in English.
"""
import os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
P = os.path.join(OUT, "l17", "grammar.html")

ROWS = [["As a result, / As a consequence,", "Cause sentence. As a result, + effect sentence.",
         "Ice sheets are melting. As a result, sea levels are rising."],
        ["Therefore, / Consequently,", "Cause sentence. Therefore, + effect sentence.",
         "Temperatures are rising. Therefore, action is urgent. Floods destroy harvests. Consequently, food security is threatened."],
        ["as a result of / as a consequence of", "Effect + as a result of + noun or gerund",
         "Crops failed as a result of extreme heat."],
        ["Position", "at the beginning of a new sentence with a comma; or at the end of the sentence",
         "Ice is melting fast. Sea levels are rising as a result."]]
CSS = (".g3{width:100%;border-collapse:collapse;margin:10px 0 12px;font-size:13px;direction:ltr;text-align:left}"
       ".g3 th,.g3 td{border:1px solid #2A2A2A;padding:7px 9px;vertical-align:top}"
       ".g3 th{background:#141414;font-weight:600}")

s = open(P, encoding="utf-8").read()
if 'class="g3"' in s:
    print("grammarfix3: rule 3 table already there")
else:
    head = "3. Result in a new sentence: as a result, as a consequence, therefore, consequently"
    i = s.find(head)
    if i < 0:
        print("grammarfix3: rule 3 heading not found")
    else:
        # end of the block that holds the heading
        end = s.find("</div>", i)
        tbl = ('<table class="g3"><thead><tr><th>Structure</th><th>Rule</th><th>Example</th></tr></thead><tbody>'
               + "".join("<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % tuple(r) for r in ROWS)
               + '</tbody></table>'
               + '<p class="bp">Note: As a result / Therefore / Consequently start a new sentence and are followed by a comma. '
                 'They do not join two sentences with a comma alone.</p>')
        s = s[:end + 6] + tbl + s[end + 6:]
        if ".g3{" not in s:
            s = s.replace("</style>", CSS + "</style>", 1)
        open(P, "w", encoding="utf-8").write(s)
        print("grammarfix3: rule 3 table restored from p345")
