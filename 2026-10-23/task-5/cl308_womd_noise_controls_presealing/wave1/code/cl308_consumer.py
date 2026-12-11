"""CL308 intended read-only prediction consumer (spec v0.2 section 6, acceptance before each seed seal).

Opens a sealed seed package only through its manifest and the identity map, re-verifies every named file, and
reconciles keys, prefix cardinalities, native rows, zero-count supports, dtypes, order and row counts for the ten
partitions.  It never opens a label; it computes no score.
"""
import collections
import io
import json
import os

import cl308_common as C
from cl308_common import np

from tests import cl308_reference as R     # noqa: E402  (key enumeration, prefix masks)


def _load_npz(data):
    with np.load(io.BytesIO(data), allow_pickle=False) as z:
        return {k: z[k] for k in z.files}


def accept(seed, gates_dir, data_dir):
    seal = json.load(open(os.path.join(gates_dir, 'SEED_SEAL_%s.json' % seed), encoding='utf-8'))
    man = os.path.join(gates_dir, 'SEED_MANIFEST_%s.jsonl' % seed)
    fails = []

    def fail(msg):
        if len(fails) < 50:
            fails.append(msg)

    if not seal.get('passed') or C.sha256_file(man) != seal['manifest_sha256']:
        fail('seal record / manifest digest')
    imap_p = os.path.join(C.WORK, 'gates', 'IDENTITY_MAP.jsonl')
    if seal.get('identity_map_sha256') and C.sha256_file(imap_p) != seal['identity_map_sha256']:
        fail('identity map digest')
    imap = {}
    for line in open(imap_p, encoding='utf-8'):
        x = json.loads(line)
        imap[x['scenario_id']] = x
    for name, digest in C.LEDGER_SHA[seed].items():          # original references mounted by digest
        if C.sha256_file(os.path.join(C.ledger_dir(seed), name)) != digest:
            fail('formal ledger %s digest' % name)
    lines = [json.loads(l) for l in open(man, encoding='utf-8')]
    by_part = collections.defaultdict(list)
    for l in lines:
        by_part[(l['method'], l['a'])].append(l)
    out = {}
    for method, ai in C.PARTITIONS:
        part = by_part.get((method, ai), [])
        st = collections.Counter()
        kinds = [l['kind'] for l in part if l['kind'] != 'shard']
        if sorted(kinds) != ['HEADER.json', 'INDEX.jsonl', 'LAUNCHES.jsonl', 'RUNS.jsonl']:
            fail('%s %d metadata files %s' % (method, ai, kinds))
        idx_line = [l for l in part if l['kind'] == 'INDEX.jsonl'][0]
        idx_bytes = open(os.path.join(data_dir, idx_line['path']), 'rb').read()
        if C.sha256_bytes(idx_bytes) != idx_line['sha256']:
            fail('%s %d index digest' % (method, ai))
        index = [json.loads(x) for x in idx_bytes.decode('utf-8').splitlines() if x.strip()]
        shards = {l['scenario_id']: l for l in part if l['kind'] == 'shard'}
        if [r['scenario_id'] for r in index] != sorted(imap, key=lambda s: imap[s]['w']):
            fail('%s %d index order / coverage' % (method, ai))
        for r in index:
            sid = r['scenario_id']
            x = imap[sid]
            k, L = x['k'], x['L']
            n = (1 + k + k * L) if method == 'N2' else k * L
            if r['n_rows'] != n or r['w'] != x['w']:
                fail('%s %d %s counts' % (method, ai, sid))
                continue
            if n == 0:
                st['zero_count_support'] += 1
                if sid in shards:
                    fail('%s %d %s zero-count window has a shard' % (method, ai, sid))
                continue
            l = shards.get(sid)
            if l is None:
                fail('%s %d %s missing shard' % (method, ai, sid))
                continue
            data = open(os.path.join(data_dir, l['path']), 'rb').read()
            if len(data) != l['bytes'] or C.sha256_bytes(data) != l['sha256'] or l['sha256'] != r['sha256']:
                fail('%s %d %s shard digest' % (method, ai, sid))
                continue
            arr = _load_npz(data)
            if arr['traj'].shape != (n, 6, 30, 2) or arr['traj'].dtype != np.float32 or \
                    arr['probs'].dtype != np.float32 or arr['top1'].dtype != np.int16:
                fail('%s %d %s dtype / shape' % (method, ai, sid))
            st['rows'] += n
            st['files'] += 1
            if method == 'N2':
                keys = list(zip(arr['a_type'].tolist(), arr['o_slot'].tolist(), arr['i_index'].tolist()))
                if keys != R.ref_actions(x['slot_ids'], x['cand_ids']):
                    fail('%s %d %s keys' % (method, ai, sid))
                for t_, o, i in keys:
                    st['kind_%d' % t_] += 1
                    if t_ == 2:                        # outgoing / incoming Track IDs recoverable
                        if x['slot_ids'][o] is None or x['cand_ids'][i] in x['slot_ids']:
                            fail('%s %d %s identity join' % (method, ai, sid))
                if keys[0] != (0, -1, -1):
                    fail('%s %d %s native row is not first' % (method, ai, sid))
            else:
                q = np.arange(n)
                o, rr = q // L + 1, q % L
                if method == 'N1' and (o.max() != k or rr.max() != L - 1):
                    fail('%s %d %s (o, r) recovery' % (method, ai, sid))
                m = R.ref_prefix_mask(method, k, L)
                if m is not None:
                    st['aligned_rows'] += int(m.sum())
                    st['aligned_windows'] += 1
        exp_rows = C.EXPECT['n2_actions'] if method == 'N2' else C.EXPECT['sum_kL']
        ok = st['rows'] == exp_rows and st['zero_count_support'] == (0 if method == 'N2' else C.EXPECT['zero_draw_windows'])
        if method == 'N2':
            ok = ok and st['kind_0'] == C.EXPECT['windows'] and st['kind_1'] == C.EXPECT['sum_k'] and st['kind_2'] == C.EXPECT['sum_kL']
        else:
            ok = ok and st['aligned_rows'] == C.EXPECT['aligned_rows'] and st['aligned_windows'] == C.EXPECT['L_ge_32']
        if not ok:
            fail('%s %d totals %r' % (method, ai, dict(st)))
        out['%s|%d' % (method, ai)] = dict(st)
    return {'seed': seed, 'consumer': 'cl308_consumer.accept', 'manifest_sha256': seal.get('manifest_sha256'),
            'partitions': out, 'files_listed': len(lines), 'failures': len(fails), 'fail_samples': fails,
            'checked': C.now(), 'passed': not fails and len(out) == 10}
