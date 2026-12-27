# CL1014-01 P4, 142 read-only: apply RULE_P4_32_RECORDS.md to womd_v1/cache_raw/training-00008/0.h5 and print the
# per-field digests of the 32 selected records; also print this line's formal training config. Writes nothing.
set -u
export LC_ALL=C
echo "CLOCK $(date '+%F %T %z')"
W=/tmp3/thsxw_wf/womd_v1
sha256sum $W/cache_raw/training-00008/0.h5 $W/configs/womd-s20261006-v1.json $W/configs/womd-s20261007-v1.json 2>&1
echo "== config s06"; cat $W/configs/womd-s20261006-v1.json; echo
echo "== DONE"; cat $W/cache_raw/training-00008/DONE.json; echo
python3 -I -B - <<'PY'
import hashlib, json, sys, types
FPSRC = r"""__FP__
"""
try:
    import numpy, h5py
except Exception as exc:
    print('NO_H5PY', type(exc).__name__, exc); raise SystemExit(3)
print('PY', sys.version.split()[0], 'numpy', numpy.__version__, 'h5py', h5py.__version__)
FP = types.ModuleType('fingerprint'); exec(FPSRC, FP.__dict__)
print('FINGERPRINT_SHA', hashlib.sha256(FPSRC.encode('utf-8')).hexdigest())
IDS = __IDS__
sdc = dict(IDS)
order = sorted(sdc, key=lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest())
by_scene = {}
with h5py.File('/tmp3/thsxw_wf/womd_v1/cache_raw/training-00008/0.h5', 'r') as f:
    names = list(f.keys())
    for g in names:
        sid = f[g]['scenario_id'][()]
        cid = f[g]['center_objects_id'][()]
        sid = sid.decode() if isinstance(sid, bytes) else str(sid)
        cid = cid.decode() if isinstance(cid, bytes) else str(cid)
        if sid in sdc and cid == sdc[sid]:
            by_scene.setdefault(sid, []).append(g)
    print('GROUPS', len(names), 'EGO_CENTRE_SCENES', len(by_scene))
    chosen = []
    for s in order:
        if s not in by_scene:
            continue
        if len(by_scene[s]) != 1:
            print('STOP_TWO_EGO_RECORDS', s, by_scene[s]); raise SystemExit(4)
        chosen.append((s, by_scene[s][0]))
        if len(chosen) == 32:
            break
    if len(chosen) < 32:
        print('STOP_FEWER_THAN_32', len(chosen)); raise SystemExit(5)
    for rank, (s, g) in enumerate(chosen):
        print('REC', json.dumps({'rank': rank, 'scenario_id': s, 'sdc_id': sdc[s], 'record_key': g, 'digests': FP.group_digests(f[g]), 'fields': sorted(f[g].keys())}, sort_keys=True))
print('SELECT32_DONE')
PY
echo "PY_RC $?"
echo "CLOCK_END $(date '+%F %T %z')"
