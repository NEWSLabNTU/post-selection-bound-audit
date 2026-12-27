"""n = 40 of the made-up set of the real size: every file through the reader's own functions, twice over, and what must be refused.
Usage: test_generated41.py <new folder>"""
import io, json, os, sys, time, zipfile
from pathlib import Path
from types import SimpleNamespace as NS
Q = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(Q / 'code'), str(Q / 'rehearsal')]
import numpy as np
import downstream, generated41 as G, ledger41
from fit29 import items18_k31, main, native
from primary_local import order_view
from store41 import Refused
LOG = []
def check(name, seen, want):
    LOG.append(seen == want)
    print(('ok   ' if seen == want else 'FAIL ') + name + '\n       observed ' + repr(seen)[:500] + '\n       expected ' + repr(want)[:500], flush=True)
def refused(f):
    try:
        f()
    except Refused as e:
        return 'refused ' + str(e)
    except downstream.Reject as e:
        return 'rejected ' + str(e)
    return 'accepted'
root, n, t0 = Path(sys.argv[1]), 40, time.time()
m, L = G.shapes()
na = 1 + m + m * L
check('totals of the full set: windows, actions, order rows', [len(m), int(na.sum()), int(m.sum())], [5858, 3150786, 148468])
check('windows with candidates, with more than 32, candidates in all', [int((L > 0).sum()), int((L > 32).sum()), int(L.sum())], [3247, 1084, 96660])
check('largest window: actions, neighbours, candidates, how many of them', [int(na.max()), int(m[na.argmax()]), int(L[na.argmax()]), int((na == 7441).sum())], [7441, 31, 239, 1])
check('candidates only beside 31 neighbours; both ranges', [bool((m[L > 0] == 31).all()), int(m.min()), int(m.max()), int(L.min()), int(L.max())], [True, 0, 31, 0, 239])
print('       windows with 0, 1..30, 31 neighbours: %d %d %d' % ((m == 0).sum(), ((m > 0) & (m < 31)).sum(), (m == 31).sum()))

a = G.Generated(root, n=n)
check('get before prepare', refused(lambda: a.get(root / 'inputs' / G.shard_name(a.ids[0]), 'ab' * 32)), 'refused made_up_set_not_prepared')
for what in ('shared', *G.SEEDS):                        # three parts, in another order, by separate instances
    for part in (2, 0, 1):
        G.Generated(str(root), n=n).prepare(what, part, 3)
    G.Generated(root, n=n).seal(what, 3)
e = a.entries()
check('keys of entries()', sorted(e), ['counts', 'inputs', 'labels', 'ledgers', 'tables'])
check('counts of 40 windows', e['counts'], [n, int(na[:n].sum()), int(m[:n].sum())])
check('07 C without READBACK, the others with it', [sorted(k + s[-2:] for s, x in e['ledgers'].items() for k in G.ARMS if 'READBACK.json' not in x[k]['pins'])], [['C07']])
again = root.with_name(root.name + '_one_part')
b = G.Generated(again, n=n)
for what in ('shared', *G.SEEDS):
    b.prepare(what)
same = lambda x: json.loads(json.dumps(x).replace(again.name, root.name))
check('one part and three parts, two folders: the same entries', same(b.entries()) == e, True)

files = G.Generated(root, n=n)                            # an instance that has made nothing yet
src = ledger41.Source(files, e['inputs'], e['ledgers'], e['counts'], 'last_two_valid')
src.roster(); src.histories()
print('       cuts of the histories %s; windows where the two constant velocities differ %d; without one %d' % (src.cuts, src.cv_rules_differ, sum(x is None for x in src.cv)))
other = ledger41.Source(files, e['inputs'], e['ledgers'], e['counts'], 'latest_consecutive_pair')
other.roster(); other.histories()
check('window 3 has no constant velocity, window 4 only by the last two valid frames', [src.cv[3] is None, other.cv[3] is None, src.cv[4] is None, other.cv[4] is None], [True, True, False, True])
check('superset order is not the roster order, nor is the lexical one', [src.origin == tuple(range(n)), src.lexical == src.origin, src.scenes], [False, False, n + 9])
lab = {}
for s in G.SEEDS:
    q = e['labels']['seeds'][str(s)]
    with np.load(io.BytesIO(files.get(q['truth']['path'], q['truth']['sha256'])), allow_pickle=False) as z:
        lab = {k: z[k] for k in z.files}
    marks = json.loads(files.get(q['annotations']['path'], q['annotations']['sha256']))
