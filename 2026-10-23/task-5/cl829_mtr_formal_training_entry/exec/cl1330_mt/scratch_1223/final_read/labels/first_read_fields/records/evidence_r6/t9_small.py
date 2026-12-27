"""1 small window counts through endpoint34 and the two checkers. 2 a refused seed's endpoint record is missing: pooled value of the two passers.
3 F_product refused twice, finished by the parent on a fresh folder. 4 time of check_records34.journal with size."""
from common2 import *
import copy, check_extra34 as X, check_records34 as K
S = d.SEEDS
rng = np.random.default_rng(3)
for n in (4, 5):
    M = rng.integers(0, n, (20000, n)); docs = {}; native = {}
    for s in S:
        h = profile33.Held(None); h.rows = [((float(a + 100), 5., 2.), rng.normal(size=2), rng.normal(size=(3, 2))) for a in rng.random(n)]
        fit = d.NS(calibration=np.zeros((n, 30, 2)), n6_fixed=.01 * rng.normal(size=(n, 30, 2)), s_choice=np.zeros(n, int), acted={'S|F0': np.ones(n, bool), 'N6|F0': np.ones(n, bool)})
        docs[s] = endpoint34.seed(s, n, h, M, fit)
        native[str(s)] = {'S0_FDE30_mm': docs[s]['cells']['E_FDE'].get('point')}
    t = endpoint34.together(docs, S)
    bad = []; K.endpoint(docs[S[0]], True, n, native[str(S[0])], bad)
    print('n=%d seed %s, joint %s | check_extra34.endpoint bad: %s | check_records34.endpoint bad: %s' % (n, docs[S[0]]['status'], t['status'], X.endpoint(json.loads(json.dumps(t)), n, list(S), native)[0], bad[:2]))
J = lambda p: json.loads(Path(p).read_bytes())
def parts(folders, drop=()):
    out = {}
    for x in folders:
        st = J(SEALED / x / 'receipts.json')['handed']
        if x in drop: st['receipts'].pop('F_endpoint'); st['unrecorded'].update(F_endpoint='OSError', F_endpoint_2='OSError')
        z = staged.restore(st, lambda arm: (SEALED / x / arm).read_bytes(), d.index); out[z.seed] = z
    return out
for drop in ((), ('s07_refused',)):
    q = parts(('s06', 's07_refused', 's08'), drop); r = staged.combined(q, d.ids, d.draws, d.index); staged.beside(r, q, d.ids)
    print('gates p r p, record of the refused seed %s: endpoint %s, pooled fields %s | projection %s' % ('absent' if drop else 'there', r.endpoint['status'], r.endpoint['pooled'] and sorted(r.endpoint['pooled']), r.projection['status']))
z, box, _ = run('t9_product_twice', refuse=('F_product', 'F_product_2', 'C_product', 'C_product_2'))
fresh = d.Folder(HERE / 't9_fresh')
staged.keep(z, fresh, 'F_product', lambda: staged.product_record(z, d.draws))
staged.keep(z, fresh, 'C_product', lambda: (dict(source=z.receipts['C'], formal=z.receipts['F'], index=z.index), dict(locked=z.C.locked, transfer=z.C.transfer)))
print('finished on a fresh folder, same bytes as the good seed:', same(HERE / 't9_fresh', ('F_product', 'C_product')), '| unfinished', staged.unfinished(z))
head = staged.wire(dict(version=2, columns=K.COLUMNS, order_columns=['ADE', 'gain_ADE']))
one = np.zeros((440, 6)).tobytes(); o = np.zeros((31, 2)).tobytes()
row = staged.wire(dict(sid='x', ix=0, slots=[], outs=[], rows=440, order_rows=31, cv_mm=None, selected=None, fixed=None)) + one + o
for n in (500, 1000, 2000):
    b = head + row * n; t = time.time(); K.journal(b, [], 'F'); print('journal of %d windows, %.0f MB: %.1f s' % (n, len(b) / 1e6, time.time() - t))
