"""Audit baca sahaja @sararaelebgul: skop token + kira post di profil. Tak post/padam apa-apa."""
import collections,json,os,re,urllib.error,urllib.parse,urllib.request
T=os.environ["THREADS_VITALIQ_ACCESS_TOKEN"].strip();B="https://graph.threads.net/v1.0/"
def g(p,**q):
    q["access_token"]=T
    try:
        with urllib.request.urlopen(B+p+"?"+urllib.parse.urlencode(q),timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e: return {"error":e.read().decode(errors="replace").replace(T,"***")[:300]}
print("USER",g("me",fields="username").get("username"))
d=g("debug_token",input_token=T); print("SCOPES",d.get("data",{}).get("scopes"),"EXP",d.get("data",{}).get("expires_at"),d.get("error"))
n=collections.Counter();after=None;dates=[];total=0
state=json.load(open("state/posted.json"));auto={v.get("media_id") for k,v in state.items() if k.startswith("vitaliq:")}
while True:
    q=dict(fields="id,text,timestamp,media_type",limit=100)
    if after:q["after"]=after
    r=g("me/threads",**q)
    if "error" in r: print("ERR",r["error"]);break
    for p in r.get("data",[]):
        t=(p.get("text") or "").lower();total+=1;dates.append(p["timestamp"])
        prod=[a for a,b in (("vitaliq","vitaliq"),("kopi",r"kopi latte|lebgul"),("seaoil","sea ?oil")) if re.search(b,t)]
        n["produk:"+("+".join(prod) or "tiada nama produk")]+=1
        n["jenis:"+p.get("media_type","?")]+=1
        n["auto" if p["id"] in auto else "manual"]+=1
    after=r.get("paging",{}).get("cursors",{}).get("after")
    if not after or not r.get("data"):break
print("TOTAL",total,min(dates,default=None),max(dates,default=None));print(json.dumps(n,indent=1))
