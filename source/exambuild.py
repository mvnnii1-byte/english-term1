# -*- coding: utf-8 -*-
"""Unit pages from the Exam Questions Book: every printed task with the book's own
model answer, kept as a written answer (the book gives answer lines, not choices)."""
import html as H
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
EXAM = "/tmp/exam.txt"
E = lambda s: H.escape(str(s), quote=False)


def clean(pages, lo, hi):
    out = []
    for p in pages[lo:hi]:
        for l in p.split("\n"):
            t = l.strip()
            if not t or "S PA R K L E S" in t or "Second Year Baccalaureate" in t:
                continue
            if t in ("WRITE HERE", "NOTES") or re.fullmatch(r"\d{1,3}", t):
                continue
            out.append(l.rstrip())
    return "\n".join(out)


def items_of(txt):
    out = []
    HEAD = re.compile(r"\s(?:Lesson \d\s*·|Section [A-Z]:|Unit Overview|[A-Z]\. (?:Answer|Match|Complete|Listen|Read|Write|Choose|Fill|Put|Correct)|Listening:|Reading:|Inquiry question)")
    for m in re.finditer(r"(M\.\d\.\d+)\s+(.*?)(?=M\.\d\.\d+\s|\Z)", txt, re.S):
        stem = re.sub(r"\s+", " ", m.group(2)).strip()
        h = HEAD.search(stem)
        if h and h.start() > 8:
            stem = stem[:h.start()].strip()
        out.append({"id": m.group(1), "stem": stem})
    return out


def parse():
    pages = open(EXAM, encoding="utf-8", errors="ignore").read().split("\f")
    q = clean(pages, 2, 27)      # printed pages 1-25
    a = clean(pages, 27, 47)     # printed pages 26-45
    qs = items_of(q)
    ans = {i["id"]: i["stem"] for i in items_of(a)}
    heads = [(m.start(), re.sub(r"\s+", " ", m.group(0)).strip()) for m in
             re.finditer(r"^(Lesson \d[^\n]*|Section [A-Z][^\n]*|Unit Overview[^\n]*|[A-Z]\. [A-Z][^\n]{3,60})$", q, re.M)]
    for m in re.finditer(r"(M\.\d\.\d+)\s", q):
        sec = ""
        for pos, name in heads:
            if pos < m.start():
                sec = name
        for it in qs:
            if it["id"] == m.group(1) and "sec" not in it:
                it["sec"] = sec
    for it in qs:
        it.setdefault("sec", "")
        it["ans"] = ans.get(it["id"], "")
    pages = {}
    for i, p in enumerate(pages_of_book()):
        for m in re.finditer(r"(M\.\d\.\d+)\s", p):
            pages.setdefault(m.group(1), i - 1)      # printed page = pdf page - 1
    for it in qs:
        it["page"] = pages.get(it["id"], 1)
        it["sec"] = SEC_FIX.get(it["sec"], it["sec"])
        if it["id"] == "M.4.14":
            it["sec"] = "Summative assessment: Writing task"
        it["stem"] = trim(it["stem"], STEM_CUT)
        it["ans"] = trim(it["ans"], ANS_CUT)
        if it["id"] == "M.2.19":
            it["stem"] = WORDS_2_19 + " " + it["stem"]
        if it["id"] == "M.3.17":
            it["stem"] = WORDS_3_17 + " " + it["stem"]
    return qs


def pages_of_book():
    return open(EXAM, encoding="utf-8", errors="ignore").read().split("\f")


STEM_CUT = (
    "Reflection questions", "Self-assessment", "Assessments", "Comprehension check",
    "Media analysis", "Grammar Focus", "Speaking and Presentation Task", "Speaking Listen",
    "Vocabulary Words", "Vocabulary A.", "T / F / NG", "Match Write your matches",
    "Mass media: Social media post for analysis", "B. State whether", "Note: if you mark",
    "A. Answer the following questions", "A. Match the following words",
    "A. Complete the sentences", "B. Write THREE sentences", "Writing in Action",
)
ANS_CUT = STEM_CUT + ("M.R.1",)
SEC_FIX = {"B. Write THREE sentences about mental health in school life. Use":
           "B. Write THREE sentences about mental health in school life. Use conditional forms."}


def trim(text, markers):
    """The book sets the next task's heading right after this task: stop there."""
    out = text
    for m in markers:
        i = out.find(m)
        if i > 8:
            out = out[:i]
    return re.sub(r"\s+", " ", out).strip()


WORDS_2_19 = ("Words: 1. well-being 2. sedentary 3. mindfulness 4. nutritionist 5. underestimated "
              "6. measurable 7. processed food. Meanings: a. involving little physical movement "
              "b. paying special attention to the present c. a state of being comfortable, healthy, "
              "and happy d. any food that has been changed from its natural state, often by adding "
              "sugar, salt or chemicals to make it last longer e. a health expert who gives advice on "
              "what to eat to stay healthy f. not valued enough g. noticeable or able to be tracked, "
              "counted, or seen.")


