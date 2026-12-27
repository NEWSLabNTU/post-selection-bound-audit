"""NDPNet E9 PC candidate. No runtime or permission to issue."""
from pathlib import Path
from hashlib import sha256
from .fixed19 import check
from .k6_method18 import DOSE,SCALE
from .k6_pairs18 import ANCHORS,Break,anchor,audit

PLAN='55a7608372c08aaafd3dfcb8ab2c4556d967dab8472f8a1381c1bdca521b1952'
def groups():
    raw=Path(__file__).with_name('GROUPS_CL1318.tsv').read_bytes()
    check(sha256(raw).hexdigest()==PLAN)
    g=[]
    for line in raw.decode().splitlines()[1:]:
        label,stream,j,a,k,b,z,_=line.split('\t')
        check(label=='.'.join((stream,j,a,k,b)) and z==stream+'.'+j+'.P0.0.0')
        g.append((int(j),a,int(k),int(b)))
    check(len(set(g))==len(g)==107)
    return sorted(g,key=lambda x:(x[0] or 20,x[3],x[1],x[2]))

def diagnose(results,seeds,view,amps,proof):
    support=tuple(seeds)
    def row(j,a,k,b,metric):
        return results[j,a,k,b]['cells'][support,view][metric]
    evidence={}
    for label,(metric,k) in ANCHORS.items():
        a=label[:2]
        z=[row(j,'P0',0,0,metric).U for j in range(1,20)]
        grid=[[row(j,a,i,0,metric) for j in range(1,4)] for i in range(1,5)]
        def after(j):
            data=results[j,a,k,1]['moves']
            return Break(row(j,a,k,1,metric),*(sum(data[s][f] for s in support)
                         for f in ('windows','moved','effective')))
        evidence[label]=anchor(label,z,grid,amps[a],[after(j) for j in range(1,20)],
                               row(0,a,k,0,metric),after(0))
    selected=all(results[0,'P2',4,0]['choices'][s,view]>0 for s in support)
    return dict(anchors=evidence,issues=audit(evidence,p2_selected=selected,**proof),release=False)
