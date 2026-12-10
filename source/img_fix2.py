import json,os,re,subprocess,time,urllib.parse
API="https://commons.wikimedia.org/w/api.php"; OV="https://api.openverse.org/v1/images/"
OUTD="/downloads/english/page/out/img"; UA="InstinctSchoolSite/1.0 (educational)"
KW={
("1","topic"):"phone smartphone mobile selfie instagram teen",
("1","passage"):"read book magazine woman",
("1","skills"):"writ notebook note student desk",
("1","grammar"):"book page text grammar learn",
("1","vocab"):"dictionary word vocabulary book page",
("1","reading"):"read newspaper magazine",
("1","listening"):"headphone earphone listen audio",
("2","topic"):"food salad vegetable fruit meal health",
("2","passage"):"vegetable fruit market food",
("2","skills"):"student study library classroom",
("2","grammar"):"notebook pencil writ desk book",
("2","vocab"):"dictionary word book page",
("2","reading"):"newspaper read news",
("2","listening"):"headphone earphone listen audio",
("3","topic"):"volunteer community cleanup help",
("3","passage"):"park tree path garden",
("3","skills"):"student discussion workshop classroom group",
("3","grammar"):"book shelf library",
("3","vocab"):"book page dictionary text",
("3","reading"):"garden vegetable plant",
("3","listening"):"microphone studio radio audio",
("4","topic"):"exam classroom student test",
("4","passage"):"classroom student desk school",
("4","skills"):"writ note hand paper",
("4","grammar"):"chalkboard blackboard classroom board",
("4","vocab"):"dictionary word book page",
("4","reading"):"friend talk conversation people",
("4","listening"):"headphone earphone listen audio",
}
Q={k:" ".join(v.split()[:3]) for k,v in KW.items()}
man=json.load(open("img_manifest.json"))
def ok(key,title):
    t=(title or "").lower()
    return any(w in t for w in KW[key].split())
def fetch_commons(q):
    url=API+"?"+urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrnamespace":"6",
        "gsrlimit":"20","gsrsearch":q+" filetype:bitmap","prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":"1000"})
    raw=subprocess.run(["curl","-sS","-A",UA,url],capture_output=True,text=True).stdout
    try: d=json.loads(raw)
    except Exception: return []
    out=[]
    for pid,pg in ((d.get("query") or {}).get("pages") or {}).items():
        ii=(pg.get("imageinfo") or [{}])[0]; em=ii.get("extmetadata") or {}
        lic=(em.get("LicenseShortName") or {}).get("value","")
        if not lic or not ii.get("thumburl"): continue
        out.append({"title":pg.get("title",""),"url":ii["thumburl"],"page":ii.get("descriptionurl"),
                    "license":lic,"artist":re.sub(r"<[^>]+>","",(em.get("Artist") or {}).get("value","") or "").strip()})
    return out
def fetch_openverse(q):
    url=OV+"?"+urllib.parse.urlencode({"q":q,"page_size":"20"})
    raw=subprocess.run(["curl","-sS","-A",UA,url],capture_output=True,text=True).stdout
    try: d=json.loads(raw)
    except Exception: return []
    out=[]
    for r in d.get("results") or []:
        u=r.get("url") or r.get("thumbnail")
        if not u: continue
        out.append({"title":r.get("title") or "","url":u,"page":r.get("foreign_landing_url") or r.get("url"),
                    "license":(r.get("license") or "").upper(),"artist":r.get("creator") or ""})
    return out
def save(name,item):
    dst=os.path.join(OUTD,name); tmp=dst+".t.jpg"
    subprocess.run(["curl","-sSL","-A",UA,"-o",dst,item["url"]],check=False)
    if not os.path.exists(dst) or os.path.getsize(dst)<8000: return 0
    for qq in (82,74,66,58,50):
        subprocess.run(["/opt/instinct/media/bin/magick",dst,"-resize","800x","-strip","-interlace","Plane",
                        "-define","jpeg:extent=76kb","-quality",str(qq),"jpg:"+tmp],check=False)
        if os.path.exists(tmp) and os.path.getsize(tmp)<=80000: break
    if not os.path.exists(tmp) or os.path.getsize(tmp)>80000: return 0
    os.replace(tmp,dst); return os.path.getsize(dst)
used={v["title"] for d in man.values() for v in d.values() if v}
for (n,slot),kw in KW.items():
    cur=man[n].get(slot)
    if cur and ok((n,slot),cur["title"]):
        continue
    got=None
    for src,fn in (("commons",fetch_commons),("openverse",fetch_openverse)):
        for it in fn(Q[(n,slot)]):
            if it["title"] in used or not ok((n,slot),it["title"]): continue
            if re.search(r'(logo|map|diagram|chart|poster|icon|sign|statue|painting|museum|gallery|engraving)',it["title"],re.I): continue
            size=save("l%s_%s.jpg"%(n,slot),it)
            if size:
                got={"file":"img/l%s_%s.jpg"%(n,slot),"title":it["title"],"page":it["page"],"license":it["license"],
                     "artist":it["artist"],"source":src,"bytes":size}
                used.add(it["title"]); break
        if got: break
        time.sleep(0.8)
    man[n][slot]=got
    print(n,slot,"->",(got or {}).get("title","EMPTY"),flush=True)
    time.sleep(0.8)
json.dump(man,open("img_manifest.json","w"),ensure_ascii=False,indent=1)
