"""test1.py <parts.json> [kinds ...]: the files of one build against the accepted readers, the recorded formats and the made values.
Every check prints observed and expected; a reader must take the good file and refuse the damaged one."""
import importlib.util, io, json, sys, time
from collections import Counter
from pathlib import Path
from types import SimpleNamespace as NS
HERE = Path(__file__).resolve().parent
Q, EXEC = HERE.parents[1], HERE.parents[3]
sys.path.insert(0, str(Q / 'rehearsal'))
import makeup41 as M
import numpy as np
import downstream
from primary_local import order_view
from fit29 import native, items18_k31, main, cl247_core
d, H = M.d, M.H
LOG = []


def check(name, observed, expected):
    LOG.append(observed == expected)
    print(('ok   ' if LOG[-1] else 'FAIL ') + name + '\n       observed ' + repr(observed)[:500] + '\n       expected ' + repr(expected)[:500], flush=True)


def refused(name, kind, f, *a):
    try:
        f(*a)
        x = 'taken'
    except Exception as e:
        x = type(e).__name__ + ' ' + str(e)
    check('must be refused: ' + name, x, kind)


def load(p):
    s = importlib.util.spec_from_file_location(p.stem, p)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


V = load(EXEC / 'cl1330_mt/order139s08/verify_order.py')
parts = json.loads(Path(sys.argv[1]).read_bytes())['parts']
KINDS = tuple(sys.argv[2:])
gates = {s: 'p' for s in parts['ledgers']}
if 'rgate' in KINDS:
    KINDS, gates = tuple(k for k in KINDS if k != 'rgate'), {s: 'r' for s in gates}
J = lambda p: json.loads(Path(p).read_bytes())
inp, sel = J(parts['inputs']['input']['path']), J(parts['inputs']['selection']['path'])
stage = [json.loads(x) for x in Path(parts['inputs']['stage']['path']).read_bytes().splitlines()]
items, chosen, root = inp['windows'], sel['windows'], Path(parts['inputs']['npz_root'])
ids = [x['meta']['window_id'] for x in items]
pairs = lambda x: ([(x['path'], x['sha256'])] if isinstance(x, dict) and set(x) == {'path', 'sha256'} else [y for v in x.values() for y in pairs(v)] if isinstance(x, dict) else [])
named = pairs(parts) + [(str(Path(a['root']) / k), h) for s in parts['ledgers'].values() for a in s.values() if isinstance(a, dict) for k, h in a['pins'].items()]
check('every named file has the digest that is returned', sum(H(Path(p).read_bytes()) == h for p, h in named), len(named))

# recorded formats: the lines SHARD_HEAD and INPUT_LIST of the server facts
facts = {}
for x in (EXEC / 'cl1118_inputs/records/ssh241_02_facts.txt').read_text('utf-8').splitlines():
    if x.startswith(('SHARD_HEAD', 'INPUT_LIST')):
        k, n, z = x.split(' ', 2)
        facts[k, n] = json.loads(z)
form = lambda blob: [(k, z[k].dtype.str, list(z[k].shape)) for z in [np.load(io.BytesIO(blob), allow_pickle=False)] for k in z.files]
want = lambda name, old, new: [(m['name'], m['dtype'], [new if s == old and m['name'][:2] != 'w_' else s for s in m['shape']]) for m in facts['SHARD_HEAD', name]['members']]
lst = facts['INPUT_LIST', 's06_inputs']
check('INPUT.json: entries, meta entries, version', (sorted(items[0]), sorted(items[0]['meta']), inp['version'], len(items[0]['meta']['frame'])),
      (lst['row_keys'], lst['meta_keys'], lst['version'], 7))
check('SELECTION.json: entries, row entries', (sorted(sel), sorted(chosen[0])), (lst['selection_keys'], lst['selection_row_keys']))
good = 0
for x in items:
    b = (root / x['file']).read_bytes()
    good += H(b) == x['sha256'] and x['file'] == M.shard(x['meta']['window_id']) and form(b) == want('s06_inputs', 29, len(x['meta']['cand_ids']))
check('history files: digest, name, 14 members in order, dtypes and shapes as recorded', (good, len(facts['SHARD_HEAD', 's06_inputs']['members'])), (len(ids), 14))

