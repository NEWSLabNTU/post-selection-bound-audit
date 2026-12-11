# -*- coding: utf-8 -*-
import json,urllib.parse,xml.etree.ElementTree as ET
from probe_access import probe,RAW
rows=[]
queries=[('model_title','ti:"Model-aware neighbor selection for vehicle motion forecasting via leave-one-agent-out sensitivity distillation"'),('cause_title','ti:"CauseGuard"'),('author','au:"Peisen_Yang" OR au:"Yang_Peisen"')]
for name,q in queries:
 rec,_=probe('r3_'+name,'https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'max_results':100}),'atom')
 row={'query':q,'probe':rec}
 if rec['usable']:
  root=ET.fromstring((RAW/('r3_'+name+'.txt')).read_bytes());ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
  row['total']=root.findtext('o:totalResults','',ns);row['results']=[{'title':e.findtext('a:title','',ns),'url':e.findtext('a:id','',ns)} for e in root.findall('a:entry',ns)]
 rows.append(row)
for num in ['23266553','23261309','23255636']:
 rec,d=probe('r3_zenodo_'+num,'https://zenodo.org/api/records/'+num,'json');rows.append({'probe':rec,'metadata':d.get('metadata') if d else None,'files':d.get('files') if d else None})
rec,_=probe('r3_orcid','https://orcid.org/0009-0006-0214-5301','text');rows.append({'probe':rec})
(RAW/'r3_priority_sources.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
print('SUMMARY',[(x.get('query'),x.get('total'),x.get('results')) for x in rows if 'query'in x])
