import gzip
import json
from pathlib import Path
base=Path(__file__).resolve().parent

def mapped(graph):
    ids=graph['ids']
    n=len(ids)
    def node(space,i):
        if space=='map': return ('map',i,0)
        if space=='time_by_agent': return ('agent',ids[i//11],i%11)
        if space=='mode_by_agent': return ('mode',ids[i//6],i%6)
        if space=='agent_by_time': return ('agent',ids[i%n],i//n)
        if space=='agent_by_mode': return ('mode',ids[i%n],i//n)
        raise ValueError(space)
    result=[]
    for e in graph['edges']:
        name=e['layer']
        if 'map_encoder' in name: spaces=('map','map')
        elif 't_attn_layers' in name: spaces=('time_by_agent',)*2
        elif 'pl2a' in name: spaces=('map','agent_by_time')
        elif 'a2a' in name: spaces=('agent_by_time',)*2
        elif 't2m' in name: spaces=('time_by_agent','mode_by_agent')
        elif 'pl2m' in name: spaces=('map','agent_by_mode')
        elif 'a2m' in name: spaces=('agent_by_mode',)*2
        elif 'm2m' in name or 'prox2lat' in name: spaces=('mode_by_agent',)*2
        else: raise ValueError(name)
        result.append((name,sorted((node(spaces[0],u),node(spaces[1],v)) for u,v in zip(*e['endpoints']))))
    return result

baseline=None
for arm in ('native','swap','delete','order'):
    with gzip.open(base/(arm+'_graph.json.gz'),'rt') as f:
        graph=json.load(f)
    rows=mapped(graph)
    if baseline is None: baseline=rows
    print(arm,'layer calls',len(rows),'edge instances',sum(len(edges) for _,edges in rows),
          'different edge multisets versus baseline',sum(x!=y for x,y in zip(rows,baseline)))
