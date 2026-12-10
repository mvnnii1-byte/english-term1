p = 'app.js'
s = open(p, encoding='utf-8').read()
n = s.count('if(cb)cb(a,ok);')
print('call sites', n)
s = s.replace('if(cb)cb(a,ok);', 'if(cb)cb(a,ok);\n        try{if(window.__paint)window.__paint()}catch(e){}')
open(p, 'w', encoding='utf-8').write(s)

p = 'build3.py'
s = open(p, encoding='utf-8').read()
old = "function each(sel,fn){Array.prototype.forEach.call(document.querySelectorAll(sel),fn);}"
new = old + "\nwindow.__paint=function(){try{paint()}catch(e){}};"
assert s.count(old) == 1
open(p, 'w', encoding='utf-8').write(s.replace(old, new))
print('paint exposed')
