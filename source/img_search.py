import json,sys,urllib.parse,subprocess
API="https://commons.wikimedia.org/w/api.php"
def search(q,limit=8):
    p={"action":"query","format":"json","generator":"search","gsrnamespace":"6","gsrlimit":str(limit),
       "gsrsearch":q+" filetype:bitmap","prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":"800"}
    url=API+"?"+urllib.parse.urlencode(p)
    r=subprocess.run(["curl","-sS","-A","InstinctSite/1.0 (education)",url],capture_output=True,text=True)
    try: d=json.loads(r.stdout)
    except Exception: print("ERR",q,r.stdout[:200]); return []
    pages=(d.get("query") or {}).get("pages") or {}
    out=[]
    for pid,pg in pages.items():
        ii=(pg.get("imageinfo") or [{}])[0]
        em=ii.get("extmetadata") or {}
        out.append({"title":pg.get("title"),"w":ii.get("width"),"h":ii.get("height"),
                    "thumb":ii.get("thumburl"),"page":ii.get("descriptionurl"),
                    "lic":(em.get("LicenseShortName") or {}).get("value",""),
                    "artist":(em.get("Artist") or {}).get("value","")})
    return out
if __name__=="__main__":
    for q in sys.argv[1:]:
        print("==",q)
        for r in search(q):
            print("   ",r["title"],r["w"],"x",r["h"],"|",r["lic"])
