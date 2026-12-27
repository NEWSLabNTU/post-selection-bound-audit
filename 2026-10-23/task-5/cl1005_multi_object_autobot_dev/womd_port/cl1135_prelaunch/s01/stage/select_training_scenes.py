"""Training scenes for preflight b, chosen BEFORE it in another interpreter (no result of this enters the preflight but the list).
Rule, the one by which the evaluation census decides what is cached: a scene counts if its history-only conversion (all
states after frame 20 zero) succeeds.  First 100 per shard in file order, ego a vehicle and valid at frame 20, plus the next one.
Also measured on every such scene of both shards: does the registered empty-mask IndexError depend on later frames?  The
arguments of the failing function are compared, full scene against history-only scene.  Training data only, same guard.
usage: select_training_scenes.py V4_DIR CONFIG_REAL OUT_JSON"""
import collections
import hashlib
import json
import os
import pickle
import sys
import traceback
import types

V4, CFG, OUT = sys.argv[1:]
sys.path[0] = V4
import numpy as np  # noqa: E402
import wmo_common as U  # noqa: E402
import wmo_gate as G  # noqa: E402
from womdr import provider as PV  # noqa: E402

CONVERTED = os.path.realpath('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
TRAIN, SHARDS, PER = '/mnt/evo/thsxw/womd_train/converted_v2', ('00008', '00020'), 100
N = [0]


def hook(event, args):
    if event in ('open', 'os.listdir', 'os.scandir') and args and isinstance(args[0], (str, bytes)):
        p = os.path.realpath(os.fsdecode(args[0]))
        if p == CONVERTED or p.startswith(CONVERTED + os.sep) or p.endswith('causal_labels.tfrecord'):
            N[0] += 1
            raise PermissionError('guard')


sys.addaudithook(hook)
cfg = json.load(open(CFG, encoding='utf-8'))
ds, _ = PV.RealProvider._prepare(types.SimpleNamespace(verified=G.Release('select', '/', {}, {'proto_dir': cfg['real']['stage0_code'] + '/compiled_proto'}), cfg=cfg))
calls = []
name = 'find_true_segments'
fn = [getattr(m, name) for k, m in sys.modules.items() if k.endswith('datasets.common_utils') and hasattr(m, name)][0]


def seen(mask, *a, **k):
    x = np.asarray(mask)
    calls.append(hashlib.sha256(repr(x.shape).encode() + x.tobytes()).hexdigest())
    return fn(mask, *a, **k)


patched = [k for k, m in list(sys.modules.items()) if getattr(m, name, None) is fn]
for k in patched:
    setattr(sys.modules[k], name, seen)


def convert(p, cut):
    with open(p, 'rb') as f:
        sc = pickle.load(f)
    if cut:
        for t in sc['tracks'].values():
            for st in t['state'].values():
                st[21:] = 0
        for s in sc['dynamic_map_states'].values():
            for a, st in s['state'].items():
                s['state'][a] = st[:21]
    calls.clear()
    try:
        with PV._quiet():
            n = len(ds.process(ds.preprocess(sc)))
        out = 'ok' if n == 1 else 'outputs %d' % n
    except Exception as e:  # noqa: BLE001
        tb = traceback.extract_tb(e.__traceback__)
        out = '%s: %s in %s' % (type(e).__name__, e, ' > '.join('%s:%d' % (x.name, x.lineno) for x in tb if 'unitraj' in x.filename))
    return out, list(calls)


tab, why, chosen, excluded, spare = collections.Counter(), collections.Counter(), [], [], []
same = total = made = 0
for sh in SHARDS:
    k = 0
    for line in open('%s/%s/raw_identity.jsonl' % (TRAIN, sh), encoding='utf-8'):
        r = json.loads(line)
        p = r['converted_file']
        if int(r.get('sdc_type', 0)) != 1 or not r.get('sdc_current_valid') or not p.startswith(TRAIN + '/'):
            continue
        (full, cf), (hist, ch) = convert(p, False), convert(p, True)
        total += 1
        made += len(cf)
        same += cf == ch
        tab[('full ' + full.split(' in ')[0], 'history-only ' + hist.split(' in ')[0])] += 1
        for w in {full, hist} - {'ok'}:
            why[w] += 1
        row = {'shard': sh, 'scenario_id': r['scenario_id'], 'sdc_id': str(r['sdc_id']), 'path': p, 'sha256': U.sha_file(p)}
        if hist != 'ok':
            if k < PER + 1:
                excluded.append(dict(row, reason=hist.split(' in ')[0]))
            continue
        k += 1
        if k <= PER:
            chosen.append(row)
        elif k == PER + 1:
            spare.append(row)
print('modules holding the function:', patched)
print('scenes', total, '| calls of %s on full scenes' % name, made, '| scenes whose arguments are identical, full against history-only:', same)
for a, b in tab.items():
    print(b, a)
for a, b in why.items():
    print(b, 'conversions:', a)
print('chosen', len(chosen), 'spare', len(spare), 'excluded before the choice was full', len(excluded))
print('guard refusals', N[0])
U.put_json(OUT, {'rule': __doc__.split('Also measured')[0], 'chosen': chosen, 'spare': spare, 'excluded': excluded, 'scenes_examined': total, 'same_arguments': same})
print('SELECTED', U.sha_file(OUT))
