"""Fresh 29L synthetic integration only. No earlier tests are imported."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import json
import sys

D = Path(__file__).resolve().parent
T = D.parents[2]
PINS = [
  [
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md",
    "4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt",
    "e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76"
  ],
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
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
    "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt",
    "5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_DISTANCE_28D_01.md",
    "bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt",
    "8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md",
    "bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt",
    "74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/RECEIPT_A04_COUNTS_AND_VIEWS_28E.md",
    "3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt",
    "c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/DISPATCH_RANGE_AND_SOURCES_28H.md",
    "b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b"
  ],
  [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt",
    "35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f"
  ],
  [
    "cl1329_keyan11/range_a04_28h/HANDOFF_ROUTE_H.md",
    "d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e"
  ],
  [
    "cl1329_keyan11/range_a04_28h/CLAIMS_HANDOFF_ROUTE_H.txt",
    "b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c"
  ],
  [
    "cl1328_wf_origin/range_a04_28h/HANDOFF_A04_WF_WOMD_28H.md",
    "bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b"
  ],
  [
    "cl1328_wf_origin/range_a04_28h/CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt",
    "b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12"
  ]
]
number = 0


def ck(label, got, expected):
    global number
    print(label, 'observed', got, 'expected', expected, flush=True)
    if got != expected:
        raise AssertionError(label)
    number += 1


def reject(label, fn, expected):
    try:
        fn()
    except ValueError as exc:
        rc = str(exc)
    else:
        rc = 'accepted'
    ck(label, rc, expected)


def pins(phase, refs):
    for name, h in refs:
        ck(phase+' '+Path(name).name, sha256((T/name).read_bytes()).hexdigest(), h)
    ck(phase+' self', sha256(Path(__file__).read_bytes()).hexdigest(), sys.argv[1])


pins('before', PINS)
for idx in [0]+list(range(9,23,2)):
    receipt = (T/PINS[idx+1][0]).read_text(encoding='utf-8-sig').splitlines()
    ck('pair '+str(idx+1), (receipt[1],receipt[-1]),
       ('draft sha256 after fill: '+PINS[idx][1], 'RESULT: PASS'))
modules = PINS[2:9]
sys.path[:0] = list(dict.fromkeys(str((T/f).parent) for f,h in modules))
import history_d1 as d
import summary_d1 as summary
import counts_e as count
import route_h as r
import adapt_h as a
import wf_a04_28h as w
import womd29 as z
for m, (name, _) in zip((d,summary,count,r,a,w,z), modules):
    ck(m.__name__, Path(m.__file__).resolve(), T/name)

AB,ND,WF = 'AutoBot','NDPNet','Wayformer'
N = (14,31,32,45,65)
S = (0.,.05,.5,5.,None)
SEC = tuple((i-20)*.1 for i in range(21))
POSE = (None,)*18+((10.,0.,0.),(6.,0.,0.),(0.,0.,0.))
KNOWN = r.Proof(True,True,True,True,True,True,True)
LAST = (4,None,10,None,15)
MIN = (1,3,7,None,11)
STATES = {AB:('no','eligible','eligible','eligible','eligible'),
          ND:('no','no','eligible','eligible','eligible'),
          WF:('no','no','eligible','unknown','eligible')}
AXES = ('le14','15-31','gt31','32-44','45-64','65+')
INDICES = ((0,), (1,), (2,3,4), (2,), (3,), (4,))
STATUS = ('all','eligible','no','unknown')


def fake(scope):
    model = scope.model
    way = model == WF
    refs, windows, menus, mapping = [], [], [], []
    prefix = 'paper-' if way else '@'
    for i, n in enumerate(N):
        ego = prefix+'ego'+str(i)
        keys = tuple(prefix+'unit'+str(i)+'_'+str(j).zfill(2) for j in range(n))
        roster = keys[::-1]
        cut = 14 if model == AB else 31
        selected, outside = keys[:cut], keys[cut:]
        def positions(j):
            track = [(0.,0.)]+[None]*20   # no ego at time 0
            if j == 0 and MIN[i] is not None:
                track[19] = (6.+MIN[i],0.)  # disappears before the anchor
            if j == n-1 and LAST[i] is not None:
                track[20] = (float(LAST[i]),0.)  # outside when full
            return tuple(track)
        if way:
            key = w.Key('paper-scene'+str(i), 100+i, ego, 'paper-w'+str(8-i))
            slots = (ego,)+selected+(None,)*(31-len(selected))
            refs.append(w.RefRow(key, slots, outside, roster))
            def track(k, points):
                return w.Track(k, tuple(p is not None for p in points), points)
            tracks = [track(k,positions(j)) for j,k in enumerate(keys)]
            s0 = (track(ego,POSE),)+tuple(tracks[:31])+(None,)*(31-len(selected))
            windows.append(w.Frame(key,0,SEC,s0,tuple(tracks[31:]),S[i]))
            rr = tuple(w.Replacement('R',s,j,k,t)
                       for s,k in enumerate(selected,1) for j,t in enumerate(outside))
            menus.append(w.Options(key,False,rr[:1]) if i==3 else w.Options(key,True,rr))
        else:
            k = '@w'+str(i)
            refs.append(d.Ref(k,ego,roster))
            tr = tuple((x,positions(j)) for j,x in enumerate(keys))[::-1]
            windows.append(d.Window(k,ego,SEC,POSE,S[i],tr))
            legal = tuple((x,y) for x in selected for y in outside)
            if model == AB:
                sid = '@scene'+str(8-i)
                mapping.append((sid,k))
                menus.append(a.AB(sid,k,selected,outside,len(outside),legal,bool(legal),True))
            else:
                menus.append(a.NDP(k,selected+(ego,),outside,legal,bool(legal),True))
    if way:
        cell = w.Cell('WOMD',WF,'paper-29L')
        ev = w.Evidence(cell,tuple(refs),True,True,True,True,True)
        return z.WayBatch(scope,'paper-29L',ev,w.Stream(cell,tuple(windows)),w.Stream(cell,tuple(menus)))
    return a.Batch(scope,d.Contract('WOMD',model,.1,21,tuple(refs)),
                   tuple(windows),tuple(menus),tuple(mapping))


def offers(scope):
    # Independent literal descriptor. The routing catalog does not construct it.
    if scope.model == WF:
        return ()
    out = []
    for i, axis in enumerate(AXES):
        for state in STATUS:
            if scope.model == ND and state!='eligible':
                continue
            path = 'models.'+scope.model+'.'+axis+'.'+state
            meaning = 'windows|non_ego_pre|anchor_mps|[0,.5),[.5,5),[5,inf),missing|'+axis+'|'+state
            out.append(r.Offer(scope,'A32',path,meaning,'@same'+str(i)+state,
                               scope.model==AB or i!=5,KNOWN))
    return tuple(out)


def verify(tag, scope, batch, prior):
    gaps, choice, b, inc = z._prepare(scope,KNOWN,batch,prior)
    result = z._finish(scope,gaps,choice,b,inc)
    add, used, pending = result['add'], result['reuse'], result['pending']
    ck(tag+' gaps', gaps, ('legal_basis','missing-speed') if tag==WF else ('missing-speed',))
    ck(tag+' groups', [b[k]['n'] for k in ('all','all_eligible','near','near_eligible')],
       [5,{AB:4, ND:3, WF:2}[tag],1,0])
    ck(tag+' actual states', b['all']['pool_x_status'],
       [[0,0,1,0],[1,int(tag==AB),int(tag!=AB),0],[2,2 if tag==WF else 3,0,int(tag==WF)]])
    ck(tag+' speed', count.speed_vector(b['all']), [2,1,1,1])
    ck(tag+' pool median', add['all.metrics.pool_count']['q'][4],32)
    ck(tag+' no extrapolation', result['units']['distance_definition'], {
        'unit':'m','cross_dataset_comparable':False,'nearest_last':'paired_centres_anchor_only',
        'nearest_min':'paired_centres_history_including_anchor'})
    for metric, expected in [('nearest_last',(3,2,10,[0,1,2,3])),
                             ('nearest_min',(4,1,5,[1,2,3,4]))]:
        t = add['all.metrics.'+metric]
        ck(tag+' '+metric,(t['valid'],t['missing'],t['q'][4],t['threshold_n']),expected)
        ck(tag+' own denominator '+metric,t['threshold_share'],[n/expected[0] for n in expected[3]])
    ck(tag+' near only anchor zero',add['near.metrics.nearest_last']['q'][4],4)
    ck(tag+' near history',add['near.metrics.nearest_min']['q'][4],1)
    ck(tag+' no duplicate',len(set(used)&set(add) | set(pending)&set(add) | set(used)&set(pending)),0)
    ck(tag+' size',(len(used),len(add),len(pending),result['missing']),
       {AB:(24,120,0,()),ND:(5,138,1,()),WF:(0,61,83,())}[tag])
    speed_rest = add['by_womd_count.gt31.all.metrics.speed.valid+q+speed_bins_share']
    ck(tag+' remainder only',sorted(speed_rest),['q','speed_bins_share','valid'])
    ck(tag+' remainder values',(speed_rest['valid'],speed_rest['q'][4],speed_rest['speed_bins_share']),
       (2,2.75,[0.,.5,.5]))
    ck(tag+' no raw',any(word in json.dumps(result,allow_nan=False)
       for word in ('paper-', '@', 'scenario_id', 'window_id','recording_id','anchor_us')),False)
    # Read the original in-memory ABC and fine axes directly. Independently
    # construct expected four-state vectors by listing the five window bins.
    for j,ix in enumerate(INDICES):
        axis = AXES[j]
        for k,status in enumerate(STATUS):
            key = 'count.'+axis+'.'+status
            vector = [0]*4
            for pos in ix:
                if status == 'all' or STATES[tag][pos]==status:
                    vector[(0,0,1,2,3)[pos]] += 1
            if j < 3 and k < 2:
                m = b['by_womd_count'][j][status]['metrics']['speed']
                raw = m['speed_bins_n'] + [m['missing']]
            elif j < 3:
                raw = inc['counts']['coarse_no_unknown'][j][1][k-2]
            else:
                raw = inc['counts']['inside_gt31'][j-3][1][k]
            ck(tag+' raw '+key,raw,vector)
            if tag==AB or tag==ND and k==1 and j!=5:
                ck(tag+' credit '+key,used[key],'A32')
            elif tag==ND and k==1:
                ck(tag+' unsigned '+key,pending[key],('independent-receipt',))
            elif tag==WF and k!=0:
                ck(tag+' waiting '+key,pending[key],('legal_basis',))
            else:
                ck(tag+' delivery '+key,add[key],vector)
    return gaps, choice, b, inc


scopes = {m:r.Scope('WOMD',m,'@round',v,'@order','@pool')
          for m,v in ((AB,'F0'),(ND,'F0-29'),(WF,'@main'))}
batches = {m:fake(s) for m,s in scopes.items()}
drafts = {m:verify(m,s,batches[m],offers(s)) for m,s in scopes.items()}
for l,t in ((AB,ND),(ND,WF),(WF,AB)):
    reject(l+' swapped increment',lambda:z._finish(scopes[l],*drafts[l][:3],drafts[t][3]),'mixed-cell')
reject('wrong batch',lambda:z.run(scopes[AB],KNOWN,batches[ND]),'scope')
reject('A32 wrong source cell',lambda:z.run(scopes[ND],KNOWN,batches[ND],offers(scopes[AB])),'scope')
reject('WF stamp',lambda:z.run(scopes[WF],KNOWN,replace(batches[WF],paper_batch='paper-other')),
       'way-crosswalk')
reject('WF A32 nonexistent route',lambda:z.run(scopes[WF],KNOWN,batches[WF],
       (replace(offers(scopes[AB])[0],scope=scopes[WF]),)),'route')
bad = batches[WF]
no_pool = replace(bad,evidence=bad.evidence._replace(full_pool=False))
blocked = z.run(scopes[WF],KNOWN,no_pool)
ck('WF missing pool',(blocked['gaps'],len(blocked['missing']),blocked['add']),
   (('full_pool','way-full_pool'),144,{}))
pins('after', modules)
print('checks',number)
print('RESULT: PASS')
