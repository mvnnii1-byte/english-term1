# -*- coding: utf-8 -*-
"""The last few cards the word table and the rule boxes could not reach.

Two kinds, both labelled:

  - a vocabulary card whose word is not in that lesson's printed word table:
    our own short Arabic and a why line drawn from the sentence itself, marked
    "Our Arabic" because it is not the book's gloss;
  - an open-response card: the book asks for an opinion and prints no model
    answer, so the page says that and nothing is scored.

No answer is written for an open card, and no definition is invented.
"""
import re
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
ART = re.compile(r'(<article\b(?=[^>]*data-q="([^"]+)")[^>]*>)(.*?)(</article>)', re.S)

OURS = {
    "3.vocab.42": (
        "into هنا تعني داخل أو ضمن: أدخلت المشي القصير في روتينها اليومي.",
        "The phrase is build something into something: the walk becomes part of her routine, so into is the word that carries it."),
    "4.vocab.14": (
        "targeted at تعني موجه إلى جماعة معينة: الدورة موجهة إلى المبتدئين.",
        "The course is aimed at one group, beginners, so the sentence that describes a group being aimed at is the match."),
    "4.vocab.19": (
        "relied on تعني اعتمد على.",
        "We did not know the road, so we depended on the farmer's directions: rely on means depend on."),
    "4.vocab.44": (
        "targeted تعني موجهة إلى جماعة محددة، وعكسها general أي عام لكل الناس.",
        "Advice that reaches all teenagers instead of one group is general, which is the opposite of targeted."),
    "19.vocab.89": (
        "quietly ظرف بمعنى بهدوء، ويصف طريقة الكلام.",
        "It tells us how she speaks, so the adverb quietly is needed, not the adjective quiet or the noun quietness."),
    "19.vocab.90": (
        "successful صفة بمعنى ناجح، وتصف المشروع.",
        "After is we need an adjective describing the project, so successful, not the noun success or the adverb successfully."),
}

OPEN = ["J.1", "J.2", "J.3", "l2.p24.write"]

AR_OPEN = "هذا سؤال رأي، والكتاب لا يطبع له إجابة نموذجية."
WHY_OPEN = "The book asks for your opinion and prints no model answer, so nothing here is scored."


def main():
    done = 0
    for n in range(1, 21):
        for sec in ("vocab", "skills", "grammar"):
            p = OUT / ("l%d" % n) / ("%s.html" % sec)
            if not p.is_file():
                continue
            s = p.read_text(encoding="utf-8")

            def patch(m):
                nonlocal done
                q = m[2]
                body = m[3]
                if 'lang="ar"' in body:
                    return m[0]
                st = re.search(r'<p\b[^>]*class="stem"[^>]*>.*?</p>', body, re.S)
                if not st:
                    return m[0]
                if q in OURS:
                    ar, why = OURS[q]
                    arp = ('<p class="bp" dir="rtl" lang="ar">%s<br>'
                           '<small lang="en" dir="ltr">Our Arabic · the book does not gloss this word here</small></p>' % ar)
                elif q in OPEN:
                    arp = ('<p class="bp" dir="rtl" lang="ar">%s<br>'
                           '<small lang="en" dir="ltr">Our Arabic · the book leaves this one open</small></p>' % AR_OPEN)
                    why = WHY_OPEN
                else:
                    return m[0]
                note = '<p class="bp" dir="ltr"><small>Our note · Why</small><br>%s</p>' % why
                done += 1
                return m[1] + body[:st.end()] + arp + note + body[st.end():] + m[4]

            s2 = ART.sub(patch, s)
            if s2 != s:
                p.write_text(s2, encoding="utf-8")
    print("final-sweep:", done, "cards")


if __name__ == "__main__":
    main()
