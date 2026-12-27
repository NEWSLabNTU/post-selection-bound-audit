# CL1014-03 P4 stop diagnostic, 142 read-only (venv310): order-insensitive agent digests of the 32 P4 training
# records and an argsort tie probe. Writes nothing.
set -u
export LC_ALL=C
echo "CLOCK_START $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
grep -m1 "model name" /proc/cpuinfo
/home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'
import json
CANONSRC = r"""'''CL1014-03 P4 stop diagnostic: order-insensitive digests of the agent axis (pure numpy, used on both hosts).
valid  = agents with obj_trajs_mask[:, 20] == 1 (distance to centre finite at line 623), digested in stored order;
rest   = the other agent rows (distance 1e10, ties), digested as a sorted set of row bytes;
allset = all agent rows as a sorted set of row bytes.'''
import hashlib
import numpy as np
AGENT_FIELDS = ('obj_trajs', 'obj_trajs_mask', 'obj_trajs_pos', 'obj_trajs_last_pos')
def rows(g):
    a = {f: np.ascontiguousarray(np.asarray(g[f])) for f in AGENT_FIELDS}
    n = a['obj_trajs_mask'].shape[0]
    return a, [b''.join(a[f][i].tobytes() for f in AGENT_FIELDS) for i in range(n)]
def canon(g):
    a, r = rows(g)
    valid = a['obj_trajs_mask'][:, -1] == 1
    hv, hr, ha = hashlib.sha256(), hashlib.sha256(), hashlib.sha256()
    for i in range(len(r)):
        if valid[i]: hv.update(r[i])
    for x in sorted(r[i] for i in range(len(r)) if not valid[i]): hr.update(x)
    for x in sorted(r): ha.update(x)
    return {'n_rows': len(r), 'n_valid_at_20': int(valid.sum()), 'valid_in_order': hv.hexdigest(),
            'rest_as_set': hr.hexdigest(), 'all_as_set': ha.hexdigest()}
def probe():
    x = np.full(40, 1e10); x[[3, 17, 29]] = [5.0, 1.0, 3.0]
    out = {'argsort_default': np.argsort(x)[:32].tolist(), 'argsort_stable': np.argsort(x, kind='stable')[:32].tolist()}
    try:
        from numpy._core._multiarray_umath import __cpu_features__ as cf
        out['simd_true'] = sorted(k for k, v in cf.items() if v and k.startswith(('AVX', 'SSE4', 'FMA')))
    except Exception as e:  # noqa: BLE001
        out['simd_true'] = 'unavailable %s' % e
    return out"""
ns = {}; exec(compile(CANONSRC, 'canon.py', 'exec'), ns)
import h5py, numpy as np
print('NUMPY', np.__version__, 'PROBE', json.dumps(ns['probe'](), sort_keys=True))
RECS = [["c71c9fbea774ab19", "womd_training_00008_sample-0-44-1"], ["a88ab964ef683e11", "womd_training_00008_sample-0-299-23"], ["f03c982b34ef2de7", "womd_training_00008_sample-0-278-6"], ["dc081938196ce00a", "womd_training_00008_sample-0-444-7"], ["85b6c5d1aa8397", "womd_training_00008_sample-0-453-5"], ["22218ff95b4742d", "womd_training_00008_sample-0-335-2"], ["b1f486ecd534dbfd", "womd_training_00008_sample-0-440-6"], ["c0d653c2e3b910d0", "womd_training_00008_sample-0-43-4"], ["2555a9632ed06114", "womd_training_00008_sample-0-331-13"], ["537f3d08ffc05e1e", "womd_training_00008_sample-0-3-6"], ["a977c9e1abd4eb8d", "womd_training_00008_sample-0-149-22"], ["abc2a1f935023972", "womd_training_00008_sample-0-135-3"], ["b0f3224aa652a002", "womd_training_00008_sample-0-298-2"], ["af82d920bbc0692a", "womd_training_00008_sample-0-411-5"], ["c66b2b73af7564a6", "womd_training_00008_sample-0-161-15"], ["3bbb8230b16b54f6", "womd_training_00008_sample-0-290-2"], ["10e424d5522ff037", "womd_training_00008_sample-0-304-22"], ["f1389bad532eafef", "womd_training_00008_sample-0-463-7"], ["88f148814a22a22a", "womd_training_00008_sample-0-46-6"], ["218322bc3416be67", "womd_training_00008_sample-0-33-7"], ["363f1cbd5106976d", "womd_training_00008_sample-0-370-25"], ["3c822228a4d15b2a", "womd_training_00008_sample-0-437-3"], ["8a9575dc1dbcf709", "womd_training_00008_sample-0-82-2"], ["3a508cc7a0fc0e12", "womd_training_00008_sample-0-293-17"], ["4fe08d1df538e935", "womd_training_00008_sample-0-325-19"], ["bb0f06a6c3e1633", "womd_training_00008_sample-0-400-15"], ["1c669abef840996c", "womd_training_00008_sample-0-384-13"], ["1cf8bce7ee409dae", "womd_training_00008_sample-0-244-14"], ["90d0e90c12b8ba36", "womd_training_00008_sample-0-199-22"], ["7737511247f4ed9", "womd_training_00008_sample-0-329-1"], ["bfc1cf0ace1a707a", "womd_training_00008_sample-0-156-4"], ["f4d23c6ddeb8b075", "womd_training_00008_sample-0-45-7"]]
with h5py.File('/tmp3/thsxw_wf/womd_v1/cache_raw/training-00008/0.h5', 'r') as f:
    for sid, g in RECS:
        grp = f[g]
        print('CANON', json.dumps({'scenario_id': sid, 'host': '142', **ns['canon']({k: grp[k][()] for k in ns['AGENT_FIELDS']})}, sort_keys=True))
print('CANON_DONE')
PY
echo "PY_RC $?"
echo "CLOCK_END $(date '+%F %T %z')"
