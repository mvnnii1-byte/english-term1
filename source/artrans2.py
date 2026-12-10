# -*- coding: utf-8 -*-
"""The four translation items, rebuilt as real multiple-choice items.

The book prints these with the options in Arabic, but its Arabic font is not
embedded: every renderer (poppler, pdftocairo, mutool) draws empty boxes. The
extracted text keeps the words in readable order but splits them across lines in
the wrong sequence, so each option below was reassembled from that text and
checked against the English sentence it translates. Nothing is translated by us:
every word is the book's.

A5-15-1 runs the other way: its question is the Arabic sentence and its options
are the English translations, which the page already carried.
"""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
E = lambda s: html.escape(s, quote=False)

ITEMS = {
    "A2-17-2": dict(
        file="exam/unit2-assessments.html", book="Unit 2", answer="b",
        prompt="A structural barrier may limit a young person\u2019s choices even when "
               "that person is highly motivated to live healthily.",
        opts=[("a", "\u0642\u062f \u064a\u0633\u0627\u0639\u062f \u0627\u0644\u062d\u0627\u0641\u0632 \u0627\u0644\u0642\u0648\u064a \u0627\u0644\u0634\u0628\u0627\u0628 \u0639\u0644\u0649 \u0627\u0644\u062a\u063a\u0644\u0628 \u0628\u0633\u0647\u0648\u0644\u0629 \u0639\u0644\u0649 \u062c\u0645\u064a\u0639 \u0627\u0644\u0645\u0634\u0643\u0644\u0627\u062a \u0627\u0644\u0635\u062d\u064a\u0629 \u0648\u0627\u0644\u0627\u062c\u062a\u0645\u0627\u0639\u064a\u0629"),
              ("b", "\u0642\u062f \u064a\u062d\u062f \u0639\u0627\u0626\u0642 \u0647\u064a\u0643\u0644\u064a \u0645\u0646 \u0627\u062e\u062a\u064a\u0627\u0631\u0627\u062a \u0627\u0644\u0634\u0628\u0627\u0628 \u062d\u062a\u0649 \u0639\u0646\u062f\u0645\u0627 \u064a\u0643\u0648\u0646 \u0644\u062f\u064a\u0647\u0645 \u062f\u0627\u0641\u0639 \u0642\u0648\u064a \u0644\u0627\u062a\u0628\u0627\u0639 \u0646\u0645\u0637 \u062d\u064a\u0627\u0629 \u0635\u062d\u064a"),
              ("c", "\u0642\u062f \u062a\u0645\u0646\u0639 \u0642\u0644\u0629 \u0627\u0644\u062f\u0627\u0641\u0639 \u0627\u0644\u0634\u0628\u0627\u0628 \u0645\u0646 \u0627\u062a\u062e\u0627\u0630 \u0623\u064a \u0642\u0631\u0627\u0631\u0627\u062a \u062a\u062a\u0639\u0644\u0642 \u0628\u0645\u0633\u062a\u0642\u0628\u0644\u0647\u0645 \u0627\u0644\u0645\u0647\u0646\u064a"),
              ("d", "\u0642\u062f \u062a\u0645\u0646\u062d \u0627\u0644\u0639\u0648\u0627\u0626\u0642 \u0627\u0644\u0627\u062c\u062a\u0645\u0627\u0639\u064a\u0629 \u0627\u0644\u0634\u0628\u0627\u0628 \u0645\u0632\u064a\u062f\u064b\u0627 \u0645\u0646 \u0627\u0644\u062e\u064a\u0627\u0631\u0627\u062a \u0644\u0627\u062a\u0628\u0627\u0639 \u0623\u0633\u0644\u0648\u0628 \u062d\u064a\u0627\u0629 \u0623\u0643\u062b\u0631 \u0635\u062d\u0629")]),
    "A5-14-2-4": dict(
        file="exam/unit5-assessments.html", book="Unit 5", answer="a",
        prompt="Renewable energy can reduce dependence on fossil fuels, although "
               "large-scale transition also requires investment, infrastructure, and "
               "reliable storage.",
        opts=[("a", "\u064a\u0645\u0643\u0646 \u0644\u0644\u0637\u0627\u0642\u0629 \u0627\u0644\u0645\u062a\u062c\u062f\u062f\u0629 \u0623\u0646 \u062a\u0642\u0644\u0644 \u0627\u0644\u0627\u0639\u062a\u0645\u0627\u062f \u0639\u0644\u0649 \u0627\u0644\u0648\u0642\u0648\u062f \u0627\u0644\u0623\u062d\u0641\u0648\u0631\u064a\u060c \u0631\u063a\u0645 \u0623\u0646 \u0627\u0644\u062a\u062d\u0648\u0644 \u0648\u0627\u0633\u0639 \u0627\u0644\u0646\u0637\u0627\u0642 \u064a\u062a\u0637\u0644\u0628 \u0623\u064a\u0636\u064b\u0627 \u0627\u0644\u0627\u0633\u062a\u062b\u0645\u0627\u0631 \u0648\u0627\u0644\u0628\u0646\u064a\u0629 \u0627\u0644\u062a\u062d\u062a\u064a\u0629 \u0648\u0627\u0644\u062a\u062e\u0632\u064a\u0646 \u0627\u0644\u0645\u0648\u062b\u0648\u0642"),
              ("b", "\u0644\u0627 \u062a\u062d\u062a\u0627\u062c \u0627\u0644\u0637\u0627\u0642\u0629 \u0627\u0644\u0645\u062a\u062c\u062f\u062f\u0629 \u0625\u0644\u0649 \u0628\u0646\u064a\u0629 \u062a\u062d\u062a\u064a\u0629 \u0623\u0648 \u0627\u0633\u062a\u062b\u0645\u0627\u0631 \u0644\u0623\u0646\u0647\u0627 \u062a\u0639\u0645\u0644 \u062a\u0644\u0642\u0627\u0626\u064a\u064b\u0627 \u0641\u064a \u0643\u0644 \u0627\u0644\u0638\u0631\u0648\u0641"),
              ("c", "\u064a\u0632\u062f\u0627\u062f \u0627\u0644\u0627\u0639\u062a\u0645\u0627\u062f \u0639\u0644\u0649 \u0627\u0644\u0648\u0642\u0648\u062f \u0627\u0644\u0623\u062d\u0641\u0648\u0631\u064a \u0643\u0644\u0645\u0627 \u062a\u0648\u0633\u0639 \u0627\u0633\u062a\u062e\u062f\u0627\u0645 \u0627\u0644\u0637\u0627\u0642\u0629 \u0627\u0644\u0645\u062a\u062c\u062f\u062f\u0629"),
              ("d", "\u0627\u0644\u062a\u062e\u0632\u064a\u0646 \u0627\u0644\u0645\u0648\u062b\u0648\u0642 \u064a\u062c\u0639\u0644 \u0627\u0644\u062a\u062d\u0648\u0644 \u0625\u0644\u0649 \u0627\u0644\u0637\u0627\u0642\u0629 \u0627\u0644\u0645\u062a\u062c\u062f\u062f\u0629 \u063a\u064a\u0631 \u0645\u0645\u0643\u0646")]),
    "A5-14-3": dict(
        file="exam/unit5-assessments.html", book="Unit 5", answer="a",
        prompt="Scientific curiosity can lead to important discoveries, but evidence from "
               "the story also shows that curiosity without practical caution may create "
               "serious danger.",
        opts=[("a", "\u0642\u062f \u064a\u0642\u0648\u062f \u0627\u0644\u0641\u0636\u0648\u0644 \u0627\u0644\u0639\u0644\u0645\u064a \u0625\u0644\u0649 \u0627\u0643\u062a\u0634\u0627\u0641\u0627\u062a \u0645\u0647\u0645\u0629\u060c \u0644\u0643\u0646 \u0623\u062f\u0644\u0629 \u0627\u0644\u0642\u0635\u0629 \u062a\u064f\u0638\u0647\u0631 \u0623\u064a\u0636\u064b\u0627 \u0623\u0646 \u0627\u0644\u0641\u0636\u0648\u0644 \u062f\u0648\u0646 \u062d\u0630\u0631 \u0639\u0645\u0644\u064a \u0642\u062f \u064a\u0633\u0628\u0628 \u062e\u0637\u0623\u064b \u062c\u0633\u064a\u0645\u064b\u0627"),
              ("b", "\u062a\u062b\u0628\u062a \u0627\u0644\u0642\u0635\u0629 \u0623\u0646 \u0627\u0644\u0641\u0636\u0648\u0644 \u0627\u0644\u0639\u0644\u0645\u064a \u0644\u0627 \u064a\u0624\u062f\u064a \u0625\u0644\u0627 \u0625\u0644\u0649 \u0627\u0644\u062e\u0637\u0631 \u0648\u0644\u0627 \u064a\u0646\u062a\u062c \u0639\u0646\u0647 \u0623\u064a \u0645\u0639\u0631\u0641\u0629"),
              ("c", "\u064a\u0645\u0646\u0639 \u0627\u0644\u062d\u0630\u0631 \u0627\u0644\u0639\u0645\u0644\u064a \u0627\u0644\u0639\u0644\u0645\u0627\u0621 \u0645\u0646 \u0627\u0644\u0648\u0635\u0648\u0644 \u0625\u0644\u0649 \u0623\u064a \u0627\u0643\u062a\u0634\u0627\u0641\u0627\u062a \u0645\u0647\u0645\u0629"),
              ("d", "\u0644\u0627 \u062a\u0648\u062c\u062f \u0639\u0644\u0627\u0642\u0629 \u0641\u064a \u0627\u0644\u0642\u0635\u0629 \u0628\u064a\u0646 \u0627\u0644\u0641\u0636\u0648\u0644 \u0648\u0627\u0644\u0645\u062e\u0627\u0637\u0631 \u0627\u0644\u062a\u064a \u064a\u0648\u0627\u062c\u0647\u0647\u0627 \u0627\u0644\u0645\u0633\u062a\u0643\u0634\u0641\u0648\u0646")]),
}

