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

def reflection(key, rows):
    body = "".join('<tr><td>%s</td><td><input type="text" data-rk="%s.%d" placeholder="Your reflection"></td></tr>'
                   % (q, key, i + 1) for i, q in enumerate(rows))
    return ('<table class="tbl refl"><thead><tr><th>Questions</th><th>Your Reflection</th></tr></thead>'
            '<tbody>%s</tbody></table>' % body)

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

BLOCKS["l15/skills.html"] = [
   part("Digital Consumption Around the World", "Ministry Book · p120",
        table(["Country", "Digital Consumption", "What I can learn"],
              [["Egypt", "High social media use; WhatsApp, Instagram, TikTok popular", "Digital literacy education"],
               ["USA", "High screen time; growing concern about mental health", "Regulation and awareness"],
               ["China", "Strict app regulations; limits on gaming time for minors", "Government regulation"],
               ["South Korea", "Very high screen time; government programs for digital balance", "Balance programs"]])
        + p("<b>Compare and Contrast:</b>",
            "1. How does digital consumption differ between Egypt and other countries?",
            "2. What can Egypt learn from countries with healthier digital habits?",
            "3. What unique challenges does Egypt face regarding digital consumption?")),
   part("Speaking — Debate Discussion", "Ministry Book · p120",
        p("<b>Motion:</b> \u201cSocial media platforms do more harm than good for teenagers.\u201d",
            "The class is divided into two teams: For (agree) and Against (disagree). Each speaker has (2-3) minutes. After all speeches, the class votes on who argued most convincingly.")
        + table(["Team FOR — Argue that social media harms teenagers.", "Team AGAINST — Argue that social media benefits teenagers."],
                [["Apps use infinite scroll and autoplay to trap users online.<br>Notifications damage concentration during studying. By 17, teenagers have spent more time on social media than in school. Platforms profit from teenagers' attention without their knowledge.",
                  "Social media helps people stay connected globally.<br>It gives students access to information and educational content. It supports creativity and self-expression for young people. Being aware of how platforms work puts users in control."]])),
   part("Oral Review Presentation", "Ministry Book · p121",
        p("<b>Task:</b> Prepare and deliver a 2-minute spoken review of a digital platform or app of your choice. To succeed, follow these steps:",
            "1. Choose your topic: Select a digital platform or app that you know well and have a clear opinion about.",
            "2. Identify your audience: Consider who you are speaking to (e.g. classmates, potential users).",
            "3. Plan your structure: Your review must follow the same four-part structure as the written review.",
            "4. Prepare your notes: You may use brief notes (maximum 5).",
            "5. Practice: Do not read from a full script. Speak naturally to engage your audience.")),
   part("Writing — Structure of a Review", "Ministry Book · p121",
        p("A well-written review follows a clear four-part structure. Each paragraph has a specific purpose.")
        + table(["Part", "Purpose", "What to Include"],
                [["Paragraph 1", "Introduction", "Name the subject of the review. Give essential background information. State your overall impression in one sentence."],
                 ["Paragraph 2", "Positives", "Describe the strengths of the subject. Use specific examples or evidence. Explain why each point is positive."],
                 ["Paragraph 3", "Negatives", "Discuss the weaknesses or limitations fairly. Avoid being overly tough. Use a balanced, simple and professional tone."],
                 ["Paragraph 4", "Conclusion", "Summarize your overall judgement. State who you would recommend it to, and why. End with a memorable final sentence."]])
        + p("A review is a critical evaluation of a subject \u2013 such as a book, product, service, performance, or piece of writing. Its primary purpose is to provide an informed opinion that helps others decide whether they should engage with that subject or avoid it.")),
   part("Useful Phrases", "Ministry Book · p122",
        table(["\u201cFor\u201d phrases", "\u201cAgainst\u201d phrases"],
              [["- ... is a [type] designed for ...<br>- At first glance, ... appears to ...<br>- One of its greatest strengths is ...<br>- What makes it particularly impressive is ...<br>- Research has shown that ...",
                "- It is worth noting that ...<br>- However, it is not without its flaws.<br>- On the other hand, ...<br>- A significant drawback is that ..."]])),
   part("Writing Task", "Ministry Book · p122",
        p("Write a review of (150-180) words about \u201ca social media app or digital platform of your choice\u201d. Your review should discuss both its benefits and its drawbacks, and end with a clear recommendation.")),
   part("Review Checklist", "Ministry Book · p122",
        ticks("l15.skills.m122", "Review Checklist",
              ["My review has four clear paragraphs.",
               "My introduction names the purpose and gives an overall impression.",
               "I use at least two useful phrases from the phrase bank.",
               "My conclusion includes a specific recommendation and a target audience.",
               "I check spelling, punctuation, and grammar."])),
]


