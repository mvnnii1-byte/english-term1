# -*- coding: utf-8 -*-
"""Ministry book presentation and writing blocks, with their own checklists.

Text is taken from the printed pages the user sent (p26, p46, p93, p116): the
tasks are the book's own wording, and every checklist line is a printed line.
"""
import os, re

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")

CSS = (".chk{margin:14px 0;border:1px solid #2A2A2A;border-radius:10px;overflow:hidden}"
       ".chk-h{display:flex;justify-content:space-between;gap:8px;padding:10px 12px;border-bottom:1px solid #2A2A2A;font-size:13px}"
       ".chk-t{font-weight:600;direction:ltr;text-align:left}"
       ".chk-n{color:#8A8A8A;white-space:nowrap}"
       ".chkrow{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border-bottom:1px solid #1E1E1E;font-size:14px;line-height:1.5;direction:ltr;text-align:left}"
       ".chkrow:last-child{border-bottom:0}"
       ".chkrow input{width:18px;height:18px;margin:2px 0 0;flex:0 0 auto;accent-color:#E2E2E2}"
       ".chkq{flex:1 1 auto}"
       ".chkh{color:#8A8A8A;font-size:12px;flex:1 1 45%;text-align:right}"
       ".chkrow.done .chkq{color:#8A8A8A;text-decoration:line-through}"
       ".tbl{width:100%;border-collapse:collapse;margin:10px 0;font-size:13px;direction:ltr;text-align:left}"
       ".tbl th,.tbl td{border:1px solid #2A2A2A;padding:7px 9px;vertical-align:top}"
       ".tbl th{background:#141414;font-weight:600}"
       ".ynrow{padding:10px 12px;border-bottom:1px solid #1E1E1E}"
       ".ynq{font-size:14px;line-height:1.45;direction:ltr;text-align:left}"
       ".ynb{display:flex;gap:6px;margin-top:8px}"
       ".ynb button{min-width:56px;padding:7px 10px;border:1px solid #3A3A3A;background:#0B0B0B;color:#E2E2E2;border-radius:8px;font-size:13px}"
       ".ynb button.on{background:#E2E2E2;color:#0B0B0B;border-color:#E2E2E2}"
       ".ync{margin-top:8px}"
       ".ync input{width:100%;box-sizing:border-box;padding:9px;background:#0B0B0B;border:1px solid #2A2A2A;color:#E2E2E2;border-radius:8px;font-size:14px}")

def ticks(key, title, items):
    rows = "".join('<label class="chkrow"><input type="checkbox" data-k="%s.%d"><span class="chkq">%s</span>'
                   '<span class="chkh"></span></label>' % (key, i + 1, t) for i, t in enumerate(items))
    return ('<div class="chk" data-chk="%s"><div class="chk-h"><span class="chk-t">%s</span>'
            '<span class="chk-n" data-n>0 of %d</span></div>%s</div>' % (key, title, len(items), rows))

def yesno(key, items):
    rows = "".join('<div class="ynrow" data-k="%s.%d"><div class="ynq">%s</div>'
                   '<div class="ynb"><button type="button" data-v="y">Yes</button>'
                   '<button type="button" data-v="n">No</button></div>'
                   '<div class="ync"><input type="text" placeholder="Your comment"></div></div>'
                   % (key, i + 1, q) for i, q in enumerate(items))
    return ('<div class="chk"><div class="chk-h"><span class="chk-t">Peer Assessment Checklist</span>'
            '<span class="chk-n">Yes / No</span></div>%s</div>' % rows)

def table(headers, rows):
    h = "".join("<th>%s</th>" % x for x in headers)
    b = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return '<table class="tbl"><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (h, b)

def part(title, ref, inner):
    return ('<div class="bpart"><div class="block-h"><span class="ins" dir="ltr">%s</span>'
            '<span class="ins">%s</span></div>%s</div>' % (title, ref, inner))

def p(*lines):
    return "".join('<p class="bp">%s</p>' % l for l in lines)