check('truth: windows, shape, type, all valid', [lab['ids'].tolist() == list(src.ids), lab['y'].shape, str(lab['y'].dtype), bool(lab['valid'].all())], [True, (n, 30, 2), 'float64', True])
print('       annotated windows %d of %d' % (len(marks), n))
lib, base, shards, worst, order_rows = main.library(), {}, 0, 0., 0
members = ['side_json', 'traj', 'probs', 'kept_ids', 'kept_traj', 'top1', 'a_type', 'o_slot', 'i_index', 'w_center_objects_world', 'w_map_center', 'w_track_index_to_predict']
types = ['|u1', '<f4', '<f4', '<i8', '<f4', '<i2', '|i1', '<i2', '<i4', '<f4', '<f4', '<i8']
form, model_error, cv_error = set(), {}, {}
for s in G.SEEDS:
    cuts, values = ledger41.table(files, e['tables'][str(s)], s)
    base[s], model_error[s], cv_error[s] = [], [], []
    for arm, stream in (('F', src.formal(s)), ('C', src.certificate(s))):
        rows = 0
        for i, (w, raw, side, oside, oarr) in enumerate(stream):
            v = order_view.project(arm, s, w, side, oside, oarr)
            xy = v if arm == 'F' else v[2]
            shards += 2; rows += len(xy)
            common, ctx = main.features.history_columns(w.history, m[i] + L[i], L[i])
            x, speed = ledger41.context(w)
            worst = max(worst, float(abs(x - (np.zeros(18) if ctx is None else ctx)).max()), abs(speed - common[4]))
            form.add((len(side), len(oside)))
            if arm == 'F':
                w.selected_ids = frozenset(marks.get(w.sid, dict(selected=()))['selected'])
                r = native.reduce_window(lib, 'MTR', w, raw, lab['y'][i], src.cv[i], xy, src.cuts, i)
                base[s].append(r.base); model_error[s].append(r.loss.J[0]); cv_error[s].append(r.base['CV'])
            order_rows += len(xy)
        check('%d %s: order rows' % (s, arm), rows, e['counts'][2])
    M = np.random.Generator(np.random.PCG64(20261115)).integers(0, n, (2000, n))
    gate = items18_k31.usability_gate(items18_k31.cl197_bootstrap(base[s], M))
    check('%d usability gate passes with 40 windows' % s, gate['pass'], True)
    J, V = np.array(model_error[s]), np.array([x for x in cv_error[s] if x is not None])
    print('       model error mm: median %.0f mean %.0f largest %.0f; constant velocity: median %.0f mean %.0f; difference %.0f [%.0f, %.0f]' % (
        np.median(J), J.mean(), J.max(), np.median(V), V.mean(), gate['point'], gate['low'], gate['high']))
check('shards through read_shard / reference and order_view.project', shards, 3 * 2 * 2 * n)
check('side_json keys: 18, order shards one more', form, {(18, 19)})
check('largest difference of the two context computations below 1e-9', worst < 1e-9, True)
fs, bs = files.files, files.bytes
print('       files read %d, %.2f GB, %.0f s so far' % (fs, bs / 1e9, time.time() - t0), flush=True)

def everything(g, e):
    for w in range(n):
        yield str(Path(e['inputs']['npz_root']) / G.shard_name(g.ids[w])), g.index('shared')['rows'][w][0]
    for s in e['ledgers']:
        for arm in G.ARMS:
            for w in range(n):
                yield str(Path(e['ledgers'][s][arm]['root']) / G.shard_name(g.ids[w])), g.index(s)['rows'][arm][w][0]
bad = count = 0
one, two = list(everything(a, e)), list(everything(b, b.entries()))
for (p, h), (q, k) in reversed(list(zip(one, two))):     # another order of calls, so other states of the small memory
    count += 1
    bad += not (h == k and b.get(q, k) == files.get(p, h))
check('two instances, opposite order of calls: equal bytes', [count, bad], [n + 12 * n, 0])

p, h = one[n]                                            # F of window 0, 931 actions
blob = files.get(p, h)
with zipfile.ZipFile(io.BytesIO(blob)) as z:
    check('zip test of a shard, members in the recorded order, stored', [z.testzip(), [x[:-4] for x in z.namelist()], {x.compress_type for x in z.infolist()}], [None, members, {0}])
with np.load(io.BytesIO(blob)) as z:
    x = {k: z[k] for k in z.files}
check('types and shapes as recorded for 931 actions', [(x[k].dtype.str, x[k].shape) for k in members[1:]], list(zip(types[1:], [(931, 64, 30, 2), (931, 64), (931, 6), (931, 6, 30, 2), (931,), (931,), (931,), (931,), (10,), (3,), ()])))
print('       bytes %d (recorded for a real window of 931 actions 16271562), side_json %d (336261)' % (len(blob), len(x['side_json'])))
plain = io.BytesIO(); np.savez(plain, **x); plain.seek(0)
with np.load(plain) as z:
    check('the same members written by np.savez load equal', all(np.array_equal(z[k], x[k]) for k in members), True)