WORDS_3_17 = ("Words: 1. agency 2. self-efficacy 3. structural barriers 4. locus of control "
              "5. resilience 6. nudge 7. disempowering. Meanings: a. the belief in one's own capacity "
              "to succeed b. obstacles in the environment that limit genuine choice c. the power to "
              "make choices and take independent action d. a gentle push towards a certain behavior "
              "without force e. a person's belief about whether they control their own life f. the "
              "ability to recover and adapt in the face of difficulty g. making someone feel less "
              "capable or in control.")

POST_1 = "Mass media: Social media post for analysis"
POST_1_TEXT = ("\"I woke up at 5 am, went on a 10-km run, prepared an amazing green smoothie, and still had "
               "time for a full skincare routine. If you're not living like this, you may feel less successful "
               "than others. Every successful person I know starts the day with intense exercise and a perfectly "
               "balanced diet. There are NO excuses. Health is a choice, always.\"")


def unit_overview():
    """The printed Unit Overview: what the unit teaches, page 1."""
    return [
        ("Reading", "identify bias in media texts and recognise rhetorical devices such as rhetorical questions and intensifiers."),
        ("Listening", "compare peers' perspectives on cultural and psychological aspects of social media and respond to them."),
        ("Speaking", "express and justify opinions on social media responsibility, platform redesign and cultural influences."),
        ("Writing", "use neutral and hedging language in evidence-based sentences and write reflective responses."),
        ("Language objectives", "participial phrases to present evidence \u00b7 relative clauses to support arguments \u00b7 \"if\" conditionals \u00b7 hedging \u00b7 persuasive and evaluative language \u00b7 JRE analytical paragraphs."),
    ]


def reflection():
    """M.R.1-M.R.5 and the self-assessment list, printed on page 24."""
    text = " ".join(l.strip() for l in pages_of_book()[26].split("\n") if l.strip())
    qs = []
    for m in re.finditer(r"(M\.R\.\d)\s+(.*?)(?=M\.R\.\d|Self-assessment|$)", text):
        qs.append((m.group(1), re.sub(r"\s+", " ", m.group(2)).strip()))
    m = re.search(r"Rate yourself \(Confident / Developing / Needs practice\) for: (.*?)(?=NOTES|$)", text)
    sa = [re.sub(r"\s+", " ", x).strip(" .") for x in m.group(1).split("\u00b7")] if m else []
    return qs, sa


def reflection_answers():
    text = " ".join(l.strip() for l in pages_of_book()[33].split("\n") if l.strip())
    out = {}
    for m in re.finditer(r"(M\.R\.\d)\s+(.*?)(?=M\.R\.\d|$)", text):
        out[m.group(1)] = re.sub(r"\s+", " ", m.group(2)).strip()
    return out



# Printed lists that a matching task points at once, exactly as the book sets them.
MATCH_LISTS = {
    2: {"section": "Reading: Creative Arts Are Good for Your Brain and Your Soul",
        "note": "A. Match the titles (A to E) to the paragraphs (1 to 5)",
        "opts": [("a", "A. Developing Valuable Collaborative Skills."),
                 ("b", "B. Building Resilience Through Failure."),
                 ("c", "C. The Psychological Benefits of Flow."),
                 ("d", "D. Self-Expression and Cultural Identity."),
                 ("e", "E. Creative Hobbies and Cognitive Growth.")],
        "items": r"^Paragraph \d$"},
}


def card(id_, stem, ans, kind="open", opts=None):
    letter = (ans or "").strip()
    m0 = re.match(r"^([a-zA-Z])\.\s", letter)
    if opts and (re.fullmatch(r"[a-zA-Z]\.?", letter) or m0):
        want = (m0.group(1) if m0 else letter[0]).lower()
        if want not in [l for l, _ in opts]:
            opts = None
    if opts and (re.fullmatch(r"[a-zA-Z]\.?", letter) or m0):
        two = len(opts) <= 2
        ob = "".join('<button class="opt" data-l="%s">%s<span>%s</span></button>'
                     % (l, "" if two else '<span class="ltr">%s</span>' % l,
                        E(re.sub(r"^[A-Za-z]\.\s*", "", t))) for l, t in opts)
        return ('<article class="q" data-id="%s" id="q%s" data-al="%s">'
                '<div class="ins" dir="ltr">%s</div><p class="stem">%s</p>'
                '<div class="opts">%s</div>'
                '<div class="ans" data-panel style="display:none">'
                '<div class="ins">From the book \u00b7 Exam Questions Book answers</div>'
                '<div class="bar" dir="ltr"><span><b>%s</b></span><span class="verdict"></span></div></div></article>'
                % (E(id_), E(id_), (m0.group(1) if m0 else letter[0]).lower(), E(id_), E(stem), ob,
                   E(letter)))
    return ('<article class="q qopen" data-kind="%s" data-id="%s" id="q%s">'
            '<div class="ins" dir="ltr">%s</div><p class="stem">%s</p>'
            '<textarea class="wans" rows="4" placeholder="Write your answer here"></textarea>'
            '<button class="btn-step rev" type="button">Show the book answer</button>'
            '<div class="ans" data-panel style="display:none">'
            '<div class="ins">From the book \u00b7 Exam Questions Book answers</div>'
            '<div class="bar" dir="ltr"><span>%s</span><span class="verdict"></span></div>'
            '<div class="self"><span class="ins">Rate yourself</span>'
            '<button class="btn-step" type="button" data-self="ok">I got it right</button>'
            '<button class="btn-step" type="button" data-self="no">I got it wrong</button></div></div></article>'
            % (kind, E(id_), E(id_), E(id_), E(stem),
               E(ans or "No model answer is printed for this task")))


