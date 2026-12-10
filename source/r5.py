# -*- coding: utf-8 -*-
"""Review 4 follow-up: a finished section belongs to one lesson.

S.sec stored the mark under the section name alone ("skills"), so marking Skills
finished in lesson 1 marked Skills finished in all 20 lessons. Every section key
now carries its lesson ("l1:skills"). Old bare keys are left in storage untouched
and are never read, so nothing is guessed about which lesson they meant.

PG has to live outside the state-loading closure or isDone cannot see it.
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

PG = ("var PG=(function(){var m=/\\/l(\\d+)\\//.exec(location.pathname);"
      "return m?'l'+m[1]+':':'';})();")

EN = {
    "'\u0627\u0644\u0642\u0633\u0645 \u062e\u0644\u0635\u0627\u0646'": "'Section done'",
    "d?'\u0631\u0627\u062c\u0639':(p?'\u0643\u0645\u0651\u0644':'\u0627\u0628\u062f\u0623')":
        "d?'Review':(p?'Continue':'Start')",
    "all?'\u0631\u0627\u062c\u0639 \u0627\u0644\u062f\u0631\u0633':(p?'\u0643\u0645\u0651\u0644 \u0627\u0644\u062f\u0631\u0633':'\u0627\u0628\u062f\u0623 \u0627\u0644\u062f\u0631\u0633')":
        "all?'Review the lesson':(p?'Continue the lesson':'Start the lesson')",
    "'\u25b6 \u062a\u0634\u063a\u064a\u0644 \u0627\u0644\u062a\u0633\u062c\u064a\u0644'":
        "'\u25b6 Play the recording'",
    "'\u25a0 \u0648\u0642\u0641 \u0627\u0644\u062a\u0633\u062c\u064a\u0644'":
        "'\u25a0 Stop the recording'",
}


def patch(s):
    # undo the earlier placement, which put PG inside the closure that builds S
    s = re.sub(r"s\.sec=s\.sec\|\|\{\};var PG=\(function\(\)\{.*?\}\)\(\);",
               "s.sec=s.sec||{};", s, count=1)
    for a, b in EN.items():
        s = s.replace(a, b)
    if "s.sec=s.sec||{};" in s and "S.sec[id]" in s:
        s = s.replace("S.sec&&S.sec[id]", "S.sec&&S.sec[PG+id]")
        s = s.replace("S.sec[sid]=", "S.sec[PG+sid]=")
        if "var PG=(function()" not in s:
            s = s.replace("var S=(function(){", PG + "\nvar S=(function(){", 1)
    return s


def main():
    n = 0
    for f in glob.glob(OUT + "/**/*.html", recursive=True):
        s = open(f, encoding="utf-8").read()
        t = patch(s)
        if t != s:
            open(f, "w", encoding="utf-8").write(t)
            n += 1
    print("r5: lesson-scoped section marks on", n, "pages")


if __name__ == "__main__":
    main()
