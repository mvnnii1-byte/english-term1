# -*- coding: utf-8 -*-
"""Write the assessment pages of units 2 to 5 from the printed book."""
import json
import os
import sys

import assessbuild
import assessparse

HERE = os.path.dirname(os.path.abspath(__file__))

OVR = json.load(open(os.path.join(HERE, "assess_over.json"), encoding="utf-8"))

CACHE = "/tmp/assess-cache"
os.makedirs(CACHE, exist_ok=True)


def cached_parse(unit):
    """Parsing the book is the slow part of this build; keep the result until
    the PDF changes."""
    src = os.path.join(CACHE, "u%d.json" % unit)
    stamp = os.path.join(CACHE, "u%d.stamp" % unit)
    pdf_mtime = str(os.path.getmtime(assessparse.BOOK))
    if os.path.exists(src) and os.path.exists(stamp) and open(stamp).read().strip() == pdf_mtime:
        return json.load(open(src, encoding="utf-8"))
    data = assessparse.parse(unit)
    json.dump(data, open(src, "w", encoding="utf-8"), ensure_ascii=False)
    open(stamp, "w").write(pdf_mtime)
    return data


for unit in (2, 3, 4, 5):
    data = cached_parse(unit)
    for key, fix in OVR.get(str(unit), {}).items():
        for b in data["blocks"]:
            for it in b["items"]:
                if it["stem"].startswith(key):
                    if fix.get("stem"):
                        it["stem"] = fix["stem"]
                    if fix.get("ans") and not it["ans"]:
                        it["ans"] = fix["ans"]
    bid = OVR.get("byid") or {}
    import assessbuild as _AB2
    for bi, b in enumerate(data["blocks"]):
        _seen = {}
        for it in b["items"]:
            _b = _AB2.base_id(unit, bi, it)
            _seen[_b] = _seen.get(_b, 0) + 1
            iid = _b if _seen[_b] == 1 else "%s-%d" % (_b, _seen[_b])
            fix = bid.get(iid)
            if fix:
                if fix.get("stem"):
                    it["stem"] = fix["stem"]
                if fix.get("noopts"):
                    it["opts"] = []
                if fix.get("opts"):
                    it["opts"] = [[o[0], o[1]] for o in fix["opts"]]
                if fix.get("ans"):
                    it["ans"] = fix["ans"]
    ip = (OVR.get("itempage") or {}).get(str(unit), {})
    import assessbuild as _AB
    for bi, b in enumerate(data["blocks"]):
        for it in b["items"]:
            iid = _AB.base_id(unit, bi, it)
            if iid in ip:
                it["page"] = ip[iid]
    drops = OVR.get("drop", [])
    for b in data["blocks"]:
        b["items"] = [i for i in b["items"]
                      if not any(d in i["stem"] for d in drops)]
    for bi_s, items in (OVR.get("additems") or {}).get(str(unit), {}).items():
        blk = data["blocks"][int(bi_s)]
        for it in items:
            blk["items"].append({"n": it.get("n", len(blk["items"]) + 1),
                                 "grp": it.get("grp", 1),
                                 "stem": it["stem"], "ans": it.get("ans", ""),
                                 "opts": it.get("opts") or [], "al": "",
                                 "page": it.get("page")})
    for bi_s, les in (OVR.get("blocklesson") or {}).get(str(unit), {}).items():
        data["blocks"][int(bi_s)]["lesson"] = les
    for spec in (OVR.get("splitblocks") or {}).get(str(unit), []):
        bi0 = spec["block"]
        src = data["blocks"][bi0]
        items = list(src["items"])
        new, i = [], 0
        for part in spec["parts"]:
            if "idx" in part:
                chunk = [items[j] for j in part["idx"]]
            else:
                cnt = part.get("count")
                chunk = items[i:] if cnt is None else items[i:i + cnt]
                i = len(items) if cnt is None else i + cnt
            blk = {"lesson": part.get("lesson", src["lesson"]),
                   "block": part["block"], "page": part.get("page", src.get("page")),
                   "items": chunk}
            if src.get("passage"):
                blk["passage"] = src["passage"]
            new.append(blk)
        data["blocks"][bi0:bi0 + 1] = new
    _rm = set((OVR.get("remove") or {}).get(str(unit), []))
    if _rm:
        for b in data["blocks"]:
            _seen = {}
            _keep = []
            for it in b["items"]:
                _b = _AB2.base_id(unit, data["blocks"].index(b), it)
                _seen[_b] = _seen.get(_b, 0) + 1
                _iid = _b if _seen[_b] == 1 else "%s-%d" % (_b, _seen[_b])
                if _iid not in _rm:
                    _keep.append(it)
            b["items"] = _keep
    import re as _re
    for b in data["blocks"]:
        for it in b["items"]:
            if it.get("opts") and not it.get("al"):
                _ans = (it.get("ans") or "").strip()
                _ls = [l for l, _ in it["opts"]]
                _m = _re.match(r"^([a-z])\.\s", _ans)
                if _m and _m.group(1) in _ls:
                    it["al"] = _m.group(1)
                elif _ans:
                    _low = _ans.lower().strip(" .")
                    for _l, _t in it["opts"]:
                        if _t.lower().strip(" .") == _low:
                            it["al"] = _l
                            break
    for b in data["blocks"]:
        for it in b["items"]:
            it.setdefault("al", "")
    json.dump(data, open(os.path.join(HERE, "assess%d.json" % unit), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    n = assessbuild.build(unit, data)
    missing = sum(1 for b in data["blocks"] for it in b["items"] if not it["ans"])
    print("assessments unit %d: %d items on the page, %d without a printed answer" % (unit, n, missing))

import cleanans  # noqa: E402  page furniture out of the answers
cleanans.run()
