# -*- coding: utf-8 -*-
"""Diagrams for the grammar pages of units 2-5 (l7-l20).

Same visual language as unit 1: the eyebrow, the left label column, the
hairline rules, the underlined key form. Examples are written here, not copied
from the book; only the grammatical terms are the book's.
"""

MORE = [
    # ---------------------------------------------------------------- l7
    dict(id="l7a", lesson=7, after="1. Noun suffixes",
         alt="Diagram: a verb or adjective becomes a noun when a noun suffix is added",
         body="""<div class="k">make a noun</div>
<div class="r"><span class="lb">-tion</span><span class="en">educate &rarr; <span class="cl">education</span></span></div>
<div class="r"><span class="lb">-ment</span><span class="en">agree &rarr; <span class="cl">agreement</span></span></div>
<div class="r"><span class="lb">-ness</span><span class="en">happy &rarr; <span class="cl">happiness</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">reading</span><span class="sm">the stem carries the meaning, the suffix tells you it is a noun</span></div>"""),

    dict(id="l7b", lesson=7, after="2. Adjective suffixes",
         alt="Diagram: the same stem takes different adjective suffixes and different meanings",
         body="""<div class="k">make an adjective</div>
<div class="r"><span class="lb">-ful</span><span class="en">care &rarr; <span class="cl">careful</span></span></div>
<div class="r"><span class="lb">-less</span><span class="en">care &rarr; <span class="cl">careless</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">note</span><span class="sm">one stem, two suffixes, opposite meanings &mdash; the suffix is doing the work</span></div>
<div class="r"><span class="lb">others</span><span class="sm">create &rarr; creative &middot; read &rarr; readable &middot; economy &rarr; economic</span></div>"""),

    dict(id="l7c", lesson=7, after="5. How to choose the right form: look at the position",
         alt="Diagram: the slot in the sentence tells you whether the word must be a noun, an adjective or an adverb",
         body="""<div class="k">read the slot</div>
<div class="r"><span class="lb">a / the ___</span><span class="sm">a noun goes here</span></div>
<div class="r"><span class="lb">___ + noun</span><span class="sm">an adjective goes here</span></div>
<div class="r"><span class="lb">verb + ___</span><span class="sm">an adverb goes here, or a noun if the verb needs an object</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">example</span><span class="en">a <span class="cl">careful</span> driver drives <span class="cl">carefully</span></span></div>"""),

    # ---------------------------------------------------------------- l8
    dict(id="l8a", lesson=8, after="1. The four narrative tenses",
         alt="Diagram: each narrative tense covers a different layer of the story",
         body="""<div class="k">four layers of a story</div>
<div class="r"><span class="lb">past simple</span><span class="sm">the events, one after another</span></div>
<div class="r"><span class="lb">past cont.</span><span class="sm">the scene that was already running</span></div>
<div class="r"><span class="lb">past perfect</span><span class="sm">what had happened before the scene</span></div>
<div class="r"><span class="lb">past perf. cont.</span><span class="sm">how long it had been going on</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">reading</span><span class="sm">top to bottom = further back in time from the moment you are telling</span></div>"""),

    dict(id="l8b", lesson=8, after="3. Past Continuous and Past Simple together",
         alt="Diagram: the long action is interrupted by the short one",
         body="""<div class="k">long action, short interruption</div>
<div class="r"><span class="en">I <span class="cl">was cooking</span> when the phone <span class="cl">rang</span>.</span></div>
<div class="tl"><div class="ax"></div>
<div class="lb3" style="left:0">was cooking</div><div class="pt" style="left:0"></div>
<div class="lb2" style="left:0">already running</div>
<div class="pt" style="right:0"></div><div class="lb3" style="right:0">rang</div>
<div class="lb2" style="right:0">cuts in</div></div>
<div class="r" style="margin-top:26px"><span class="lb">order</span><span class="sm">the long action starts first, the short one lands inside it</span></div>"""),

    dict(id="l8c", lesson=8, after="4. Past Perfect: which happened first?",
         alt="Diagram: the past perfect action sits further back than the past simple action",
         body="""<div class="k">which one came first</div>
<div class="tl"><div class="ax"></div>
<div class="pt" style="left:8%"></div><div class="lb3" style="left:0">had left</div>
<div class="lb2" style="left:0">earlier</div>
<div class="pt" style="right:6%"></div><div class="lb3" style="right:0">arrived</div>
<div class="lb2" style="right:0">later</div></div>
<div class="r" style="margin-top:26px"><span class="en">The train <span class="cl">had left</span> when we <span class="cl">arrived</span>.</span></div>
<div class="r"><span class="lb">test</span><span class="sm">if you can put &ldquo;already&rdquo; before it, it takes the past perfect</span></div>"""),

    # ---------------------------------------------------------------- l9
    dict(id="l9a", lesson=9, after="1. Place: at, on, in",
         alt="Diagram: at marks a point, on marks a surface, in marks an area",
         body="""<div class="k">point &middot; surface &middot; area</div>
<div class="r"><span class="lb">at</span><span class="en">at <span class="cl">the door</span></span></div>
<div class="r"><span class="lb"></span><span class="sm">a point on the map</span></div>
<div class="r"><span class="lb">on</span><span class="en">on <span class="cl">the wall</span></span></div>
<div class="r"><span class="lb"></span><span class="sm">a line or a surface</span></div>
<div class="r"><span class="lb">in</span><span class="en">in <span class="cl">the room</span></span></div>
<div class="r"><span class="lb"></span><span class="sm">a space with edges</span></div>"""),

    dict(id="l9b", lesson=9, after="2. Time: at, on, in",
         alt="Diagram: at for a clock time, on for a day, in for a longer period",
         body="""<div class="k">clock &middot; day &middot; period</div>
<div class="r"><span class="lb">at</span><span class="en">at <span class="cl">seven o'clock</span></span></div>
<div class="r"><span class="lb">on</span><span class="en">on <span class="cl">Monday</span></span></div>
<div class="r"><span class="lb">in</span><span class="en">in <span class="cl">July</span> &middot; in <span class="cl">2027</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">reading</span><span class="sm">the longer the period, the wider the word</span></div>"""),

    # ---------------------------------------------------------------- l10
    dict(id="l10a", lesson=10, after="1. Linking words that need a full clause (subject + verb)",
         alt="Diagram: a full clause follows because, although and while",
         body="""<div class="k">+ full clause</div>
<div class="r"><span class="lb">because</span><span class="en">because <span class="cl">the road was closed</span></span></div>
<div class="r"><span class="lb">although</span><span class="en">although <span class="cl">the road was closed</span></span></div>
<div class="r"><span class="lb">while</span><span class="en">while <span class="cl">the road was closed</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">check</span><span class="sm">after the word you need a subject and a verb &mdash; nothing less</span></div>"""),

    dict(id="l10b", lesson=10, after="2. Linking words followed by a noun phrase or V-ing",
         alt="Diagram: because of, despite and during take a noun phrase or an -ing form",
         body="""<div class="k">+ noun phrase</div>
<div class="r"><span class="lb">because of</span><span class="en">because of <span class="cl">the closed road</span></span></div>
<div class="r"><span class="lb">despite</span><span class="en">despite <span class="cl">the closed road</span></span></div>
<div class="r"><span class="lb">during</span><span class="en">during <span class="cl">the storm</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">or -ing</span><span class="en">despite <span class="cl">being late</span></span></div>
<div class="r"><span class="lb">never</span><span class="sm">no subject + verb straight after these three</span></div>"""),

    dict(id="l10c", lesson=10, after="5. Rewriting: although to despite",
         alt="Diagram: although plus a clause turns into despite plus a noun or an -ing form",
         body="""<div class="k">clause &rarr; phrase</div>
<div class="r"><span class="lb">step 1</span><span class="en">although <span class="cl">he was tired</span></span></div>
<div class="r"><span class="lb">step 2</span><span class="sm">drop the subject, drop <span class="mn">be</span></span></div>
<div class="r"><span class="lb">step 3</span><span class="en">despite <span class="cl">being tired</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">or</span><span class="en">despite <span class="cl">his tiredness</span></span></div>
<div class="r"><span class="lb">never</span><span class="sm"><span class="mn">despite he was tired</span> &mdash; a clause cannot follow despite</span></div>"""),

    # ---------------------------------------------------------------- l11
    dict(id="l11a", lesson=11, after="1. Inversion: negative adverb + auxiliary + subject + verb",
         alt="Diagram: after a fronted negative adverb the auxiliary moves in front of the subject",
         body="""<div class="k">order flips</div>
<div class="r"><span class="lb">normal</span><span class="en">I have <span class="st">never</span> seen such a crowd.</span></div>
<div class="r"><span class="lb">fronted</span><span class="en"><span class="cl">Never</span> <span class="cl">have</span> <span class="cl">I</span> seen such a crowd.</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">slots</span><span class="sm">negative adverb + auxiliary + subject + verb</span></div>
<div class="r"><span class="lb">no aux</span><span class="sm">use <span class="mn">do / does / did</span>: Rarely <span class="mn">do</span> shops give food away.</span></div>"""),

    dict(id="l11b", lesson=11, after="2. Reporting a claim",
         alt="Diagram: a claim is reported with a source and a careful verb",
         body="""<div class="k">who says it, how strongly</div>
<div class="r"><span class="lb">source</span><span class="en">According to <span class="cl">the report</span>, &hellip;</span></div>
<div class="r"><span class="lb">claim</span><span class="en">The report <span class="cl">claims</span> that &hellip;</span></div>
<div class="r"><span class="lb">careful</span><span class="en">The report <span class="cl">suggests</span> that &hellip;</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">note</span><span class="sm">the verb you choose decides how sure the claim sounds</span></div>"""),

    # ---------------------------------------------------------------- l12
    dict(id="l12a", lesson=12, after="1. The passive in all tenses",
         alt="Diagram: in the passive the object moves to the front and the verb becomes be plus the past participle",
         body="""<div class="k">object comes first</div>
<div class="r"><span class="lb">active</span><span class="en">They <span class="cl">built</span> the bridge in 1990.</span></div>
<div class="r"><span class="lb">passive</span><span class="en">The bridge <span class="cl">was built</span> in 1990.</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">pattern</span><span class="sm">be (in the right tense) + past participle</span></div>
<div class="r"><span class="lb">why</span><span class="sm">the doer is unknown, obvious, or less important than the action</span></div>"""),

    dict(id="l12b", lesson=12, after="3. Tense in the five parts of a news report",
         alt="Diagram: a news report moves from present in the headline to past perfect for background",
         body="""<div class="k">tense by part</div>
<div class="r"><span class="lb">headline</span><span class="sm">present simple &mdash; <span class="mn">Bridge closes after storm</span></span></div>
<div class="r"><span class="lb">lead</span><span class="sm">past simple &mdash; what happened</span></div>
<div class="r"><span class="lb">body</span><span class="sm">past simple, then past perfect for what came before</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">quote</span><span class="sm">the tense of the speaker stays as it was said</span></div>"""),

    # ---------------------------------------------------------------- l13
    dict(id="l13a", lesson=13, after="A. Normal fronting (no inversion): Phrase + comma + subject + verb",
         alt="Diagram: fronting keeps the subject before the verb, fronting with a negative adverb flips them",
         body="""<div class="k">fronted, but in what order</div>
<div class="r"><span class="lb">fronting</span><span class="en"><span class="cl">In Egypt</span>, food waste is a problem.</span></div>
<div class="r"><span class="lb"></span><span class="sm">phrase + comma + subject + verb &mdash; order unchanged</span></div>
<div class="r"><span class="lb">inversion</span><span class="en"><span class="cl">Never</span> have I seen so much waste.</span></div>
<div class="r"><span class="lb"></span><span class="sm">negative phrase + auxiliary + subject + verb &mdash; order flipped</span></div>"""),

    # ---------------------------------------------------------------- l14
    dict(id="l14a", lesson=14, after="1. Comparatives and superlatives",
         alt="Diagram: one quality measured across three points, from plain to comparative to superlative",
         body="""<div class="k">one scale, three steps</div>
<div class="r"><span class="lb">plain</span><span class="en">tall</span></div>
<div class="r"><span class="lb">two</span><span class="en">taller <span class="sm">than</span></span></div>
<div class="r"><span class="lb">all</span><span class="en">the tallest</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">long words</span><span class="sm">more careful &middot; the most careful</span></div>
<div class="r"><span class="lb">watch</span><span class="sm">never <span class="mn">more taller</span> &mdash; one marker is enough</span></div>"""),

    dict(id="l14b", lesson=14, after="2. Making a comparison stronger or weaker",
         alt="Diagram: a comparison can be pushed up or pulled down with a small word in front",
         body="""<div class="k">how big is the gap</div>
<div class="r"><span class="lb">strong</span><span class="en">much <span class="cl">cheaper</span> &middot; far <span class="cl">better</span></span></div>
<div class="r"><span class="lb">small</span><span class="en">slightly <span class="cl">cheaper</span> &middot; a bit <span class="cl">better</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">equal</span><span class="en">as <span class="cl">fast</span> as</span></div>
<div class="r"><span class="lb">note</span><span class="sm">the small word changes the size of the gap, not the comparison itself</span></div>"""),

    dict(id="l14c", lesson=14, after="3. Double comparatives: the + comparative, the + comparative",
         alt="Diagram: the first comparative sets the cause, the second gives the result",
         body="""<div class="k">cause &rarr; result</div>
<div class="r"><span class="en"><span class="cl">The more</span> you practise, <span class="cl">the better</span> you get.</span></div>
<div class="r"><span class="lb">part 1</span><span class="sm">the cause: more practice</span></div>
<div class="r"><span class="lb">part 2</span><span class="sm">the result: a better level</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">shape</span><span class="sm">the + comparative, the + comparative &mdash; both halves stay</span></div>"""),

    # ---------------------------------------------------------------- l15
    dict(id="l15a", lesson=15, after="1. Relative clauses",
         alt="Diagram: each relative pronoun fills a different slot in the clause",
         body="""<div class="k">which pronoun, which slot</div>
<div class="r"><span class="lb">who</span><span class="sm">a person, as the subject</span></div>
<div class="r"><span class="lb">whom</span><span class="sm">a person, as the object</span></div>
<div class="r"><span class="lb">whose</span><span class="sm">possession &mdash; whose + noun</span></div>
<div class="r"><span class="lb">which</span><span class="sm">a thing, or the whole idea</span></div>
<div class="r"><span class="lb">where</span><span class="sm">a place &mdash; the noun is not repeated after it</span></div>"""),

    dict(id="l15b", lesson=15, after="2. Conditional sentences",
         alt="Diagram: the four conditionals on one line, from always true to a past that never happened",
         body="""<div class="k">four conditionals</div>
<div class="r"><span class="lb">zero</span><span class="sm">always true &mdash; present, present</span></div>
<div class="r"><span class="lb">first</span><span class="sm">real future &mdash; present, will</span></div>
<div class="r"><span class="lb">second</span><span class="sm">unreal now &mdash; past, would</span></div>
<div class="r"><span class="lb">third</span><span class="sm">unreal past &mdash; past perfect, would have</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">reading</span><span class="sm">top to bottom = further from what is really true</span></div>"""),

    # ---------------------------------------------------------------- l16
    dict(id="l16a", lesson=16, after="3. Time words",
         alt="Diagram: for measures a length, since marks a starting point, just and yet mark position near now",
         body="""<div class="k">time words with the present perfect</div>
<div class="r"><span class="lb">for</span><span class="sm">a length &mdash; for three years</span></div>
<div class="r"><span class="lb">since</span><span class="sm">a starting point &mdash; since 2020, since March</span></div>
<div class="r"><span class="lb">just</span><span class="sm">a moment ago, still fresh</span></div>
<div class="r"><span class="lb">yet</span><span class="sm">up to now, usually in questions and negatives</span></div>"""),

    dict(id="l16b", lesson=16, after="4. have been to and have gone to",
         alt="Diagram: have been to means the person went and came back, have gone to means they are still away",
         body="""<div class="k">back or still away</div>
<div class="r"><span class="lb">been to</span><span class="en">She <span class="cl">has been to</span> Rome.</span></div>
<div class="r"><span class="lb"></span><span class="sm">she went and she is back &mdash; the visit is finished</span></div>
<div class="r"><span class="lb">gone to</span><span class="en">She <span class="cl">has gone to</span> Rome.</span></div>
<div class="r"><span class="lb"></span><span class="sm">she left and she is still there</span></div>"""),

    dict(id="l16c", lesson=16, after="6. Present perfect or past simple?",
         alt="Diagram: past simple closes the period, present perfect keeps it open up to now",
         body="""<div class="k">closed or still open</div>
<div class="tl"><div class="ax" style="right:35%"></div><div class="sl" style="left:65%;right:0"></div>
<div class="pt" style="left:12%"></div><div class="lb2" style="left:0">then</div>
<div class="lb3" style="left:28%">past simple</div>
<div class="lb3" style="right:0">now</div><div class="pt" style="right:0"></div></div>
<div class="r" style="margin-top:26px"><span class="lb">closed</span><span class="en">I <span class="cl">saw</span> him yesterday.</span></div>
<div class="r"><span class="lb">open</span><span class="en">I <span class="cl">have seen</span> him this week.</span></div>"""),

    # ---------------------------------------------------------------- l17
    dict(id="l17a", lesson=17, after="1. Cause + noun phrase: because of, due to, owing to, thanks to",
         alt="Diagram: because of and its partners are followed by a noun phrase, never a clause",
         body="""<div class="k">cause + noun</div>
<div class="r"><span class="lb">because of</span><span class="en">because of <span class="cl">the heavy rain</span></span></div>
<div class="r"><span class="lb">due to</span><span class="en">due to <span class="cl">the heavy rain</span></span></div>
<div class="r"><span class="lb">thanks to</span><span class="en">thanks to <span class="cl">the early warning</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">note</span><span class="sm"><span class="mn">thanks to</span> usually carries a good result; the others stay neutral</span></div>"""),

    dict(id="l17b", lesson=17, after="2. Cause + full clause: because, since, as",
         alt="Diagram: because, since and as are followed by a subject and a verb",
         body="""<div class="k">cause + clause</div>
<div class="r"><span class="lb">because</span><span class="en">because <span class="cl">it rained all night</span></span></div>
<div class="r"><span class="lb">since</span><span class="en">since <span class="cl">it rained all night</span></span></div>
<div class="r"><span class="lb">as</span><span class="en">as <span class="cl">it rained all night</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">swap</span><span class="sm">a clause becomes a noun phrase with <span class="mn">because of</span>, not with <span class="mn">because</span></span></div>"""),

    # ---------------------------------------------------------------- l18
    dict(id="l18a", lesson=18, after="1. Advice: should, ought to, had better",
         alt="Diagram: the three ways of giving advice differ in strength",
         body="""<div class="k">how strong is the advice</div>
<div class="r"><span class="lb">soft</span><span class="en">You <span class="cl">could</span> ask the teacher.</span></div>
<div class="r"><span class="lb">normal</span><span class="en">You <span class="cl">should</span> ask the teacher.</span></div>
<div class="r"><span class="lb">strong</span><span class="en">You <span class="cl">had better</span> ask the teacher.</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">note</span><span class="sm">stronger advice also hints at a result if it is ignored</span></div>"""),

    dict(id="l18b", lesson=18, after="5. Obligation and necessity: must, have to, need",
         alt="Diagram: must comes from the speaker, have to comes from outside, need not means it is not necessary",
         body="""<div class="k">who says so</div>
<div class="r"><span class="lb">must</span><span class="sm">the speaker feels it is necessary</span></div>
<div class="r"><span class="lb">have to</span><span class="sm">a rule, a timetable or someone else decides</span></div>
<div class="r"><span class="lb">need not</span><span class="sm">not necessary &mdash; different from <span class="mn">must not</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">watch</span><span class="sm"><span class="mn">must not</span> = forbidden &middot; <span class="mn">need not</span> = your choice</span></div>"""),

    dict(id="l18c", lesson=18, after="2. Possibility: may, might, could",
         alt="Diagram: may, might and could sit at different points on a scale of certainty",
         body="""<div class="k">how likely</div>
<div class="r"><span class="lb">may</span><span class="en">It <span class="cl">may</span> rain later.</span></div>
<div class="r"><span class="lb">might</span><span class="en">It <span class="cl">might</span> rain later.</span></div>
<div class="r"><span class="lb">could</span><span class="en">It <span class="cl">could</span> rain later.</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">reading</span><span class="sm">all three leave the door open; none of them promises anything</span></div>"""),

    # ---------------------------------------------------------------- l19
    dict(id="l19a", lesson=19, after="1. The six kinds of adverbs",
         alt="Diagram: six kinds of adverb, each answering a different question",
         body="""<div class="k">what does the adverb answer</div>
<div class="r"><span class="lb">manner</span><span class="sm">how? &mdash; carefully</span></div>
<div class="r"><span class="lb">place</span><span class="sm">where? &mdash; outside</span></div>
<div class="r"><span class="lb">time</span><span class="sm">when? &mdash; yesterday</span></div>
<div class="r"><span class="lb">frequency</span><span class="sm">how often? &mdash; rarely</span></div>
<div class="r"><span class="lb">degree</span><span class="sm">how much? &mdash; slightly</span></div>
<div class="r"><span class="lb">sentence</span><span class="sm">the writer's view &mdash; Luckily, &hellip;</span></div>"""),

    dict(id="l19b", lesson=19, after="2. Adverbs of frequency: position and use",
         alt="Diagram: frequency adverbs go before the main verb but after the verb be",
         body="""<div class="k">where it sits</div>
<div class="r"><span class="lb">main verb</span><span class="en">She <span class="cl">often</span> walks to school.</span></div>
<div class="r"><span class="lb"></span><span class="sm">before the verb</span></div>
<div class="r"><span class="lb">be</span><span class="en">She <span class="cl">is often</span> late.</span></div>
<div class="r"><span class="lb"></span><span class="sm">after the verb be</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">never</span><span class="sm">already negative &mdash; do not add <span class="mn">not</span></span></div>"""),

    # ---------------------------------------------------------------- l20
    dict(id="l20a", lesson=20, after="1. Tense changes (reporting verb in the past)",
         alt="Diagram: when the reporting verb is past, the reported tense steps one step back",
         body="""<div class="k">one step back</div>
<div class="r"><span class="lb">present</span><span class="en">works &rarr; <span class="cl">worked</span></span></div>
<div class="r"><span class="lb">past</span><span class="en">worked &rarr; <span class="cl">had worked</span></span></div>
<div class="r"><span class="lb">will</span><span class="en">will &rarr; <span class="cl">would</span></span></div>
<div class="r"><span class="lb">can</span><span class="en">can &rarr; <span class="cl">could</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">note</span><span class="sm">the step happens because the reporting verb is in the past</span></div>"""),

    dict(id="l20b", lesson=20, after="2. Changes of pronouns, time and place",
         alt="Diagram: reported speech moves the words for time and place away from the speaker",
         body="""<div class="k">words that move</div>
<div class="r"><span class="lb">now</span><span class="en">now &rarr; <span class="cl">then</span></span></div>
<div class="r"><span class="lb">today</span><span class="en">today &rarr; <span class="cl">that day</span></span></div>
<div class="r"><span class="lb">here</span><span class="en">here &rarr; <span class="cl">there</span></span></div>
<div class="r"><span class="lb">this</span><span class="en">this &rarr; <span class="cl">that</span></span></div>
<div class="hr"></div>
<div class="r"><span class="lb">note</span><span class="sm">a place or a time that is still true does not have to move</span></div>"""),

    dict(id="l20c", lesson=20, after="3. Reported statements, questions and commands",
         alt="Diagram: statements, questions and commands each take a different reporting pattern",
         body="""<div class="k">three patterns</div>
<div class="r"><span class="lb">statement</span><span class="sm">said that + subject + verb</span></div>
<div class="r"><span class="lb">question</span><span class="sm">asked + if / wh-word + subject + verb &mdash; no question mark</span></div>
<div class="r"><span class="lb">command</span><span class="sm">told / asked + object + to + verb</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">watch</span><span class="sm">the reported question keeps the word order of a statement</span></div>"""),
    dict(id="l13b", lesson=13, after="B. Fronting with inversion: Negative / restrictive phrase + auxiliary + subject + verb",
         alt="Diagram: a negative phrase moves to the front and the auxiliary jumps in front of the subject",
         body="""<div class="k">the auxiliary jumps forward</div>
<div class="r"><span class="lb">normal</span><span class="en">I <span class="cl">have</span> never seen such a storm.</span></div>
<div class="r"><span class="lb">fronted</span><span class="en">Never <span class="cl">have</span> I seen such a storm.</span></div>
<div class="r"><span class="lb">moved</span><span class="sm"><span class="mn">have</span> leaves its place and sits in front of the subject; the main verb stays where it is</span></div>
<div class="hr"></div>
<div class="r"><span class="lb">no aux</span><span class="en">Rarely <span class="cl">does</span> he complain.</span></div>
<div class="r"><span class="lb"></span><span class="sm">with no auxiliary in the sentence, add <span class="mn">do / does / did</span> and use the base verb</span></div>"""),
]
