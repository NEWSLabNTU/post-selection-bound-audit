"""One new synthetic full-path example per development adapter. No data loaders."""
from pathlib import Path
from dataclasses import replace
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
W = ROOT / 'cl1331_wf_nuplan_142/range_a04_28h'
M = ROOT / 'cl1332_mtr_nuplan_118/range_a04_28h'
A = ROOT / 'cl1329_keyan11/range_a04_28h'
D = ROOT / 'cl1329_keyan11/range_a04_28d_distance'
E = ROOT / 'cl1329_keyan11/range_a04_28e'
T = HERE.parent
PINS = {
    T/'DISPATCH_AUX_PARALLEL_29L.md': '4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41',
    T/'CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt': 'e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76',
    W/'HANDOFF_NW_A04_28H.md': '32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837',
    M/'HANDOFF_NM_A04_28H.md': '657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f',
    A/'HANDOFF_ROUTE_H.md': 'd6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e',
    W/'nw28h.py': 'e8aa04a768156abd9a469680e262db57670abe0f7e74d5f87a269b2338afd5cc',
    M/'nm28h.py': '77cc4168d05914e628e412172f48a3144bd5860008f6aa9b5b075e0eb96c708a',
    A/'adapt_h.py': '1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206',
    A/'route_h.py': '88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44',
    D/'history_d1.py': '7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281',
    D/'summary_d1.py': '98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36',
    E/'counts_e.py': 'b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb',
}
N = 0


def check(label, got, want):
    global N
    print(label, 'observed', repr(got), 'expected', repr(want), flush=True)
    if got != want:
        raise AssertionError(label)
    N += 1


def reject(label, fn, want):
    try:
        fn()
    except ValueError as exc:
        check(label, str(exc), want)
    else:
        check(label, 'accepted', want)


for src, sha in PINS.items():
    check('source.'+src.name, hashlib.sha256(src.read_bytes()).hexdigest(), sha)
gate = (T/'CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt').read_text(encoding='utf-8').splitlines()
check('order.link', gate[1], 'draft sha256 after fill: '+PINS[T/'DISPATCH_AUX_PARALLEL_29L.md'])
check('order.receipt', gate[-1], 'RESULT: PASS')
sys.path[:0] = list(map(str, (HERE, D, E, A, M, W)))
import history_d1 as h
import route_h as r
import adapt_h as a
import nw28h as w
import nm28h as m
import join_dev as j

for mod, folder in ((h,D),(r,A),(a,A),(w,W),(m,M),(j.D,D),(j.E,E),(j,HERE)):
    check('loaded.'+mod.__name__, Path(mod.__file__).resolve()==folder/(mod.__name__+'.py'), True)

# Six original windows, not derived from a filtered menu index.
DOMAIN = 'nuPlan_dev'
NS = (0, 1, 32, 32, 33, 31)
SPEED = (None, .5, .02, 5., None, .05)
CLOCK = tuple(range(-2000,1,100))
S = tuple(i/1000 for i in CLOCK)
POSE = tuple((float(i), 0., 0.) for i in range(-20, 1))
OK = r.Proof(True, True, True, True, True, True, True)


def roster(n):
    return tuple('@p%02d'%z for z in range(n))


