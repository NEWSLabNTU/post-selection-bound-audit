import json
from probe_access import RAW,probe
SEEDS=['2506.18291','2509.19789','2511.00126','2410.07191','2606.31157','2106.15321','2312.04540']
def main():
 rec,d=probe('r4_dynamic_oa','https://api.openalex.org/works/https://doi.org/10.48550/arXiv.2511.00126','json')
 if d:
  wid=d['id'].split('/')[-1]
  probe('r4_dynamic_oa_citations','https://api.openalex.org/works?filter=cites:'+wid+'&per-page=200','json')
 unique={}; counts=[]
 for seed in SEEDS:
  d=json.loads((RAW/('snowball_arXiv_'+seed+'.json')).read_text(encoding='utf8'))
  counts.append({'seed':seed,'references':len(d['references']),'citations':len(d['citations']),'probes':d['edge_probes']})
  for edge in ['references','citations']:
   for p in d[edge]:
    key=p.get('paperId') or p['title'].lower()
    if key not in unique:unique[key]=dict(p,origins=[])
    unique[key]['origins'].append(seed+':'+edge)
 rows=list(unique.values())
 for i,p in enumerate(rows,1): p['screen_index']=i
 (RAW/'r4_final_edge_candidates.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
 (RAW/'r4_final_edge_counts.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2),encoding='utf8')
 print('COUNTS',[(x['seed'],x['references'],x['citations']) for x in counts], 'UNIQUE',len(rows))
 for p in rows:print(p['screen_index'],p.get('year'),p['title'],p.get('externalIds'))
if __name__=='__main__':main()
