p = 'app.js'
s = open(p, encoding='utf-8').read()

old = """    var fresh=all.filter(function(x){return !S.q[x.id]});
    var box0=document.getElementById('quiz');
    if(fresh.length<10){
      if(box0)box0.innerHTML='<div class="kcard"><div class="kh"><div class="kt">Not enough new questions yet</div>'+
        '<div class="kp"><span class="num">'+fresh.length+'</span> left</div></div>'+
        '<div class="ka">A quiz needs 10 questions you have not answered yet. Answer more in your lessons and come back.</div>'+
        '<a class="btn" href="../unit1.html">Open a lesson</a></div>';
      var sc0=document.getElementById('score');if(sc0)sc0.innerHTML='';
      return;
    }
    var pool=fresh;
    var pick=[],used={};
    while(pick.length<10&&pool.length&&Object.keys(used).length<pool.length){
      var i=Math.floor(Math.random()*pool.length);
      if(used[i])continue;used[i]=1;pick.push(pool[i]);
    }
    var box=document.getElementById('quiz');
    if(!box)return;
    var right=0,answeredN=0;
    box.innerHTML=pick.map(qcard).join('');
    var r0=restore(box);right=r0.ok;answeredN=r0.n;"""

new = """    var fresh=all.filter(function(x){return !S.q[x.id]});
    var review=fresh.length===0;
    var pool=review?all:fresh;
    var want=Math.min(10,pool.length);
    var pick=[],used={};
    while(pick.length<want&&pool.length&&Object.keys(used).length<pool.length){
      var i=Math.floor(Math.random()*pool.length);
      if(used[i])continue;used[i]=1;pick.push(pool[i]);
    }
    var box=document.getElementById('quiz');
    if(!box)return;
    var sub=document.querySelector('.dhead .dsub');
    if(sub){
      if(review)sub.textContent='Review quiz \\u00b7 questions you have answered before';
      else if(pick.length<10)sub.textContent=pick.length+' questions available \\u00b7 only unanswered questions count';
      else sub.textContent='10 questions you have not answered yet. Only those count toward your score.';
    }
    var right=0,answeredN=0;
    box.innerHTML=pick.map(qcard).join('');
    var r0=review?{n:0,ok:0}:restore(box);right=r0.ok;answeredN=r0.n;"""
assert s.count(old) == 1, ('quiz block', s.count(old))
s = s.replace(old, new)

old2 = "          if(t)t.textContent=ok?'Done \\u00b7 postponed to next time':'Needs review again tomorrow';"
new2 = """          if(t){
            var gone=ok&&S.redo[id]&&S.redo[id].done;
            t.textContent=gone?'Done \\u00b7 leaves the list':(ok?'Done \\u00b7 postponed to next time':'Needs review again tomorrow');
          }"""
assert s.count(old2) == 1, ('redo msg', s.count(old2))
s = s.replace(old2, new2)
open(p, 'w', encoding='utf-8').write(s)
print('app.js quiz + redo message patched')