with np.load(io.BytesIO(files.get(*one[0]))) as z:
    check('members of a history file', [(k, z[k].dtype.str, z[k].shape) for k in z.files], [
        ('s0_obj_trajs', '<f4', (32, 21, 39)), ('s0_obj_trajs_mask', '|b1', (32, 21)), ('s0_obj_trajs_pos', '<f4', (32, 21, 3)), ('s0_obj_trajs_last_pos', '<f4', (32, 3)),
        ('cand_obj_trajs', '<f4', (29, 21, 39)), ('cand_obj_trajs_mask', '|b1', (29, 21)), ('cand_obj_trajs_pos', '<f4', (29, 21, 3)), ('cand_obj_trajs_last_pos', '<f4', (29, 3)),
        ('w_map_polylines', '<f4', (768, 20, 29)), ('w_map_polylines_mask', '|b1', (768, 20)), ('w_map_polylines_center', '<f4', (768, 3)), ('w_track_index_to_predict', '<i8', ()),
        ('w_center_objects_world', '<f4', (10,)), ('w_map_center', '<f4', (3,))])
texts = []
for p_, h_ in (one[n], one[n + n], one[n + 2 * n], one[n + 2 * n + 2], one[n + 3 * n]):      # F, C, O, O without neighbours, O_CERT
    with np.load(io.BytesIO(files.get(p_, h_))) as z:
        s_ = z['side_json'].tobytes()
    texts.append(json.dumps(json.loads(s_), ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode() == s_)
check('side_json is canonical text', texts, [True] * 5)
finite = all(np.isfinite(v).all() for v in x.values() if v.dtype.kind == 'f')
check('all numbers finite', finite, True)

wrong = h[:-1] + ('0' if h[-1] != '0' else '1')
before = files.files
check('a digest that differs', refused(lambda: files.get(p, wrong)), 'refused file_digest')
check('a digest that is none', refused(lambda: files.get(p, '0' * 64)), 'refused file_pin')
check('the digest of another file', refused(lambda: files.get(p, one[n + 1][1])), 'refused file_digest')
check('a small file under a wrong digest', refused(lambda: files.get(e['inputs']['input']['path'], wrong)), 'refused file_digest')
check('a path outside the root', refused(lambda: files.get(root.parent / 'x.json', h)), 'refused outside_made_up_root')
check('a shard name that does not exist', refused(lambda: files.get(Path(p).with_name('0' * 24 + '.npz'), h)), 'refused no_such_file')
check('refused calls are not counted', files.files, before)
check('another size over the same root', refused(lambda: G.Generated(root, n=41).get(p, h)), 'refused made_up_set_not_prepared')
check('a part number out of range', refused(lambda: a.prepare('shared', 3, 3)), 'refused made_up_part')
row, item, sel, head = src.arms[20261006]['F'].rows[0], src.items[0], src.selected[0], src.arms[20261006]['F'].head
check('read_shard takes the shard', refused(lambda: downstream.read_shard(blob, row, item, sel, head)), 'accepted')
harm = bytearray(blob); harm[len(harm) // 2] ^= 1
check('read_shard: one bit changed', refused(lambda: downstream.read_shard(bytes(harm), row, item, sel, head)), 'rejected shard digest')
c = one[n + n]                                           # C of the same window
check('read_shard: the C shard under the header of F', refused(lambda: downstream.read_shard(files.get(*c), dict(row, sha256=c[1]), item, sel, head)), 'rejected batches')
g = src.window(20261006, 'F', 'O', 0); k = src.window(20261006, 'C', 'O_CERT', 0)
def project(arm, w, side, oside, oarr):
    try:
        order_view.project(arm, 20261006, w, side, oside, oarr)
    except ValueError as x:
        return str(x)
    return 'accepted'
check('order_view: O beside F; O_CERT beside F', [project('F', g[0], g[2], g[3], g[4]), project('F', g[0], g[2], k[3], k[4])], ['accepted', 'order window mismatch'])
check('F and C: same inputs, other numbers', [g[2]['tensor_sha256'] == k[2]['tensor_sha256'], g[2]['post_ids'] == k[2]['post_ids'], np.array_equal(g[1]['traj'], k[1]['traj']), float(abs(g[1]['traj'] - k[1]['traj']).max()) < .03], [True, True, False, True])
check('the last order row is the input of S0', g[3]['tensor_sha256'][-1] == g[2]['tensor_sha256'][0], True)
z = [src.window(s, 'F', 'O', 0) for s in G.SEEDS[:2]]
check('seeds: same menu, other paths', [z[0][0].physical == z[1][0].physical, np.array_equal(z[0][1]['traj'], z[1][1]['traj'])], [True, False])
check('no shard and no history file on disk', [p for p in map(str, root.rglob('*.npz')) if Path(p).parent.name != 'labels'], [])
paths = [x['path'] for s in e['labels']['seeds'].values() for x in s.values()]
check('one pair of label files per seed, the same bytes', [len(paths), len(set(paths)), len({Path(p).read_bytes() for p in paths})], [6, 6, 2])
print('       size on disk %.1f MB' % (sum(p.stat().st_size for p in root.rglob('*') if p.is_file()) / 1e6))
print('checks=%d failed=%d, %.0f s' % (len(LOG), LOG.count(False), time.time() - t0))
sys.exit(1 if False in LOG else 0)
