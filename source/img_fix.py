import json,os,re,subprocess,time,urllib.parse
API="https://commons.wikimedia.org/w/api.php"
OUTD="/downloads/english/page/out/img"
UA="InstinctSchoolSite/1.0 (educational)"
BAD=re.compile(r'(map|logo|diagram|chart|poster|cover|icon|sign|graph|plot|seal|cigarette|wallet|army|soldier|military|war|weapon|gun|statue|monument|painting|museum|gallery|engraving|lithograph|drawing|portrait of|art project|national gallery)',re.I)
man=json.load(open("/downloads/english/page/img_manifest.json"))
seen={v["title"] for d in man.values() for v in d.values() if v}
JOBS=[("4","vocab","dictionary page words"),("2","listening","person wearing headphones")]
def pick(q):
    url=API+"?"+urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrnamespace":"6",
        "gsrlimit":"20","gsrsearch":q+" filetype:bitmap","prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":"1000"})
    d=json.loads(subprocess.run(["curl","-sS","-A",UA,url],capture_output=True,text=True).stdout)
    pages=(d.get("query") or {}).get("pages") or {}
    for pid,pg in pages.items():
        t=pg.get("title","")
        if t in seen or BAD.search(t): continue
        ii=(pg.get("imageinfo") or [{}])[0]
        w,h=ii.get("width") or 0,ii.get("height") or 0
        if w<700 or h<400: continue
        em=ii.get("extmetadata") or {}
        lic=(em.get("LicenseShortName") or {}).get("value","")
        if not lic or not ii.get("thumburl"): continue
        art=re.sub(r"<[^>]+>","",(em.get("Artist") or {}).get("value","") or "").strip()
        return {"title":t,"thumb":ii["thumburl"],"page":ii.get("descriptionurl"),"license":lic,"artist":art}
    return None
for lesson,slot,q in JOBS:
    b=pick(q)
    if not b:
        print(lesson,slot,"NONE",flush=True); time.sleep(1.2); continue
    name="l%s_%s.jpg"%(lesson,slot); dst=os.path.join(OUTD,name)
    subprocess.run(["curl","-sS","-A",UA,"-o",dst,b["thumb"]],check=True)
    tmp=dst+".tmp.jpg"
    for qual in (82,74,66,58,50):
        subprocess.run(["/opt/instinct/media/bin/magick",dst,"-resize","800x","-strip","-interlace","Plane",
                        "-define","jpeg:extent=76kb","-quality",str(qual),"jpg:"+tmp],check=True)
        if os.path.getsize(tmp)<=80000: break
    os.replace(tmp,dst)
    if os.path.getsize(dst)>80000:
        print(lesson,slot,"TOOBIG",flush=True); os.remove(dst); continue
    seen.add(b["title"])
    man[lesson][slot]={"file":"img/"+name,"title":b["title"],"page":b["page"],"license":b["license"],
                       "artist":b["artist"],"query":q,"bytes":os.path.getsize(dst)}
    print(lesson,slot,b["title"],flush=True)
    time.sleep(1.2)
json.dump(man,open("/downloads/english/page/img_manifest.json","w"),ensure_ascii=False,indent=1)
