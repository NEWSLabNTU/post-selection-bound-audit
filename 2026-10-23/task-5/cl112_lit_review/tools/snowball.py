import concurrent.futures
import json
import pathlib
import sys
import time
import urllib.parse
from probe_access import probe, ROOT, RAW

def collect(pid):
    tag=pid.replace(':','_').replace('/','_')
    fields='title,authors,year,venue,externalIds,abstract,openAccessPdf,citationCount,referenceCount,url'
    record, paper=probe('s2_'+tag+'_record','https://api.semanticscholar.org/graph/v1/paper/'+pid+'?'+urllib.parse.urlencode({'fields':fields}),'json')
    result={'pid':pid,'record_probe':record,'paper':paper,'citations':[],'references':[],'edge_probes':[]}
    for edge in ['citations','references']:
        offset=0
        while True:
            params={'fields':'title,year,externalIds,venue,abstract','limit':1000,'offset':offset}
            if edge=='citations' and paper and paper.get('citationCount',0)>1000:
                params['year']='2023:2026'
            rec,data=probe('s2_'+tag+'_'+edge+'_'+str(offset),'https://api.semanticscholar.org/graph/v1/paper/'+pid+'/'+edge+'?'+urllib.parse.urlencode(params),'json')
            result['edge_probes'].append(rec)
            if not rec['usable']: break
            key='citingPaper' if edge=='citations' else 'citedPaper'
            result[edge].extend(x[key] for x in (data.get('data') or []) if x.get(key))
            if data.get('next') is None: break
            offset=data['next']
            time.sleep(1)
    (RAW/('snowball_'+tag+'.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print('SNOWBALL',pid,len(result['references']),len(result['citations']),flush=True)
    return result

if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(collect,sys.argv[1:]))
