import json,os,re,subprocess,time,urllib.parse
API="https://commons.wikimedia.org/w/api.php"
OUTD="/downloads/english/page/out/img"
UA="InstinctSchoolSite/1.0 (educational; contact: site@example.org)"
SLOTS={
 1:[("topic","mobile phone hand"),("passage","young woman reading a book"),("skills","student writing notebook"),
    ("grammar","open book pages text"),("vocab","dictionary"),("reading","woman reading newspaper"),("listening","headphones white background")],
 2:[("topic","healthy food salad"),("passage","fruit vegetables market stall"),("skills","study group library"),
    ("grammar","pencil paper desk"),("vocab","dictionary book"),("reading","newspaper reading"),("listening","headphones audio")],
 3:[("topic","volunteers park cleanup"),("passage","park bench trees"),("skills","students group discussion"),
    ("grammar","library books shelf"),("vocab","open book pages"),("reading","vegetable garden"),("listening","microphone studio")],
 4:[("topic","student exam classroom"),("passage","classroom students desks"),("skills","writing notes hand"),
    ("grammar","chalkboard texture"),("vocab","book page text"),("reading","friends talking"),("listening","headphones listening")],
}
BAD=re.compile(r'(map|logo|diagram|chart|poster|cover|icon|sign|graph|plot|seal|coat of arms|cigarette|wallet|army|soldier|military|war|weapon|gun)',re.I)
seen=set(); manifest={}
def api(params):
    url=API+"?"+urllib.parse.urlencode(params)
    r=subprocess.run(["curl","-sS","-A",UA,url],capture_output=True,text=True)
    return json.loads(r.stdout)
def pick(q):
    d=api({"action":"query","format":"json","generator":"search","gsrnamespace":"6","gsrlimit":"15",
           "gsrsearch":q+" filetype:bitmap","prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":"1000"})
    pages=(d.get("query") or {}).get("pages") or {}
    best=None
    for pid,pg in pages.items():
        t=pg.get("title","")
        if t in seen or BAD.search(t): continue
        ii=(pg.get("imageinfo") or [{}])[0]
        w,h=ii.get("width") or 0, ii.get("height") or 0
        if w<700 or h<450: continue
        ar=w/max(h,1)
        if not (0.6<=ar<=2.4): continue
        em=ii.get("extmetadata") or {}
        lic=(em.get("LicenseShortName") or {}).get("value","")
        if not lic: continue
        score=abs(ar-1.6)
        if best is None or score<best[0]:
            art=re.sub(r"<[^>]+>","",(em.get("Artist") or {}).get("value","") or "").strip()
            best=(score,t,ii.get("thumburl"),ii.get("descriptionurl"),lic,art)
    return best
def save(lesson,slot,q):
    for attempt in range(2):
        try:
            b=pick(q)
        except Exception as e:
            time.sleep(2); continue
        if not b: return None
        _,title,thumb,page,lic,art=b
        name="l%d_%s.jpg"%(lesson,slot)
        dst=os.path.join(OUTD,name)
        subprocess.run(["curl","-sS","-A",UA,"-o",dst,thumb],check=True)
        for qual in (82,74,66,58):
            subprocess.run(["/opt/instinct/media/bin/magick",dst,"-resize","800x","-strip","-interlace","Plane",
                            "-quality",str(qual),dst],check=True)
            if os.path.getsize(dst)<=80000: break
        if os.path.getsize(dst)>80000:
            os.remove(dst); return None
        seen.add(title)
        return {"file":"img/"+name,"title":title,"page":page,"license":lic,"artist":art,"query":q,
                "bytes":os.path.getsize(dst)}
    return None
prev=json.load(open("/downloads/english/page/img_manifest.json")) if os.path.exists("/downloads/english/page/img_manifest.json") else {}
KEEP=set()
KEEP={(n,k) for n,v in (json.load(open("/downloads/english/page/img_manifest.json")).items()) for k,x in v.items() if x}
for _n,_s in (prev or {}).items():
    for _k,_v in (_s or {}).items():
        if _v: seen.add(_v["title"])
for n,slots in SLOTS.items():
    for slot,q in slots:
        if (n,slot) in KEEP and prev.get(str(n),{}).get(slot):
            print(n,slot,"kept",flush=True); manifest.setdefault(str(n),{})[slot]=prev[str(n)][slot]; continue
        r=save(n,slot,q)
        print(n,slot,q,"->",(r or {}).get("title","NONE"),flush=True)
        manifest.setdefault(str(n),{})[slot]=r
        time.sleep(1.1)
json.dump(manifest,open("/downloads/english/page/img_manifest.json","w"),ensure_ascii=False,indent=1)
