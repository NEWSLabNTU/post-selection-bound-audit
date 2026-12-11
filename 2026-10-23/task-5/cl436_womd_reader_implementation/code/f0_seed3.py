"""CL436: seed 20261008's S0 feature table (15 columns) and its assembled 36-column replaceable-window F0 view.

Label-free.  Follows CL279 `adapters.womd_features` for the first two seeds (same functions, same order, same checks):
for every cached window, the ledger action identity must equal `cl131.ledger.actions_for(meta)`, the ledger row's action
count must equal the identity count plus the cache's order-control count, the ledger S0 xy30 must equal `full_s0[:, :30,
:2]` bitwise, and the S0 summary is `features.ledger_summary`.  The first two seeds are rebuilt by the same loop and their
CSV bytes must equal the CL279 files (regression check of this builder); only the third seed's table is written.

Inputs (read-only, label-free): cache/WINDOWS.jsonl and its per-window meta/NPZ (history only, future_zero), the three
CL250 ledgers, CL279 FEATURES_WOMD_HISTORY.csv / FOLDS_WOMD.csv / FEATURES_WOMD_S0_s20261006/07.csv.
Output: <out>/FEATURES_WOMD_S0_s20261008.csv and <out>/F0_SEED3_RECEIPT.json (counts, shapes, SHA-256 only).
"""
import argparse
import csv
import hashlib
import io
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import adapters as AD  # noqa: E402  (CL279 port module, bound bytes 3e3383f5...)
from features import ALL_NAMES, REP_NAMES, S0_NAMES, assemble  # noqa: E402
from cl131 import ledger as LG  # noqa: E402

ROOT = AD.WOMD_ROOT
LEDGERS = {
    20261006: (ROOT / 'phase_b_r3' / 'ledger_20261006', 'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
               '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1'),
    20261007: (ROOT / 'phase_b_r3' / 'ledger_20261007', 'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
               'd1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307'),
    20261008: (ROOT / 'phase_b_s3' / 'ledger_20261008', '377c0ffb857496769b7cd9d25ab4eb2c0deb10ac4451ff3859ffc6a93bdfa616',
               'f9878fb40e41ceb8e990df0908bfb97f5c5599b08c2340ed969604a24d98165c'),
}
ACTION_IDENTITIES_SHA = '018e82f10d4fa7db33a94952b3631d8101fe3c38fdbb68cfe3faa46d732091c5'
PORT = ROOT / 'cl279_port'
PORT_FILES = {
    'FOLDS_WOMD.csv': '400fcf4769ed723feec129e0d8dc5e03de3024de320c1d0481bd93a2d104a064',
    'FEATURES_WOMD_HISTORY.csv': '2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792',
    'FEATURES_WOMD_S0_s20261006.csv': '7dfd7efe064b55ece4864206552e35d284a6c869a5c867acb48b6d407ce61276',
    'FEATURES_WOMD_S0_s20261007.csv': '9e355d5ca2fd95a7497dec3b094ea36003a1fe608aed9966b66866ef0ea435ba',
}


class Ledger:
    """CL279 `adapters.WomdLedger` with the root and index digest as parameters, plus the header digest."""

    def __init__(self, seed, cache):
        root, index_sha, header_sha = LEDGERS[seed]
        self.root = root
        index = AD.confined_path(root, 'INDEX.json')
        AD.check_sha(index, index_sha)
        AD.check_sha(AD.confined_path(root, 'HEADER.json'), header_sha)
        AD.check_sha(AD.confined_path(root, 'ACTION_IDENTITIES.jsonl'), ACTION_IDENTITIES_SHA)
        self.rows = sorted(AD.read_json(index), key=lambda r: r['superset_index'])
        if [(r['scenario_id'], r['superset_index']) for r in self.rows] != list(zip(cache.ids, cache.indices)):
            raise ValueError('ledger and cache index differ for %d' % seed)
        header = AD.read_json(AD.confined_path(root, 'HEADER.json'))
        if (header['seed'], header['store'], header['cache_index_sha256']) != (seed, 'xy30', AD.WOMD_CACHE_SHA):
            raise ValueError('ledger provenance differs for %d' % seed)

    def load(self, i):
        row = self.rows[i]
        path = AD.confined_path(self.root, row['file'])
        AD.check_sha(path, row['sha256'])
        with np.load(path, allow_pickle=False) as f:
            return {k: f[k] for k in ('traj', 'probs', 'top1', 'a_type', 'o_slot', 'i_index', 'full_s0')}


