# -*- coding: utf-8 -*-
"""Explanatory diagrams for the grammar pages, drawn in the site's own style."""
import os, subprocess, html as H, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
CHROME = "/usr/bin/google-chrome"
MAGICK = "/opt/instinct/media/bin/magick"
TMP = "/tmp/figs"

CSS = """
html,body{margin:0;padding:0;background:#0B0B0B}
.d{width:390px;box-sizing:border-box;background:#0F0F0F;border:1px solid #2B2B2B;padding:15px 17px 16px;
   font-family:'Space Grotesk','DejaVu Sans',system-ui,sans-serif;color:#EDEDED}
.k{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:9px;letter-spacing:.13em;
   text-transform:uppercase;color:#9A9A9A;margin-bottom:11px}
.r{display:flex;align-items:baseline;gap:9px;margin:0 0 9px}
.lb{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:8.5px;letter-spacing:.1em;
    text-transform:uppercase;color:#7A7A7A;width:64px;flex:none}
.en{font-size:14px;line-height:1.5}
.sm{font-size:12px;line-height:1.45;color:#B4B4B4}
.cl{border-bottom:1px solid #EDEDED;padding-bottom:1px}
.cm{color:#EDEDED}
.st{color:#7A7A7A;text-decoration:line-through}
.hr{height:1px;background:#2B2B2B;margin:11px 0}
.mn{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:11px;color:#9A9A9A}
.tl{position:relative;height:46px;margin:4px 0 0}
.tl .ax{position:absolute;left:0;right:0;top:20px;height:1px;background:#414141}
.tl .sl{position:absolute;left:0;right:0;top:20px;height:1px;
        background:repeating-linear-gradient(90deg,#414141 0 5px,transparent 5px 10px)}
.tl .pt{position:absolute;top:15px;width:9px;height:9px;border:1px solid #EDEDED;background:#0F0F0F;border-radius:50%}
.tl .lb2{position:absolute;top:30px;font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;
         font-size:8.5px;letter-spacing:.08em;text-transform:uppercase;color:#7A7A7A;white-space:nowrap}
.tl .lb3{position:absolute;top:0;font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;
         font-size:8.5px;letter-spacing:.08em;text-transform:uppercase;color:#9A9A9A;white-space:nowrap}
.sc{display:flex;align-items:center;gap:0;margin:6px 0 0}
.sc .n{font-family:'JetBrains Mono','DejaVu Sans Mono',monospace;font-size:10.5px;color:#EDEDED}
.sc .b{flex:1;height:1px;background:#414141;margin:0 7px}
"""

