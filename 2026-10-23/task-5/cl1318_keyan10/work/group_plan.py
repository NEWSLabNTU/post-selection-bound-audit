"""PC-only schedule accounting. No import of readers, no PRNG, no simulation."""
from pathlib import Path
from collections import Counter
rows=[]
def put(stream,j,target,k,broken,reference):
    label=f'{stream}.{j}.{target}.{k}.{broken}'
    base=f'{stream}.{j}.P0.0.0'
    rows.append((label,stream,j,target,k,broken,base,reference))
anchors=(('P1',2),('P1',4),('P2',4))
for j in range(1,20):put('cal',j,'P0',0,0,'-')
for j in range(1,4):
    for target in ('P1','P2'):
        for k in range(1,5):put('cal',j,target,k,0,'-')
for j in range(1,20):
    for target,k in anchors:
        put('cal',j,target,k,1,f'cal.{j}.{target}.{k}.0' if j<=3 else 'NA')
put('accept',0,'P0',0,0,'-')
for target,k in anchors:
    put('accept',0,target,k,0,'-')
    put('accept',0,target,k,1,f'accept.0.{target}.{k}.0')
ids={r[0] for r in rows}
assert len(ids)==len(rows)==107
assert all(b in ids and (ref in ids or ref in ('-','NA')) for *_,b,ref in rows)
assert sum(r[-1]=='NA' for r in rows)==48
assert Counter((r[1],r[5]) for r in rows)=={('cal',0):43,('cal',1):57,('accept',0):4,('accept',1):3}
out=Path(__file__).resolve().parents[1]/'dense/GROUPS_CL1318.tsv'
with out.open('x',encoding='utf8',newline='\n') as f:
    f.write('design_only\tstream\tdraw_label\taxis\tlevel\tbreak\tbackground\tunbroken_comparator\n')
    for r in rows:f.write('\t'.join(map(str,r))+'\n')
print(len(rows),'groups',sum(r[5] for r in rows),'breaks',sum(r[-1] in ids for r in rows),'paired')
