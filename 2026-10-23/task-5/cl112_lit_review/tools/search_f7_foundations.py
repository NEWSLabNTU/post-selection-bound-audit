import json, urllib.parse, xml.etree.ElementTree as ET
from probe_access import probe, RAW
groups=[('AS','per-instance algorithm selection virtual best solver single best solver closed gap ASlib','all:"algorithm selection" AND (all:"virtual best" OR all:ASlib OR all:"closed gap")'),('DS','dynamic classifier selection dynamic ensemble selection oracle accuracy upper bound','(all:"dynamic classifier selection" OR all:"dynamic ensemble selection") AND all:oracle')]
rows=[]
for group,plain,aq in groups:
 for source in ['arxiv','s2','openalex']:
  if source=='openalex' and rows[-1]['probe']['usable']: continue
  if source=='arxiv': url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':aq,'max_results':30,'sortBy':'relevance'});kind='atom'
  elif source=='s2': url='https://api.semanticscholar.org/graph/v1/paper/search?'+urllib.parse.urlencode({'query':plain,'fields':'title,year,externalIds,venue,abstract','limit':30});kind='json'
  else: url='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':plain,'per-page':30});kind='json'
  name='F7_foundation_'+group+'_'+source
  rec,data=probe(name,url,kind)
  row=dict(group=group,query=aq if source=='arxiv' else plain,source=source,probe=rec,reading_level='B only; excluded from A count by explicit user instruction',results=[])
  if rec['usable'] and source=='arxiv':
   root=ET.fromstring((RAW/(name+'.txt')).read_bytes());ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
   row['total']=root.findtext('o:totalResults','',ns)
   row['results']=[dict(rank=i,title=' '.join(e.findtext('a:title','',ns).split()),url=e.findtext('a:id','',ns),abstract=' '.join(e.findtext('a:summary','',ns).split())) for i,e in enumerate(root.findall('a:entry',ns),1)]
  elif rec['usable']: row.update(total=data.get('total',data.get('meta',{}).get('count')),results=data.get('data') or data.get('results') or [])
  rows.append(row)
  (RAW/'f7_foundation_search.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
  print(group,source,rec['usable'],row.get('total'),len(row['results']),flush=True)
