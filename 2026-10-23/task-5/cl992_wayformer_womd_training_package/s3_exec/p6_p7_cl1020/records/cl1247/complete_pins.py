"""Supplement CL1247. Restrict content extraction to interpreter fields and CL1089 C02."""
from pathlib import Path
import csv,hashlib,json,collections
V=Path(__file__).resolve().parent
T=V.parents[4]
I=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1229_rehearsal/inventory.json'
G=T/'cl1089_gate_cl1019_wf31_fit_return/GATE_CL1089_CL1019_WF31_FIT_RETURN.md'
E=T/'wayformer_posttraining_ports/policy31/cl1019_fit/records/EXIT.json'
L=V/'live.tsv'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for p,w in [(I,'132856aba600f0a2471411076a5fe86a5496b1b18620cae4bc2b52cc6f93a99a'),(G,'da924411e752ec6fc84077cc0d48d5a7968c9cf1a880570c141368c3702b0575'),(E,'4b70c6fe24163c857c692a909d1f4740b1850935750f06a858939b8e43d16759'),(L,'3a0da53a4de0c00b9573bcdc2f9a060cef388b672e6457a9ce8fba831794ae0a')]:
    print(p,'observed',sha(p),'expected',w)
    assert sha(p)==w
with I.open(encoding='utf-8-sig') as f:
    import itertools
    ir=json.loads('{'+''.join(itertools.islice(f,762,765)).strip().rstrip(',')+'}')
with G.open(encoding='utf-8-sig') as f:
    c,=[line.strip() for line in f if line.startswith('C02 | ')]
assert c=='C02 | sha | T5\\'+str(E.relative_to(T))+' | '+sha(E)
assert ir['target']=='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python' and ir['expected']==ir['actual']
with L.open(encoding='utf8') as f: rows=list(csv.DictReader(f,delimiter='\t'))
for idx,target,digest,src in [(30,'/home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json',sha(E),str(G)+' C02 -> '+str(E)),(32,ir['target'],ir['expected'],str(I)+' L763-765')]:
    row=rows[idx]
    print(idx+1,target,'observed',row['observed'],'expected',digest)
    assert row['241 target']==target and row['result']=='UNPINNED' and row['observed']==digest
    row.update({'PC source':src,'SHA256':digest,'result':'MATCH'})
counts=collections.Counter(r['result'] for r in rows)
assert counts=={'MATCH':68,'NEEDS_CREATION':1,'STAGED_PC':26}
assert all(r['observed']==r['SHA256'] if r['result']=='MATCH' else r['observed']=='ABSENT' for r in rows)
out=V/'live_pinned.tsv'
with out.open('x',encoding='utf8',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t')
    writer.writeheader()
    writer.writerows(rows)
print('241',len(rows),dict(counts),'unresolved digests 0 conflicts 0 deployment pending')
print(out,sha(out))