# A5-15-1: the Arabic sentence is the question; the English options are already on the page.
AR_PROMPT = ("\u064a\u0645\u0643\u0646 \u0644\u0644\u0645\u0624\u0633\u0633\u0627\u062a \u0623\u0646 \u062a\u0648\u0633\u0639 \u0646\u0637\u0627\u0642 \u0627\u0644\u0627\u062e\u062a\u064a\u0627\u0631 \u0627\u0644\u062d\u0642\u064a\u0642\u064a \u0645\u0646 \u062e\u0644\u0627\u0644 \u0625\u0632\u0627\u0644\u0629 \u0627\u0644\u0639\u0648\u0627\u0626\u0642\u060c \u0644\u0643\u0646 \u0627\u0644\u0623\u0641\u0631\u0627\u062f \u0645\u0627 \u0632\u0627\u0644\u0648\u0627 \u0645\u0633\u0624\u0648\u0644\u064a\u0646 \u0639\u0646 \u0627\u0644\u0642\u0631\u0627\u0631\u0627\u062a \u0627\u0644\u062a\u064a \u064a\u062a\u062e\u0630\u0648\u0646\u0647\u0627 \u062f\u0627\u062e\u0644 \u062a\u0644\u0643 \u0627\u0644\u0641\u0631\u0635")

