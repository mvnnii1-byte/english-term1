import io, re

# 1) rtlfix: keep a bracket that opens a Latin run inside the isolated run
p = 'rtlfix.py'
s = open(p, encoding='utf-8').read()
old = "RUN = re.compile(r'[A-Za-z0-9][A-Za-z0-9 \\t,.;:+\\-=/()\\'\\u2019\\u2018]*[A-Za-z0-9.)]|[A-Za-z0-9]')"
new = "RUN = re.compile(r'[A-Za-z0-9(][A-Za-z0-9 \\t,.;:+\\-=/()\\'\\u2019\\u2018]*[A-Za-z0-9.)]|[A-Za-z0-9]')"
assert s.count(old) == 1, ('rtlfix RUN', s.count(old))
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('rtlfix patched')

# 2) quiz: only unanswered questions, and say so when there are fewer than ten
p = 'app.js'
s = open(p, encoding='utf-8').read()
old = """    var fresh=all.filter(function(x){return !S.q[x.id]});
    var pool=fresh.length>=10?fresh:all;"""
new = """    var fresh=all.filter(function(x){return !S.q[x.id]});
    var box0=document.getElementById('quiz');
    if(fresh.length<10){
      if(box0)box0.innerHTML='<div class="kcard"><div class="kh"><div class="kt">Not enough new questions yet</div>'+
        '<div class="kp"><span class="num">'+fresh.length+'</span> left</div></div>'+
        '<div class="ka">A quiz needs 10 questions you have not answered yet. Answer more in your lessons and come back.</div>'+
        '<a class="btn" href="../unit1.html">Open a lesson</a></div>';
      var sc0=document.getElementById('score');if(sc0)sc0.innerHTML='';
      return;
    }
    var pool=fresh;"""
assert s.count(old) == 1, ('quiz', s.count(old))
s = s.replace(old, new)
open(p, 'w', encoding='utf-8').write(s)
print('app.js quiz patched')

# 3) the finish bar talks about sections, not mastery
p = 'build3.py'
s = open(p, encoding='utf-8').read()
old = "'<div class=\"donebar\"><div class=\"dl\">Lesson done \u2713</div>'"
new = "'<div class=\"donebar\"><div class=\"dl\">All 5 sections finished</div>'"
assert s.count(old) == 1, ('build3 donebar', s.count(old))
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('build3 patched')
