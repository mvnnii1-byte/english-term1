"""Restore the Explanation Book's original L15 review table and model layout."""
from html import escape
from pathlib import Path
import re

OUT=Path(__file__).resolve().parent/'out/l15/skills.html'
ROWS=[
 ('1. Introduction','Names the subject, gives essential background and states your overall impression in one sentence.','... is a [type] designed for ... / This review looks at ... / At first glance, ... appears to ... / Overall, it seems to be ...','المقدمة: سمِّ موضوع المراجعة وقدّم خلفية أساسية وانطباعك العام.'),
 ('2. Positives','Describes strengths with examples or evidence and explains why each is good.','One of its greatest strengths is ... / What makes it particularly impressive is ... / A useful feature is ... / It helps users to ...','الإيجابيات: اذكر نقاط القوة، وادعمها بأمثلة أو أدلة واشرح فائدتها.'),
 ('3. Negatives','Discusses weaknesses fairly, with a balanced tone. Not too harsh.','It is worth noting that ... / However, it is not without its flaws. / A significant drawback is ... / One limitation is ...','السلبيات: ناقش نقاط الضعف بإنصاف وبنبرة متوازنة.'),
 ('4. Conclusion','Summarises the judgment, says who it suits and why, ends with a memorable sentence.','Overall, I would recommend ... to ... / In conclusion, ... is suitable for ... / I would not recommend it for ...','الخاتمة: لخّص حكمك، واذكر من يناسبه الموضوع ولماذا، وأنهِ المراجعة بجملة يسهل تذكرها.'),
]
INTRO=('A review is a critical evaluation of a book, product, service, performance or piece of writing. It gives an informed '
       'opinion that helps readers decide whether to use or avoid the subject. A good review is balanced and professional: it '
       'gives information, examples and a personal judgment.')
MODEL=[
 'At first glance, StudyPlan appears to be a simple app designed for teenagers who want to organise their time. It lets users enter exams and tasks and sends reminders.',
 'One of its greatest strengths is that it helps students plan each day in a few minutes. A useful feature is the weekly summary, which shows how much time was spent on each subject.',
 'However, it is not without its flaws. Too many notifications can affect concentration, and some features are available only in the paid version.',
 'Overall, I would recommend this app to students who want a simple way to organise their study time, but I would turn off most notifications.',
]
QUEST='Follow the four parts of a review. Write 150 to 180 words.'


def main():
    s=OUT.read_text(); pattern=r'<p class="bp">Writing Guide · The review.*?<div class="lbls">9\. JRE worked model</div>'
    group=re.search(pattern,s,re.S)
    if not group:raise ValueError('L15 printed review excerpt missing')
    checklist=re.search(r'(<div class="chk".*?</div>)(?=<p class="bp">subject and give an impression)',group[0],re.S)
    if not checklist:
        ix=group[0].find('Does the introduction name the subject'); start=group[0].rfind('<div',0,ix); print(group[0][max(start-150,0):start+160]); raise ValueError('L15 original checklist missing')
    review='<div data-review-book><h3>Writing Guide · The review</h3><p class="bp">'+INTRO+'</p>'
    for title,function,phrases,ar in ROWS:
        review+=f'<div class="bpart"><h4>{title}</h4><p class="bp">{function}</p><p class="bp">{phrases}</p><p class="bp" lang="ar" dir="rtl">{ar}<br><small dir="ltr">Our Arabic</small></p></div>'
    review+='<h3>Model review</h3><h4>A Simple App for Busy Students</h4>'+''.join(f'<p class="bp">{p}</p>' for p in MODEL)+checklist[1]+'</div>'
    s=s[:group.start()]+review+s[group.end():]
    qid='15.writing.review'
    card=(f'<article class="q qopen" data-q="{qid}" data-kind="open" id="q{qid}">'
          '<div class="meta"><span class="ins">Writing · From the book</span></div>'
          f'<p class="stem">{QUEST}</p><p class="bp" lang="ar" dir="rtl">اتبع الأجزاء الأربعة للمراجعة. اكتب من 150 إلى 180 كلمة.<br><small dir="ltr">Our Arabic</small></p>'
          '<textarea class="wans" rows="7" style="width:100%;max-width:100%;box-sizing:border-box" aria-label="Write your review" placeholder="Write your review here"></textarea>'
          f'<button class="btn-step rev" type="button">Show the book model</button><div class="ans" data-panel="{qid}" style="display:none">'
          '<div class="ins">Explanation Book model review</div><h4>A Simple App for Busy Students</h4>'
          +''.join(f'<p class="bp">{p}</p>' for p in MODEL)+
          '<p class="bp"><small>Our note · Why</small><br>The model uses the four required parts in order. The example explains the app’s strengths and weaknesses before making a recommendation.</p>'
          '<div class="where">Explanation Book · pp305–306</div></div></article>')
    loc=s.find('<div data-review-book>');s=s[:loc]+card+s[loc:]
    OUT.write_text(s);print('L15 review: printed layout restored and writing task made answerable')


if __name__=='__main__':main()
