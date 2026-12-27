from metadata import *
import fitz,re,requests,concurrent.futures,urllib.parse
oa=dl('openalex')
refusals={a['url'] for a in map(json.loads,(b/'records/refused_urls.jsonl').read_text('utf8').splitlines())}
old={a['url'] for a in map(json.loads,(b/'records/requests.jsonl').read_text('utf8').splitlines())}
urls={u:[l['pdf_url'].replace('http://','https://') for l in a['locations'] if l['is_oa'] and l['pdf_url']] for u,a in oa.items()}
urls={u:ls for u,ls in urls.items() if ls and u not in ['W0121','W0468']}
urls['W0387']=['https://theses.hal.science/tel-03592845/document',*urls['W0387'][1:]]
urls['W0861'].reverse()
urls['W0209'].reverse()
def proc(itm):
 u,ls=itm
 status=[]
 for url in ls:
  if url in old|refusals:continue
  try:
   res=requests.get(url,timeout=(8,18),stream=True)
   if res.status_code!=200:status.append((url,res.status_code));continue
   content=res.content
   if b'%PDF' not in content[:120]:
    status.append((url,str(res.status_code)+' HTML'));continue
   f=fitz.open(stream=content,filetype='pdf')
   if len(f)<3: status.append((url,len(f)));continue
   text=[page.get_text() for page in f];(d/(u+'.txt')).write_text('\n\f\n'.join(text),'utf8')
   status.append((url,'PDF',len(f),sum(map(len,text)),text[0][:155]))
   break
  except Exception as e:status.append((url,type(e).__name__))
 print(u,str([a[1:] for a in status])[:230],flush=True)
 return u,status
print(len(urls))
with concurrent.futures.ThreadPoolExecutor(4) as exe:dump('verif',dict(exe.map(proc,urls.items())))

