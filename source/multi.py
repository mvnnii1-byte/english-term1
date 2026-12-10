# -*- coding: utf-8 -*-
"""Build units 2-5 from the per-lesson JSONs, same shell as unit 1."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build3 as B3, build4 as B4, unit2 as U2

OUT = os.path.join(HERE, "out")
D = "/downloads/"

UNITS = {
    2: dict(dirs=[5, 6, 7, 8], en="Experiences: Leisure Time",
            les=[("unit2-lesson1-cc8f22e9.json", "unit2-lesson1-ff174c6f.json"),
                 ("unit2-lesson2-0cec6865.json", "unit2-lesson2-7322afeb.json"),
                 ("unit2-lesson3-aadf5603.json", "unit2-lesson3-757f8ca5.json"),
                 ("unit2-lesson4-82d44ff9.json", "unit2-lesson4-d642113b.json")]),
    3: dict(dirs=[9, 10, 11, 12], en="Echoes of the Past",
            les=[("unit3-lesson1-d0304186.json", "unit3-lesson1-a485b60b.json"),
                 ("unit3-lesson2-0b2888dc.json", "unit3-lesson2-df891704.json"),
                 ("unit3-lesson3-6dcdb07b.json", "unit3-lesson3-7baf6554.json"),
                 ("unit3-lesson4-7d038405.json", "unit3-lesson4-d43e8f6a.json")]),
    4: dict(dirs=[13, 14, 15, 16], en="Consumption and Choice",
            les=[("unit4-lesson1-cfbbe7fa.json", "unit4-lesson1-f187fb45.json"),
                 ("unit4-lesson2-a03558a9.json", "unit4-lesson2-a8474a54.json"),
                 ("unit4-lesson3-8c9b2d55.json", "unit4-lesson3-53ce8ed2.json"),
                 ("unit4-lesson4-1d44dfeb.json", "unit4-lesson4-db4aa414.json")]),
    5: dict(dirs=[17, 18, 19, 20], en="Sharing the Planet",
            les=[("unit5-lesson1-b3b8ed9d.json", "unit5-lesson1-1656ad5a.json"),
                 ("unit5-lesson2-e9f594b3.json", "unit5-lesson2-85982200.json"),
                 ("unit5-lesson3-c622cae3.json", "unit5-lesson3-045f4e15.json"),
                 ("unit5-lesson4-04338db3.json", "unit5-lesson4-692d1dd3.json")]),
}


def merge(data, optpath):
    """Options for the questions the book printed without any, keyed by question id."""
    if not optpath:
        return data, 0
    opts = {o["id"]: o for o in json.load(open(D + optpath))}
    n = 0
    for q in data["questions"]:
        o = opts.get(q["id"])
        if not o or not o.get("options"):
            continue
        q["options"] = o["options"]
        cor = next((x for x in o["options"] if x["letter"] == o.get("correct")), None)
        q["answer"] = ("%s. %s" % (cor["letter"], cor["text"])) if cor else q.get("answer", "")
        q["ours"] = True
        n += 1
    return data, n


def build_unit(U):
    cfg = UNITS[U]
    dirs = cfg["dirs"]
    B3.UNIT = U
    B3.LESSON_DIRS = dirs
    LES, qmap, qtsum, titles, merged = {}, {}, {}, [], 0
    for i, (lf, of) in enumerate(cfg["les"], 1):
        d = json.load(open(D + lf))
        if dirs[i - 1] == 5:        # the book's listening questions for 2.1
            import l5listen
            d = l5listen.add(d)
        if dirs[i - 1] == 9:        # the book's listening questions for 3.1
            import l9listen
            d = l9listen.add(d)
        if dirs[i - 1] == 12:       # the book's listening questions for 3.4
            import l12listen
            d = l12listen.add(d)
        if dirs[i - 1] == 15:       # the book's listening questions for 4.3
            import l15listen
            d = l15listen.add(d)
        if dirs[i - 1] == 18:       # the book's listening questions for 5.2
            import l18listen
            d = l18listen.add(d)
        if dirs[i - 1] == 19:       # the book's listening questions for 5.3
            import l19listen
            d = l19listen.add(d)
        if dirs[i - 1] == 20:       # the book's questions for 5.4
            import l20listen
            d = l20listen.add(d)
        if dirs[i - 1] in (2, 3):
            # the book prints no listening part in these two lessons: drop it
            d["questions"] = [q for q in d.get("questions", [])
                              if "listen" not in ((q.get("group") or "") + (q.get("section") or "")).lower()]
            d.pop("listening", None)
        d, m = merge(d, of)
        merged += m
        dn = dirs[i - 1]
        _rd = os.path.join(HERE, "readpdf", "l%d.txt" % dn)
        if os.path.exists(_rd):
            d["reading"]["text"] = open(_rd, encoding="utf-8").read()
        # a lesson whose recording exists plays it; the rest keep the note
        mp3 = "l%d_listening.mp3" % dn
        au = mp3 if os.path.exists(os.path.join(HERE, mp3)) else None
        TOT, total, secs = B4.build_lesson(dn, d, audio=au, dur=None, unit=U, lno=i)
        LES[i] = (d["lesson"]["title"], total, secs)
        titles.append((i, d["lesson"]["title"]))
        for q in d["questions"]:
            k = "l%d:%s" % (dn, q["category"])
            qmap[q["id"]] = k
            qtsum[k] = qtsum.get(k, 0) + 1
    B3.LESSONS = [("الدرس %d" % i, t, True) for i, t in titles]
    body = U2.unit_page(U, LES, "l%d/", B3.topbar("index.html", "Unit %d" % U, "./", None, "lessons"),
                        qmap, qtsum, "", dirs={i: dirs[i - 1] for i in range(1, 5)}, unit_en=cfg["en"])
    open(os.path.join(OUT, "unit%d.html" % U), "w", encoding="utf-8").write(body)
    print("unit %d: lessons %s merged %d" % (U, dirs, merged))


if __name__ == "__main__":
    for u in [int(x) for x in sys.argv[1:]]:
        build_unit(u)
