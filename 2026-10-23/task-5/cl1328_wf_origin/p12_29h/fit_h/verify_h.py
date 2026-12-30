"""PC fixtures only. Every example is invented here, including all keys and targets."""
import ast
from dataclasses import replace
import hashlib
from pathlib import Path
import re
import sys
import types

import numpy as np

D = Path(__file__).resolve().parent
T = D.parents[2]
PINS = [
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py",
  "377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"
 ],
 [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 [
  "cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py",
  "2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 [
  "cl1329_keyan11/primary_29a/shared/shared_target.py",
  "1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"
 ],
 [
  "cl1329_keyan11/primary_29a/p12_29h/intake_h.py",
  "6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"
 ],
 [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 [
  "cl1328_wf_origin/p12_29h/wf29h.py",
  "9248866451221e91371a317767aad9471fd6f260e9839745b52af7147d6fb85f"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/records/terms.txt",
  "4c0fa1c339537946b5aece6b5c3dab4ebe5455a4fafbf2b58db01b43df792a0e"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/records/deps.txt",
  "0296572b68ac15b600a19ffe53776ddf355a88aba64e5762205da52a971fb2f5"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/kernels.py",
  "2a4c242db5a662925edef40396f05ff8aba94cfc1697649e0e769f5d1dc4eba9"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/prepare_h.py",
  "bc2b8967fd29d454370f4093b01d3fddb2f1425fd022114a6b39228244d0ea75"
 ],
 [
  "cl1328_wf_origin/p12_29h/fit_h/choose_h.py",
  "e3fb02498a43adce10c34e4521acaf30537f11f8fbfc3f87a252839e924d7d28"
 ]
]
count = 0


def check(label, want, got):
    global count
    count += 1
    same = want == got
    print(count, label, 'expected', want, 'observed', got, 'MATCH' if same else 'HOLD',
          file=o, flush=True)
    if not same:
        raise SystemExit(3)


def close(label, want, got, tol=1.e-8):
    delta = float(np.max(np.abs(np.asarray(want) - np.asarray(got))))
    print('max absolute deviation', delta, 'limit', tol, file=o, flush=True)
    check(label, True, delta <= tol)


def reject(label, why, fn):
    try:
        fn()
    except ValueError as e:
        got = str(e)
    else:
        got = 'accepted'
    check(label, why, got)


def pkg(name, folder):
    p = sys.modules[name] = types.ModuleType(name)
    p.__path__ = [str(folder)]
    return p


def load(name, pin, data):
    mod = sys.modules[name] = types.ModuleType(name)
    mod.__file__ = str(T/PINS[pin][0])
    mod.__package__ = name.rpartition('.')[0]
    exec(compile(data[pin], mod.__file__, 'exec'), mod.__dict__)
    if '.' in name:
        parent, _, leaf = name.rpartition('.')
        setattr(sys.modules[parent], leaf, mod)
    return mod


def software():
    files = []
    for path, want in PINS:
        src = (T/path).read_bytes()
        check('code or capture '+Path(path).name, want, hashlib.sha256(src).hexdigest())
        files.append(src.decode('utf-8-sig'))
    # Compare code as syntax trees, independent of line and doc layout.
    class Names(ast.NodeTransformer):
        def visit_Attribute(self, node):
            if isinstance(node.value, ast.Name) and node.value.id in ('C','P','Q','Z','W','K5','K9'):
                return ast.Name(id=node.attr, ctx=node.ctx)
            return self.generic_visit(node)
    def functions(s):
        tree = ast.parse(s)
        return {node.name:ast.dump(Names().visit(node)) for node in tree.body
                if isinstance(node, (ast.ClassDef, ast.FunctionDef))}
    extracted = {}
    for capture in files[8:10]:
        for line in capture.splitlines():
            match = re.fullmatch(r'(\w+) (\d+) (.*)', line)
            if match:
                m, num, line = match.groups()
                extracted.setdefault(m, {})[int(num)] = line
    expected = {}
    for m, parts in extracted.items():
        expected.update(functions('\n'.join(parts[t] for t in sorted(parts))))
    observed = functions(files[10])
    check('extracted definitions plus finite adapter', sorted(expected),
          sorted(set(observed)-{'finite'}))
    for name in sorted(expected):
        check('source AST '+name, True, expected[name]==observed[name])
    for i, name in enumerate(('exact16','book16','plane_29d','p12_bridge','shared_target','intake_h')):
        load(name, i, files)
    pkg('p12_29h', D.parent)
    pkg('p12_29h.fit_h', D)
    load('p12_29h.wire29h', 6, files)
    wf = load('p12_29h.wf29h', 7, files)
    k, prep, calc = [load('p12_29h.fit_h.'+s, n, files)
                     for s,n in [('kernels',10),('prepare_h',11),('choose_h',12)]]
    return sys.modules['intake_h'], wf, k, prep, calc


def invented():
    # A separate big-endian fold calculation assigns invented identifiers.
    slots = [[] for _ in range(5)]
    for t in range(1000):
        key = 'FICTION_%04d' % t
        h = hashlib.sha256(('womd-fold-v1|'+key).encode('utf8')).digest()
        f = int.from_bytes(h, byteorder='big') % 5
        if len(slots[f]) < 3:
            slots[f].append(key)
        if all(len(s) == 3 for s in slots):
            break
    return tuple(z for s in slots for z in s)


def sample(wf, keys, speeds=None):
    def row(i, t):
        sign = (1,-1,0)[i%3]
        ids = tuple(range(32)) if sign else (0,1)
        outside = (42,) if sign else ()
        slots = ids+(None,)*(32-len(ids))
        actions = (('S0',None,None),)+tuple(('D',j,None) for j in ids[1:])
        if sign:
            actions += tuple(('R',j,42) for j in range(1,32))
        y = np.empty((len(actions),30,2))
        y[:] = (t,-t)
        if sign:
            y[33:35] -= (3.,4.)
            y[35:37] += (3.,4.)
        x = np.zeros(36)
        x[0] = sign
        x[18:21] = (.32,.01,1.) if sign else (.01,0.,.75)
        if speeds is not None:
            x[20] = speeds[i]
        x[21], x[27] = 1., 1.
        x[28:34] = (t,-t)*3
        return dict(key=keys[i],fold=i//3,slots=slots,outside=outside,actions=actions,top_m=y,x=x)
    return dict(cell='Wayformer', axis=keys, columns=wf.COLUMNS,
                seeds=tuple((s, tuple(row(i,t) for i in range(15)))
                            for t,s in enumerate(('06','07','08'),1)))


def simulated(cell, world, offsets=False):
    def entry(i, key):
        sign = (1,-1,0)[i%3]
        xy = np.full((30,2), (-3000.*sign,-4000.*sign) if sign else (8000.,6000.))
        if offsets:
            xy[:,0] -= 10000*(i//3)
        return key, 'made-'+world, xy
    return tuple(entry(i, key) for i,key in enumerate(cell.keys))


def negatives(p, prep):
    cell, bank = p.cell, p.bank
    def flat(a):
        a.setflags(write=False)
        return a
    def single(row):
        return replace(cell,records=((row,)+cell.records[0][1:],)+cell.records[1:])
    reject('no three banks','one-bank',lambda: prep.prepare(cell,(bank,)*3))
    reject('target order','bank-order',lambda: prep.prepare(cell,bank[1:]+bank[:1]))
    reject('target length','bank-mm',lambda: prep.prepare(cell,(bank[0][:2]+(bank[0][2][:-1],),)+bank[1:]))
    bad = bank[0][2].copy()
    bad[0,0] = np.inf
    reject('finite target','bank-mm',lambda: prep.prepare(cell,(bank[0][:2]+(flat(bad),),)+bank[1:]))
    reject('lost support','wf-live',lambda: prep.prepare(replace(cell,live=cell.live[1:]),bank))
    row = cell.records[0][0]
    reject('wrong original fold','wf-fold-key',lambda: prep.prepare(single(replace(row,fold=1)),bank))
    reject('wrong physical row','wf-positions',lambda: prep.prepare(single(replace(row,positions=(31,)+row.positions[1:])),bank))
    x = row.x.copy()
    x[20] = 2.
    reject('shared speed','wf-shared-history',lambda: prep.prepare(single(replace(row,x=flat(x))),bank))
    reject('wrong F0','wf-columns',lambda: prep.prepare(replace(cell,columns=cell.columns[:-1]),bank))

def run():
    intake, wf, k, prep, calc = software()
    keys = invented()
    a = sample(wf, keys)
    calls = []
    def generate(cell, world):
        calls.append((cell.name,world))
        return simulated(cell,world)
    p = prep.project_and_prepare(a,'both',generate)
    check('common generator', [('Wayformer','both')], calls)
    check('original keys and common target', True, p.cell.keys==keys and all(
        z.target_mm is p.target_mm and not z.target_mm.flags.writeable for z in p.seeds.values()))
    check('fold codes', list(np.repeat(np.arange(5),3)), p.dev.fold.tolist())
    check('excluded sets', (5,10,10), tuple(sum(len(K)==h for K in p.train) for h in [1,2,3]))
    check('eligible != denominator', (8,12), (int(p.train[frozenset({0})].sum()),int(p.keep[0].sum())))
    check('all exclusion masks', True, all(
          np.array_equal(v, [i%3!=2 and i//3 not in K for i in range(15)]) for K,v in p.train.items()))
    check('tier edge', [0,1,1,2], k.stratum_p3([0.,.5,4.999,5.]).tolist())
    check('quantile right & missing', [9,9,0]*5, p.strata[frozenset({0})].tolist())
    for t, tag in enumerate(('06','07','08'),1):
        seed = p.seeds[tag]
        close(tag+' E metres', [3+t,4-t], seed.E_m[0])
        close(tag+' P10 and P3 correction', [t,-t], seed.calibration_m)
        close(tag+' calibrated origin', 0., seed.cal_mm)
        close(tag+' residual direction all', p.target_mm, seed.u_mm)
        close(tag+' zero-extension baseline remains', 1000*(np.hypot(t-8,-t-6)-10),
              seed.baseline_mm[2::3])
    negatives(p, prep)
    offset = prep.prepare(p.cell,intake.shared(p.cell,'move',lambda c,w: simulated(c,w,True)))
    s = offset.seeds['06']
    close('holdout 0 median across 1..4', [26.,-1.], s.calibration_m[0])
    close('extra exclusion 1 under 0', [-17.,4.], s.residuals_m[frozenset({0})][3])
    close('extra exclusion 2 under 0,1', [-12.,4.], s.residuals_m[frozenset({0,1})][6])
    speed = [1.,1.,1.,2.,2.,2.,3.,3.,3.,4.,4.,4.,4.5,4.5,4.5]
    varied = prep.project_and_prepare(sample(wf,keys,speed),'direct',simulated)
    close('outer 0 trained 8-sample median',3.5,varied.cuts[frozenset({0})][4])
    close('outer 4 trained 8-sample median',2.5,varied.cuts[frozenset({4})][4])
    missing = [1.]*15
    missing[2] = .25
    reject('no fallback','C-eval NaN for exclusion [0], affected windows 1',
           lambda: prep.project_and_prepare(sample(wf,keys,missing),'blank',simulated))
    changed_y = p.bank[0][2].copy()
    changed_y[0,0] += 9000.
    changed_y.setflags(write=False)
    altered = prep.prepare(p.cell,(p.bank[0][:2]+(changed_y,),)+p.bank[1:])
    shadow = next(calc.iter_folds(altered))
    live = np.array([i%3!=2 for i in range(15)])
    seq = []
    sorted_live = sorted(np.flatnonzero(live), key=lambda j:keys[j].encode())
    nearest = [-1]*15
    for j,i in enumerate(sorted_live):
        nearest[i] = int(sorted_live[j-1 if j else 1])
    for f in calc.iter_folds(p):
        a = f.outer
        seq.append((f.tag,a))
        name = f.tag+' outer '+str(a)+' '
        test = (np.arange(15)//3)==a
        train = live & ~test
        check(name+'denominator and heldout', True,
              np.array_equal(f.keep,~test) and np.array_equal(f.test,test) and
              np.array_equal(f.train_idx,np.flatnonzero(train)) and
              np.array_equal(f.test_idx,np.flatnonzero(live & test)))
        check(name+'grids', {'C':45,'CG':480,'S':480,'Sdonor':480,'N6':420},
              {arm:len(g) for arm,g in f.grids.items()})
        close(name+'signed u',p.target_mm,f.u_mm)
        for arm, col in f.arms.items():
            label = name+arm
            pick = f.choices[arm]
            check(label+' actual act including null',live.tolist(),col.act.tolist())
            close(label+' nonlive move',0.,col.move_mm[~live])
            close(label+' nonlive gain',0.,col.gain_mm[~live])
            if arm in ('C','CG'):
                check(label+' choice',(.1,1.),(pick['alpha'],pick['lam']))
                close(label+' U across 12',5000.*6/6.1*8/12,pick['U'])
                close(label+' outer displacement',p.target_mm[test & live]*(8/8.1),col.move_mm[test & live])
                close(label+' inner displacement',p.target_mm[train]*(6/6.1),col.move_mm[train])
            else:
                close(label+' U across 12',5000.*8/12,pick['U'])
                close(label+' selected displacement',p.target_mm[live],col.move_mm[live])
            if arm != 'C':
                check(label+' finite grid support',8,pick['S_size'])
                close(label+' rate across 12',8/12,pick['rate'])
            if arm in ('S','Sdonor'):
                check(label+' first R maximizer', [1,3,-1]*5,col.j.tolist())
                check(label+' real position', [33,35,-1]*5,col.executed_position.tolist())
                check(label+' physical keys', [(2,42),(4,42),None]*5,list(col.actions))
                check(label+' source',nearest if arm=='Sdonor' else
                      [i if i%3!=2 else -1 for i in range(15)],col.source.tolist())
                check(label+' strict equal grid holds',True,all(r['acted']==0 for r in f.grids[arm]
                      if r['alpha']==.1 and r['lam']==.1 and r['grid']==8))
        check(name+' frozen-policy source',(nearest,f.arms['S'].source.tolist()),(f.T.source.tolist(),f.R.source.tolist()))
        if len(seq)==1:
            check('test single target edit changes residual',True,shadow.u_mm[0,0,0]!=f.u_mm[0,0,0])
            check('test edit cannot change inner selection',True,f.grids==shadow.grids and f.choices==shadow.choices)
            check('test edit cannot change displacement',True,all(np.array_equal(f.arms[n].move_mm,shadow.arms[n].move_mm)
                  for n in f.arms))
    check('seed and fold order',[(s,a) for s in ('06','07','08') for a in range(5)],seq)
    check('strict gate at exact equality',[False,True],k.gated([1.,2.],[7.,8.],7.)[1].tolist())
    check('no-tier N6 and zero IP', [False,False],k.n6_corr([1.,0.],np.ones((2,30,2)),[1.,1.],[False,True],1.)[2].tolist())
    print('checks',count,file=o)
    print('RESULT: PASS',file=o)


if __name__ == '__main__':
    with (D/'records/verify.txt').open('x', encoding='utf8', newline='\n') as o:
        run()
