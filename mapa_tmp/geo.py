import json, time, re, urllib.request, urllib.parse, sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open('site/data/boletim.json',encoding='utf-8'))
UA={"User-Agent":"balneabilidade-pb-estudo/1.0"}
def q(**kw):
    url="https://nominatim.openstreetmap.org/search?"+urllib.parse.urlencode({**kw,"format":"json","limit":1,"countrycodes":"br"})
    time.sleep(1.1)
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=20))
    except Exception as e:
        return None
    return (float(r[0]["lat"]),float(r[0]["lon"]),r[0]["display_name"][:70]) if r else None
out={}
praias={}
for p in d['pontos']: praias.setdefault((p['municipio'],p['praia']),None)
for (m,pr) in praias:
    nomes=re.split(r",| e ",pr)
    nomes=[n.strip() for n in nomes if n.strip()]
    res=None
    for n in nomes:
        res=q(q=f"Praia {n}, {m}, Paraíba") or q(q=f"{n}, {m}, Paraíba")
        if res: break
    out[f"{m}|{pr}"]=res
    print(m,"|",pr,"->",res,flush=True)
json.dump(out,open('mapa_tmp/anchors.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