FIGS = [
 dict(id="l1a", lesson=1, after="1. Defining and non-defining relative clauses",
      alt="Diagram: a defining clause adds no commas, a non-defining clause sits between commas",
      body="""<div class="k">two kinds of clause</div>
<div class="r"><span class="lb">defining</span><span class="en">The bird <span class="cl">that is on the branch</span> is an eagle.</span></div>
<div class="r"><span class="lb"></span><span class="sm">no commas &middot; the clause is essential &middot; you cannot drop it</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">non-def</span><span class="en">The eagle<span class="cm">,</span> <span class="cl">which is a bird</span><span class="cm">,</span> is a symbol of strength.</span></div>
<div class="r"><span class="lb"></span><span class="sm">commas at both ends &middot; extra information &middot; you can drop the clause</span></div>"""),

 dict(id="l1b", lesson=1, after="5. Sentential relative clause (which = the whole idea)",
      alt="Diagram: which points back at the whole sentence, not at one noun",
      body="""<div class="k">which = the whole idea</div>
<div class="r"><span class="en">He arrived late<span class="cm">,</span> <span class="cl">which</span> annoyed everyone.</span></div>
<div class="r"><span class="lb">points at</span><span class="sm">the whole fact &ldquo;he arrived late&rdquo; &mdash; not at the word <span class="mn">late</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">compare</span><span class="en">the book <span class="cl">which</span> I lost</span></div>
<div class="r"><span class="lb"></span><span class="sm">here <span class="mn">which</span> points at one noun: the book</span></div>"""),

 dict(id="l1c", lesson=1, after="9. Reducing a relative clause to a participial phrase",
      alt="Diagram: who is is dropped and the relative clause becomes a participial phrase",
      body="""<div class="k">clause &rarr; phrase</div>
<div class="r"><span class="lb">clause</span><span class="en">the man <span class="st">who is</span> standing there</span></div>
<div class="r"><span class="lb">becomes</span><span class="en">the man <span class="cl">standing there</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">rule</span><span class="sm">drop the pronoun + the verb <span class="mn">be</span>, keep the <span class="mn">-ing</span> word</span></div>
<div class="r"><span class="lb">only if</span><span class="sm">the clause is defining &mdash; a non-defining clause keeps its commas and cannot be reduced</span></div>"""),

 dict(id="l2a", lesson=2, after="1. Present participial phrases (V-ing): active meaning",
      alt="Diagram: the -ing phrase and the main clause share the same doer",
      body="""<div class="k">v-ing &middot; the doer does it</div>
<div class="r"><span class="en"><span class="cl">Walking home</span>, she saw the accident.</span></div>
<div class="r"><span class="lb">same doer</span><span class="sm"><span class="mn">she</span> was walking <span class="mn">and</span> <span class="mn">she</span> saw &mdash; one subject does both</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">meaning</span><span class="sm">active: the noun in front of the phrase <span class="cm">does</span> the action</span></div>"""),

 dict(id="l2b", lesson=2, after="2. Past participial phrases (V3): passive meaning",
      alt="Diagram: the past participle phrase shows the noun receiving the action",
      body="""<div class="k">v3 &middot; the noun receives it</div>
<div class="r"><span class="en"><span class="cl">Broken by the boy</span>, the window stayed open.</span></div>
<div class="r"><span class="lb">receiver</span><span class="sm">the window did not break anything &mdash; it <span class="cm">was broken</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">active</span><span class="sm">walking &rarr; the noun walks</span></div>
<div class="r"><span class="lb">passive</span><span class="sm">broken &rarr; the noun is acted on</span></div>"""),

 dict(id="l2c", lesson=2, after="8. Participial adjectives: -ing or -ed?",
      alt="Diagram: the -ing adjective names the cause, the -ed adjective names the feeling",
      body="""<div class="k">cause or feeling</div>
<div class="r"><span class="lb">-ing</span><span class="en">the film is <span class="cl">boring</span></span></div>
<div class="r"><span class="lb"></span><span class="sm">the film causes the feeling</span></div>
<div class="r"><span class="lb">-ed</span><span class="en">the students are <span class="cl">bored</span></span></div>
<div class="r"><span class="lb"></span><span class="sm">the students feel it</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">ask</span><span class="sm">who feels it? if the answer is the person &rarr; <span class="mn">-ed</span></span></div>"""),

 dict(id="l2d", lesson=2, after="10. Dangling participles: how to fix them",
      alt="Diagram: a dangling participle has no doer in the main clause, the fix puts the doer back",
      body="""<div class="k">who is doing it?</div>
<div class="r"><span class="lb">wrong</span><span class="en"><span class="cm" style="margin-right:7px">&#10007;</span><span class="cl">Walking home</span>, the rain started.</span></div>
<div class="r"><span class="lb"></span><span class="sm">the rain was not walking &mdash; the doer is missing</span></div>
<div class="r"><span class="lb">right</span><span class="en"><span class="cm" style="margin-right:7px">&#10003;</span><span class="cl">Walking home</span>, I was caught in the rain.</span></div>
<div class="r"><span class="lb"></span><span class="sm">the doer of the phrase is the subject of the clause: <span class="mn">I</span></span></div>"""),

 dict(id="l4a", lesson=4, after="1. Zero conditional: facts and rules",
      alt="Diagram: the zero conditional is a straight line, the result follows every time",
      body="""<div class="k">always true</div>
<div class="r"><span class="en">If ice gets hot, it melts.</span></div>
<div class="tl"><div class="ax"></div><div class="lb3" style="left:0">if + present simple</div>
<div class="pt" style="left:0"></div><div class="lb2" style="left:0;top:30px">condition</div>
<div class="lb3" style="right:0">present simple</div><div class="pt" style="right:0"></div>
<div class="lb2" style="right:0">result</div></div>
<div class="r" style="margin-top:26px"><span class="lb">meaning</span><span class="sm">every time, no exception &mdash; a fact or a rule</span></div>"""),

 dict(id="l4b", lesson=4, after="3. Second conditional (hypothetical / unlikely)",
      alt="Diagram: the second conditional leaves the real present and follows a dashed imagined path",
      body="""<div class="k">unreal now</div>
<div class="r"><span class="en">If I had more time, I would learn the guitar.</span></div>
<div class="tl"><div class="ax" style="right:60%"></div><div class="sl" style="left:40%;right:0"></div>
<div class="pt" style="left:0"></div><div class="lb2" style="left:0">now</div>
<div class="lb3" style="left:34%">real: no time</div>
<div class="lb3" style="right:0;color:#EDEDED">imagined: would learn</div>
<div class="pt" style="right:0;border-style:dashed"></div></div>
<div class="r" style="margin-top:26px"><span class="lb">form</span><span class="sm">if + past simple &rarr; would / could / might + base verb</span></div>"""),

 dict(id="l4c", lesson=4, after="4. Third conditional (unreal past)",
      alt="Diagram: the third conditional looks back at a past that did not happen",
      body="""<div class="k">unreal past</div>
<div class="r"><span class="en">If I had studied, I would have passed.</span></div>
<div class="tl"><div class="ax" style="right:60%"></div><div class="sl" style="left:40%;right:0"></div>
<div class="pt" style="left:0"></div><div class="lb3" style="left:0">past</div>
<div class="lb2" style="left:0">did not study</div>
<div class="lb3" style="right:0;color:#EDEDED">would have passed</div>
<div class="pt" style="right:0;border-style:dashed"></div>
<div class="lb2" style="right:0">never happened</div></div>
<div class="r" style="margin-top:26px"><span class="lb">form</span><span class="sm">if + past perfect &rarr; would have + p.p.</span></div>"""),

 dict(id="l4d", lesson=4, after="6. Inverted (formal) conditionals",
      alt="Diagram: dropping if moves the auxiliary in front of the subject",
      body="""<div class="k">drop if, invert</div>
<div class="r"><span class="en">If I <span class="cl">had</span> known, I would have called.</span></div>
<div class="r"><span class="lb">formal</span><span class="en"><span class="cl">Had</span> I known, I would have called.</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">moves</span><span class="sm">the auxiliary (<span class="mn">had / were / should</span>) jumps in front of the subject, and <span class="mn">if</span> goes</span></div>"""),

 dict(id="l4e", lesson=4, after="8. Conditionals in writing: hedging a claim",
      alt="Diagram: a scale from will to could showing how certainty drops",
      body="""<div class="k">how sure is the writer?</div>
<div class="sc"><span class="n">will</span><span class="b"></span><span class="n">may</span><span class="b"></span><span class="n">might</span><span class="b"></span><span class="n">could</span></div>
<div class="r" style="margin-top:9px"><span class="lb">sure</span><span class="sm">certain &mdash; no hedge</span></div>
<div class="r"><span class="lb"></span><span class="sm">possible &mdash; hedged, safer for a JRE claim</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">use</span><span class="sm">move right when the evidence is thin: <span class="mn">will &rarr; may &rarr; might &rarr; could</span></span></div>"""),
 dict(id="l6a", lesson=6, after="1. Verbs followed by the -ing form (gerund)",
      alt="Diagram: a verb takes either the -ing form or to plus the base verb, never both shapes at once",
      body="""<div class="k">two shapes after the verb</div>
<div class="r"><span class="lb">-ing form</span><span class="en">She <span class="cl">avoided answering</span> the question.</span></div>
<div class="r"><span class="lb"></span><span class="sm">verb + <span class="mn">-ing</span> &middot; avoid, enjoy, mind, suggest</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">to + V1</span><span class="en">She <span class="cl">decided to answer</span> the question.</span></div>
<div class="r"><span class="lb"></span><span class="sm">verb + <span class="mn">to</span> + base verb &middot; decide, hope, plan, refuse, promise</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">check</span><span class="sm">the verb decides the shape &mdash; the meaning of the sentence does not</span></div>"""),

 dict(id="l6b", lesson=6, after="4. Verbs that change meaning: stop, remember, forget, regret, try, go on",
      alt="Diagram: stop doing and stop to do point at different moments of the same action",
      body="""<div class="k">the meaning flips</div>
<div class="r"><span class="lb">stop -ing</span><span class="en">He stopped <span class="cl">smoking</span>.</span></div>
<div class="r"><span class="lb"></span><span class="sm">the action ends &mdash; he does not smoke any more</span></div>
<div class="r"><span class="lb">stop to V1</span><span class="en">He stopped <span class="cl">to smoke</span>.</span></div>
<div class="r"><span class="lb"></span><span class="sm">he pauses something else in order to smoke</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">remember</span><span class="sm"><span class="mn">+ -ing</span> &middot; the action happened first, the memory comes after</span></div>
<div class="r"><span class="lb">remember</span><span class="sm"><span class="mn">+ to V1</span> &middot; the memory comes first, the action follows</span></div>"""),

 dict(id="l6c", lesson=6, after="8. make, let, help and the senses",
      alt="Diagram: make and let take an object and a bare verb, help accepts to as well",
      body="""<div class="k">object + bare verb</div>
<div class="r"><span class="en">They <span class="cl">made him wait</span> outside.</span></div>
<div class="r"><span class="lb">pattern</span><span class="sm">make / let + object + base verb &mdash; no <span class="mn">to</span></span></div>
<div class="hr"></div>
<div class="r"><span class="en">They <span class="cl">let him leave</span> early.</span></div>
<div class="r"><span class="lb">help</span><span class="sm">takes both: <span class="mn">helped him carry</span> and <span class="mn">helped him to carry</span></span></div>
<div class="r"><span class="lb">senses</span><span class="sm">see / hear / watch + object + base verb or <span class="mn">-ing</span></span></div>"""),
]