def head_block(page, name):
    return ('<div class="bpart"><div class="block-h"><span class="ins">Exam Questions Book \u00b7 p%s</span>'
            '<span class="ins" dir="ltr">%s</span></div></div>\n' % (E(page), E(name)))


def overview_block():
    rows = "".join('<tr><td class="vt">%s</td><td>%s</td></tr>' % (E(k), E(v)) for k, v in unit_overview())
    return (head_block(1, "Unit Overview \u00b7 What you will be able to do") +
            '<div class="vtab"><table>%s</table></div>\n' % rows)


def self_assessment(sa):
    rows = []
    for i, item in enumerate(sa):
        rows.append('<div class="sa-row"><div class="sa-t">%s</div><div class="sa-b">'
                    '<button class="btn-step" type="button" data-sa="%d" data-v="confident">Confident</button>'
                    '<button class="btn-step" type="button" data-sa="%d" data-v="developing">Developing</button>'
                    '<button class="btn-step" type="button" data-sa="%d" data-v="practice">Needs practice</button>'
                    '</div></div>' % (E(item), i, i, i))
    return (head_block(24, "Self-assessment") +
            '<div class="ins ar2" dir="ltr" style="margin:2px 0 10px">Rate yourself for each line the book '
            'prints: Confident, Developing or Needs practice.</div>\n'
            '<div class="sawrap">%s</div>\n' % "".join(rows))


SA_JS = r"""
(function(){
var KEY='eng2.v2';
function load(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
function save(o){try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}}
var c=load().sa||{};
[].forEach.call(document.querySelectorAll('[data-sa]'),function(b){
  var i=b.getAttribute('data-sa'),v=b.getAttribute('data-v');
  if(c[i]===v)b.classList.add('on');
  b.addEventListener('click',function(){
    var d=load();d.sa=d.sa||{};
    if(d.sa[i]===v){delete d.sa[i];b.classList.remove('on');save(d);return;}
    d.sa[i]=v;save(d);
    [].forEach.call(document.querySelectorAll('[data-sa="'+i+'"]'),function(x){x.classList.remove('on')});
    b.classList.add('on');
  });
});
})();
"""