BLOCKS = {
 "l1/skills.html": [
   part("Presentation Task", "Ministry Book · p26",
        p("After discussing your ideas with your classmates, create a 2-3-minute individual presentation.",
          "Choose ONE habit:", "Explain:",
          "- Why it is important for well-being.",
          "- How it affects individuals and society and how it is linked to their well-being.",
          "- Include a counterargument.",
          "- Conclude with a clear judgment.")),
   part("Presentation Task Checklist", "Ministry Book · p26",
        p("After your presentation, evaluate yourself:")
        + ticks("l1.skills.m26", "Presentation Task Checklist",
                ["I speak clearly and loudly.", "I look at my audience.",
                 "I give relevant ideas and examples.", "I use appropriate vocabulary.",
                 "I speak in full sentences.", "I give reasons for my opinions."])),
 ],
 "l2/skills.html": [
   part("Presentation Task", "Ministry Book · p46",
        p("Give a short individual presentation on ONE of the topics below.")
        + table(["Role", "Audience", "Purpose"],
                [["an informed student presenting to your class",
                  "classmates who will assess your presentation using the shared rubric",
                  "To persuade with a clear structure : Opening → main idea → conclusion"]])
        + p("<b>Topic A:</b> How does screen time affect teenagers' mental health? Use evidence from the reading. Present at least TWO effects and explain them clearly.",
            "<b>Topic B:</b> Do the benefits of gaming outweigh the risks for young people today? Present both sides of the argument and give your own opinion with a reason.",
            "<b>Topic C:</b> What is the best way for Egyptian teenagers to balance screen time with offline activities? Refer to the audio and use examples from your own daily life or Egyptian culture.")),
   part("Peer Assessment Checklist", "Ministry Book · p46",
        p("As your partner speaks, write Yes or No and write a short comment.")
        + yesno("l2.skills.m46",
                ["Did the speaker introduce the topic clearly?",
                 "Did the speaker support their points with evidence from the audio?",
                 "Did the speaker express a personal opinion with a reason?",
                 "Did the speaker use linking words (firstly, however, in conclusion...)?",
                 "Were the speaker's voice and pronunciation easy to understand?"])),
 ],
 "l11/skills.html": [
   part("Presentation Task", "Ministry Book · p93",
        p("As a young fact-checker for your school media club page, prepare a presentation to help students identify unreliable historical information on social media.",
          "Evaluate ONE example of a viral post about this topic using the reliability table above.",
          "Elaborate : how social media can be misleading. Then give your conclusion on how to protect historical accuracy online.")),
   part("Presentation Checklist", "Ministry Book · p93",
        ticks("l11.skills.m93", "Presentation Checklist",
              ["I introduce the topic clearly.",
               "I state the purpose of my presentation precisely.",
               "I describe the historical site/discovery with accurate details and significance.",
               "I use prepositional phrases of place and time correctly.",
               "I analyze how the topic is presented on social media (accurate / misleading).",
               "I give a relevant example of a viral post and evaluate its reliability.",
               "I conclude with a clear opinion on how to protect historical accuracy online."])),
 ],
 "l14/skills.html": [
   part("Writing — Opinion Article", "Ministry Book · p116",
        p("<b>How to structure an opinion article:</b>")
        + table(["Section", "What to include"],
                [["1. Headline", "a short, catchy title that shows your opinion"],
                 ["2. Introduction", "give the topic and state your main opinion clearly"],
                 ["3. Body paragraph 1", "first reason + example or evidence"],
                 ["4. Body paragraph 2", "second reason + example or evidence"],
                 ["5. Concession", "mention one point from the other side"],
                 ["6. Conclusion", "restate your opinion and end with a strong final sentence"]])
        + p("<b>Writing Guide: Opinion Article</b> — An opinion article gives your view on a topic and supports it with reasons.",
            "<b>Reflection</b> — When you write an opinion article, turn your insight into an intervention: don't just observe the world, but use your analysis to pinpoint a specific problem and then provide a clear, actionable path forward. Diagnose the issue, then prescribe the cure.",
            "<b>Writing Task</b> — Write an opinion article of (150-180) words for your school magazine on this topic: \u201cBrand culture has more negative effects than positive effects on young people today\u201d.")),
   part("Writing Checklist", "Ministry Book · p116",
        ticks("l14.skills.m116", "Writing Checklist",
              ["I write a short, catchy title that shows my opinion.",
               "I state my main opinion in the introduction.",
               "I support it with an example or evidence.",
               "I give a second reason with an example.",
               "I mention one point from the other side.",
               "I restate my opinion."])),
 ],
}

for rel, parts in BLOCKS.items():
    f = os.path.join(OUT, rel)
    s = open(f, encoding="utf-8").read()
    key = rel.split("/")[0]
    if 'data-chk="%s.skills.m' % key in s:
        print("ministryblocks: %s already has its ministry blocks" % rel); continue
    anchor = '<div class="nextbar">'
    if anchor not in s:
        print("ministryblocks: no anchor on", rel); continue
    html = "".join(parts)
    s = s.replace(anchor, html + anchor, 1)
    if ".chkrow{" not in s:
        s = s.replace("</style>", CSS + "</style>", 1)
    open(f, "w", encoding="utf-8").write(s)
    print("ministryblocks: %s -> %d blocks" % (rel, len(parts)))