# shapes of the set
occ = [sum(s is not None for s in x['meta']['slot_ids']) - 1 for x in items]
L = [len(x['meta']['cand_ids']) for x in items]
if not KINDS:
    check('windows with fewer than 31 neighbours, with none, without candidates, with 33', (sorted(k for k in occ if k < 31), occ.count(0), L.count(0), L.count(33), L.count(1)), ([0, 5], 1, 3, 2, 5))
print('       neighbours', Counter(occ), 'candidates', Counter(L))
check('counts', parts['counts'], [len(ids), sum(1 + k + k * n for k, n in zip(occ, L)), sum(occ)])
by = {r['scenario_id']: r for r in stage}
sup = [s['superset_index'] for s in chosen]
rank = {k: j for j, k in enumerate(sorted(by, key=lambda x: x.encode('utf-8')))}
lex = [rank[k] for k in ids]
check('ids are those of made40', tuple(ids), d.ids)
check('superset indices increase, are those of the stage list, never the window number nor the lexical rank',
      (sup == sorted(set(sup)), sup == [by[k]['superset_index'] for k in ids], [r['superset_index'] for r in stage] == list(range(len(stage))),
       sum(a == b for a, b in zip(sup, range(len(ids)))), sum(a == b for a, b in zip(lex, range(len(ids)))), sum(a == b for a, b in zip(sup, lex)), len(stage) - len(ids)),
      (True, True, True, 0, 0, 0, 4))


def objects(r, slots, outs):
    """<WF>/physical.stage_objects, conditions only"""
    x = r['context'] + r['outside']
    named = [s for s in slots[1:] if s is not None]
    return r['N'] == len(x) and [o['rank'] for o in x] == list(range(1, len(x) + 1)) and {o['track_id'] for o in x} == set(named + outs) and r['sdc_id'] == slots[0] and all(
        (o['current_distance'] is not None) == o['current_valid'] for o in x)


ok = flags = moved = 0
for x in items:
    m = x['meta']
    r, z = by[m['window_id']], np.load(io.BytesIO((root / x['file']).read_bytes()))
    a = {o['track_id']: o for o in r['context'] + r['outside']}
    ok += objects(r, m['slot_ids'], m['cand_ids'])
    mask = dict(zip(m['slot_ids'][1:] + m['cand_ids'], np.concatenate([z['s0_obj_trajs_mask'][1:], z['cand_obj_trajs_mask']])))
    flags += all((int(v.sum()), bool(v[20])) == (a[k]['history_valid_frames'], a[k]['current_valid']) if k else not v.any() for k, v in mask.items())
    moved += [o['track_id'] for o in r['context']] != [s for s in m['slot_ids'][1:] if s] or [o['track_id'] for o in r['outside']] != m['cand_ids']
check('stage rows: ranks, objects, ego; masks agree with the flags of every object; list order differs from slot order', (ok, flags, moved), (len(ids), len(ids), 1))
extra = [r for r in stage if r['scenario_id'] not in ids]
check('scenes outside the roster hold an object without a current distance', [r['context'][3]['current_distance'] for r in extra], [None] * 4)