try:
    from figs_more import MORE
    FIGS.extend(MORE)
except ImportError:
    pass


LEADS = [
 dict(id="l1lead", lesson=1,
      alt="Diagram: a relative clause sits straight after the noun it describes",
      body="""<div class="k">the clause follows its noun</div>
<div class="r"><span class="en">The nutritionist <span class="cl">who works at the clinic</span> gave us advice.</span></div>
<div class="r"><span class="lb">noun</span><span class="sm">nutritionist &mdash; this is what the clause describes</span></div>
<div class="r"><span class="lb">clause</span><span class="sm">who works at the clinic &mdash; it cannot move away from the noun</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">choose</span><span class="sm">who / whom = people &middot; which = things &middot; whose = possession &middot; where / when / why = place, time, reason</span></div>"""),

 dict(id="l2lead", lesson=2,
      alt="Diagram: the three participial forms and what each one means",
      body="""<div class="k">three participial forms</div>
<div class="r"><span class="lb">v-ing</span><span class="en">Walking home, she saw it.</span></div>
<div class="r"><span class="lb"></span><span class="sm">active &mdash; the noun does the action</span></div>
<div class="r"><span class="lb">v3</span><span class="en">Broken by the boy, the window stayed open.</span></div>
<div class="r"><span class="lb"></span><span class="sm">passive &mdash; the noun receives it</span></div>
<div class="r"><span class="lb">having</span><span class="en">Having eaten, we left.</span></div>
<div class="r"><span class="lb"></span><span class="sm">having + p.p. &mdash; the first action finished before the second</span></div>"""),

 dict(id="l4lead", lesson=4,
      alt="Diagram: the four conditionals, from always true to a past that never happened",
      body="""<div class="k">four conditionals</div>
<div class="r"><span class="lb">zero</span><span class="sm">always true &mdash; if + present simple, present simple</span></div>
<div class="r"><span class="lb">first</span><span class="sm">real future &mdash; if + present simple, will + base verb</span></div>
<div class="r"><span class="lb">second</span><span class="sm">unreal now &mdash; if + past simple, would + base verb</span></div>
<div class="r"><span class="lb">third</span><span class="sm">unreal past &mdash; if + past perfect, would have + p.p.</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">reading</span><span class="sm">top to bottom = further from what is really true</span></div>"""),

]


