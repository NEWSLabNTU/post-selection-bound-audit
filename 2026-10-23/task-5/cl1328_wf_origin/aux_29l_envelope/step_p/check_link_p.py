"""PC-only, new adapter integration only. No argument or real input routes."""
from pathlib import Path
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from hashlib import sha256
from io import BytesIO
import importlib
import sys
import traceback

D = Path(__file__).resolve().parent
T = D.parents[2]
PROGRAMS = [
 [
  1630,
  "cl1329_keyan11/b2_1226/null_core.py",
  "0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6"
 ],
 [
  1641,
  "cl1329_keyan11/aux_28i/aux_i.py",
  "b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d"
 ],
 [
  1714,
  "cl1329_keyan11/aux_28i_key/aux_i_key.py",
  "125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd"
 ],
 [
  1937,
  "cl1329_keyan11/aux_nd_28j/cells_j.py",
  "8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825"
 ],
 [
  1939,
  "cl1329_keyan11/aux_nd_28j/reuse_j.py",
  "1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0"
 ],
 [
  2441,
  "cl1329_keyan11/aux_nd_28k/cell_k.py",
  "3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea"
 ],
 [
  3988,
  "cl1329_keyan11/aux_29m_a24/a24_m.py",
  "ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702"
 ],
 [
  5123,
  "cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py",
  "fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c"
 ],
 [
  5251,
  "cl1329_keyan11/aux_29l/entry29l.py",
  "fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a"
 ],
 [
  5411,
  "cl1329_keyan11/aux_29l_site/axis_nd.py",
  "3508efe3b18b1c30384c01a2570ffc3524cddb5a6d237052afe4a1461dc8cac4"
 ],
 [
  0,
  "cl1328_wf_origin/aux_29l_envelope/step_p/wf_a24_p.py",
  "59704c03cc865d0843e5198dd8de0dadf03585d3d6a6ecca47b62127ce8462c5"
 ]
]


def check(name, seen, wanted):
    print(name, 'observed', seen, 'expected', wanted, flush=True)
    if seen != wanted:
        raise AssertionError(name)


def main():
    import numpy as np
    for code, rel, pin in PROGRAMS:
        f = T / rel
        check('source ' + f.name, sha256(f.read_bytes()).hexdigest(), pin)
        sys.path.insert(0, str(f.parent))
    for code, rel, _ in PROGRAMS:
        f = T / rel
        mod = importlib.import_module(f.stem)
        check('module ' + f.name, Path(mod.__file__).resolve() == f.resolve(), True)
    import wf_a24_p as p
    import a24_m as m
    from entry29l import Header
    from axis_nd import ordered_sha
    from cell_k import SEEDS, fold_of

    keys = ('mock-no-swap', 'mock-swap')
    axis = np.tile(np.array([[1,0]], dtype='<i8'), (20000,1))
    axis.flags.writeable = False
    ref = sha256(axis.tobytes()).hexdigest()
    pre = sha256(axis[:2000].tobytes()).hexdigest()
    a = Header('unit-P', 'Wayformer', 'local-synthetic', ordered_sha(keys), ref,
               SEEDS,(True,True,True),tuple(range(20000)),axis,keys)
    b = replace(a)
    inactive = m.Window(keys[0], fold_of(keys[0]), False, 5,0,6,'stub-off')
    w = m.Window(keys[1], fold_of(keys[1]), True, 31,2,94,'stub-on')
    scope = m.Scope((inactive,w),1,'top1')
    index = ((0,'S0',-1,-1),) + tuple(
        (row,'R', 1+(row-32)//2, (row-32)%2) for row in range(32,94))
    only = (0,) + tuple(range(32,94))
    wid = sha256(b'synthetic-member').hexdigest()
    shards = {}
    errors = {}
    references = {}
    for q, seed in enumerate(SEEDS,1):
        xy = np.zeros((94,6,60,5), dtype='<f4')
        top = np.full(94,4,dtype='<i2')
        prob = np.zeros((94,6),dtype='<f4')
        prob[:,4] = 1
        xy[93,4,:30,1] = q
        xy[32,0,:,0] = 100
        xy[33,4,30:,0] = 100
        xy[34,4,:,2] = 100
        xy[1:32,4,:,:2] = 100
        buf = BytesIO()
        np.savez(buf,trajectory=xy,probability=prob,top1=top)
        raw = buf.getvalue()
        shards[seed] = raw
        J = np.full(94,15.,dtype='<f8')
        J[0] = 10.
        J[1:32] = 0.
        J[93] = 10.-q
        J.flags.writeable = False
        errors[seed] = J
        tag = (a.batch,a.model,a.version,seed,w.key,w.fold,w.menu_ref)
        references[seed] = p.Route(tag,index,wid,sha256(raw).hexdigest())

    class Fixture:
        def __init__(self, refs):
            self.refs = refs
            self.calls = []
            self.bound = False

        def bind_once(self, x, y, z):
            if self.bound or not (x is a and y is b and z is scope):
                return False
            self.bound = True
            return True

        def seed_binding(self, s):
            return int(s), True, ref, pre

        def route(self, s, key):
            check('eligible route', key == w.key, True)
            return self.refs[s]

        def take_error(self, s, key):
            self.calls.append((s,key,'J'))
            e = p.error_field(self.refs[s].stamp, w, errors[s])
            check('full block to S0+R', e.rows == only and e.value.shape == (63,) and
                  (e.value[1:-1]==15.).all() and e.value[0]==10., True)
            return e

        def take_shard(self, s, member):
            self.calls.append((s,member,'F'))
            return shards[s]

    ok = Fixture(references)
    out = p._join(a,b,scope,ok)
    check('single eligible stream per seed', ok.calls == [item for s in SEEDS for item in
          ((s,w.key,'J'),(s,wid,'F'))], True)
    check('mask', out['n'], 1)
    check('coincident original and F row', (out['greedy']['point'],out['H']['point']), (2.,2.))
    check('locked winner retained', out['locked_random']['point'] > 1., True)
    check('draw support', out['greedy']['invalid_draws'], 0)
    # Change just one slot, preserving every other value and the very same buffers.
    bad = dict(references)
    bad[SEEDS[0]] = replace(bad[SEEDS[0]], actions=index[:1]+((32,'R',2,0),)+index[2:])
    altered = Fixture(bad)
    try:
        p._join(a,b,scope,altered)
    except ValueError as exc:
        observed = str(exc)
    else:
        observed = 'accepted'
    check('only physical slot differs', observed, 'physical-order')
    check('negative payload takes', len(altered.calls), 0)
    for _, rel, pin in PROGRAMS:
        f = T / rel
        check('post ' + f.name,sha256(f.read_bytes()).hexdigest(),pin)
    print('PASS PC NEW LINK ONLY',flush=True)


if __name__ == '__main__':
    with (D/'records'/'check_link_p.txt').open('x',encoding='utf-8',newline='\n') as log:
        with redirect_stdout(log), redirect_stderr(log):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                sys.exit(1)
