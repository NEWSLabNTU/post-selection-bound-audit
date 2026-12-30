"""PC-only new A04 join. Two artificial rows; never a data source or a result."""
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
from pathlib import Path
import json, sys, traceback
import numpy as np

D = Path(__file__).resolve().parent
T = D.parents[5]
LOCK = '29da8452b1a0d15ce71e4bbcf99a81a22a83695ddc4182db7b00d542ce038250'


def ck(name, got, want):
    print(name, 'observed', got, 'expected', want, flush=True)
    if got != want:
        raise AssertionError(name)


def pin(s):
    return sha256(s.encode()).hexdigest()


def main():
    raw = (D/'LOCK_A04_Q7.tsv').read_bytes()
    ck('lock', sha256(raw).hexdigest(), LOCK)
    items = [r.split('\t') for r in raw.decode().splitlines()[1:]]
    ck('count', len(items), 9)
    for code, name, digest in items:
        f = T/name
        ck('before '+code, sha256(f.read_bytes()).hexdigest(), digest)
        if code in ('C7944', 'C8121', 'C8602'):
            sys.path.insert(0, str(f.parent))
    import bridge_q5
    api = bridge_q5.link()
    import wf_past_q7 as a
    w, h, r = a.wf, api.history, api.route
    for code, name, digest in items:
        f = T/name
        if f.suffix == '.py':
            ck('module '+code, Path(sys.modules[f.stem].__file__).resolve() == f.resolve(), True)
    ck('same modules', (a.h is h, a.route is r, w.Contract is h.Contract), (True, True, True))
    scope = r.Scope('WOMD', 'Wayformer', '@fixture','@view','@order','@pool')
    selected = tuple('inside'+str(i) for i in range(1,32))
    keys = ('artificial-A', 'artificial-B')
    seen = []
    refs, locators = [], []
    for i, name in enumerate(keys):
        ego = 'actor'+str(i)
        ident = dict(recording_id=name, anchor_us=2000000, center_id=ego)
        wid = pin(json.dumps(ident, separators=(',', ':'), sort_keys=True))
        slots = (ego,) + (selected if i == 0 else (None,)*31)
        outside = ('outside',) if i == 0 else ()
        refs.append(h.Ref(name, ego, outside+tuple(reversed(selected)) if not i else ()))
        locators.append(a.Locator(w.Key(name,2000000,ego,wid), name, 'original', slots,
                                outside, pin('member'+name), pin('past'+name),
                                tuple(j/10 for j in range(21))))
    c = h.Contract('WOMD','Wayformer',.1,21,tuple(refs),True)
    idx = a.Index(scope,pin('cache'),tuple(locators))
    cases = (('direct','ok'),('unverified','ok'),('wrong-key','source-key'),
             ('member','member-binding'),('different-clock','clock-disagreement'),
             ('no-precision','AXIS'),('outside-lost','mask-occupancy'),
             ('pair','R_IDENTITY'),('production-size','full-evaluation'))
    for case, want in cases:
        verified = case != 'unverified'
        proof = r.Proof(True,True,True,True,True,verified,verified)
        taken, requested, moves = [], [], []
        left, right = idx.rows
        if case == 'wrong-key':
            right = right._replace(vehicle_day='other')
        if case == 'no-precision':
            left = left._replace(original_seconds=None)
        index = idx._replace(rows=(left,right))

        def borrow(i, wid):
            row = index.rows[i]
            taken.append((i, wid == row.key.window_id))

            def block(native):
                names = row.slot_ids if native else row.candidate_ids
                mask = np.zeros((len(names),21), dtype=bool)
                if native:
                    mask[0] = True
                    mask[0,7] = False
                    if i == 0:
                        mask[1:,20] = True
                        mask[1,7] = True
                elif i == 0 and case != 'outside-lost':
                    mask[0,19] = True
                mask.flags.writeable = False

                def at(label):
                    j,t,col = label
                    requested.append((i,native,j,t,col))
                    if not mask[j,t]:
                        raise AssertionError('invalid frame requested')
                    if col == 32:
                        shift = 1 if case=='different-clock' and not native else 0
                        return np.float32((t+shift)/10)
                    if col in (0,1):
                        return np.float32((2,3)[col] if not native else (20-t,0)[col])
                    if not native or j or (col in (35,36) and (t!=20 or not verified)):
                        raise AssertionError('unapproved field')
                    return np.float32({33:0,34:1,35:3,36:4}[col])

                return a.Block(mask,at)
            return a.Past(scope, index.cache_sha256, i, wid,
                          pin('wrong') if case=='member' else row.shard_sha256,
                          row.history_sha256,0,block(True),block(False))

        def options(i,wid):
            row = index.rows[i]
            moves.append((i, wid == row.key.window_id))
            pairs = tuple(w.Replacement('R',n,0,name,'outside')
                          for n,name in enumerate(selected,1)) if not i else ()
            if case=='pair' and not i:
                pairs = (pairs[0]._replace(candidate_id='other'),) + pairs[1:]
            return w.Options(row.key,True,pairs)

        try:
            fn = a.read_inputs if case=='production-size' else a._project
            result = fn(scope,scope,proof,c,index,borrow,options if verified else None)
            ck(case+' shared contract',api._triple(scope,c,result,proof) is result, True)
            got = 'ok'
        except ValueError as exc:
            got = str(exc)
        ck(case+' status', got, want)
        seen.append(got)
        if want != 'ok':
            ck(case+' source prefix', taken, [] if case in ('wrong-key','production-size') else [(0,True)])
            ck(case+' menu prefix', moves, [(0,True)] if case=='pair' else [])
            if case in ('wrong-key','production-size','member'):
                ck(case+' no fields',requested,[])
            continue
        ck(case+' order',taken,[(0,True),(1,True)])
        ck(case+' menu access',moves,taken if verified else [])
        original, windows, menus = result
        one,two = windows
        ck(case+' independent',original is c,True)
        ck(case+' clock',one.seconds,tuple(j/10-2 for j in range(21)))
        ck(case+' masked anchor and speed',(one.pose[7],one.pose[20],one.anchor_mps),
           (None,(0.,0.,0.),5. if verified else None))
        ck(case+' prior outside',one.others[0],('outside',(None,)*19+((2.,3.),None)))
        ck(case+' order maintained',tuple(name for name,_ in one.others),refs[0].roster)
        ck(case+' empty population',two.others,())
        ck(case+' witnesses',tuple(m.legal for m in menus),
           (tuple((v,'outside') for v in selected),()) if verified else (None,None))
        want_trace=[]
        for i in (0,1):
            for t in range(21):
                if t == 7:
                    continue
                cols = (32,0,1,33,34)+((35,36) if verified and t==20 else ())
                want_trace.extend((i,True,0,t,k) for k in cols)
            if not i:
                want_trace.extend((0,True,1,7,k) for k in (32,0,1))
                want_trace.extend((0,True,j,20,k) for j in range(1,32) for k in (32,0,1))
                want_trace.extend((0,False,0,19,k) for k in (32,0,1))
        ck(case+' exact call count',len(requested),len(want_trace))
        ck(case+' ordered field access',requested == want_trace,True)
    ck('all cases',seen,[v for _,v in cases])
    for code, name, digest in items:
        ck('after '+code,sha256((T/name).read_bytes()).hexdigest(),digest)
    print('PASS Q7 PC ONLY. NO ACTUAL INPUTS, AUTHORITY, ESTIMATOR OR OUTPUT CALL.')


if __name__=='__main__':
    with (D/'records'/'check_past_q7_r2.txt').open('x',encoding='utf-8',newline='\n') as stream:
        with redirect_stdout(stream), redirect_stderr(stream):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
