# -*- coding: utf-8 -*-
import json,urllib.parse
from probe_access import probe,RAW
rows=[]
for name,title,doi in [('modelaware','Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation','23266552'),('causeguard','CauseGuard Online mechanism-consistency attribution for vehicle motion forecasting under operator shift','23261308')]:
 rec,data=probe(name+'_arxiv','https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':'ti:"'+title+'"','max_results':10}),'atom');rows.append(rec)
 rec,data=probe(name+'_doi','https://doi.org/10.5281/zenodo.'+doi,'html');rows.append(rec)
 if rec['usable']:
  rec,data=probe(name+'_zenodo_record','https://zenodo.org/api/records/'+doi,'json');rows.append(rec)
  if rec['usable']: print(name,json.dumps({'metadata':data.get('metadata'),'files':data.get('files')},ensure_ascii=False),flush=True)
(RAW/'zenodo_candidates_probes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
