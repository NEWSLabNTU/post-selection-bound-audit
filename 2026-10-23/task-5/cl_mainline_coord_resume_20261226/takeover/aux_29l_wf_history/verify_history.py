"""First-only synthetic projection checks. No P12 modules or data loaders."""
from pathlib import Path
import hashlib
import sys
import json
from math import pi, isclose
from dataclasses import replace
import numpy as np

D = Path(__file__).resolve().parent
T = D.parents[2]
PINS = [
  [
    "cl1329_keyan11/range_a04_28d_distance/history_d1.py",
    "7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281"
  ],
  [
    "cl1329_keyan11/range_a04_28d_distance/summary_d1.py",
    "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
  ],
  [
    "cl1329_keyan11/range_a04_28e/counts_e.py",
    "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
  ],
  [
    "cl1329_keyan11/range_a04_28h/route_h.py",
    "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
  ],
  [
    "cl1329_keyan11/range_a04_28h/adapt_h.py",
    "1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206"
  ],
  [
    "cl1328_wf_origin/range_a04_28h/wf_a04_28h.py",
    "4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/aux_29l_womd/womd29.py",
    "658adb7e54536136c60b34085f613a45f94b1faf3b3b9ca8cd39276791f2776e"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/aux_29l_wf_history/wf_history.py",
    "20ddf78de5533e2fa315c7f9a09e03766f64b30eeef081b47fc9703bf39dabe8"
  ]
]

n = 0
def ck(label,seen,target):
    global n
    print(label,'observed',seen,'expected',target,flush=True)
    if seen != target:
        raise AssertionError(label)
    n += 1

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pins(phase):
    ck(phase+' self',digest(Path(__file__)),sys.argv[1])
    for rel,d in PINS:
        ck(phase+' '+Path(rel).name,digest(T/rel),d)


pins('before')
sys.path[:0] = list(dict.fromkeys(str((T/rel).parent) for rel,_ in PINS))
import wf_history as f
import womd29
import history_d1
w,r = f.w,f.r
for rel,_ in PINS:
    ck('origin '+Path(rel).name,Path(sys.modules[Path(rel).stem].__file__).resolve()==T/rel,True)
ck('shared history',w.Contract is history_d1.Contract,True)

scope = r.Scope('WOMD','Wayformer','@new_batch','@view','@order','@pool')
proof = r.Proof(True,True,True,True,True,True,False)
times = tuple((i-20)/10. for i in range(21))


def fixture(which):
    many = which == 0
    peer_n = 31 if many else 1
    outside = 2 if many else 0
    keys = w.Key('invented-scene-'+str(which),800000+which,'invented-self','invented-id-'+str(1-which))
    neighbors = tuple('invented-S%02d'%i for i in range(peer_n))
    candidates = ('invented-X','invented-Y') if many else ()
    slots = (keys.center_id,)+neighbors+(None,)*(31-peer_n)
    roster = tuple(reversed(neighbors+candidates))
    a = f.Reference(keys,slots,candidates,roster,times,many)
    m = dict(key=dict(recording_id=keys.recording_id,center_id=keys.center_id,anchor_us=keys.anchor_us),
             window_id=keys.window_id,vehicle_day=keys.recording_id,slot_ids=list(slots),
             candidate_ids=list(candidates))
    s = np.full((32,21,39),np.nan,dtype=np.float32)
    sm = np.zeros((32,21),dtype=np.bool_)
    c = np.full((outside,21,39),np.nan,dtype=np.float32)
    cm = np.zeros((outside,21),dtype=np.bool_)
    sm[0,18:] = True
    s[0,18:,:2] = ((4,0),(2,0),(0,0))
    s[0,18:,33:35] = ((0,1),(1,0),(1,0))
    s[0,20,35:37] = (3,4) if many else (9,12)
    if many:
        s[1:,20,:2] = (0,16)
        sm[1:,20] = True
        c[0,18,:2] = (5,0)
        c[1,20,:2] = (0,8)
        # Ego invalid at this earlier candidate frame.
        c[0,10,:2] = (0,0)
        cm[0,10] = cm[0,18] = cm[1,20] = True
    else:
        s[1,19,:2] = (2,4)
        sm[1,19] = True
    return a, (m,dict(zip(f.HIST,(s,sm,c,cm,np.array(0,dtype=np.int64)))))


a,p = fixture(0)
b,q = fixture(1)
refs = (a,b)
members = (p,q)
observed = []
def once():
    for i,pair in enumerate(members):
        observed.append(i)
        yield pair


def project(ordered=refs, pieces=members, basis=proof):
    return f.project(scope,basis,'paper-novel',ordered,pieces)