# the ledgers
total, seen, digests = Counter(), Counter(), {}
fields = {k: (t, s) for k, t, s in want('s06_formal', 931, -1)}
sidekeys = sorted(facts['SHARD_HEAD', 's06_formal']['side_json_keys'])
made = M.Made(KINDS, ''.join(gates.get(str(s), 'p') for s in M.SEEDS))
for s, led in parts['ledgers'].items():
    seed = int(s)
    streams = {}
    for arm in ('F', 'C'):
        r = Path(led[arm]['root'])
        rec = {k + '_sha256': h for k, h in led[arm]['pins'].items()}
        rec.update({'INPUT.json_sha256': parts['inputs']['input']['sha256'], 'SELECTION.json_sha256': parts['inputs']['selection']['sha256'], 'seed': seed,
                    'checkpoint_sha256': led['checkpoint_sha256'], 'run_identity': J(r / 'HEADER.json')['model']['run_identity']})
        streams[arm] = downstream.stream(r, parts['inputs']['input']['path'], parts['inputs']['selection']['path'], rec, ids, arm == 'C')
        check(s + ' %s: files beside the shards' % arm, sorted(led[arm]['pins']), sorted(p.name for p in r.iterdir() if p.is_file()))
        check(s + ' %s: READBACK there' % arm, 'READBACK.json' in led[arm]['pins'], (s, arm) != ('20261007', 'C'))
        refused(s + ' %s taken for the other role' % arm, 'Reject ledger role', lambda: next(downstream.stream(r, parts['inputs']['input']['path'], parts['inputs']['selection']['path'], rec, ids, arm == 'F')))
    heads = {a: J(Path(led[a]['root']) / 'HEADER.json') for a in M.ROLE}
    rows = {a: [json.loads(x) for x in (Path(led[a]['root']) / 'LEDGER.jsonl').read_bytes().splitlines()] for a in M.ROLE}
    for a, b in (('O', 'F'), ('O_CERT', 'C')):
        V.same_setup(heads[a], heads[b])
        run = J(Path(led[a]['root']) / 'RUN_IDENTITY.json')
        check(s + ' %s: identity and totals as highest_order.source asks' % a, (run['model'] == heads[a]['model'] == heads[b]['model'], run['launch_code'] == heads[a]['code'], run['s4b']['verdict'],
              heads[a]['model']['matmul_precision'], [r['window_id'] for r in rows[a]] == ids == heads[a]['window_order'], sum(r['n_actions'] for r in rows[a])), (True, True, 'pass', 'highest', True, sum(occ)))
    refused(s + ': the header of O_CERT against F', 'Bad O-3: header entry batch_size differs from the formal ledger', V.same_setup, heads['O_CERT'], heads['F'])
    truth = np.load(io.BytesIO(Path(parts['labels']['seeds'][s]['truth']['path']).read_bytes()))
    check(s + ': labels: ids, dtypes, shapes, valid', ([str(x) for x in truth['ids']] == ids, truth['y'].dtype.str, truth['y'].shape, truth['valid'].dtype.str, truth['valid'].shape, bool(truth['valid'].all())),
          (True, '<f8', (len(ids), 30, 2), '|b1', (len(ids), 30), True))
    ann = J(parts['labels']['seeds'][s]['annotations']['path'])
    check(s + ': annotations: one window has none', (set(ids) - set(ann), sum(v['unresolved'] for v in ann.values())), ({ids[-1]}, 1))
    count = Counter()
    for i, (tw, item, ch) in enumerate(zip(made.rows(seed), items, chosen)):
        meta, native_z = item['meta'], np.load(io.BytesIO((root / item['file']).read_bytes()))
        base = {f: native_z['s0_' + f] for f in V.AGENT}
        W, Raw, Y, _, O0 = d.window(seed, i, 2, gates[s] == 'p') if not KINDS else made.window(seed, i, 2, gates[s] == 'p')      # the made values, straight from the source
        Cert = d.certificate(seed, i, Raw) if not KINDS else made.certificate(seed, i, Raw)
        n, k = len(tw.m.physical), occ[i]
        keep = [j for j, t in enumerate(W.physical) if t[1] <= k and t[2] < L[i]]
        count['label is the made y'] += np.array_equal(truth['y'][i], Y) and set(ann.get(ids[i], dict(selected=[]))['selected']) == set(W.selected_ids) & {x for x in meta['slot_ids'] + meta['cand_ids'] if x}
        h = native_z['s0_obj_trajs']
        count['history is the float32 of the made one'] += np.array_equal(np.delete(h, 3, 2), np.delete(W.history['s0_obj_trajs'].astype(np.float32), 3, 2)) and np.array_equal(h[0], W.history['s0_obj_trajs'][0].astype(np.float32)) and np.array_equal(native_z['s0_obj_trajs_mask'][0], W.history['s0_obj_trajs_mask'][0])
        for main_arm, order_arm, made_raw in (('F', 'O', Raw), ('C', 'O_CERT', Cert)):
            raw, side = next(streams[main_arm])
            total['main shards taken by downstream.read_shard'] += 1
            blob = (Path(led[main_arm]['root']) / rows[main_arm][i]['file']).read_bytes()
            count['main: members, dtypes, 18 entries as recorded'] += form(blob)[1:] == want('s06_formal', 931, n)[1:] and form(blob)[0][:2] == want('s06_formal', 931, n)[0][:2] and sorted(side) == sidekeys
            count['main: float32 of the made values'] += all((np.asarray(made_raw[f][keep], np.float32) == raw[f]).all() for f in ('traj', 'probs', 'kept_traj')) and all(
                np.array_equal(np.asarray(made_raw[f][keep]), raw[f]) for f in ('kept_ids', 'top1'))
            count['main: made.rows() is what the file holds'] += all(np.array_equal(v, raw[f]) and v.dtype == raw[f].dtype for f, v in getattr(tw, main_arm).items())
            a = native.decode('MTR', tuple(meta['slot_ids']), tuple(meta['cand_ids']), native.menu(meta['slot_ids'], meta['cand_ids']), raw)
            total['windows taken by native.decode'] += len(a.Y) == n
            row, blob = rows[order_arm][i], (Path(led[order_arm]['root']) / rows[order_arm][i]['file']).read_bytes()
            ar = {k_: v for k_, v in np.load(io.BytesIO(blob)).items()}
            oside = json.loads(bytes(ar.pop('side_json')))
            arm = 'F' if main_arm == 'F' else 'C'
            z = order_view.project(arm, seed, tw.m, side, oside, ar)
            xy = z if arm == 'F' else z[2]
            total['order shards taken by order_view.project'] += 1
            count['order: digest, name, row'] += H(blob) == row['sha256'] and row['file'] == M.shard(ids[i]) and row['n_actions'] == k
            count['order: 18 entries and order_object_ids'] += sorted(oside) == sorted(sidekeys + ['order_object_ids'])
            count['order: paths are the made ones'] += np.array_equal(xy, O0[:k]) and xy.shape == (k, 30, 2)
            V.check_shard(meta, base, ar, oside, fields, 128 if arm == 'F' else 1)
            total['order shards taken by verify_order.check_shard (O-1, O-2, O-4, O-5)'] += 1
            count['order: the last row is fed the input of S0'] += k == 0 or oside['tensor_sha256'][-1] == side['tensor_sha256'][0]
            digests[s, main_arm, i] = side['tensor_sha256']
        if i in (0, len(ids) - 1) or i == 5:
            r_, p_, b_ = rows['F'][i], Path(led['F']['root']), None
            b_ = bytearray((p_ / r_['file']).read_bytes())
            b_[len(b_) // 2] ^= 1
            refused('%s window %d: one bit of an F shard' % (s, i), 'Reject shard digest', downstream.read_shard, bytes(b_), r_, item, ch, heads['F'])
            refused('%s window %d: an F shard under the header of C' % (s, i), 'Reject batches', downstream.read_shard, (p_ / r_['file']).read_bytes(), r_, item, ch, heads['C'])
            refused('%s window %d: O_CERT given for F' % (s, i), 'ValueError order window mismatch', order_view.project, 'F', seed, tw.m, side, oside, ar)
            if k > 1:
                bad = {k_: v.copy() for k_, v in ar.items()}
                bad['probs'][1, 0] = 0
                refused('%s window %d: another order path most probable' % (s, i), 'ValueError order window mismatch', order_view.project, 'C', seed, tw.m, side, oside, bad)
                w = dict(oside, tensor_sha256=oside['tensor_sha256'][::-1])
                refused('%s window %d: two order inputs exchanged' % (s, i), 'Bad O-1/O-2: the fed input of window %s slot 1 is not the expected one' % ids[i], V.check_shard, meta, base, ar, w, fields, 1)
                raw2 = dict(raw, top1=raw['top1'].copy())
                raw2['top1'][0] = (raw2['top1'][0] + 1) % 64
                refused('%s window %d: another winner' % (s, i), 'ValueError incompatible native record', native.decode, 'MTR', meta['slot_ids'], meta['cand_ids'], native.menu(meta['slot_ids'], meta['cand_ids']), raw2)
    for arm in streams:
        check('%s %s: the reader is at its end' % (s, arm), next(streams[arm], 'end'), 'end')
    n = len(ids)
    for k, v in sorted(count.items()):
        check('%s: %s' % (s, k), v, n if k in ('label is the made y', 'history is the float32 of the made one') else 2 * n)
q = 2 * len(ids) * len(parts['ledgers'])
for k, v in sorted(total.items()):
    check(k, v, q)
seeds = list(parts['ledgers'])
check('fed inputs: the same digests in F and C and in every seed, all different within a window', (sum(digests[s, a, i] == digests[seeds[0], 'F', i] for s, a, i in digests),
      sum(len(set(v)) == len(v) for v in digests.values())), (len(digests),) * 2)
print('checks=%d failed=%d' % (len(LOG), LOG.count(False)))
sys.exit(1 if LOG.count(False) else 0)
