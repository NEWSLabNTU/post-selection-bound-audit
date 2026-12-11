# -*- coding: utf-8 -*-
"""Public GET lookup of existing A papers, excluding user-exempt items."""
import json,concurrent.futures,urllib.parse,xml.etree.ElementTree as ET
from probe_access import probe,RAW
rows=json.loads((RAW/'r3_classification.json').read_text(encoding='utf8'))
def get(x):
 i=x['original_index'];title=x['title'];q=urllib.parse.quote('ti:"'+title+'"')
 probe(f'r4_{i}_arxiv','https://export.arxiv.org/api/query?search_query='+q+'&max_results=5','atom')
 rec,data=probe(f'r4_{i}_oa_corrected','https://api.openalex.org/works/https://doi.org/'+x['id'],'json')
 if data:
  print('SOURCE',i,json.dumps({'title':data.get('title'),'authors':[a['author']['display_name'] for a in data.get('authorships',[])],'oa':data.get('open_access'),'locations':data.get('locations')},ensure_ascii=False),flush=True)
  probe(f'r4_{i}_publisher',x['url'],'text')
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:list(p.map(get,[x for x in rows if x['original_index'] in [33,46,50,51,52,61,68,69]]))