batch = project(pieces=once())
ck('one pass',observed,[0,1])
ck('batch type',type(batch) is womd29.WayBatch,True)
one,two = batch.frames.rows
ck('source time grid',one.seconds is times,True)
ck('outside kept',len(one.candidates),2)
ck('no-candidate padding',(two.s0[2],two.candidates),(None,()))
ck('ego invalid unfilled',one.s0[0].samples[10],None)
ck('heading from columns',one.s0[0].samples[19],(2.,0.,pi/2))
ck('masked object',one.candidates[0].samples[20],None)
ck('independent roster symbol',batch.evidence.ordered[0].roster[0]==one.candidates[1].identity,True)
ck('anchor independent of chord',[one.anchor_mps,two.anchor_mps],[5.,None])
ck('no inferred eligibility',[(x.complete,x.replacements) for x in batch.options.rows],[(None,None)]*2)
out = womd29.run(scope,proof,batch)
add = out['add']
ck('gaps',out['gaps'],('legal_basis','missing-speed'))
ck('all',add['all.n'],2)
ck('near',add['near.n'],0)
ck('pool sizes',[add['all.metrics.pool_count']['q'][i] for i in (0,8)],[1,33])
ck('anchor bands',add['all.metrics.speed']['speed_bins_n'],[0,0,1])
ck('missing speed retained',add['all.metrics.speed']['missing'],1)
ck('outside anchor',add['all.metrics.nearest_last']['q'][4],8.)
ck('anchor missing',add['all.metrics.nearest_last']['missing'],1)
ck('paired min',add['all.metrics.nearest_min']['q'][4],2.5)
ck('yaw rate',isclose(add['all.metrics.yaw_abs']['q'][4],5*pi,rel_tol=1e-14),True)
ck('fine',add['count.32-44.all'],[0,0,1,0])
ck('none eligible reported',('all_eligible.n' not in add and
    out['pending']['all_eligible.n']==('legal_basis',)),True)
ck('no key in aggregate',any(x in json.dumps(out,allow_nan=False)
                             for x in ('paper-','invented-','@order','@pool','800000')),False)

def bad(label,why,**kwargs):
    try:
        project(**kwargs)
    except ValueError as ex:
        ck(label,str(ex),why)
    else:
        ck(label,'accepted',why)


def change(name,value):
    return ((p[0],dict(p[1],**{name:value})),q)


bad('raw member swap','binding',pieces=(q,p))
bad('source list reversed','reference-order',ordered=(b,a))
bad('missing member','missing-member',pieces=(p,))
bad('extra member','extra-member',pieces=(p,q,p))
bad('raw anchor','binding',pieces=((dict(p[0],key=dict(p[0]['key'],anchor_us=800001)),p[1]),q))
bad('candidate name clash','binding',pieces=((dict(p[0],candidate_ids=list(reversed(a.candidates))),p[1]),q))
bad('axis drift','source-clock',ordered=(replace(a,seconds=times[:18]+(-.201,)+times[19:]),b))
bad('pool mismatch','pre-pool',ordered=(replace(a,roster=a.roster[:-1]),b))
bad('unproved speed','unproved-speed',basis=replace(proof,anchor_source=False))
bad('menu inferred','no-menu-source',basis=replace(proof,legal_basis=True))
ignored=[]
def unadmitted():
    ignored.append(True)
    yield p
bad('absent pool','full_pool',pieces=unadmitted(),basis=replace(proof,full_pool=False))
bad('absent history authorization','history_only',pieces=unadmitted(),basis=replace(proof,history_only=False))
ck('not consumed',ignored,[])
bad('foreign field','projection-only',pieces=change('other',np.zeros(())))
bad('outside frame missing','history-shape',pieces=change(f.HIST[2],p[1][f.HIST[2]][:1]))
bad('mask type','history-shape',pieces=change(f.HIST[1],p[1][f.HIST[1]].astype(np.uint8)))
bad('wrong centre','ego-index',pieces=change(f.HIST[4],np.array(1)))
for label,k,i,j,value,why in (
       ('candidate empty',3,1,20,False,'track-mask'),
       ('ego last',1,0,20,False,'track-mask'),
       ('invalid pad',1,2,19,True,'padding')):
    m,z = q if label=='invalid pad' else p
    altered = z[f.HIST[k]].copy()
    altered[i,j] = value
    pieces = (p,(m,dict(z,**{f.HIST[k]:altered}))) if label=='invalid pad' else change(f.HIST[k],altered)
    bad(label,why,pieces=pieces)
for label,k,value,why in (('speed corrupt',35,np.nan,'speed'),('ego off origin',0,2.,'origin')):
    altered = p[1][f.HIST[0]].copy()
    altered[0,20,k] = value
    bad(label,why,pieces=change(f.HIST[0],altered))
pins('after')
print('checks',n)
print('RESULT: PASS')