def mk_ref(i, n, ego):
    return h.Ref('@win%d'%i, ego, roster(n), '@rec%d'%(i//2), '@day%d'%(i//4))


def path(close):
    return (None,)*18 + (((1.,0.), (3.,4.), None) if close else ((12.,0.), (13.,0.), None))


def track(key, positions):
    return m.Track(key, positions, tuple(p is not None for p in positions))


def fixture(model):
    scope = r.Scope(DOMAIN, model, '@batch', '@main', '@order', '@pool')
    ego = 'ego' if model == 'MTR' else '@ego'
    original = h.Contract(DOMAIN, model, .1, 21,
                          tuple(mk_ref(i,n,ego) for i,n in enumerate(NS)))
    refs, windows, menus, dev, ev = [], [], [], [], []
    bs, ds, ts, rs = [], [], [], []
    for i, (n, v) in enumerate(zip(NS, SPEED)):
        ref = mk_ref(i,n,ego)
        refs.append(ref)
        k = ref.key
        sel, outside = ref.roster[:31], ref.roster[31:]
        physical = (ego,) + sel
        slots = physical + (None,)*(32-len(physical))
        legal = None if i==3 else tuple((u,z) for u in sel for z in outside)
        others = tuple((s0, path(z==n-1)) for z,s0 in enumerate(ref.roster))
        windows.append(h.Window(k,ego,S,POSE,v,others))
        menus.append(h.Menu(k,DOMAIN,model,n,sel,outside,legal))
        dev.append(a.Dev(k,ref.recording,ref.vehicle_day,n,len(outside),
                         sel,outside,legal,legal is not None))
        ev.append(w.Eval(k,ref.recording,ref.vehicle_day,slots,outside,v))
        if model != 'MTR':
            continue
        token = m.Key(k,ref.recording,4000000+i*100000,ego)
        b = m.Build(i,token,'@inp%d'%i,'@hist%d'%i,slots,outside,
                    ref.roster,len(physical),len(outside),n+1)
        bs.append(b)
        ds.append(m.CacheDay(scope.batch,token,ref.vehicle_day,True))
        tracks = {id0:track(id0,x) for id0,x in others}
        tracks[None] = track(None,(None,)*21)
        tracks[ego] = track(ego,tuple((x,y,0.,1.) for x,y,ang in POSE))
        ts.append(m.History(scope.batch,token,b.input_token,b.history_token,CLOCK,
                            tuple(tracks[x] for x in slots),tuple(tracks[x] for x in outside),v))
        edits = None if legal is None else tuple(
            m.Edit(o,z,slots[:o]+slots[o+1:]+(name,))
            for o in range(1,len(physical)) for z,name in enumerate(outside))
        rs.append(m.Replacements(scope.batch,token,DOMAIN,model,legal,edits))
    if model=='AutoBot':
        return j.autobot, dict(batch=a.Batch(scope,replace(original, ordered=tuple(refs)),
                                           tuple(windows),tuple(dev))), original, scope
    if model=='Wayformer':
        return j.wayformer, dict(eval_windows=tuple(ev),windows_index=('@win2','@win3','@win4'),
                                 history=tuple(windows),menus=tuple(menus),same_batch=True,
                                 speed_source='ego_speed_t0_mps'), original, scope
    return j.mtr, dict(origin=m.Origin(scope.batch,DOMAIN,model,True,True,True,True,tuple(bs)),
                       days=tuple(ds),histories=tuple(ts),replacements=tuple(rs)), original, scope


def run(model):
    fn, kw, order, scope = fixture(model)
    def call(ref=order, evidence=OK, offers=(), **changes):
        return json.loads(fn(scope,evidence,ref,offers=offers,**dict(kw,**changes)))
    def ck(name, got, want):
        check(model+'.'+name, got, want)
    out = call()
    f = out['fields']
    ck('fields', (len(f),out['unavailable']), (52,[]))
    ck('denominators',[f[name+'.n'] for name in r.SUPPORT],[6,2,1,1])
    ck('actual',f['all.pool_x_status'],[[0,0,1,0],[1,0,1,0],[31,0,1,0],[32,1,0,1],[33,1,0,0]])
    ck('eligible',f['all_eligible.pool_x_status'],[[32,1,0,0],[33,1,0,0]])
    ck('unknown',out['coverage'],{'speed':'valid_only','eligibility':'known_only'})
    ck('gaps',out['gaps'],['legal_basis','missing-speed'])
    expected = {
        'all': [[0,0,0,1],[0,1,0,0],[1,0,0,0],[1,0,1,0],[0,0,0,1]],
        'eligible': [[0]*4,[0]*4,[0]*4,[1,0,0,0],[0,0,0,1]],
        'no': [[0,0,0,1],[0,1,0,0],[1,0,0,0],[0]*4,[0]*4],
        'unknown': [[0]*4,[0]*4,[0]*4,[0,0,1,0],[0]*4]}
    for status,val in expected.items():
        ck('speed-cross.'+status,f['count.actual.'+status],[[n,v] for n,v in zip([0,1,31,32,33],val)])
    for group,v in [('all',(4,2,[.5,.25,.25])), ('all_eligible',(1,1,[1.,0.,0.]))]:
        speed=f[group+'.metrics.speed']
        ck('anchor.'+group,(speed['valid'],speed['missing'],speed['speed_bins_share']),v)
    for name,d,hits in [('nearest_last',5.,[0,5,5,5]), ('nearest_min',1.,[5,5,5,5])]:
        metric=f['all.metrics.'+name]
        ck(name,(metric['valid'],metric['missing'],metric['q'],metric['threshold_n'],
                 metric['top1']), (5,1,[d]*9,hits,dict(windows=5,recordings=3,vehicle_days=2)))
        ck(name+'.denominator',metric['threshold_share'],[v/5 for v in hits])
    ck('scope', (out['domain'],out['model'],out['meta']['count_axis'],out['meta']['pool']),
       (DOMAIN,model,'actual','pre_truncation_non_ego'))
    ck('no-id-or-proof', '@' in json.dumps(out),False)
    # One eligible-dependent field must remain pending. Two independent fields are reusable.
    def offer(source, path):
        return r.Offer(scope,source,path,r.catalog(scope)[source,path][1],'@bound',True,OK)
    old = offer('28D01','all.n')
    old2 = offer('28E','counts.actual.*.all')
    held = offer('28E','counts.actual.*.eligible')
    partial = call(offers=(old,old,old2,held))
    ck('reuse', (partial['reuse'],partial['pending'],len(partial['fields'])),
       (['all.n','count.actual.all'],{'count.actual.eligible':['legal_basis']},49))
    ck('same-other-fields',partial['fields']=={k:v for k,v in f.items() if
          k not in ('all.n','count.actual.all','count.actual.eligible')},True)
    reject(model+'.bad-binding', lambda: call(offers=(old,replace(old,binding='@other'))),
           'conflicting-fields')
    blocked = call(evidence=replace(OK,ordered=False))
    ck('no-original',(blocked['fields'],blocked['gaps'],len(blocked['unavailable'])),({},['ordered'],52))
    reverse = replace(order,ordered=order.ordered[::-1])
    reject(model+'.permutation',lambda:call(ref=reverse),
           'reference-order' if model=='Wayformer' else 'original-order')
    reject(model+'.unsupported-speed',lambda:call(evidence=replace(OK,anchor_source=False)),
           'anchor-source' if model=='AutoBot' else 'speed-evidence')
    bad_pool = replace(order,ordered=order.ordered[:2]+(
        replace(order.ordered[2],roster=order.ordered[2].roster[:-1]),)+order.ordered[3:])
    reject(model+'.missing-outside',lambda:call(ref=bad_pool),
           'pool' if model=='Wayformer' else 'original-order')
    # Validate the consumer detects a single changed aggregate in each frozen hand case.
    for path0, expected0, changed0 in [
            ('all_eligible.n',2,3),('near.n',1,2),
            ('all.metrics.nearest_last',5.,13.),('all.metrics.nearest_min',1.,3.),
            ('all.metrics.speed',.5,2/6)]:
        def verify(value):
            if value!=expected0:
                raise ValueError('hand-reference')
        source=f[path0]
        if path0.endswith('speed'):
            source=source['speed_bins_share'][0]
        elif 'nearest' in path0:
            source=source['q'][4]
        verify(source)
        reject(model+'.one-change.'+path0,lambda:verify(changed0),'hand-reference')
    if model=='AutoBot':
        batch=kw['batch']
        changed=replace(batch,rows=tuple(replace(row,legal=None,complete=False) for row in batch.rows))
        absent=call(batch=changed)
        ck('all-unknown', (absent['coverage']['eligibility'],len(absent['unavailable']),
            absent['fields']['all.n'], 'count.actual.eligible' in absent['fields']),
           ('unavailable',26,6,False))
    if model=='Wayformer':
        reject('Wayformer.batch',lambda:call(same_batch=False),'support-proof')
    if model=='MTR':
        reject('MTR.batch',lambda:call(origin=replace(kw['origin'],batch='@else')),'origin-batch')
        missing=call(histories=tuple(replace(x,ego_speed_t0_mps=None) for x in kw['histories']))
        speed=missing['fields']['all.metrics.speed']
        ck('no-speed',(missing['coverage']['speed'],speed['speed_bins_share'],speed['missing'],
            'near.n' in missing['fields'],len(missing['unavailable'])),('unavailable',[None]*3,6,False,24))


for cell in ('AutoBot','Wayformer','MTR'):
    run(cell)
print('PASS',N,'synthetic and source checks')
