"""CL739 v1.3: the label-free object-ID table used by family 2 (addendum 06 s1) and by stage 0 (derivation v1.2 s2).

build  (241): reads cache_v2 HEADER.json (SHA-checked), WINDOWS.jsonl and every window's meta (SHA-checked as
       features_v1.load_cache_window does): slot_ids[1..14] (role "slot"), cand_ids (role "candidate", ledger order,
       the order of the x_oi candidate index i), recording_id and the start-time field.  It is the same meta the v1.0
       feature build read (features_v1.py:352).  No npz array, no label, no ledger is opened.
synthetic: a stand-in with the real table's window shapes (recordings, N_w, L_w, order) but invented object IDs that
       persist from window to window with a fixed probability; for rehearsals only (source 'synthetic').

The start-time field is START_FIELD below (the window's anchor time in microseconds; the history window of every
evaluation window has the same fixed length, so ordering by it equals ordering by the first history frame).
Whether this field is the "window start time" of derivation v1.2 s2 item 1 is a question to the reviewer (CL739
report); stage 0 on the real table is not run before that ruling.
"""
import argparse
import csv
import hashlib
import json
import os
import sys

import numpy as np

FORMAT = 'cl739-object-ids-v1'
START_FIELD = 'anchor_us'
K = 14


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def read_eval(feat_dir):
    with open(os.path.join(feat_dir, 'eval_windows.csv'), newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write_table(path, obj):
    if os.path.exists(path):
        raise FileExistsError(path)
    data = json.dumps(obj, indent=0, sort_keys=True, ensure_ascii=False).encode('utf-8')
    with open(path, 'wb') as f:
        f.write(data)
    return hashlib.sha256(data).hexdigest()


def build(cache, cache_header_sha256, feat_dir, out_path):
    if sha256_file(os.path.join(cache, 'HEADER.json')) != cache_header_sha256:
        raise RuntimeError('cache HEADER.json SHA mismatch')
    with open(os.path.join(cache, 'WINDOWS.jsonl'), encoding='utf-8') as f:
        rows = {r['window_id']: r for r in (json.loads(x) for x in f if x.strip())}
    ev = read_eval(feat_dir)
    if set(rows) != {r['window_id'] for r in ev}:
        raise RuntimeError('cache windows differ from the feature table evaluation windows')
    out, problems = [], []
    for r in ev:
        wid = r['window_id']
        row = rows[wid]
        mp = os.path.join(cache, row['meta_file'])
        if sha256_file(mp) != row['meta_sha256']:
            raise RuntimeError('cache meta SHA mismatch %s' % mp)
        with open(mp, encoding='utf-8') as f:
            meta = json.load(f)
        ent = {'window_id': wid, 'recording_id': meta.get('recording_id'), 'N_w': meta.get('N_w'),
               'L_w': meta.get('L_w'), 'start_time': meta.get(START_FIELD),
               'slot_ids': (meta.get('slot_ids') or [None])[1:K + 1], 'cand_ids': meta.get('cand_ids')}
        if ent['recording_id'] != r['recording_id'] or int(ent['L_w']) != int(r['L_w']) or int(ent['N_w']) != int(r['N_w']):
            problems.append('%s: recording / N_w / L_w differ from eval_windows.csv' % wid)
        if not isinstance(ent['start_time'], int):
            problems.append('%s: %s missing or not an integer' % (wid, START_FIELD))
        if int(r['replaceable']):
            if not (isinstance(ent['cand_ids'], list) and len(ent['cand_ids']) == int(r['L_w'])):
                problems.append('%s: cand_ids length' % wid)
            if len(ent['slot_ids']) != K or any(x is None for x in ent['slot_ids']):
                problems.append('%s: slot_ids not 14 objects' % wid)
        out.append(ent)
    obj = {'format': FORMAT, 'source': 'cache', 'cache_header_sha256': cache_header_sha256,
           'start_time_field': START_FIELD, 'start_time_file': 'cache_v2/<WINDOWS.jsonl meta_file> (per-window meta JSON)',
           'features_manifest_sha256': sha256_file(os.path.join(feat_dir, 'MANIFEST.json')),
           'problems': problems, 'windows': out}
    sha = write_table(out_path, obj)
    return sha, problems


def synthetic(feat_dir, out_path, seed, keep=0.85, role_move=0.03):
    """Invented IDs on the real window shapes: per recording, windows in window_id order of their middle field (the
    anchor written into window_id); each object of the previous window keeps its role with probability `keep`
    (moves to the other role with probability role_move), the rest are new IDs."""
    ev = read_eval(feat_dir)
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([739, 900, int(seed)])))
    by_rec = {}
    for r in ev:
        by_rec.setdefault(r['recording_id'], []).append(r)
    out = []
    counter = [0]

    def new():
        counter[0] += 1
        return 'syn%07d' % counter[0]

    for rec in sorted(by_rec, key=lambda s: s.encode('utf-8')):
        ws = sorted(by_rec[rec], key=lambda r: (int(r['window_id'].split('|')[1]), r['window_id'].encode('utf-8')))
        prev_s, prev_c = [], []
        for r in ws:
            L, N = int(r['L_w']), int(r['N_w'])
            n_s = K if int(r['replaceable']) else min(N, K)
            ks = [o for o in prev_s if rng.random() < keep]
            kc = [o for o in prev_c if rng.random() < keep]
            mv_sc = [o for o in prev_s if o not in ks and rng.random() < role_move]
            mv_cs = [o for o in prev_c if o not in kc and rng.random() < role_move]
            slots = (ks + mv_cs)[:n_s]
            slots += [new() for _ in range(n_s - len(slots))]
            used = set(slots)
            cands = [o for o in (kc + mv_sc) if o not in used][:L]
            cands += [new() for _ in range(L - len(cands))]
            rng.shuffle(slots)
            rng.shuffle(cands)
            out.append({'window_id': r['window_id'], 'recording_id': rec, 'N_w': N, 'L_w': L,
                        'start_time': int(r['window_id'].split('|')[1]),
                        'slot_ids': list(slots) + [None] * (K - len(slots)), 'cand_ids': list(cands)})
            prev_s, prev_c = list(slots), list(cands)
    out.sort(key=lambda e: e['window_id'].encode('utf-8'))
    obj = {'format': FORMAT, 'source': 'synthetic', 'generator': {'seed': int(seed), 'keep': keep, 'role_move': role_move,
                                                                   'module': 'cl162.object_ids.synthetic'},
           'start_time_field': 'window_id middle field (synthetic stand-in)',
           'features_manifest_sha256': sha256_file(os.path.join(feat_dir, 'MANIFEST.json')), 'problems': [],
           'windows': out}
    return write_table(out_path, obj), []


def main(argv=None):
    ap = argparse.ArgumentParser(description='CL739 object-ID table (label-free)')
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('build')
    b.add_argument('--cache', required=True)
    b.add_argument('--cache-header-sha256', required=True)
    b.add_argument('--features', required=True)
    b.add_argument('--out', required=True)
    s = sub.add_parser('synthetic')
    s.add_argument('--features', required=True)
    s.add_argument('--out', required=True)
    s.add_argument('--seed', type=int, required=True)
    a = ap.parse_args(argv)
    if a.cmd == 'build':
        sha, problems = build(a.cache, a.cache_header_sha256, a.features, a.out)
    else:
        sha, problems = synthetic(a.features, a.out, a.seed)
    print(json.dumps({'sha256': sha, 'problems': len(problems)}))
    return 0 if not problems else 4


if __name__ == '__main__':
    sys.exit(main())
