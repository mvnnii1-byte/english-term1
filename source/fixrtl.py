# -*- coding: utf-8 -*-
"""Scrambled RTL/LTR runs and flattened tables, put back the way the book prints them.

Each case below was read off the rendered book page, never guessed:
  l1/grammar    p24   the Arabic note lost its tail; a reversed duplicate line followed it
  l4/grammar    p100  the ten if-alternatives table came out as two run-together paragraphs
  l16/grammar   p319  the uses note kept a reversed ")4( )3(" row inside the table
  l19/skills    p379  the sentence-adverbs note came out reversed
  l20/grammar   p393  a note fragment was glued into the Example cell
  l3 listening/reading  p64  "Three perspectives at a glance" collapsed into one paragraph
"""
import os
import re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
LOG = []


def rd(p):
    fp = os.path.join(OUT, p)
    if not os.path.exists(fp):     # a page this build no longer produces
        return ""
    with open(fp, encoding="utf-8") as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(OUT, p), "w", encoding="utf-8") as f:
        f.write(s)


def sub(p, old, new, label, regex=False):
    s = rd(p)
    if not s:
        return
    if new and new in s:
        return
    if regex:
        s2, n = re.subn(old, new, s, count=1, flags=re.S)
    else:
        n = 1 if old in s else 0
        s2 = s.replace(old, new, 1)
    if n != 1:
        LOG.append("MISS " + label)
        return
    wr(p, s2)
    LOG.append("ok   " + label)


# ---- l1/grammar: finish the note, drop the reversed duplicate line
L1_JUNK = '<p class="bp">all / everything / the only / that . )the thing that =( what :</p>'
L1_TAIL = ('all / everything / the only</p>')
L1_NEW = ('all / everything / the only<span class="ar" dir="rtl"> / superlative، '
          'ولا نحذف الضمير إذا كان فاعلًا. ولا نكرر الضمير العائد داخل الجملة.</span></p>')
sub("l1/grammar.html", L1_JUNK, "", "l1 reversed line removed")
sub("l1/grammar.html", L1_TAIL, L1_NEW, "l1 note completed")

# ---- l16/grammar: the reversed row and the stray bracket
sub("l16/grammar.html", '<tr><td data-l="Use">)4( )3(</td><td data-l="Example">)2( )1( :</td></tr>', "",
    "l16 reversed row removed")
sub("l16/grammar.html", '<span class="ar" dir="rtl">الاستخدامات: (</span>1)',
    '<span class="ar" dir="rtl">الاستخدامات:</span> 1)', "l16 note header")

# ---- l19/skills: the note, in Arabic, as printed
L19_OLD = '<p class="bp">Fortunately, : )Sentence adverbs( .</p>'
L19_NEW = ('<p class="bp arp"><span class="ar" dir="rtl">ظروف الجملة</span> (Sentence adverbs) '
           '<span class="ar" dir="rtl">تُعبّر عن رأي الكاتب في الجملة كلها، وتأتي غالبًا في أولها '
           'ويليها فاصلة، مثل:</span> Fortunately, Clearly, Undoubtedly, Arguably.</p>')
sub("l19/skills.html", L19_OLD, L19_NEW, "l19 sentence adverbs note")
sub("l19/skills.html", '<p class="bp">Clearly, Undoubtedly, Arguably ✗ He is always late.</p>',
    '<p class="bp">✗ He is always late.</p>', "l19 duplicated tail words")

# ---- l20/grammar: the cell keeps only what the book prints
sub("l20/grammar.html",
    '<td data-l="Example">She promised to help. : .)She said the Earth is round(</td>',
    '<td data-l="Example">She promised to help.</td>', "l20 example cell")

# ---- l4/grammar: the ten if-alternatives, back as a table
L4_ROWS = [
    ("1. provided / providing (that), on condition (that), as long as", "Only if (on the condition that)",
     "You may use my laptop provided that you return it before evening."),
    ("2. unless + positive verb", "if ... not",
     "You won't pass the test unless you revise regularly. = ... if you don't revise regularly."),
    ("3. in case of / in the event of + noun", "if there is ...",
     "Keep this number nearby in case of an emergency. = ... if there is an emergency."),
    ("4. without + V-ing / noun", "if ... not (second and third type)",
     "Without his encouragement, I wouldn't have completed the race."),
    ("5. but for + noun", "if ... not (third type)",
     "But for the doctor's quick action, the patient would have died. = If the doctor hadn't acted quickly, ..."),
    ("6. in case + clause", "to avoid a problem (different meaning from if)",
     "Save a copy of the file in case the computer crashes. (We cannot replace it with if.)"),
    ("7. Should + subject + infinitive", "first conditional, formal",
     "Should the weather improve, we will continue the trip."),
    ("8. Were + subject + noun / adjective / to-infinitive", "second conditional, formal",
     "Were I sick, I'd consult a doctor. / Were the company to reduce prices, sales would increase."),
    ("9. Had + subject + past participle (negative: Had + subject + not)", "third conditional, formal",
     "Had they informed us earlier, we would have attended the ceremony."),
    ("10. Suppose / Supposing / Imagine (that) + clause, question",
     "an imaginary situation; the result is often a question",
     "Imagine that you won a million pounds, what would you spend it on?"),
]
L4_TABLE = ('<table class="gtbl"><thead><tr><th>Structure</th><th>Meaning</th><th>Example</th></tr></thead>'
            '<tbody>' + "".join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in L4_ROWS) +
            '</tbody></table>')
sub("l4/grammar.html",
    '<table class="gtbl"><thead><tr><th>Structure</th><th>Meaning</th><th>Example</th></tr></thead><tbody></tbody></table>',
    L4_TABLE, "l4 table filled")
sub("l4/grammar.html", r'<p class="bp">1\. provided / providing.*?</p>', "", "l4 flattened rows 1-7 removed", True)
sub("l4/grammar.html", r'<p class="bp">8\. Were \+ subject.*?</p>', "", "l4 flattened rows 8-10 removed", True)

# ---- l3: the three perspectives table
L3_TABLE = ('<p class="bp">Three perspectives at a glance</p>'
            '<div class="gtblwrap" dir="ltr"><table class="gtbl"><tbody>'
            '<tr><td>1. Personal responsibility</td><td>agency + internal locus of control + self-efficacy. '
            'Benefit: confidence, resilience, purpose.</td></tr>'
            '<tr><td>2. Social and environmental influences</td><td>where we grow up, family money, culture; '
            'structural barriers (no parks, limited income); advertising pressure on teenagers.</td></tr>'
            '<tr><td>3. Shared responsibility</td><td>governments, schools, families and communities; policies '
            '(sugar taxes, advertising limits near schools, campaigns); the nudge.</td></tr>'
            '</tbody></table></div>')
for page in ("l3/listening.html", "l3/reading.html"):
    sub(page, r'<p class="bp">Three perspectives at a glance.*?</p>', L3_TABLE, page + " perspectives table", True)

print("\n".join(LOG))