def csv_bytes(columns, rows):
    """Byte image of `adapters.write_csv` (same writer, same line terminator)."""
    buf = io.StringIO(newline='')
    w = csv.writer(buf, lineterminator='\n')
    w.writerow(columns)
    w.writerows(rows)
    return buf.getvalue().encode('utf-8')


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    if os.path.exists(a.out):
        raise SystemExit('%s exists' % a.out)
    t0 = time.time()
    for name, want in PORT_FILES.items():
        AD.check_sha(PORT / name, want)
    cache = AD.WomdCache()
    identities, orders = [], []
    for i in range(AD.WOMD_N):
        meta, _ = cache.load(i)
        identities.append(np.asarray(LG.actions_for(meta)))
        orders.append(int(cache.rows[i]['order']))
        if len(meta['cand_ids']) != meta['L_w']:
            raise ValueError('L_w differs from candidates at %d' % cache.indices[i])
    receipt = {'windows': AD.WOMD_N, 'seeds': {}, 'inputs': dict(PORT_FILES), 'cache_index_sha256': AD.WOMD_CACHE_SHA}
    summaries = {}
    for seed in (20261006, 20261007, 20261008):
        ledger = Ledger(seed, cache)
        values, n_actions, n_full = [], 0, 0
        for i, expected in enumerate(identities):
            arrays = ledger.load(i)
            actual = np.column_stack([arrays[x] for x in ('a_type', 'o_slot', 'i_index')])
            if not np.array_equal(actual, expected) or len(actual) + orders[i] != ledger.rows[i]['actions']:
                raise ValueError('action identity differs for %d at %d' % (seed, cache.indices[i]))
            s0 = AD.s0_index(arrays)
            traj, full = arrays['traj'][s0], arrays['full_s0'][:, :30, :2]
            if traj.shape != full.shape or traj.dtype != full.dtype or traj.tobytes() != full.tobytes():
                raise ValueError('S0 and full_s0 differ for %d at %d' % (seed, cache.indices[i]))
            n_full += 1
            n_actions += len(actual)
            values.append(AD.ledger_summary(arrays, s0))
        summaries[seed] = np.stack(values)
        if not np.isfinite(summaries[seed]).all():
            raise ValueError('non-finite S0 summary for %d' % seed)
        body = csv_bytes(('scenario_id', *S0_NAMES), ((w, *row) for w, row in zip(cache.ids, summaries[seed])))
        rec = {'actions_without_order': n_actions, 's0_full_match': n_full, 'csv_sha256': sha_bytes(body),
               'columns': len(S0_NAMES)}
        if seed != 20261008:
            rec['equals_cl279_file'] = rec['csv_sha256'] == PORT_FILES['FEATURES_WOMD_S0_s%d.csv' % seed]
            if not rec['equals_cl279_file']:
                raise ValueError('rebuilt S0 table for %d differs from the CL279 file' % seed)
        else:
            os.makedirs(a.out)
            path = os.path.join(a.out, 'FEATURES_WOMD_S0_s20261008.csv')
            with open(path, 'xb') as f:
                f.write(body)
        receipt['seeds'][str(seed)] = rec
    # Assembled F0 views from the CL279 history table and each seed's S0 summary (CL279 select path layout).
    hist = AD.read_csv(PORT / 'FEATURES_WOMD_HISTORY.csv')
    if [r['scenario_id'] for r in hist] != cache.ids:
        raise ValueError('history rows differ from cache order')
    common = np.array([[float(r[c]) for c in ALL_NAMES[:5]] for r in hist])
    length = np.array([int(r['L_w']) for r in hist])
    ctx = np.array([[float(r[c]) for c in AD.CTX_CSV_NAMES] for r in hist if int(r['L_w']) >= 1])
    repl = length >= 1
    for seed in (20261006, 20261007, 20261008):
        all_f, rep_f = assemble(common, ctx, summaries[seed], repl)
        if all_f.shape != (AD.WOMD_N, len(ALL_NAMES)) or rep_f.shape != (int(repl.sum()), len(REP_NAMES)):
            raise ValueError('F0 layout differs for %d' % seed)
        receipt['seeds'][str(seed)].update(
            all_view_shape=list(all_f.shape), rep_view_shape=list(rep_f.shape),
            all_view_sha256_f64le=sha_bytes(np.ascontiguousarray(all_f, dtype='<f8').tobytes()),
            rep_view_sha256_f64le=sha_bytes(np.ascontiguousarray(rep_f, dtype='<f8').tobytes()),
            all_finite=bool(np.isfinite(all_f).all() and np.isfinite(rep_f).all()))
    receipt.update(replaceable=int(repl.sum()), rep_columns=list(REP_NAMES), all_columns=list(ALL_NAMES),
                   numpy=np.__version__, seconds=round(time.time() - t0, 1))
    with open(os.path.join(a.out, 'F0_SEED3_RECEIPT.json'), 'x', encoding='utf-8') as f:
        json.dump(receipt, f, indent=1, sort_keys=True)
        f.write('\n')
    print(json.dumps({k: receipt[k] for k in ('windows', 'replaceable', 'seconds')}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
