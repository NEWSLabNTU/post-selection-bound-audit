import concurrent.futures
import json
import pathlib
import time
import urllib.parse
import xml.etree.ElementTree as ET
from probe_access import probe, ROOT, RAW

FACETS = {
'F1': [
('trajectory prediction agent selection relevant agents', '(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"agent selection" OR all:"relevant agents")'),
('motion forecasting neighbor selection context selection', '(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"neighbor selection" OR all:"context selection")'),
('trajectory prediction interaction relevance irrelevant agents selection', '(all:"trajectory prediction" OR all:"motion prediction") AND (all:"interaction relevance" OR all:"irrelevant agents")'),
('motion prediction surrounding agents selection fixed budget', '(all:"motion prediction" OR all:"trajectory prediction") AND all:"surrounding agents" AND (all:selection OR all:budget)')],
'F2': [
('trajectory prediction agent removal robustness', '(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"agent removal" OR all:"agent deletion")'),
('motion forecasting counterfactual agents perturbation', '(all:"motion forecasting" OR all:"trajectory prediction") AND (all:counterfactual OR all:perturbation)'),
('trajectory prediction random neighbor replacement robustness', 'all:"trajectory prediction" AND (all:replacement OR all:"random neighbors")'),
('causal agents trajectory prediction confounders', '(all:"trajectory prediction" OR all:"motion forecasting") AND (all:"causal agents" OR all:confounders)')],
'F3': [
('trajectory prediction Shapley agent importance', '(all:"trajectory prediction" OR all:"motion forecasting") AND all:Shapley'),
('motion forecasting feature attribution agents', '(all:"trajectory prediction" OR all:"motion forecasting") AND all:attribution'),
('trajectory prediction agent importance estimation influence', 'all:"trajectory prediction" AND (all:"agent importance" OR all:"importance estimation")'),
('motion prediction interaction influence explainability agents', '(all:"motion prediction" OR all:"trajectory prediction") AND (all:influence AND all:explainability)')],
'F4': [
('motion forecasting token pruning efficient', '(all:"motion forecasting" OR all:"trajectory prediction") AND all:"token pruning"'),
('trajectory prediction agent pruning budget', 'all:"trajectory prediction" AND (all:"agent pruning" OR all:budget)'),
('efficient motion forecasting sparse attention', 'all:"motion forecasting" AND (all:efficient OR all:"sparse attention")'),
('trajectory prediction load aware agent selection computational budget', 'all:"trajectory prediction" AND (all:"load aware" OR all:"computational budget" OR all:sparsification)')],
'F5': [
('Who2com When2com collaborator selection bandwidth', 'all:Who2com OR all:When2com'),
('Where2comm cooperative perception communication selection', 'all:Where2comm OR (all:"cooperative perception" AND all:"collaborator selection")'),
('V2X selective transmission trajectory prediction', 'all:V2X AND (all:"selective transmission" OR all:"trajectory prediction")'),
('collaborative perception agent selection bandwidth budget', 'all:"collaborative perception" AND (all:"agent selection" OR all:"bandwidth budget")')],
'F6': [
('planning aware agent relevance autonomous driving', 'all:"autonomous driving" AND (all:"planning aware" OR all:"agent relevance")'),
('which agents matter planning autonomous driving', 'all:planning AND all:agents AND (all:relevance OR all:importance)'),
('risk aware agent selection autonomous driving prediction', 'all:"autonomous driving" AND all:selection AND (all:risk OR all:criticality)'),
('planning critical agents identification prediction importance', 'all:planning AND all:"critical agents"')],
'F7': [
('oracle gap learned feature subset selection', 'all:oracle AND (all:"feature selection" OR all:"subset selection")'),
('oracle upper bound deployable selector trajectory prediction', 'all:oracle AND (all:"trajectory prediction" OR all:"motion forecasting") AND (all:selection OR all:selector)'),
('realizable gain oracle dynamic feature selection', '(all:"realizable gain" OR all:"oracle gap") AND all:selection'),
('prospective evaluation learned selection oracle algorithm selection', 'all:"algorithm selection" AND (all:oracle OR all:"prospective evaluation")')],
}

def run_source(source):
    rows = []
    for facet, queries in FACETS.items():
        for idx, (plain, arxiv) in enumerate(queries, 1):
            name = f'{facet}_{idx}_{source}'
            query = arxiv + ' AND submittedDate:[199001010000 TO 202611082359]' if source == 'arxiv' else plain
            base = 'https://export.arxiv.org/api/query?' if source == 'arxiv' else 'https://api.openalex.org/works?'
            params = {'search_query':query,'start':0,'max_results':30,'sortBy':'relevance'} if source == 'arxiv' else {'search':query,'per-page':30,'filter':'to_publication_date:2026-11-08'}
            record, data = probe(name, base + urllib.parse.urlencode(params), 'atom' if source == 'arxiv' else 'json')
            row = {'facet':facet,'index':idx,'source':source,'query':query,'web_query':plain,'probe':record,'total':None,'results':[]}
            if record['usable']:
                if source == 'arxiv':
                    root = ET.fromstring((RAW / (name+'.txt')).read_bytes())
                    ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/'}
                    row['total'] = int(root.findtext('o:totalResults','0',ns))
                    for rank,e in enumerate(root.findall('a:entry',ns),1):
                        row['results'].append({'rank':rank,'title':' '.join(e.findtext('a:title','',ns).split()),'url':e.findtext('a:id','',ns),'date':e.findtext('a:published','',ns),'abstract':' '.join(e.findtext('a:summary','',ns).split())})
                else:
                    row['total'] = data.get('meta',{}).get('count')
                    for rank,w in enumerate(data.get('results',[]),1):
                        inv=w.get('abstract_inverted_index') or {}
                        seq={i:t for t,positions in inv.items() for i in positions}
                        row['results'].append({'rank':rank,'title':w['title'],'url':w.get('doi') or w['id'],'id':w['id'],'year':w['publication_year'],'abstract':' '.join(seq[i] for i in sorted(seq)),'oa':w.get('open_access',{})})
            rows.append(row)
            (RAW / ('facet_results_'+source+'.json')).write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
            print(name,'TOTAL',row['total'],'RETURNED',len(row['results']),flush=True)
            time.sleep(3.1 if source == 'arxiv' else 0.5)
    return rows

if __name__ == '__main__':
    (RAW/'facet_queries.json').write_text(json.dumps(FACETS,ensure_ascii=False,indent=2),encoding='utf-8')
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        results=list(pool.map(run_source,['arxiv','openalex']))
    (RAW/'facet_results.json').write_text(json.dumps(sum(results,[]),ensure_ascii=False,indent=2),encoding='utf-8')
