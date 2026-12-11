# -*- coding: utf-8 -*-
import json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'raw'
rows=json.loads((R/'facet_results.json').read_text(encoding='utf8'))
picks=json.loads((R/'screening_candidates.json').read_text(encoding='utf8'))
seen=set()
for row in rows:
 key='/'.join([row['facet'],str(row['index']),row['source']])
 if row['facet']!=sys.argv[1] or (len(sys.argv)>2 and row['source']!=sys.argv[2]):continue
 if len(sys.argv)>3 and str(row['index'])!=sys.argv[3]:continue
 for v in row['results']:
  if v['rank'] not in picks.get(key,[]) or v['title'] in seen:continue
  seen.add(v['title']);print('\n'+key+'/'+str(v['rank'])+' '+v['title']+' | '+v['url']+'\n'+(v.get('abstract') or '[NO ABSTRACT]'))
