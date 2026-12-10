# -*- coding: utf-8 -*-
"""Ministry pages 17, 18 and 24: the L1 media-analysis work and the L2 vocabulary match."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

CSS = (".mb{width:100%;border-collapse:collapse;margin:10px 0;font-size:13px;direction:ltr;text-align:left}"
       ".mb th,.mb td{border:1px solid #2A2A2A;padding:7px 9px;vertical-align:top}"
       ".mb th{background:#141414;font-weight:600}"
       ".mbl{margin:8px 0;font-size:14px;line-height:1.6;direction:ltr;text-align:left}")

def table(headers, rows):
    return ('<table class="mb"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>'
            % ("".join("<th>%s</th>" % h for h in headers),
               "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)))

def p(*lines):
    return "".join('<p class="bp">%s</p>' % l for l in lines)

def part(title, ref, inner):
    return ('<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">%s</span>'
            '<span class="ins">%s</span></div>%s</div>' % (title, ref, inner))

def open_item(qid, stem, rows=3):
    return ('<article class="q qopen" data-kind="open" data-id="%s" id="q%s">'
            '<p class="stem">%s</p>'
            '<textarea class="wans" rows="%d" placeholder="Write your answer here"></textarea>'
            '<button class="btn-step rev" type="button">Show the book answer</button>'
            '<div class="ans" data-panel style="display:none"><div class="ins">From the book · Ministry Book answers</div>'
            '<div class="bar" dir="ltr"><span>The book prints no model answer for this task.</span>'
            '<span class="verdict"></span></div></div></article>' % (qid, qid, stem, rows))

BIAS = [["Everyone knows exercise is essential.", "Many studies suggest that regular exercise play an important role in maintaining health."],
        ["Social media makes all teenagers aggressive.", "Some research implies that certain types of social media content could influence aggressive behavior."],
        ["Social media destroys teenagers' confidence.", "Research indicates that excessive social media use may negatively affect some teenagers' self-esteem."],
        ["All teenagers believe everything they read online.", "Some teenagers might accept online information without critical evaluation."],
        ["Social media is completely dangerous and should be banned for teenagers.", "Social media presents certain risks that may warrant guidelines for teenagers."]]

BLOCKS = {
 "l1/reading.html": [
   part("Language in Context : Media Analysis", "Ministry Book · p17",
        table(["Original (Biased)", "Revised (Neutral + Hedging)"], BIAS)
        + p("<b>Interactive Exercise : Rewrite the Bias</b>",
            "<b>A. Rewrite these biased sentences using neutral and hedging language</b>")
        + open_item("mb1.17a1", "1. \u201cSocial media completely controls the way young people think.\u201d")
        + open_item("mb1.17a2", "2. \u201cTeenagers waste all their time on social media.\u201d")
        + open_item("mb1.17a3", "3. \u201cSocial media is the worst thing that ever happened to young people.\u201d")
        + p("<b>B. Find ONE example of a rhetorical question and ONE example of an intensifier in the social media post.</b>")
        + table(["Type", "Example from the audio", "Effect on the Listener"],
                [["Rhetorical question", "", ""], ["Intensifier", "", ""]])),
   part("Media Analysis: Key Concepts", "Ministry Book · p18",
        p("<b>Social Media Post for Analysis</b>",
            "\u201cI woke up at 5 am, went on a 10-km run, prepared an amazing green smoothie, and still had time for a full skincare routine. If you\u2019re not living like this, you may feel less successful than others. Every successful person I know starts the day with intense exercise and a perfectly balanced diet. There are NO excuses. Health is a choice, always.\u201d")
        + table(["Word / Expression", "Definition / Use in Context"],
                [["highlight-reel effect", "the tendency to post only the best moments online, creating a false image of reality"],
                 ["social comparison", "evaluating yourself by comparing yourself to others"],
                 ["evaluative adjective", "an adjective that expresses a judgement or opinion (e.g. amazing, toxic, unrealistic)"]])
        + p("<b>Comprehension Check</b> — Answer the following questions.")
        + open_item("mb1.18q1", "1. Analyze — Why are teenagers more affected by social media than others?")
        + open_item("mb1.18q2", "2. Analyze — Why is social comparison considered dangerous?")),
 ],
 "l2/vocab.html": [
   part("Vocabulary", "Ministry Book · p24",
        p("<b>1. Match the following words with their meanings.</b>")
        + table(["Words", "Meanings"],
                [["1. well-being", "a. involving little physical movement"],
                 ["2. sedentary", "b. paying careful attention to the present moment"],
                 ["3. mindfulness", "c. a state of being comfortable, healthy, and happy"],
                 ["4. nutritionist", "d. any food that has been changed from its natural state often by adding sugar, salt or chemicals to make it last longer"],
                 ["5. underestimated", "e. a health expert who gives advice on what to eat to stay healthy"],
                 ["6. measurable", "f. not valued enough"],
                 ["7. processed food", "g. noticeable or able to be tracked, counted, or seen"]])
        + p("<b>The book\u2019s answers:</b> 1 well-being = c \u00b7 2 sedentary = a \u00b7 3 mindfulness = b \u00b7 4 nutritionist = e \u00b7 5 underestimated = f \u00b7 6 measurable = g \u00b7 7 processed food = d")
        + p("<b>2. Write TWO sentences using the vocabulary in bold that you identified in the text.</b>")
        + '<textarea class="wans" rows="4" placeholder="Write your two sentences here"></textarea>'),
 ],
}

for rel, parts in BLOCKS.items():
    f = os.path.join(OUT, rel)
    s = open(f, encoding="utf-8").read()
    anchor = '<div class="nextbar">'
    if anchor not in s:
        print("ministryblocks2: no anchor on", rel); continue
    added = 0
    for html in parts:
        h = html[html.find('<span class="ins" dir="ltr">'):html.find('</span><span class="ins">')]
        if h and h in s:
            continue
        s = s.replace(anchor, html + anchor, 1)
        added += 1
    if added:
        if ".mb{" not in s:
            s = s.replace("</style>", CSS + "</style>", 1)
        open(f, "w", encoding="utf-8").write(s)
        print("ministryblocks2: %s -> %d blocks" % (rel, added))
