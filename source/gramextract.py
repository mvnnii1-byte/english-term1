# -*- coding: utf-8 -*-
"""Pull every printed grammar exercise block out of the built site.

A block is a run of numbered items followed by a printed "Answers:" line, the
way the book prints its exam questions. The script only reads the pages; it
never changes one.
"""
import json
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
NUM = re.compile(r'(?<![\d.])(\d{1,2})\.\s+')


def _text(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    for a, b in (('&amp;', '&'), ('&lt;', '<'), ('&gt;', '>'), ('&quot;', '"'),
                 ('&#39;', "'"), ('&nbsp;', ' ')):
        s = s.replace(a, b)
    return ' '.join(s.split())


def _items(block):
    parts = NUM.split(block)
    out = []
    for i in range(1, len(parts) - 1, 2):
        stem = re.sub(r'\s+', ' ', parts[i + 1]).strip(' ;·')
        if stem:
            out.append((int(parts[i]), stem))
    return out


def _answers(block):
    block = re.sub(r'^\s*Answers?:\s*', '', block, flags=re.I)
    ans = {}
    for n, txt in _items(block):
        ans[n] = re.sub(r'\s+', ' ', txt).strip(' ;,')
    if not ans:  # comma-separated: '1 decision, 2 influential, 3 confidently'
        # split only where the NEXT item number starts, so commas inside an answer survive
        marks, want = [], 1
        for m in re.finditer(r'(?:^|[,·;]\s*)(\d{1,2})[.)]?\s+', block):
            if int(m.group(1)) == want:
                marks.append(m); want += 1
        for i, m in enumerate(marks):
            end = marks[i + 1].start() if i + 1 < len(marks) else len(block)
            ans[int(m.group(1))] = re.sub(r'\s+', ' ', block[m.end():end]).strip(' ;,')
    return ans


def kind_of(stem, answer):
    a = (answer or '').strip()
    words = len(a.split())
    if not a:
        return 'unknown'
    if re.search(r'\b(Rewrite|Report it|Join|Make passive|Reduce|Change|Turn|Combine)\b', stem, re.I):
        return 'rewrite'
    if ';' in a:
        return 'fill'
    if words >= 5:
        return 'rewrite'
    return 'fill'


def blocks_of(path, min_items=3):
    h = open(path, encoding="utf-8").read()
    paras = re.findall(r'<(p|h4)[^>]*class="(?:bp|bh4)"[^>]*>(.*?)</\1>', h, re.S)
    blocks, pending, title = [], [], ""
    for tag, raw in paras:
        t = _text(raw)
        if not t:
            continue
        m = re.search(r'Answers?:', t, re.I)
        if m:
            head, tail = t[:m.start()].strip(), t[m.end():]
            if head and len(NUM.findall(head)) >= 2:
                pending.extend(_items(head))
            if pending:
                ans = _answers("Answers: " + tail)
                qs = []
                for n, stem in pending:
                    a = ans.get(n, "")
                    qs.append({"n": n, "stem": stem, "answer": a, "kind": kind_of(stem, a)})
                ok = len(qs) == len(ans) and all(q["answer"] for q in qs)
                blocks.append({"block_title": title or "Complete or rewrite:",
                               "parsed": ok, "questions": qs})
                pending = []
            continue
        if NUM.search(t) and len(NUM.findall(t)) >= min_items:
            pending.extend(_items(t))
            title = title or "Complete or rewrite:"
        elif tag == 'h4':
            title = t
    return blocks


def main():
    pages, extra = [], []
    for n in range(5, 21):
        fp = os.path.join(OUT, "l%d" % n, "grammar.html")
        if not os.path.exists(fp):
            continue
        bl = blocks_of(fp) or blocks_of(fp, min_items=1)
        if bl:
            pages.append({"lesson": n, "page": "l%d/grammar.html" % n, "blocks": bl})
    # any other page that prints its answers instead of asking the question
    for root, _, files in os.walk(OUT):
        for f in sorted(files):
            if not f.endswith(".html"):
                continue
            rel = os.path.relpath(os.path.join(root, f), OUT).replace(os.sep, "/")
            if rel.startswith("story/") or re.match(r'l(5|6|7|8|9|1\d|20)/grammar\.html$', rel):
                continue
            fp2 = os.path.join(root, f)
            bl = blocks_of(fp2) or blocks_of(fp2, min_items=1)
            if bl:
                extra.append({"page": rel, "blocks": bl})
    for r in pages + extra:
        seen, keep = set(), []
        for b in r["blocks"]:
            key = tuple(q["stem"][:60] for q in b["questions"])
            if key in seen:
                continue
            seen.add(key)
            keep.append(b)
        r["blocks"] = keep

    def flat(rows):
        return [q for r in rows for b in r["blocks"] for q in b["questions"]]
    def parsed_only(rows):
        return [q for r in rows for b in r["blocks"] if b.get("parsed", True) for q in b["questions"]]
    qs = parsed_only(pages)
    flagged = [(r["page"], b["block_title"], len(b["questions"])) for r in pages + extra
               for b in r["blocks"] if not b.get("parsed", True)]
    data = {
        "source": "printed blocks on the built site: numbered items + the book's own Answers: line",
        "scope_l6_l20": pages,
        "also_printed_answers": extra,
        "totals": {
            "pages_l6_l20": len(pages),
            "questions_l6_l20": len(qs),
            "fill_l6_l20": sum(1 for q in qs if q["kind"] == "fill"),
            "rewrite_l6_l20": sum(1 for q in qs if q["kind"] == "rewrite"),
            "without_printed_answer": sum(1 for q in qs if not q["answer"]),
            "other_pages": len(extra),
            "other_questions": len(parsed_only(extra)),
            "flagged_blocks": flagged,
        },
    }
    p = "/downloads/grammar-printed-questions.json"
    json.dump(data, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("l6-l20:", {k: v for k, v in data["totals"].items() if k != "flagged_blocks"})
    print("flagged:", flagged)
    for r in pages:
        q = flat([r])
        print("  %-18s %2d questions (%d fill / %d rewrite)" % (
            r["page"], len(q), sum(1 for x in q if x["kind"] == "fill"),
            sum(1 for x in q if x["kind"] == "rewrite")))
    print("other pages with printed answers:")
    for r in extra:
        print("  %-20s %2d questions in %d block(s)" % (r["page"], len(flat([r])), len(r["blocks"])))
    print("written", p)


if __name__ == "__main__":
    main()