def render(force=False):
    os.makedirs(TMP, exist_ok=True)
    made = 0
    for f in FIGS + LEADS:
        png = os.path.join(OUT, "img", "g_%s.png" % f["id"])
        if os.path.exists(png) and not force:
            continue
        hp = os.path.join(TMP, "%s.html" % f["id"])
        open(hp, "w", encoding="utf-8").write(
            '<!doctype html><meta charset="utf-8">'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500&family=JetBrains+Mono:wght@400&display=swap" rel="stylesheet">'
            '<style>%s</style><body><div class="d">%s</div></body>' % (CSS, f["body"]))
        subprocess.run([CHROME, "--headless=new", "--no-sandbox", "--hide-scrollbars", "--disable-gpu",
                        "--force-device-scale-factor=2", "--virtual-time-budget=6000",
                        "--window-size=392,900", "--screenshot=" + hp + ".png", "file://" + hp],
                       capture_output=True, timeout=90)
        subprocess.run([MAGICK, hp + ".png", "-trim", "+repage",
                        "-bordercolor", "#0B0B0B", "-border", "1", png], check=True)
        made += 1
    return made


def insert():
    n = 0
    for f in LEADS:
        p = os.path.join(OUT, "l%d" % f["lesson"], "grammar.html")
        h = open(p, encoding="utf-8").read()
        if "g_%s.png" % f["id"] in h:
            continue
        marker = '<div class="bpart"'
        if marker not in h:
            print("!! no bpart:", f["id"])
            continue
        fig = ('<figure class="fig figd figr"><img src="../img/g_%s.png" alt="%s">'
               '<figcaption>Diagram &middot; drawn for this page</figcaption></figure>'
               % (f["id"], H.escape(f["alt"], quote=True)))
        import mount_images as MI
        nh = MI.after_opening(h, fig)
        h = MI.mark(nh) if nh else h.replace(marker, fig + marker, 1)
        open(p, "w", encoding="utf-8").write(h)
        n += 1
    for f in FIGS:
        p = os.path.join(OUT, "l%d" % f["lesson"], "grammar.html")
        h = open(p, encoding="utf-8").read()
        if "g_%s.png" % f["id"] in h:
            continue
        anchor = ">%s</span>" % f["after"]
        i = h.find(anchor)
        if i < 0:
            print("!! header not found:", f["after"])
            continue
        j = h.find("</div>", i)
        fig = ('<figure class="fig figd"><img src="../img/g_%s.png" alt="%s">'
               '<figcaption>Diagram &middot; drawn for this page</figcaption></figure>'
               % (f["id"], H.escape(f["alt"], quote=True)))
        h = h[:j + 6] + fig + h[j + 6:]
        open(p, "w", encoding="utf-8").write(h)
        n += 1
    return n


def run(out, force=False):
    global OUT
    OUT = out
    m = render(force)
    k = insert()
    print("figs rendered=%d inserted=%d" % (m, k))
