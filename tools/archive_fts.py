import json,urllib.parse,subprocess,sys
def q(query, rows=10):
    url="https://archive.org/services/search/beta/page_production/?user_query="+urllib.parse.quote(query)+f"&hits_per_page={rows}&page=1&aggregations=false&service_backend=fts"
    out=subprocess.run(["curl","-s","-m","25",url],capture_output=True,text=True).stdout
    d=json.loads(out)
    h=d.get('response',{}).get('body',{}).get('hits',{})
    print("###",query,"total=",h.get('total'))
    for it in (h.get('hits') or []):
        f=it.get('fields',{})
        print("  ID:",f.get('identifier'),"|",str(f.get('title'))[:60],"| pages:",it.get('page'), f.get('page_num'))
        for s in (it.get('highlight',{}) or {}).get('text',[]):
            print("   *",s.replace("\n"," / "))
    print()
for a in sys.argv[1:]: q(a)
