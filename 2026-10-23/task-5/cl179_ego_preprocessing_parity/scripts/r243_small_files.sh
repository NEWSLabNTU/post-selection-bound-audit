# CL179 read-only probe on 243 (seed 1 training is running): only specific small code/config/receipt files.
# No H5, no scenes, no training output dirs, no process changes, nothing written.
set -u
P=/mnt/disk1/thsxw/unitraj_av2_v1
echo "== host $(hostname) $(date -Is)"
echo "== dev conversion code dir (task_D dev2915, 2026-10-23)"
for f in production_entry.py anchor_81_adapter.py anchor_backward_velocity_adapter.py; do
  nice -n 19 ionice -c2 -n7 sha256sum "$P/code/task_C_cross_stage_ledger_v1_0/$f" 2>&1
done
echo "== ScenarioNet converter + repos (read-only git)"
F=$P/repos/ScenarioNet/scenarionet/converter/nuplan/utils.py
nice -n 19 ionice -c2 -n7 sha256sum "$F"; stat -c '%s %y' "$F"
ls -1 $P/repos
for r in $P/repos/*/; do
  echo "-- $r"; ( cd "$r" && GIT_OPTIONAL_LOCKS=0 nice -n 19 ionice -c2 -n7 git --no-optional-locks log -1 --format='%H %cI' 2>&1 | head -2 )
done
echo "== python-side probe"
GIT_OPTIONAL_LOCKS=0 nice -n 19 ionice -c2 -n7 /usr/bin/python3 - <<'PY'
import json, os, hashlib
P='/mnt/disk1/thsxw/unitraj_av2_v1'
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(1<<20),b''): h.update(b)
    return h.hexdigest()
def brief(x, depth=0):
    if isinstance(x, dict):
        return {k: brief(v, depth+1) for k, v in x.items()} if depth < 3 else '<dict %d>' % len(x)
    if isinstance(x, list):
        return x if len(x) <= 6 and depth < 3 else '<list %d>' % len(x)
    return x
rt = P + '/code/task_CL106_repack_rest_s01/roots_table.json'
print('ROOTS_TABLE', sha(rt))
table = json.load(open(rt))
roots = table['roots'] if isinstance(table, dict) and 'roots' in table else table
for r in roots:
    d = r['h5_dir']
    wi = os.path.join(d, 'writer_identity.json')
    out = {'root_id': r['root_id'], 'h5_dir': d, 'artifact_sha256': r.get('artifact_sha256')}
    try:
        out['writer_identity'] = json.load(open(wi)); out['writer_identity_sha256'] = sha(wi)
    except Exception as e:
        out['writer_identity_error'] = repr(e)
    print('ROOT', json.dumps(out, sort_keys=True))
cb = [P + '/runtime/task_D_train_s02_continuation_v0_27/train-s02-batch-%04d/scenes/index/conversion_binding.json' % i for i in range(2, 6)]
cb += [P + '/runtime/task_D_batch6_recovery_v0_5_attempt1/train-s02-batch-%04d/scenes/index/conversion_binding.json' % i for i in range(6, 21)]
for p in cb:
    try:
        print('CB', p, sha(p), json.dumps(brief(json.load(open(p))), sort_keys=True)[:3000])
    except Exception as e:
        print('CB', p, 'ERR', repr(e))
for p in (P + '/data/scenarionet/train-s02-batch-0001/production_manifest.json',
          P + '/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/production_manifest.json'):
    try:
        print('PM', p, sha(p), json.dumps(brief(json.load(open(p))), sort_keys=True)[:3000])
    except Exception as e:
        print('PM', p, 'ERR', repr(e))
PY
echo "== end $(date -Is)"
