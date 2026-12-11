"""CL999D steps 3-5 checks, on 241 (held-out outputs). Prints counts, digests and verdicts only, no names.

usage: python -I -B ho_check.py cache CACHE_DIR WANT_H5 WANT_PROV WANT_MANIFEST
       python -I -B ho_check.py attrs CACHE_DIR ATTRS_CSV
       python -I -B ho_check.py ledgers CACHE_DIR LEDGER_DIR... -- CKPT_SHA...

cache:   status counts; header split and the three digests against the build receipt values.
attrs:   attribute rows vs cache windows: same window set; recording_id and vehicle_day equal to the cache meta.
ledgers: per ledger: rows, actions, header digest, header checkpoint digest vs the bound one, cache binding, split;
         window sets of the ledgers equal each other and equal the set of cached windows; per-window action counts
         equal across ledgers; every ledger row's cache_npz_sha256 equals the cache row.
"""
import collections
import csv
import hashlib
import json
import os
import sys


def sha_file(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 22), b''):
            h.update(b)
    return h.hexdigest()


def jl(p):
    with open(p, encoding='utf-8') as f:
        return [json.loads(l) for l in f if l.strip()]


def cache(d, h5, prov, man):
    h = json.load(open(os.path.join(d, 'HEADER.json'), encoding='utf-8'))
    rows = jl(os.path.join(d, 'WINDOWS.jsonl'))
    st = collections.Counter(r['status'] for r in rows)
    print('cache rows %d; distinct windows %d; status counts %s' % (len(rows), len({r['window_id'] for r in rows}), sorted(st.items())))
    print('cache HEADER sha256 %s; WINDOWS.jsonl sha256 %s' % (sha_file(os.path.join(d, 'HEADER.json')), sha_file(os.path.join(d, 'WINDOWS.jsonl'))))
    checks = {'split is ho7b': h['split'] == 'ho7b', 'h5_sha256 equals 0.h5 of the receipt': h['h5_sha256'] == h5,
              'provenance_sha256 equals the receipt': h['provenance_sha256'] == prov,
              'scene_manifest_sha256 equals input_manifest_sha256': h['scene_manifest_sha256'] == man}
    for k, v in checks.items():
        print('%s: %s' % (k, 'yes' if v else 'no'))
    print('header window_list_sha256 %s; tools_sha256 %s; native_base_dataset_sha256 %s' % (
        h['window_list_sha256'], h['tools_sha256'], h['native_base_dataset_sha256']))
    ok = all(checks.values()) and len(rows) == len({r['window_id'] for r in rows})
    print('HO CACHE CHECK: %s' % ('PASS' if ok else 'FAIL'))
    return ok


def attrs(d, a):
    rows = {r['window_id']: r for r in jl(os.path.join(d, 'WINDOWS.jsonl'))}
    with open(a, encoding='utf-8', newline='') as f:
        rd = csv.DictReader(f)
        cols = rd.fieldnames
        att = list(rd)
    ids = [r['window_id'] for r in att]
    rec_eq = day_eq = 0
    for r in att:
        if r['window_id'] not in rows:
            continue
        m = json.load(open(os.path.join(d, rows[r['window_id']]['meta_file']), encoding='utf-8'))
        rec_eq += m['recording_id'] == r['recording_id']
        day_eq += m['vehicle_day'] == r['vehicle_day']
    print('attribute columns %s; rows %d; distinct ids %d; ids not in cache %d; cache windows not in attributes %d'
          % (cols, len(att), len(set(ids)), len(set(ids) - set(rows)), len(set(rows) - set(ids))))
    print('recording_id equal to cache meta %d; vehicle_day equal to cache meta %d; empty city %d'
          % (rec_eq, day_eq, sum(1 for r in att if not r['city'])))
    ok = cols == ['window_id', 'recording_id', 'vehicle_day', 'city'] and set(ids) == set(rows) and \
        len(ids) == len(set(ids)) == rec_eq == day_eq and all(r['city'] for r in att)
    print('ATTRIBUTES CHECK: %s' % ('PASS' if ok else 'FAIL'))
    return ok


def ledgers(d, dirs, ckpts):
    crow = {r['window_id']: r for r in jl(os.path.join(d, 'WINDOWS.jsonl'))}
    cached = {w for w, r in crow.items() if r['status'] == 'cached'}
    chead = json.load(open(os.path.join(d, 'HEADER.json'), encoding='utf-8'))
    canon = json.dumps(chead, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=True)
    chs = hashlib.sha256(canon.encode('utf-8')).hexdigest()
    sets, counts, ok = [], [], True
    for ld, ck in zip(dirs, ckpts):
        h = json.load(open(os.path.join(ld, 'HEADER.json'), encoding='utf-8'))
        rows = jl(os.path.join(ld, 'LEDGER.jsonl'))
        bind = sum(1 for r in rows if crow.get(r['window_id'], {}).get('npz_sha256') == r['cache_npz_sha256'])
        c = {r['window_id']: int(r['n_actions']) for r in rows}
        sets.append(set(c)); counts.append(c)
        good = h['model']['checkpoint_sha256'] == ck and h['cache_header_sha256'] == chs and h['split'] == 'ho7b' \
            and h['store'] == 'full' and int(h['batch_size']) == 128 and h['model']['matmul_precision'] == 'highest' \
            and bind == len(rows) == len(c)
        ok &= good
        print('ledger %s: rows %d; actions %d; HEADER sha256 %s; checkpoint digest equals bound: %s; cache header binds: %s; '
              'split ho7b: %s; rows bound to cache npz %d; checks %s' % (
                  os.path.basename(ld.rstrip('/')), len(rows), sum(c.values()), sha_file(os.path.join(ld, 'HEADER.json')),
                  'yes' if h['model']['checkpoint_sha256'] == ck else 'no', 'yes' if h['cache_header_sha256'] == chs else 'no',
                  'yes' if h['split'] == 'ho7b' else 'no', bind, 'PASS' if good else 'FAIL'))
        print('  LEDGER.jsonl sha256 %s' % sha_file(os.path.join(ld, 'LEDGER.jsonl')))
    same = all(s == sets[0] for s in sets) and sets[0] == cached
    acts = all(c == counts[0] for c in counts)
    print('cached windows %d; ledger window sets equal to each other and to the cached set: %s; per-window action counts equal: %s'
          % (len(cached), 'yes' if same else 'no', 'yes' if acts else 'no'))
    ok &= same and acts
    print('LEDGERS CHECK: %s' % ('PASS' if ok else 'FAIL'))
    return ok


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'cache':
        r = cache(*sys.argv[2:6])
    elif m == 'attrs':
        r = attrs(sys.argv[2], sys.argv[3])
    else:
        i = sys.argv.index('--')
        r = ledgers(sys.argv[2], sys.argv[3:i], sys.argv[i + 1:])
    sys.exit(0 if r else 1)
