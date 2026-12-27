from pathlib import Path
import json,collections
b=Path('cl_mainline_novelty_deep_20261223/out2')
def get(n):return json.loads((b/'records'/(n+'.json')).read_text('utf8'))
read=get('readings')
it={x['uid']:x for x in get('items_dom')}
scr={x['uid']:x for x in get('screen')}
cr={x['uid'] for x in scr.values() if any('/crossref/' in w for w in x['seen'])}
rows={u:x for x in read for u in x['uids'] if u in cr and x['status']!='读过正文'}
d=Path('novelty_crossref_20261226')
d.mkdir(exist_ok=True)
def dump(fname,obj): (d/(fname+'.json')).write_text(json.dumps(obj,ensure_ascii=False,indent=1),'utf8')
def dl(fname):return json.loads((d/(fname+'.json')).read_text('utf8'))
doi={u:r['ids'][0][4:].lower() for u,r in rows.items()}
rev={v:k for k,v in doi.items()}
assert len(doi)==len(rev)==143
if __name__=='__main__':
 import requests, time
 o={}
 keys=list(doi)
 for i in range(0,len(keys),25):
  try:
   z=requests.get('https://api.openalex.org/works',params={'filter':'doi:'+'|'.join([doi[k] for k in keys[i:i+25]]),'per_page':50,'select':'id,doi,title,publication_year,locations,open_access,abstract_inverted_index,authorships,type'},timeout=16)
   print(i,z.status_code,len(z.content), flush=True)
   if z.status_code!=200:
    print(z.text[:250]);break
   for item in z.json()['results']:
    k=item['doi'].lower().replace('https://doi.org/','')
    if k not in rev:continue
    u=rev[k]; item['authorships']=[a['author']['display_name'] for a in item.get('authorships',[])];a=item.pop('abstract_inverted_index',{}) or {};item['abstract']=' '.join(t for i,t in sorted((i,t) for t,ns in a.items() for i in ns)); o[u]=item
   dump("openalex",o)
   time.sleep(0.8)
  except Exception as e: print(str(e));break
 print(len(o),len([1 for k in o if o[k]['open_access']['is_oa']]))
