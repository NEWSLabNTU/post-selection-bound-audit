"""Diagnosis of the P-2 stop of preflight_b_r2 (not a check, no verdict).  Training scenes only, no label of the
evaluation set; same audit guard.  Every scene of the same selection goes ALONE through the registered scan body, and
separately through the native conversion with all states after frame 20 set to zero (the history-only conversion by which
the evaluation census decides what is cached: cl196 window_candidates_stage0_v2.main).  Prints counts and code places.
usage: diag_p2.py V4_DIR CONFIG_REAL SHARD_COUNT"""
import collections
import json
import os
import pickle
import sys
import traceback
import types

V4, CFG, PER = sys.argv[1], sys.argv[2], int(sys.argv[3])
sys.path[0] = V4
import numpy as np  # noqa: E402
import wmo_common as U  # noqa: E402
import wmo_core  # noqa: E402,F401
import wmo_gate as G  # noqa: E402
from womdr import provider as PV  # noqa: E402

CONVERTED = os.path.realpath('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
TRAIN = '/mnt/evo/thsxw/womd_train/converted_v2'
N = [0]


def hook(event, args):
    if event in ('open', 'os.listdir', 'os.scandir') and args and isinstance(args[0], (str, bytes)):
        p = os.path.realpath(os.fsdecode(args[0]))
        if p == CONVERTED or p.startswith(CONVERTED + os.sep) or p.endswith('causal_labels.tfrecord'):
            N[0] += 1
            raise PermissionError('guard')


sys.addaudithook(hook)
cfg = json.load(open(CFG, encoding='utf-8'))
PV.consume_attempt = lambda *a, **k: None
ns = lambda loc, prep=None: types.SimpleNamespace(verified=G.Release('diag', '/', loc, {'proto_dir': cfg['real']['stage0_code'] + '/compiled_proto'}), cfg=cfg, run_dir='/nonexistent', _scanned=False, _scan_done=False, _prepare=prep)  # noqa: E731
ds, lab = PV.RealProvider._prepare(ns({}))


def place(e):
    tb = traceback.extract_tb(e.__traceback__)[-1]
    own = [x for x in traceback.extract_tb(e.__traceback__) if 'unitraj' in x.filename]
    q = own[-1] if own else tb
    return '%s: %s | %s:%d %s | %s' % (type(e).__name__, str(e)[:90], '/'.join(q.filename.split('/')[-2:]), q.lineno, q.name, q.line)


tab, where, rows = collections.Counter(), collections.Counter(), []
for sh in ('00008', '00020'):
    k = 0
    for line in open('%s/%s/raw_identity.jsonl' % (TRAIN, sh), encoding='utf-8'):
        r = json.loads(line)
        p = r['converted_file']
        if int(r.get('sdc_type', 0)) != 1 or not r.get('sdc_current_valid') or not p.startswith(TRAIN + '/'):
            continue
        if k == PER:
            break
        k += 1
        sid, sdc = r['scenario_id'], str(r['sdc_id'])
        loc = {sid: {'path': p, 'sha256': U.sha_file(p), 'scenario_id': sid, 'sdc_id': sdc}}
        try:
            out = list(PV.RealProvider.scan(ns(loc, lambda: (ds, lab)), 1, [{'scenario_id': sid, 'sdc_id': sdc, 'cached': True}]))
            full = 'ok' if len(out) == 1 and out[0][1].all() and out[0][2].shape == (30, 2) else 'not eligible'
        except Exception as e:  # noqa: BLE001
            full = 'stops'
            where['full scene  ' + place(e)] += 1
        with open(p, 'rb') as f:
            sc = pickle.load(f)
        feats = len(sc.get('map_features') or {})
        lanes = sum(1 for m in (sc.get('map_features') or {}).values() if 'LANE' in str(m.get('type', '')).upper())
        for t in sc['tracks'].values():
            for st in t['state'].values():
                st[21:] = 0
        for s in sc['dynamic_map_states'].values():
            for a, st in s['state'].items():
                s['state'][a] = st[:21]
        try:
            with PV._quiet():
                hist = 'ok' if len(ds.process(ds.preprocess(sc))) == 1 else 'no output'
        except Exception as e:  # noqa: BLE001
            hist = 'fails'
            where['history only ' + place(e)] += 1
        tab[(full, hist)] += 1
        if full == 'stops' or hist != 'ok':
            rows.append((sh, k, full, hist, 'map_features=%d' % feats, 'lanes=%d' % lanes, 'tracks=%d' % len(sc['tracks'])))
print('scenes', sum(tab.values()), 'table (registered scan on the full scene, history-only conversion):', {str(k): v for k, v in tab.items()})
for k, v in where.items():
    print(v, k)
for x in rows:
    print(x)
x = [json.loads(l) for l in open(U.bound(cfg['excluded']), encoding='utf-8')]
print('evaluation census, excluded input windows:', len(x), 'fields', sorted(x[0]))
print(collections.Counter(json.dumps({a: b for a, b in r.items() if a in ('reason', 'category', 'exception', 'error', 'stage', 'exclusion', 'status')}, sort_keys=True)[:300] for r in x))
print('guard refusals', N[0])
