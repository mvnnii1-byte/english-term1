"""Verified L15 non-audio tasks and Arabic, from Sparkles printed pages."""
from html import escape
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
OUT = HERE / 'out/l15'

GRAMMAR = [
    ('l15-g-1', 'The students ........ phones are nearby perform worse. (who / whose)', 'whose', 'مستوى الطلاب الذين تكون هواتفهم قريبة يكون أضعف.', 'Use “whose” because the phones belong to the students.', ['who','whose']),
    ('l15-g-2', 'Apps ........ collect data are not free. (who / which)', 'which', 'التطبيقات التي تجمع البيانات ليست مجانية.', 'Use “which” for things, in this case apps.', ['who','which']),
    ('l15-g-3', 'If you ........ (ignore) notifications, you will focus better.', 'ignore', 'إذا ........ (تجاهل) الإشعارات فستركز بشكل أفضل.', 'The first conditional uses the present simple in the if-clause.', []),
    ('RW15.4', 'If I ........ (be) you, I would turn off autoplay.', 'were', 'لو ........ مكانك لأوقفت التشغيل التلقائي.', 'Use “were” in the second-conditional expression “If I were you”.', []),
    ('l15-g-5', 'If the teenager ........ (study) without a phone, he would have passed. (third)', 'had studied', 'لو أن المراهق ........ (ذاكر) من دون هاتف لنجح. (الشرط الثالث)', 'The third conditional takes the past perfect after “if”.', []),
    ('RW15.6', '........ you turn it off, it will distract you. (Unless / If)', 'Unless', '........ تطفئه فسوف يشتت انتباهك. (إلا إذا / إذا)', '“Unless” means “if … not”; it distracts you if you do not turn it off.', ['Unless','If']),
    ('RW15.7', 'Join: The app is free. It collects data. (which)', 'The app, which is free, collects data.', 'اربط الجملتين باستخدام «which»: التطبيق مجاني. إنه يجمع البيانات.', 'The fact that the app is free is extra information, so set it off with commas.', []),
    ('RW15.8', 'Join: The designers built it. They want you online. (who)', 'The designers who built it want you online.', 'اربط الجملتين باستخدام «who»: صممه المصممون. يريدونك أن تبقى متصلاً.', '“Who built it” identifies which designers we mean, so there are no commas.', []),
]
AR_GRAMMAR = [
    'القاعدة: جملة الصلة تصف الاسم الذي قبلها. نستخدم <bdi>who</bdi> للعاقل و<bdi>which</bdi> لغير العاقل و<bdi>that</bdi> للاثنين في الجملة المحددة، و<bdi>whose</bdi> للملكية. في الجملة غير المحددة نضع فاصلتين ولا نستخدم <bdi>that</bdi>. ويمكن حذف الضمير إذا كان مفعولاً به في الجملة المحددة.',
    'القاعدة: الشرط الصفري للحقائق، والأول للمستقبل المحتمل، والثاني لغير المحتمل في الحاضر، والثالث للماضي الذي لم يحدث. لا نستخدم <bdi>will</bdi> في جملة <bdi>if</bdi>. ونستخدم <bdi>were</bdi> مع كل الضمائر في الشرط الثاني.',
]
READ = [
    ('ماذا تعني عبارة «أنت المنتج» في النص؟','The text says the app collects users’ data and sells it to companies that want to advertise to them.'),
    ('ما التمرير اللانهائي؟','The text says the feed never ends, so you can keep scrolling.'),
    ('ما التشغيل التلقائي؟','The text says the next video starts automatically, without pressing play.'),
    ('ما أثر الإشعار حتى إن لم تفتحه؟','The text says even receiving a notification can make it harder to focus.'),
    ('ما الفرق لدى الطلاب الذين يبقون هواتفهم قريبة أثناء المذاكرة؟','The text compares them with students who leave their phones in another room and says the first group performs less well.'),
    ('ما الخطوة الأولى للتحكم في عاداتك الرقمية؟','The last paragraph says control starts with knowing that your attention has a value.'),
]
ESSAY = [
    ('هل توافق على أن فهم طريقة عمل التطبيقات يساعد المستخدمين على التحكم في عاداتهم الرقمية؟ اذكر سبباً.', 'The model connects awareness of how apps work to practical choices, such as turning off notifications.'),
    ('كيف يُبقي مصممو التطبيقات المستخدمين متصلين؟ ادعم إجابتك بدليل.', 'The model names two examples from the text: infinite scroll and autoplay.'),
    ('إلى أي مدى تؤثر الإشعارات في التركيز؟ اذكر سبباً ودليلاً من النص.', 'The model uses the text’s point that a notification can distract you even if you never open it.'),
    ('هل ينصح الكاتب المستخدمين بتجنب التطبيقات تماماً؟ برّر إجابتك من النص.', 'The model balances the downsides with benefits such as staying in touch and accessing information.'),
    ('لماذا يُعد إدراك أن للانتباه قيمة الخطوة الأولى للتحكم؟ ادعم إجابتك.', 'The model links awareness to a choice: once users know why apps want their attention, they can protect it.'),
]


