"""PC tests for the parent and external service boundaries, no field handles."""
import sys, traceback, pickle
from pathlib import Path
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
from types import ModuleType, SimpleNamespace as NS
from dataclasses import replace
import numpy as np

D = Path(__file__).resolve().parent
T5 = D.parents[1]
PREVIOUS = D.parent / 'pc_join_1226'
REPAIR = D.parent / 'pc_join_fault_1226'
PIN = '17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019'
TRIO = {
    'three': ('three_join.py', '089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea'),
    'wire': ('join_pc.py', '3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38'),
    'final': ('final_join.py', 'f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e')}
ADDED = {
    'pc_parent': ('parent.py', '0b368a6210c57a495f39d008d0371b388ddfc8a05cebaddaa98c13cadb61bbdd'),
    'pc_sample': ('sample.py', '988e1e4f21558b590ca29d49a65b7328121e42dc5a90a26d899e317cfcb01a41')}


def sha(data):
    return sha256(data).hexdigest()


def eq(label, observed, expected):
    print(label, 'observed', repr(observed), 'expected', repr(expected), flush=True)
    if observed != expected:
        raise AssertionError(label)


def pinned(path, wanted):
    data = path.read_bytes()
    eq(str(path.relative_to(T5)), sha(data), wanted)
    return path, data


def module(name, source=None):
    if name in sys.modules:
        raise AssertionError('module collision ' + name)
    obj = sys.modules[name] = ModuleType(name)
    package, _, leaf = name.rpartition('.')
    if package:
        setattr(sys.modules[package], leaf, obj)
    if source is None:
        obj.__path__ = []
    else:
        path, data = source
        obj.__file__, obj.__package__ = str(path), package
        exec(compile(data, str(path), 'exec'), obj.__dict__)
    return obj


def load():
    together = {n:pinned(REPAIR/f, h) for n, (f,h) in TRIO.items()}
    local = {n:pinned(D/f, h) for n, (f,h) in ADDED.items()}
    _, text = pinned(PREVIOUS/'pins.tsv', PIN)
    refs = {n:(T5/p[3:], h) for n,p,h in (x.split('\t') for x in text.decode().splitlines())}
    names = ('wf.r2.day_bands', 'wf.r2.stat_inference', 'wf.r2.postlabel_analysis',
             'wf.secondary22.secondary_r2', 'wf.cosine22.bands', 'after', 'choice', 'post',
             'link', 'sections', 'joint', 'cal2', 'flow', 'core', 'join', 'six', 'daily3',
             'transfer_join', 'cosine_join')
    sources = {n:pinned(*refs[n]) for n in names}
    eq('group and base', (len(together), len(sources)), (3,19))
    for pkg in ('wf', 'wf.r2', 'wf.secondary22', 'wf.cosine22'):
        module(pkg)
    lib = NS()
    for n, data in sources.items():
        setattr(lib, n.split('.')[-1], module(n, data))
    lib.transfer, lib.cosine = lib.transfer_join, lib.cosine_join
    for n, data in together.items():
        setattr(lib, n, module('repaired_'+n, data))
    return lib, module('pc_parent',local['pc_parent']), module('pc_sample',local['pc_sample'])


def frozen(x):
    # Stable type-aware comparison of in-memory toys, independent of object sharing.
    if isinstance(x, dict):
        return ('map', tuple((frozen(k),frozen(v)) for k,v in x.items()))
    if isinstance(x, (tuple,list)):
        return (type(x).__name__, tuple(frozen(i) for i in x))
    if isinstance(x, np.ndarray):
        return ('array', x.dtype.str, x.shape, x.tobytes())
    if isinstance(x, (float,np.floating)):
        return ('float', float(x).hex())
    return x


def raw(kind, value):
    # Toy-only encoding. Never deserialize or persist the payload.
    return pickle.dumps((kind,value), protocol=5)