BLOCKS["l1/reading.html"] = [
   part("Inquiry Question", "Ministry Book · p14",
        p("What does it mean to live well in a complex world?",
          "Look at the diagram and answer.",
          "<b>Living well</b> — the four elements of the diagram: maintaining physical well-being · developing responsible habits · social connection · coping positively with stress.",
          "<b>Explain</b> — What message does the diagram give about balance?",
          "<b>Analyze</b> — Which element in the diagram do you think has the greatest impact on overall well-being?",
          "<b>Evaluate</b> — How far do you agree that all the elements in the diagram are equally important?",
          "Look at the picture and discuss the question.",
          "<b>What does having a healthy lifestyle look like?</b>")),
]
BLOCKS["l1/skills.html"].extend([
   part("Speaking — Discussion Questions in groups", "Ministry Book · p20",
        p("<b>Analyze</b> — How does the writer\\u2019s purpose affect the language choices they make?",
          "<b>Analyze</b> — Can the same information be presented differently depending on the audience? Give an example.",
          "<b>Evaluation</b> — To what extent does social media create unrealistic expectations about lifestyle and identity? Justify your position with reasons and examples from your own observations.")),
   part("Self-Reflection", "Ministry Book · p20",
        reflection("l1.skills.m20",
                   ["What new vocabulary did you learn in this section?",
                    "Which skill (identifying bias, analyzing language, evaluating arguments) do you feel most confident in?",
                    "Which skill do you need more practice with?",
                    "How can you apply what you\\u2019ve learned about media literacy to your daily life?",
                    "What questions do you still have about social media and self-image?",
                    "How would you know you have improved your media literacy skills?"])),
])
BLOCKS["l3/reading.html"] = [
   part("Section B 1.3 — Whose Responsibility Is It?", "Ministry Book · p28",
        p("Who is responsible for the way we live?",
          "People have different opinions about who is responsible for a person\\u2019s lifestyle and well-being. Some believe that individuals should make their own healthy choices and take control of their habits. Others argue that family, society, money, and social media strongly influence people\\u2019s decisions. The article explores different perspectives on responsibility, well-being, and the factors that shape human behavior and identity.")
        + table(["Personal Choices", "Family & Upbringing", "Society & Media"],
                [["diet, exercise, sleep, habits", "values, routines, role models", "advertising, culture, peer pressure"]])
        + p("<b>Inquiry Question:</b> What factors might affect a person\\u2019s ability to live a healthy life?",
            "<b>Discussion in pairs</b>",
            "<b>Explain</b> — What does \\u201ctaking responsibility for your life\\u201d mean to you?",
            "<b>Analyze</b> — Look at the table above. Which factor do you think has the greatest influence over how we live?",
            "<b>Evaluate</b> — How far do personal choices shape human behavior and identity?")),
   part("Brainstorming", "Ministry Book · p28 (printed in the margin)",
        p("<b>Brainstorm : Responsibility</b>",
          "1. In 2 minutes, write as many words or short ideas as possible about \\u201cresponsibility\\u201d.",
          "2. Group your ideas in categories (e.g. personal, school ...).",
          "3. Share with a partner and explain one idea.")),
]
BLOCKS["l3/skills.html"] = [
   part("Speaking — Small-Group Discussion", "Ministry Book · p32",
        p("To what extent is it fair to hold individuals responsible for their own poor health choices? Consider factors such as access to resources, education, and social influence. Take a position, explain your reasoning, and support your view with examples.")),
   part("Presentation Task", "Ministry Book · p32",
        p("Choose ONE perspective on responsibility and create an individual presentation :",
          "Explain whether you agree that this perspective best explains responsibility for health using (a claim + reason + evidence).",
          "Include an opposing view and explain how the debate relates to personal or social identity.")),
   part("Writing Task", "Ministry Book · p32",
        p("To what extent is personal responsibility important in maintaining a healthy lifestyle?",
          "Write an analytical paragraph of (150-180) words. Use ideas from the text to support your answer using:",
          "I believe that ...... . \\u00b7 The text shows that ...... . \\u00b7 Therefore, ...... . \\u00b7 It\\u2019s suggested that ...... . \\u00b7 This is because ...... . \\u00b7 However, ...... . \\u00b7 It\\u2019s argued that ...... .")
        + '<textarea class="wans" rows="6" placeholder="Write your paragraph here"></textarea>'),
]
BLOCKS["l4/grammar.html"] = [
   part("Grammar in Context", "Ministry Book · p35",
        p("<b>A. Complete the sentences with \\u201cif\\u201d conditionals.</b>",
          "1. If teenagers exercise regularly, they ............ .",
          "2. If schools had offered health support earlier, fewer students ............ stress.",
          "3. If social media were less popular, teenagers ............ less pressure.")),
   part("Write THREE sentences", "Ministry Book · p35",
        p("<b>B. Write THREE sentences about mental health in school life. Use conditional forms.</b>")
        + '<textarea class="wans" rows="6" placeholder="Write your three sentences here"></textarea>'),
]

for rel, parts in BLOCKS.items():
    f = os.path.join(OUT, rel)
    s = open(f, encoding="utf-8").read()
    anchor = '<div class="nextbar">'
    if anchor not in s:
        print("ministryblocks: no anchor on", rel); continue
    added = 0
    for html in parts:
        h = re.search(r'<span class="ins" dir="ltr">(.*?)</span><span class="ins">(.*?)</span>', html, re.S)
        if h and h.group(0) in s:
            continue
        s = s.replace(anchor, html + anchor, 1)
        added += 1
    if added:
        if ".chkrow{" not in s:
            s = s.replace("</style>", CSS + "</style>", 1)
        open(f, "w", encoding="utf-8").write(s)
        print("ministryblocks: %s -> %d new blocks" % (rel, added))
