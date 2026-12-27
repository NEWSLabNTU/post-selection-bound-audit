"""Signed PC references only. No custody, grant, access to model or production data."""
import json,hashlib,csv
from pathlib import Path
D=Path(__file__).resolve().parent
A=D.parent
T=A.parents[2]
O=T/'cl_mainline_operations_20261222'
Q=T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330'
N=Q/'wf_k31_day_mt/preseal13_22'
OWNER='f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
FIRST='81fba258505f6d0c0afbc9a97272e44ed1bac347806086a71bba1526c7f51916'
DESK='9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48'
ANALYSIS='b0e669393902eb22b7e594e64268143fc98ba5256ff7ed011cbea5bc84c403ef'
PROOFS={20261006:'6a25eabe5c3aa8f3b86c46c9086ec5ba87dff8af4b85b2ab227337549ab2aae5',
20261007:'4a56fb10f026da9618ec6e83031129d18aff9a7ea972127670972e1e2c032cb4',
20261008:'955fa44e229b778698e25a1e9670119a3eac8312aedf7f3427a576ec948b3f1e'}
def need(x):
    if not x:raise ValueError('witness mismatch')
def H(b):return hashlib.sha256(b).hexdigest()
def get(p,h):
    raw=p.read_bytes()
    need(H(raw)==h)
    return raw
def doc(stem,h,ch):
    raw=get(O/(stem+'.md'),h)
    lines=get(O/('CLAIMS_'+stem+'.txt'),ch).decode().splitlines()
    need('draft sha256 after fill: '+h in lines and lines[-1]=='RESULT: PASS')
    return raw
def verify():
    doc('WF7B_ITEM13_20261222_r2',OWNER,'c93e5fae3033f61d1859d2e8d1e9a2eeedc1b8120e6632a9d4948c9a000e29b7')
    get(O/'WF7B_USER_20261222.txt','abf252bd36a32687fcc00b1b1460912ce6189419e70ff670d13a7037cf67428e')
    get(O/'WF7B_BINDING_20261222.json','a4d8fffb0527f1657bbaf685f5d330d04703aab74ad065e0c00f049a4d1f4505')
    first=doc('WF7B_FIRST_20261222',FIRST,'4d9290a37a13870a8536b0dc5dfac58674b72fb13a956df4b68d877b998c035f')
    rows=json.loads(get(A/'desk22.json',DESK))['systems']
    idx=json.loads(get(A/'issue13_r3/INDEX13.json','383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4'))
    need(rows==idx['first_receipts'] and len(rows)==3)
    get(A/'issue13_r3/SCOPE13.md','88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031')
    get(A/'service_pc01/FIT_TIMING.md','2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51')
    for (s,h),r in zip(PROOFS.items(),rows):
        raw=get(O/'WF7B_FIRST_20261222'/(str(s)+'.json'),h)
        expected={k:r[k] for k in ('binding','closed','first','handoff','launch_id','manifest','receipt','system','terminal')}
        expected.update(desk=DESK,item13=OWNER,kind='ACCOUNTED_DECLARATION_ONLY',scope='Wayformer-nuPlan-7b-apply-only')
        need(s==r['system'] and h.encode() in first and json.loads(raw)==expected)
        print('archive_proof',s,h,'13 fields',r['first_log'][0],r['exit_log'][0])
    get(N/'ANALYSIS13.json',ANALYSIS)
    b=get(N/'FILES.tsv','4ba3316dd8bd42048304f9046d1f2b9faf0140a1f2b922cf74fb5822f7b13eff')
    items=list(csv.DictReader(b.decode('utf8').splitlines(),delimiter='\t'))
    need(len(items)==len({r['t5_relative'] for r in items})==141)
    # This is the preseal inventory of code, reports and synthetic tests, no live inputs.
    for r in items:
        path=(T/r['t5_relative']).resolve(strict=True)
        need(T in path.parents and len(get(path,r['sha256']))==int(r['bytes']))
    print('analysis references',len(items),'no live seal, no consumption')
if __name__=='__main__':verify()