def case(change):
    print('BEGIN', change, flush=True)
    events, checks, db, reads, confirmed = [], [], {}, [], {}
    host, cap, binding, day, main = sample.make(L, P, events)
    initial = raw('primary',main)
    expected = tuple(r['key'] for r in cap.rows)
    eq('same ordered source', expected == tuple(r[0] for r in binding.roster), True)
    eq('capture and original P7', (len(cap.rows),len(cap.metrics),bool(cap.errors)),(10,30,False))
    if change == 'row':
        cap.rows[1]['key'] = 'foreign'
    original = tuple(P.arrays(cap.rows,cap.metrics,L.wire.SEEDS))
    source = (binding,host,cap)
    fault_calls = []
    saves = {}
    def acquire(scope, h, c):
        if scope is not source[0] or h is not source[1] or c is not source[2] or events:
            raise AssertionError('acquire')
        events.append('acquire')
        return NS(live=live, release=release)

    def live(scope, h, c, stage):
        checks.append(stage)
        if scope is not binding or h is not host or c is not cap or 'release' in events:
            raise AssertionError('lease scope')
        if change == 'revoked' and stage == 'put.bilateral':
            return False
        if change == 'epoch' and stage == 'confirmed.primary':
            return scope.generation == binding.generation + 1
        if stage == 'borrowed':
            events.append('borrowed')
            if c.rows or c.metrics or not c.spent:
                raise AssertionError('list closure')
        return True

    def release():
        events.append('release')

    def put(scope, kind, data):
        events.append('put.' + kind)
        if scope is not binding or kind in db or (kind == 'primary' and data != initial):
            raise AssertionError('exclusive write')
        # Distinct copy, keyed only by the authenticated batch and purpose.
        db[kind] = bytes(bytearray(data))
        return 'pc-ref-' + kind

    def read(scope, kind):
        events.append('read.' + kind)
        if scope is not binding or kind in reads:
            raise AssertionError('read')
        reads.append(kind)
        body = db[kind]
        rec = P.Receipt(binding.batch,binding.generation,binding.package_sha,binding.key_sha,
                        kind,'pc-ref-'+kind,sha(body))
        if change == 'identity' and kind == 'primary':
            rec = replace(rec, batch='pc-other-set')
        if change == 'payload' and kind == 'primary':
            body += b'!'
        if change == 'buffer' and kind == 'primary':
            cap.rows[0]['target_xy'] = L.post.frozen(cap.rows[0]['target_xy'])
        if change == 'ack' and kind == 'forced':
            rec = replace(rec, purpose='bilateral')
        confirmed[kind] = rec
        return rec, body

    def predictions(obj):
        events.append('predictions')
        if obj is not main or confirmed['primary'].digest != sha(initial):
            raise AssertionError('dependency before receipt')
        if change == 'permission':
            raise PermissionError('prediction permission')
        return True

    def common(kind, handle, kw):
        events.append(kind)
        if (handle != kind or kind in saves or kw['primary_sha'] != sha(initial)
                or kw['package_sha'] != binding.package_sha):
            raise AssertionError('previous save arguments')
        if change == 'save_permission' and kind == 'retention':
            raise PermissionError('retention permission')

    def retain(handle, packs, records, **kw):
        common('retention', handle, kw)
        if packs is not host.main.packages or len(records) != len(cap.metrics):
            raise AssertionError('original retention')
        saves['retention'] = dict(toy=True, count=len(records))
        return saves['retention']

    def means(handle, rows, **kw):
        common('means', handle, kw)
        if kw['key_sha'] != binding.key_sha or kw['n'] != host.main.n or len(rows)!=9:
            raise AssertionError('menu batch')
        saves['means'] = {k:dict(toy=True,count=len(v[3])) for k,v in rows.items()}
        return saves['means']

    def saved(scope,kind,ref,result):
        return scope is binding and ref is confirmed['primary'] and result is saves[kind]

    svc = NS(acquire=acquire, writer=NS(put_once=put), reader=NS(read=read), encode=raw,
             ret=NS(save=retain), means=NS(MENUS=('swap','native','calibrated'), save=means),
             scale=None, predictions=NS(check=predictions), open_new='retention',
             open_means='means', check_saved=saved)

    def reduced(*a, **kw):
        events.append('reduce')
        if not cap.spent or cap.rows or cap.metrics or 'release' in events:
            raise AssertionError('buffer lifetime')
        if change == 'arithmetic':
            fault_calls.append('forced')
            raise ArithmeticError('toy reduction')
        return L.final.reduced(*a, **kw)

    def bilateral(*a, **kw):
        events.append('bilateral')
        if any(x.flags.writeable for x in original) or 'release' in events:
            raise AssertionError('invalid borrow')
        return L.final.bilateral(*a, **kw)

    # Observe two final calls by forwarding just those attributes. Old calibration intact.
    final = NS(**{k:getattr(L.final,k) for k in
                  ('Draw','forced_row','Native','PAIRS','after_primary')},
               reduced=reduced, bilateral=bilateral)
    lib = NS(**{**vars(L),'final':final})
    sequence = ['acquire','finish','put.primary','read.primary','predictions','retention','means',
                'borrowed','reduce','bilateral','put.prior','read.prior','put.forced',
                'read.forced','put.bilateral','read.bilateral']
    breaks = {
        'row':(P.Stop,'row order',1),
        'identity':(P.Stop,'returned identity',4),
        'payload':(P.Stop,'returned payload',4),
        'epoch':(P.Stop,'lease',4),
        'buffer':(P.Stop,'buffer',4),
        'permission':(PermissionError,'prediction permission',5),
        'save_permission':(PermissionError,'retention permission',6),
        'ack':(P.Stop,'returned identity',14),
        'revoked':(P.Stop,'lease',14)}
    try:
        result = P.run(lib,host,cap,binding,day,svc)
    except (P.Stop, PermissionError) as exc:
        if change not in breaks:
            raise
        typ, why, end = breaks[change]
        eq('expected guard', (type(exc).__name__,str(exc)),(typ.__name__,why))
    else:
        eq('expected normal completion', change not in breaks, True)
        end = len(sequence)
    eq('exact call boundary', events, sequence[:end] + ['release'])
    eq('first dependent operation', 'before.six' in checks, end >= 6)
    eq('exact exclusive writes', list(db), [x[4:] for x in sequence[:end] if x.startswith('put.')])
    eq('independent lookups', reads, [x[5:] for x in sequence[:end] if x.startswith('read.')])
    eq('primary intact', (raw('primary',main) == initial and db.get('primary',initial)==initial), True)
    eq('single release', events.count('release'), 1)
    if change in breaks:
        eq('prohibited continuation', 'confirmed.bilateral' in checks, False)
        return
    prior, extra, receipts = result
    eq('primary chain', prior[0][0][0] is confirmed['primary'],True)
    eq('private confirmations', tuple(receipts), ('primary','prior','forced','bilateral'))
    eq('service bindings', all(receipts[k] is confirmed[k] and receipts[k].digest==sha(v)
                               for k,v in db.items()), True)
    eq('full menu and retention', (len(saves['means']), saves['retention']['count']), (9,30))
    eq('independent bilateral completion', tuple(extra['bilateral']['pairs']),L.final.PAIRS)
    eq('original supplementary coverage', all('amounts' in x for x in extra['bilateral']['pairs'].values()), True)
    if change == 'arithmetic':
        eq('single injected arithmetic failure', fault_calls, ['forced'])
        eq('original missing status', extra['forced'], dict(status='unavailable', error='ArithmeticError'))
    else:
        eq('forced completion',tuple(extra['forced']), (*L.wire.SEEDS,'shared3'))
    for kind in ('forced','bilateral'):
        eq('separate payload '+kind,db[kind]==raw(kind,{'label':extra['label'],kind:extra[kind]}),True)
    return {k:frozen(v) for k,v in (('primary',main),('prior',prior),('bilateral',extra['bilateral']))}


def main():
    global L, P, sample
    L, P, sample = load()
    base = case('normal')
    for key in ('row','identity','payload','epoch','buffer'):
        case(key)
    print('P1 PASS', flush=True)
    other = case('arithmetic')
    for k in base:
        eq('intact under forced fault '+k, base[k]==other[k], True)
    for key in ('permission','save_permission','ack','revoked'):
        case(key)
    print('P2 PASS', flush=True)
    print('PASS 2 properties / 1 positive / 1 isolated arithmetic / 9 expected stops / PC in-memory only')


if __name__ == '__main__':
    with (D/'records/exercise.txt').open('x',encoding='utf8') as file, redirect_stdout(file), redirect_stderr(file):
        try:
            main()
        except Exception:
            traceback.print_exc()
            raise
