"""Offline reconciliation. No issue/consume or custody grant. Use only named PC metadata."""
from pathlib import Path
import csv,hashlib,json,sys
from datetime import datetime,timezone,timedelta
D=Path(__file__).resolve().parent
A=D.parent
T=A.parents[2]
I=A/'issue13_r3'
F=A/'service_pc01'
H=lambda b:hashlib.sha256(b).hexdigest()
def check(role,got,want):
    print(role,'observed',got,'expected',want,flush=True)
    if got!=want:raise ValueError(role)
def file(p,h):
    data=p.read_bytes()
    check(p.name,H(data),h)
    return data
def unique(p):
    if len(dict(p))!=len(p):raise ValueError('duplicate')
    return dict(p)
def obj(b):return json.loads(b,object_pairs_hook=unique)
def ser(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def doc(p,pin):
    b=file(p,pin)
    t=(p.parent/('CLAIMS_'+p.stem+'.txt')).read_text('utf8').splitlines()
    check(p.name+' paired',('draft sha256 after fill: '+pin in t,t[-1]),(True,'RESULT: PASS'))
    return b
idx=obj(file(I/'INDEX13.json','383a1e872d3d0aa5c5cb60f206d934bd9754723b835e3414ca52342dab294af4'))
scope=doc(I/'SCOPE13.md','88e509952bba3e27503b99f4d3c5f9fc42e341959842b1d62c3df86d42dac031')
timing=doc(F/'FIT_TIMING.md','2a459db1c05b29ff690bbf361e63849abc5a954337f685168d3af25ef7b86b51')
check('scope',idx['scope_sha256'],H(scope))
check('signature reference time only',datetime.fromtimestamp(1797912012,timezone(timedelta(hours=8))).isoformat(),'2026-12-22T12:00:12+08:00')
check('item numbers',[e['item'] for e in idx['items']],list(range(1,13)))
for v in idx['items']:
    d=dict(v)
    pin=d.pop('entry_sha256')
    check(d['item'],H(ser(d)),pin)
check('snapshot does not authorize a stage',(idx['truth_join'],idx['permit'],idx['deploy']),(False,False,False))
check('signed conditions',idx['at_signing'],dict(archive='ACCOUNTED_DECLARATION_ONLY',additional_bands=False,
      formal_only=True,per_window_batch=128,tail_inclusive=[1,128],certificate_build=False,
      certificate_score=False,certificate_bounds_or_outputs=False,additional_action_scalar_retention=False))
desk=obj(file(A/'desk22.json','9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48'))
review=file(T/'wayformer_posttraining_ports/policy31/cl1206_7b/cl1330/cuda_review/REVIEW.tsv',
            '3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0')
table=list(csv.DictReader(review.decode('utf8').splitlines(),delimiter='\t'))
check('review and desk count',(len(table),len(desk['systems'])),(3,3))
check('snapshot rows and no immutable claim',(idx['first_receipts']==desk['systems'],desk['archive_attested_independently']),(True,False))
prev=None
for i,r in enumerate(desk['systems']):
    s=20261006+i
    t=table[i]
    check(str(s)+' administrative identity',(r['system'],r['launch_id'],r['checkpoint_epoch'],r['previous'],r['evidence']),
          (s,'wf%d_a01'%s,150,prev,'ACCOUNTED_DECLARATION_ONLY'))
    check(str(s)+' binding',(str(s),r['launch_id'],r['binding'],r['manifest']),
          (t['seed'],t['attempt'],t['binding_sha256'],t['manifest_sha256']))
    for field in ('first_log','exit_log'):
        n,pin=r[field]
        # Only already delivered administrative records. No host calls.
        path=T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%d_10.4.42.241'%n)
        meta=obj((path/'meta.json').read_bytes())
        check(n,(meta['n'],meta['host'],meta['rc'],meta['stdout_sha256'],H((path/'stdout.txt').read_bytes())),
                (n,'10.4.42.241',0,pin,pin))
    prev=r['closed']
check('three distinct identities',[len(set(r[k] for r in desk['systems'])) for k in
    ('checkpoint','binding','first','terminal','receipt','handoff','closed')],[3]*7)
print('Historical metadata only. Independent custody assurance and live stage authorization are separate.')