def page(qs, unit=1):
    import revbuild as R
    head, body = R.shell("Unit %d exam practice \u00b7 Sparkles English" % unit,
                         "Unit %d \u00b7 Exam practice" % unit, "Exam practice",
                         "From the Exam Questions Book \u00b7 every model answer is the one the book prints", unit)
    parts = [body,
             '<style>.wans{width:100%;box-sizing:border-box;min-height:96px;background:#0F0F0F;color:#EDEDED;'
             'border:1px solid #414141;padding:10px 12px;font:inherit;font-size:15px;line-height:1.55;'
             'resize:vertical;margin:10px 0}'
             '.vtab table{width:100%;border-collapse:collapse;font-size:15px;line-height:1.5}'
             '.vtab td{border-top:1px solid #2A2A2A;padding:8px 10px;vertical-align:top}'
             '.vtab td.vt{font-weight:600;width:32%}'
             '.sa-row{border-top:1px solid #2A2A2A;padding:10px 0}'
             '.sa-t{font-size:15px;line-height:1.5;margin-bottom:8px}'
             '.sa-b{display:flex;gap:8px;flex-wrap:wrap}'
             '#revfin{display:none;margin:14px 0 0}'
             '</style>',
             '<div class="ins ar2" style="margin:2px 0 10px">%d tasks in this unit</div>\n'
             % (len(qs) + (5 if unit == 1 else 0))]
    if unit == 1:
        parts.append(overview_block())
    sec = None
    for it in qs:
        if it["sec"] != sec:
            sec = it["sec"]
            if sec:
                parts.append(head_block(it.get("page", 1), sec))
        ml = MATCH_LISTS.get(unit)
        if ml and re.match(ml["items"], it["stem"].strip()):
            if not it.get("_list_printed"):
                parts.append('<ul class="blist" dir="ltr">%s</ul>'
                             % "".join('<li>%s</li>' % E(t) for _, t in ml["opts"]))
                it["_list_printed"] = True
            it["opts"] = [list(o) for o in ml["opts"]]
        if it["id"] == "M.1.19":
            parts.append('<div class="bpart"><div class="block-h"><span class="ins">Exam Questions Book \u00b7 p5</span>'
                         '<span class="ins" dir="ltr">%s</span></div></div>\n<p class="bp" dir="ltr">%s</p>'
                         % (E(POST_1), E(POST_1_TEXT)))
        parts.append(card(it["id"], it["stem"], it["ans"], opts=it.get("opts")))
    if unit == 1:
        q, sa = reflection()
        ans = reflection_answers()
        parts.append(head_block(25, "Reflection questions"))
        for n, stem in q:
            parts.append(card(n, stem, ans.get(n, "")))
        if sa:
            parts.append(self_assessment(sa))
    parts.append('<div class="sfin"><span class="gr" id="revgr"></span>'
                 '<button class="sdone" id="revdone" type="button">Finish section</button>'
                 '<div id="revfin"><div class="ins">Your answers are saved on this device \u00b7 the book\u2019s '
                 'answers are shown after you write</div>'
                 '<a class="btn" href="../unit%d.html">Back to unit %d</a>'
                 '<a class="btn" href="unit%d-assessments.html">Open the assessments</a></div></div>'
                 % (unit, unit, unit))
    parts.append('</div>\n<script>%s</script>\n<script>%s</script>\n</body></html>' % (R.JS, SA_JS))
    os.makedirs(os.path.join(OUT, "exam"), exist_ok=True)
    open(os.path.join(OUT, "exam", "unit%d.html" % unit), "w", encoding="utf-8").write(head + '<div id="rev">' + "\n".join(parts))


def cards():
    f = os.path.join(OUT, "unit1.html")
    s = open(f, encoding="utf-8").read()
    if 'href="exam/unit1.html"' in s:
        return True
    card = ('<div class="kcard"><div class="kh"><div class="kt">Unit 1 \u00b7 Exam practice</div>'
            '<div class="kp">%d tasks</div></div>'
            '<div class="ke" dir="ltr">Exam Questions Book \u00b7 Unit overview, lessons 1 to 4</div>'
            '<div class="ka">Every task with the book\u2019s model answer \u00b7 written answers keep your text</div>'
            '<a class="btn" href="exam/unit1.html">Open exam practice</a></div>\n')
    i = s.find('Unit 1 \u00b7 Revision test')
    i = s.rfind('<div class="kcard">', 0, i) if i > 0 else -1
    if i < 0:
        return False
    s = s[:i] + card % len(parse()) + s[i:]
    if 'href="exam/unit1-assessments.html"' not in s:
        import json as _j
        _d = _j.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assess1.json"), encoding="utf-8"))
        _n = sum(len(b["items"]) for b in _d["blocks"])
        acard = ('<div class="kcard"><div class="kh"><div class="kt">Unit 1 \u00b7 Assessments</div>'
                 '<div class="kp">%d items</div></div>'
                 '<div class="ke" dir="ltr">Exam Questions Book \u00b7 Class Performance, Home and Weekly Assessment</div>'
                 '<div class="ka">Every answer is the one the book shades in its own answer section</div>'
                 '<a class="btn" href="exam/unit1-assessments.html">Open the assessments</a></div>\n') % _n
        j = s.find('Unit 1 \u00b7 Exam practice')
        j = s.rfind('<div class="kcard">', 0, j) if j > 0 else -1
        if j >= 0:
            s = s[:j] + acard + s[j:]
    open(f, "w", encoding="utf-8").write(s)
    return True


def build_unit(unit):
    """Units 2 to 5, read straight off the printed pages (see unitparse)."""
    import unitparse as U
    qs = U.items(unit)
    ans = U.answers(unit)
    for q in qs:
        q["ans"] = ans.get(q["id"], "")
    page(qs, unit)
    return len(qs), sum(1 for q in qs if q["ans"])


if __name__ == "__main__":
    qs = parse()
    page(qs)
    print("exam unit1: %d tasks, %d with a printed model answer" % (len(qs), sum(1 for q in qs if q["ans"])))
    print("card:", cards())
    for _u in (2, 3, 4, 5):
        _n, _a = build_unit(_u)
        print("exam unit%d: %d tasks, %d with a printed model answer" % (_u, _n, _a))
