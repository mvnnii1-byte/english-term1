# -*- coding: utf-8 -*-
"""Dashboard page: one big number, one action, then a ledger table."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from css import CSS

HTML = f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>لوحة التقدم — الوحدة 1</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&family=IBM+Plex+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}
.dwrap{{max-width:860px;margin:0 auto;padding:40px 20px 60px}}
.big{{display:flex;align-items:flex-end;gap:18px;margin:6px 0 4px}}
.bignum{{font-family:var(--mono);font-size:56px;line-height:.9;font-weight:500;letter-spacing:-.02em;color:var(--accent);direction:ltr}}
.biglab{{font-family:var(--ar);font-size:13px;color:var(--muted);padding-bottom:6px}}
.hr{{height:1px;background:var(--line);margin:26px 0}}
table.ledger{{width:100%;border-collapse:collapse}}
table.ledger th,table.ledger td{{text-align:right;padding:13px 8px;border-bottom:1px solid var(--line);font-family:var(--ar);font-size:14px;font-variant-numeric:tabular-nums}}
table.ledger th{{font-family:var(--mono);font-size:10.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);font-weight:400}}
table.ledger td.n{{font-family:var(--mono);direction:ltr;text-align:left;color:var(--ink)}}
table.ledger td.dim{{color:var(--muted)}}
.btn{{display:inline-block;background:var(--accent);color:#0A0A0A;border:0;padding:13px 22px;font-family:var(--ar);font-size:14px;font-weight:600;text-decoration:none}}
.note{{font-family:var(--ar);font-size:12px;color:var(--muted);margin-top:18px;line-height:1.9}}
</style></head><body>
<div class="dwrap">
 <div class="ins">SPARKLES · ENGLISH · TERM 1</div>
 <h1 style="font-family:var(--ar);font-size:24px;font-weight:600;margin:8px 0 26px">الوحدة 1 · الرفاهية والإعلام</h1>

 <div class="ins ar2">دقة الإجابات</div>
 <div class="big"><div class="bignum" data-acc>—</div><div class="biglab"><span data-done class="num">0</span> من 236 سؤال</div></div>
 <a class="btn" href="lesson1.html">كمّل الدرس 1</a>

 <div class="hr"></div>
 <div class="ins ar2" style="margin-bottom:10px">سجل التقدم</div>
 <table class="ledger">
   <thead><tr><th>الدرس</th><th>كلمات متذكرة</th><th>أسئلة</th><th>الدقة</th><th>آخر مرة</th></tr></thead>
   <tbody>
     <tr><td>الدرس 1 — Social Media and Self-Image</td><td class="n" data-w>0 / 63</td><td class="n" data-q>0 / 236</td><td class="n" data-a>—</td><td class="n dim" data-t>—</td></tr>
     <tr><td class="dim">الدرس 2 — Exploring Modern Lifestyles</td><td class="n dim">—</td><td class="n dim">—</td><td class="n dim">—</td><td class="n dim">—</td></tr>
     <tr><td class="dim">الدرس 3 — Shared Responsibility</td><td class="n dim">—</td><td class="n dim">—</td><td class="n dim">—</td><td class="n dim">—</td></tr>
     <tr><td class="dim">الدرس 4 — Living Under Pressure</td><td class="n dim">—</td><td class="n dim">—</td><td class="n dim">—</td><td class="n dim">—</td></tr>
   </tbody>
 </table>
 <div class="note">كل الأرقام دي محفوظة على جهازك بس (localStorage). مفيش حساب ومفيش سيرفر ومفيش حاجة بتطلع من المتصفح.</div>
</div>
<script>
const KEY='eng2.v1';
const S=JSON.parse(localStorage.getItem(KEY)||'{{}}');
const q=S.q||{{}}, v=S.v||{{}};
let done=0,right=0,last=0;
for(const k in q){{done++; if(q[k].ok)right++; if(q[k].t&&q[k].t>last)last=q[k].t;}}
const rec=Object.values(v).filter(x=>x==='recalled').length;
const acc=done?Math.round(right/done*100):null;
document.querySelector('[data-acc]').textContent=acc===null?'—':acc+'%';
document.querySelector('[data-done]').textContent=done;
document.querySelector('[data-w]').textContent=rec+' / 63';
document.querySelector('[data-q]').textContent=done+' / 236';
document.querySelector('[data-a]').textContent=acc===null?'—':acc+'%';
if(last){{var d0=new Date(last);document.querySelector('[data-t]').textContent=d0.getFullYear()+'/'+(d0.getMonth()+1)+'/'+d0.getDate();}}
</script>
</body></html>"""

if __name__ == "__main__":
    p = os.path.join(HERE, "index.html")
    open(p, "w").write(HTML)
    print("index.html", os.path.getsize(p))
