# -*- coding: utf-8 -*-
"""Lesson 3 grammar: the book's section 8, verb patterns that change meaning.

The Explanation Book prints this lesson's grammar as "8. Verb patterns: Verbs
that change meaning: -ing or to + infinitive" (printed pp76-77) with a two
column table, not under a "Grammar Focus" heading, so the lesson data came out
with an empty grammar list and the site had no grammar section for lesson 3.
The table below is the book's own, copied row for row.
"""

PAGE_HEAD = 76
PAGE_TABLE = 77

PART = {
    "title": "Verb patterns: Verbs that change meaning: -ing or to + infinitive",
    "page": PAGE_HEAD,
    "text": "Learn which form follows each verb. List: stop, remember, forget, "
            "regret, try, go on, mean, need.",
    "blocks": [
        {"kind": "text", "text": "Learn which form follows each verb. List: stop, remember, forget, "
                                 "regret, try, go on, mean, need."},
        {"kind": "table",
        "page": PAGE_TABLE,
         "headers": ["Verb", "Example"],
        "rows": [
            ["stop + V-ing", "He stopped drinking energy drinks. (He no longer drinks them.)"],
            ["stop + to + inf.", "He stopped to drink some water. (He paused in order to drink.)"],
            ["remember + V-ing", "I remember reading about the study. (I recall the past action.)"],
            ["remember + to + inf.", "Remember to log off before bed. (Do not forget the task.)"],
            ["regret + V-ing", "She regrets sharing the photo. (She is sorry about the past.)"],
            ["regret + to + inf.", "We regret to inform you that the club is closed. (formal news)"],
            ["try + V-ing", "Try going to bed earlier. (Experiment and see.)"],
            ["try + to + inf.", "She tried to stay awake but failed. (Make an effort.)"],
            ["go on + V-ing", "He went on arguing for an hour. (continued)"],
            ["go on + to + inf.", "She went on to explain the second cause. (the next step)"],
            ["mean + V-ing", "Staying healthy means eating well. (involve)"],
            ["mean + to + inf.", "I didn't mean to upset you. (intend)"],
        ]},
    ],
}


def add(data):
    """Give lesson 3 the grammar part the book prints, once."""
    if data.get("grammar"):
        return data
    data["grammar"] = [PART]
    return data
