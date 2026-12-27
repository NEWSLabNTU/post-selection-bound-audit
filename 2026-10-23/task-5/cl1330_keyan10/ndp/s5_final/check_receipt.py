"""Check only the new wire path. No scores, reserved identities, data, issuance or fitting."""
from pathlib import Path
from types import SimpleNamespace as NS
from copy import deepcopy
import sys,tempfile
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here/'code'),str(here)]
from site_custody import SEEDS,Sink,sha,parse,pack
from receipt_pc import project,PACKAGE,VIEWS
plan=(here/'code/retained107/GROUPS_CL1318.tsv').read_bytes()
g=[]
for l in plan.decode().splitlines()[1:]:
    j,a,k,b=l.split('\t')[2:6]
    g.append((int(j),a,int(k),int(b)))
g.sort(key=lambda k:(k[0] or 20,k[3],k[1],k[2]))
by={s:set(('physical','fold','views','sign','arms','native','draw')) for s in SEEDS}
joint={'pool','failed','report'}
events=[((0,'P2',4,0),s,k,'control_accepted','mutation_rejected','synthetic',1)
        for s,ks in [*by.items(),('joint',joint)] for k in sorted(ks)]
cv={'joint':dict(passing=SEEDS[:2],rows=24,W2_fault='rejected'),
    'seed only':dict(passing=SEEDS[:1],rows=8,W2_fault='not_separated')}
proof=NS(events=events,by_seed=by,detected=joint,endpoints=cv,
         cv_both=lambda:True,faults=lambda:True,finished=True)
ctx=sha(b'PC only')
attempt='metadata fixture'
def make(stable):
    rows={}
    for i,key in enumerate(g):
        u=SEEDS[:2 if stable else i%4]
        count=len(u)+int(len(u)>=2)
        state=('no_passing','incomplete','complete','error')[i%4] if not stable else 'complete'
        c=dict(primary=dict(group=key,scope='E9',passing=u,training='pending_control',primary_rows=count*8),
               supplement=dict(status=state,columns=33,supplement_rows=count))
        a={s:dict(seed=s,n=5858,n_eligible=3247,first=dict.fromkeys(('S0','R_swap','H_cv','H_cv_zero')),
                  K1={},K2={},K7={}) for s in SEEDS}
        rows[key]=dict(table_check=c,passing=u,views=6,choices={},moves={},retained=a,
                       eligible={},matched_joint=stable,cells={})
    diagnostics={}
    for sub in [(s,) for s in SEEDS]+([SEEDS[:2]] if stable else []):
        for view in VIEWS:
            if stable and sub!=SEEDS[2:]:
                anchors={name:dict(certified=False,recovered=False,independent=dict(recovery=False,decreased=False),
                            detail=[dict(matched=dict(decreased=False))]*19,screen=dict(any_recovery=False))
                            for name in ('P1a','P1b','P2')}
                val=dict(anchors=anchors,issues=dict(by_anchor={k:['review'] for k in anchors}),release=False)
            else:val=dict(unresolved=True,eligible=False,positive_amplitude=True,release=False)
            diagnostics[sub,view]=val
    summary=dict(table_checks={k:r['table_check'] for k,r in rows.items()},training='pending_control',
        scope='E9',eligibility={k:r['passing'] for k,r in rows.items()},faults_by_seed=by,
        joint_faults=joint,directed_endpoints=cv,fault_events=tuple(events),release=False,
        zero_proven=False,extremes='screen only',diagnostics=diagnostics,
        proof=dict(oracle_agrees=True,cv_both=True,faults_covered=True),
        moves={},amplitudes={},joint_support=stable)
    with tempfile.TemporaryDirectory() as td:
        f=Path(td)/'fixture'
        pin=Sink(f,ctx,attempt,PACKAGE).receive(rows,summary,proof,g)
        data=f.read_bytes()
    assert sha(data)==pin
    return data
def call(data,n=20,scope=ctx,seal=None):
    raw=pack(dict(context=ctx,attempt=attempt,groups=107,buckets=20,exits={i:0 for i in range(n)},
                  private_sha=seal or sha(data),cpu_ns=100))+b'\n'
    return project(data,raw,closed_sha=sha(raw),context=scope,attempt=attempt,group_table=plan)
def reject(data,**kw):
    try:call(data,**kw)
    except ValueError:return
    raise AssertionError('missing rejection')
for stable in (True,False):
    data=make(stable)
    out=call(data)
    assert out['joint'] is stable and len(out['diagnostics'])==(8 if stable else 6)
    assert not out['certified'] and not out['release']
    assert len(set(x[-1] for x in out['rows']))==107 and len(set(x[-1] for x in out['events']))==24
    if not stable:assert {r[3] for r in out['rows']}=={'no_passing','incomplete','complete','error'}
    print('PC metadata only, joint',stable,'groups',len(out['rows']),'events',len(out['events']))
reject(data,n=19)
reject(data,scope='f'*64)
reject(data,seal='e'*64)
def mutate(fn):
    z=parse(data)
    fn(z)
    reject(pack(z)+b'\n')
mutate(lambda z:z['rows']['@pairs'].reverse())
mutate(lambda z:z['summary']['fault_events']['@tuple'].pop())
mutate(lambda z:z['summary'].update(joint_support=True))
mutate(lambda z:z.update(T1=True))
mutate(lambda z:z['summary'].update(release=True))
print('receipt only PASS 8 negatives, no site or calculation')
