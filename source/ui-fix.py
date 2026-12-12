# -*- coding: utf-8 -*-
"""Two UI repairs on every built page.

1. Glyphs that a phone can render as colour emoji (the play triangle, the close
   cross, the back arrow) become inline SVG; the remaining geometric marks in
   running text get the text-presentation selector so iOS keeps them as text.
2. A text-size control in the top bar: three steps, remembered across pages.
   The Words page, which used to sit behind the "Aa" affordance, gets a row in
   the menu on every page that lacks one.
"""
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"

SVG = {
    "play": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M8 5v14l11-7z"/></svg>',
    "pause": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 5h4v14H6zM14 5h4v14h-4z"/></svg>',
    "prev": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 5h2v14H6zM20 5v14l-9-7z"/></svg>',
    "next": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M16 5h2v14h-2zM4 5l9 7-9 7z"/></svg>',
    "dl": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M11 4h2v9l3.5-3.5 1.4 1.4L12 18l-5.9-7.1 1.4-1.4L11 13z"/></svg>',
    "close": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6.4 5 12 10.6 17.6 5 19 6.4 13.4 12 19 17.6 17.6 19 12 13.4 6.4 19 5 17.6 10.6 12 5 6.4z"/></svg>',
    "back": '<svg class="i" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M13.3 5 14.7 6.4 9.1 12l5.6 5.6-1.4 1.4L6.3 12z"/></svg>',
}

STYLE = ('<style>svg.i{width:1em;height:1em;fill:currentColor;vertical-align:-.14em}'
         '.secfoot{padding-bottom:env(safe-area-inset-bottom,0px)}'
         '@supports (min-height:100dvh){.wrap{min-height:100dvh}}'
         'textarea,input[type=text],input[type=search],input:not([type]){font-size:max(16px,1em)}'
         '.vx{margin-top:6px;font-size:11.5px;line-height:1.5;color:#9A9A9A;display:flex;flex-wrap:wrap;gap:3px 12px}'
         '.vx span{overflow-wrap:anywhere;min-width:0}'
         '.vx b{color:#7A7A7A;font-weight:600;margin-right:4px}'
         '.vx i{font-style:normal;color:#6F6F6F}'
         '.vx [data-src=dict] b{color:#8A8A8A}'
         '.vxleg{font-size:11px;color:#6F6F6F;margin:2px 0 8px}'
         '@media print{'
         'html,body{background:#fff!important;color:#000!important}'
         '*{color:#000!important;background:transparent!important;box-shadow:none!important}'
         '.tbin,.topbar,.secfoot,.foot,.menu,.sheet,.vp,.pbtn,.btn-step,.rev,.spk,.sn,.chip,.chips,.fabs,.wordcount,.wc,.timer,.ttl,.lab,.bar,.rs,.more,.fig,.figs{display:none!important}'
         '.q,.card,article{break-inside:avoid;page-break-inside:avoid}'
         '.bpart,.qgroup,.passage{break-inside:auto;page-break-inside:auto}'
         '.q,.bpart,.card{background:#fff!important;border-color:#bbb!important;color:#000!important}'
         '.opt,.opts button{border:1px solid #999!important;background:#fff!important;color:#000!important}'
         'textarea,input{background:#fff!important;color:#000!important;border:1px solid #999!important}'
         '.ans{display:none!important}'
         'a{color:#000!important;text-decoration:none}'
         '@page{margin:14mm}'
         '}'

         '#fsz{font-weight:600;letter-spacing:.5px}'
         'html.fs-1{zoom:1.12}html.fs-2{zoom:1.26}'
         '.mrow .idx{min-width:2.2em}</style>')