def ar(s):
    return f'<p class="bp" dir="rtl" lang="ar">{escape(s)}<br><small dir="ltr" lang="en">Our Arabic</small></p>'


def why(s):
    return f'<p class="bp" dir="ltr"><small>Our note · Why</small><br>{escape(s)}</p>'


def update(text,q,edit):
    pat = re.compile(r'<article\b(?=[^>]*\bdata-q="'+re.escape(q)+r'")[\s\S]*?</article>')
    text,n=pat.subn(lambda m:edit(m[0]),text)
    if n!=1: raise ValueError((q,n))
    return text


def card(q,stem,answer,arabic,explanation,opts=(),source='Explanation Book · p305'):
    stem=f'<p class="stem" dir="ltr">{escape(stem)}</p>'+ar(arabic)
    ans=f'<p class="bp" dir="ltr"><b>{escape(answer)}</b></p>'+why(explanation)+f'<div class="where">{source}</div>'
    meta='<div class="meta"><span class="ins">From the book</span></div>'
    if opts:
        idx=opts.index(answer); letter='ab'[idx]
        o=''.join(f'<button type="button" class="opt" data-l="{l}"><span class="ltr">{l}</span><span>{x}</span></button>' for l,x in zip('ab',opts))
        return f'<article class="q" data-q="{q}" data-al="{letter}" data-ans="{escape(answer)}" id="q{q}">{meta}{stem}<div class="opts">{o}</div><div class="ans" data-panel="{q}" style="display:none">{ans}</div></article>'
    return (f'<article class="q qopen" data-q="{q}" data-kind="open" id="q{q}">{meta}{stem}'
            '<textarea class="wans l15write" rows="3" aria-label="Write your answer" placeholder="Write your answer here"></textarea>'
            f'<button class="btn-step rev" type="button">Show the book answer</button><div class="ans" data-panel="{q}" style="display:none">{ans}</div></article>')


def main():
    p=OUT/'grammar.html';s=p.read_text()
    for row in GRAMMAR:s=update(s,row[0],lambda _,row=row:card(*row))
    for i,title in enumerate(['2. Conditional sentences','Complete or rewrite']):
        if i==0:
            ix=s.find(title); ix=s.rfind('<div class="bpart"',0,ix)
        else:
            ix=s.find('<article class="q" data-q="l15-g-1"')
        if ix<0:raise ValueError(title)
        note=f'<div class="bpart"><div class="ins">From the book · Explanation Book · p{304+i}</div><p class="bp" dir="rtl" lang="ar">{AR_GRAMMAR[i]}</p></div>'
        s=s[:ix]+note+('<p class="bp"><b>Complete or rewrite:</b></p>' if i else '')+s[ix:]
    p.write_text(s)
    p=OUT/'reading.html';s=p.read_text()
    d=json.loads((HERE/'l15-reading-refs.json').read_text())
    for i,(arabic,explanation) in enumerate(READ,1):
        def help_read(b):
            b=b.replace('</p>', '</p>'+ar(arabic),1)
            b=re.sub(r'<div class="rule1">.*?</button>',lambda _:why(explanation)+f'<div class="where">Questions Book · p{d[i-1]} | GuideAnswer · p66</div>',b,count=1,flags=re.S)
            return b
        s=update(s,f'15.reading.{i}',help_read)
    p.write_text(s)
    p=OUT/'skills.html';s=p.read_text()
    for i,(arabic,explanation) in enumerate(ESSAY,1):
        def help_essay(b):
            if i==5:
                x=json.loads((HERE/'l15-essay5.json').read_text());return card('15.skills.5',x['wording'],x['answer'],arabic,explanation,source='Questions Book · p273 | GuideAnswer · p66')
            return b.replace('</p>', '</p>'+ar(arabic),1).replace('<div class="where">',why(explanation)+'<div class="where">',1)
        s=update(s,f'15.skills.{i}',help_essay)
    p.write_text(s)
    print('L15: 8 grammar tasks, 6 reading cards and 5 essay cards checked and supported')


if __name__=='__main__':main()