SELF = ('<div class="self"><span class="ins">Rate yourself</span>'
        '<button class="btn-step" type="button" data-self="ok">I got it right</button>'
        '<button class="btn-step" type="button" data-self="no">I got it wrong</button></div>')

def build(qid, cfg, ins, opts, prompt, rtl_prompt=False):
    if rtl_prompt:
        stem = '<p class="stem" dir="rtl" style="text-align:right">%s</p>' % E(prompt)
        opts_html = ''.join('<button class="opt" data-l="%s"><span class="ltr">%s</span><span>%s</span></button>'
                            % (l, l, E(t)) for l, t in opts)
    else:
        stem = '<p class="stem">%s</p>' % E(prompt)
        opts_html = ''.join('<button class="opt" data-l="%s" dir="rtl" style="text-align:right">'
                            '<span class="ltr">%s</span><span>%s</span></button>' % (l, l, E(t))
                            for l, t in opts)
    ans = dict(opts)[cfg["answer"]]
    return ('<article class="q" data-al="%s" data-id="%s" id="q%s">%s%s'
            '<div class="opts">%s</div>'
            '<div class="ans" data-panel style="display:none"><div class="ins">From the book · '
            'Answers · Assessments %s</div><div class="bar" dir="ltr"><span>%s</span>'
            '<span class="verdict"></span></div>%s</div></article>'
            % (cfg["answer"], qid, qid, ins, stem, opts_html, cfg["book"], E(ans), SELF))

for qid, cfg in ITEMS.items():
    path = os.path.join(OUT, cfg["file"])
    s = open(path, encoding="utf-8").read()
    m = re.search(r'<article[^>]*id="q%s".*?</article>' % re.escape(qid), s, re.S)
    if not m:
        print("artrans2:", qid, "not on page"); continue
    ins = re.search(r'<div class="ins"[^>]*>.*?</div>', m.group(0), re.S).group(0)
    s = s[:m.start()] + build(qid, cfg, ins, cfg["opts"], cfg["prompt"]) + s[m.end():]
    open(path, "w", encoding="utf-8").write(s)
    print("artrans2:", qid, "rebuilt as", len(cfg["opts"]), "options, answer", cfg["answer"])

# A5-15-1: Arabic question, the English options already in the page
path = os.path.join(OUT, "exam/unit5-assessments.html")
s = open(path, encoding="utf-8").read()
m = re.search(r'<article[^>]*id="qA5-15-1".*?</article>', s, re.S)
if m:
    art = m.group(0)
    ins = re.search(r'<div class="ins"[^>]*>.*?</div>', art, re.S).group(0)
    FULL = [("a", "Institutions can widen genuine choice by removing barriers, but individuals are still responsible for the decisions they make within those opportunities."),
            ("b", "Institutions are fully responsible for every personal decision once barriers are removed."),
            ("c", "Individuals have no responsibility when schools or governments provide support."),
            ("d", "Removing barriers means forcing everyone to make exactly the same choice.")]
    opts = FULL
    if opts:
        cfg = dict(file="exam/unit5-assessments.html", book="Unit 5", answer="a")
        s = s[:m.start()] + build("A5-15-1", cfg, ins, opts, AR_PROMPT, rtl_prompt=True) + s[m.end():]
        open(path, "w", encoding="utf-8").write(s)
        print("artrans2: A5-15-1 rebuilt with the Arabic question and", len(opts), "English options")