SCRIPT = ('<script>(function(){var K="eng2.fs",v=0;try{v=parseInt(localStorage.getItem(K)||"0",10)||0}catch(e){v=0}'
          'function ap(){var h=document.documentElement;h.classList.toggle("fs-1",v===1);h.classList.toggle("fs-2",v===2);'
          'var b=document.getElementById("fsz");if(b)b.setAttribute("aria-label","Text size: "+(v===0?"normal":v===1?"large":"largest"));}'
          'ap();document.addEventListener("click",function(e){var t=e.target;while(t&&t!==document.body){'
          'if(t.id==="fsz"){v=(v+1)%3;try{localStorage.setItem(K,v)}catch(e2){}ap();e.preventDefault();return}t=t.parentNode}});})();</script>')

BTN = '<button class="tbtn" id="fsz" type="button" aria-label="Text size: normal">Aa</button>'


def words_row(prefix):
    return ('<a class="mrow" href="%swords.html"><span class="idx">Aa</span>'
            '<span class="nm">Words<span class="ck" data-ck></span></span></a>' % prefix)


def main():
    icons = texts = sizes = menus = 0
    for p in sorted(OUT.rglob("*.html")):
        s = p.read_text(encoding="utf-8", errors="ignore")
        orig = s
        rel = p.relative_to(OUT)
        prefix = "" if len(rel.parts) == 1 else "../"

        # 1. glyphs inside controls become SVG
        s, n = re.subn(r'(<button class="pbtn"[^>]*>)\s*(?:&#9654;|▶)\s*',
                       lambda m: m.group(1) + SVG["play"] + " ", s)
        icons += n
        s, n = re.subn(r'(<a class="tbtn"[^>]*aria-label="Back"[^>]*>)\s*(?:&#8592;|←)\s*(</a>)',
                       lambda m: m.group(1) + SVG["back"] + m.group(2), s)
        icons += n
        s, n = re.subn(r'(<button class="x"[^>]*>)\s*(?:&#10005;|✕)\s*(</button>)',
                       lambda m: m.group(1) + SVG["close"] + m.group(2), s)
        icons += n

        # 2. geometric marks left in running text keep text presentation
        head, sep, tail = s.partition("</head>")
        def vs15(m):
            return m.group(0) + "\ufe0e"
        body = re.sub(r"[▶✓✗□■●](?!\ufe0e)", vs15, tail) if sep else s
        if sep:
            s = head + sep + body
        texts += len(re.findall(r"[\u25b6\u2713\u2717\u25a1\u25a0\u25cf]\ufe0e", s))

        # 3. text-size control in the top bar
        if 'id="fsz"' not in s:
            if 'id="morebtn"' in s:
                s = s.replace('<button class="tbtn" id="morebtn"', BTN + '<button class="tbtn" id="morebtn"', 1)
                sizes += 1
            elif '<div class="ttl">' in s:
                s = re.sub(r'(<div class="ttl">.*?</div>)', lambda m: m.group(1) + BTN, s, count=1, flags=re.S)
                sizes += 1
            elif '<div class="lg">Sparkles English</div>' in s:
                s = s.replace('<div class="lg">Sparkles English</div>',
                              '<div class="lg">Sparkles English</div>' + BTN, 1)
                sizes += 1

        # 4. Words reachable from the menu
        if 'words.html"' not in s.split('</head>')[-1][:20000] and '<div class="sheet">' in s:
            s = re.sub(r'(<a class="mrow"[^>]*>.*?</a>)(?=\s*</div>)', lambda m: m.group(1) + words_row(prefix), s, count=1, flags=re.S)
            menus += 1

        if STYLE not in s and "</head>" in s:
            s = s.replace("</head>", STYLE + "</head>", 1)
        if 'id="fsz"' in s and SCRIPT not in s and "</body>" in s:
            s = s.replace("</body>", SCRIPT + "</body>", 1)

        if s != orig:
            p.write_text(s, encoding="utf-8")
    print("ui-fix: %d control glyphs to SVG, %d marks forced to text, %d size controls, %d Words rows" % (icons, texts, sizes, menus))


if __name__ == "__main__":
    main()
