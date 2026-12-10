# -*- coding: utf-8 -*-
"""Wire the four listening option sets of unit 1 lesson 1 by question id."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build4 as B4

OPT = "/downloads/unit1-lesson1-listening-af571584.json"
MAP = {"L.5": "1.1.23.5", "L.6": "1.1.23.6", "L.7": "1.1.23.7", "L.8": "1.1.23.8"}


def run(out):
    fp = os.path.join(out, "l1", "listening.html")
    if not os.path.exists(fp):
        return 0
    h = open(fp, encoding="utf-8").read()
    sets = {o["id"]: o for o in json.load(open(OPT))}
    n = 0
    for qid, oid in MAP.items():
        m = re.search(r'<article class="q qopen" data-q="%s"[^>]*>(.*?)</article>' % re.escape(qid), h, re.S)
        if not m:
            continue
        inner = m.group(1)
        stem = re.search(r'<p class="stem">(.*?)</p>', inner, re.S)
        ans = re.search(r'<b>(.*?)</b>', inner, re.S)
        meta = re.search(r'<span class="ins" dir="ltr">(.*?)</span>', inner, re.S)
        o = sets.get(oid)
        if not (stem and o):
            continue
        opts = [(x["letter"], x["text"]) for x in o["options"]]
        cor = next((x for x in o["options"] if x["letter"] == o.get("correct")), None)
        if not cor:
            continue
        new = B4.mcq_block(qid, re.sub(r"<[^>]+>", "", stem.group(1)).strip(), opts,
                           cor["letter"], cor["text"], "الإجابة من كتاب الإجابات.", "Listening · L.5-L.8",
                           meta.group(1) if meta else "Q", ours=True)
        h = h[:m.start()] + new + h[m.end():]
        n += 1
    open(fp, "w", encoding="utf-8").write(h)
    return n


if __name__ == "__main__":
    print("l1list", run(os.path.join(HERE, "out")))
