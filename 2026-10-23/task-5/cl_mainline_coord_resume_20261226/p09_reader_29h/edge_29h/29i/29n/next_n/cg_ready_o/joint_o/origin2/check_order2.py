from pathlib import Path
from dataclasses import asdict
from copy import deepcopy
import sys
here=Path(__file__).resolve().parent
wf=here.parents[8]/'cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o'
sys.path[:0]=list(map(str,[here,here.parent/'ready2',here.parent,here.parents[1],wf]))
import order2 as m
s,o=m.s,m.o
def h(v):
    return s.digest(s.wire(v))
def compare(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:
        raise AssertionError(k)

def invented():
    a=dict(batch='fiction',checked=dict(at=1,event=h(1),sources=True,software=True,protection=True),
           reserved=dict(at=2,event=h(2),exclusive=True,no_targets=True),
           proofs=[],approved=dict(at=6,event=h(6),independent=True),preissue=[])
    cat={}
    tickets=[]
    bindings=[]
    for n,seed in enumerate(s.SEEDS):
        c={k:h(k) for k in s.COMMON}
        c.update(scope=o.ORDER,registration=o.PLAN,program=o.ENGINE)
        y={k:h([n,k]) for k in s.SYSTEM}
        cat[seed]=dict(shared=dict(common={k:c[k] for k in
                       ('features','folds','cache_index','eval_list','dev_store','group_map')}),
                       system={k:y[k] for k in ('checkpoint','ledger_header','ledger_index')},
                       historical_index=h(['old',n]))
        a['proofs'].append(dict(at=n+3,event=h(n+3),seed=seed,basis=o.basis(seed,cat[seed]),
            generation=h(['g',n]),pins=dict(roster=c['roster'],columns=c['columns'],
            projection=y['projection']),keys=h('keys'),single_capture=True,
            targets=False,groups=False,old_seals=False))
        issue='invented'+str(n)
        a['preissue'].append(dict(at=7,seed=seed,issue=issue,authorization=y['authorization'],
                                  reservation=y['reservation'],independent=True))
        raw=s.wire(dict(arm=s.ARM,seed=seed,profile='BOUND_DEV',days=40,windows=2915,common=c,system=y))
        tickets.append(s.Ticket(seed,issue,s.digest(raw)))
        bindings.append(raw)
    plan=s.Plan('fiction','PC_SYNTHETIC',h('runtime'),tuple(tickets),
                s.Root('unused_a',1,2),s.Root('unused_b',1,3))
    a['bound']=dict(at=8,event=h(8),plan=h(asdict(plan)),tickets=[asdict(t) for t in tickets])
    return plan,cat,a,tuple(bindings)

class Sim:
    seed=s.SEEDS[0]
    def __init__(self,case):
        self.case=case
    def event(self,desk,name,body,expected):
        result=dict(isolated=True,private_channels=True,prior_complete=True,active=True,
                    permitted=[] if body['side']=='parent' else [self.seed],no_inheritance=True)
        if desk=='observer':
            if self.case=='parent' and body['side']=='parent':
                result['permitted']=[self.seed]
            if self.case=='other' and body['side']=='child':
                result['permitted'].append(s.SEEDS[1])
            if self.case in result:
                result[self.case]=False
        s.need(name=='isolation' and result==expected,'isolation '+body['side'])

def run(case):
    p,cat,a,b=invented()
    rows=a['proofs']
    if case=='protection':a['checked']['protection']=False
    if case=='occupation':a['reserved']['at']=3
    if case=='missing':rows.pop()
    if case=='order':rows[1]['seed']=s.SEEDS[0]
    if case=='repeat':rows[0]['single_capture']=False
    if case in ('targets','groups','old_seals'):rows[0][case]=True
    if case=='key':rows[2]['keys']=h('changed')
    if case=='basis':rows[2]['basis']=h('changed')
    if case=='projection':rows[1]['pins']['projection']=h('changed')
    if case=='approval':a['approved']['independent']=False
    if case=='early':a['bound']['at']=5
    if case=='cycle':a['preissue'][0]['authorization']=p.tickets[2].expected_sha256
    if case=='pre':a['preissue'][0]['at']=9
    if case=='third':b=b[:2]
    if case=='reservation':a['preissue'][1]['reservation']=h('changed')
    if case=='plan':a['bound']['plan']=h('changed')
    second=deepcopy(a)
    if case=='disagree':second['reserved']['exclusive']=False
    proofs=m._match(p,cat,a,second,b)
    s.need(len(proofs)==3 and all(proofs[i]['receipt']==h(i+3) for i in range(3)),'proofs')
    for side in ('parent','child'):
        m._isolation(Sim(case),side)
    return 'verified'

for case,expected in dict(good='verified',protection='checked',occupation='chronology',
        missing='three',order='capture',repeat='capture',targets='capture',groups='capture',
        old_seals='capture',key='cohort',basis='capture',projection='pre-attested projection',
        approval='approved',early='chronology',cycle='circular',pre='chronology',
        third='complete plan',reservation='originals',plan='complete plan',disagree='two histories',
        parent='isolation parent',other='isolation child',private_channels='isolation parent',
        prior_complete='isolation parent',active='isolation parent',no_inheritance='isolation parent').items():
    try:
        status=run(case)
    except s.Hold as exc:
        status=str(exc)
    compare(case,status,expected)
print('RESULT: PASS')
