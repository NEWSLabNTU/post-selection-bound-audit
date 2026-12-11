#!/bin/bash
# Item 4(2)(4): prepare inputs and regenerate the cross-machine samples on 48329 with the parameterised production script.
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || { echo WRONG_HOST; exit 97; }
set -e
P=/root/autodl-tmp/autobot_prep_v1; I=$P/item4; IN=$I/in; PY=/root/miniconda3/envs/autobot_v1/bin/python; export PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled CUDA_VISIBLE_DEVICES=""
mkdir -p $IN/manifests $IN/source $I/tmp; test ! -e $I/regen
cp -p $P/item1/env52950/config_used.yaml $IN/source/config_used.yaml; cp -p $I/prod_manifests/id_lists.json $IN/source/id_lists.json; cp -p $I/prod_manifests/FILES.json $IN/manifests/FILES.json
# maps: a private COPY (not a link). The devkit writes lock files and raster caches (.maplocks/, *.npy.npz) next to the maps at run time; nothing may be written into the existing map directory.
[ -L $IN/raw/maps ] && rm $IN/raw/maps
[ -e $IN/raw/maps ] || cp -a /root/autodl-tmp/wf_risk_cd_gpu_v3/inputs/maps $IN/raw/maps
$PY -B - <<'EOF'
import json, hashlib
from pathlib import Path
I = Path('/root/autodl-tmp/autobot_prep_v1/item4'); IN = I / 'in'; M = I / 'prod_manifests'
S = json.loads((I / 'crossmachine_samples.json').read_text())['samples']; files = json.loads((M / 'FILES.json').read_text())['files']
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(8 << 20), b''): h.update(b)
    return h.hexdigest()
rec = {Path(f['relative_path']).name: f['sha256'] for f in files}; rr = json.loads((M / 'RAW_RECEIPTS.json').read_text()); rec52 = {Path(f['relative_path']).name: f['sha256'] for f in rr['files']}
out = dict(dbs=[], maps=[])
for db in sorted({s['db'] for s in S}):
    got = sha(IN / 'raw/nuplan-v1.1/mini' / db); out['dbs'].append(dict(db=db, sha256=got, equals_52950_receipt=got == rec52[db], equals_local_manifest=got == rec[db])); assert got == rec52[db] == rec[db], db
for f in files:
    if f['kind'] == 'map':
        p = IN / 'raw' / f['relative_path']; got = sha(p) if p.exists() else None; out['maps'].append(dict(path=f['relative_path'], exists=p.exists(), equals_manifest=got == f['sha256']))
static = [m for m in out['maps'] if m['path'].endswith(('.gpkg', '.json'))]; out['maps_runtime_generated_absent_before_run'] = [m['path'] for m in out['maps'] if not m['exists']]
assert len(static) == 5 and all(m['equals_manifest'] for m in static), 'map source files (4 gpkg + version json) on 48329 differ from the production manifest'
assert all(m['exists'] is False or m['equals_manifest'] for m in out['maps'])
for name, role in [('TRAIN_CANDIDATES.json', 'train'), ('VALIDATION_WINDOWS.json', 'validation')]:
    src = json.loads((M / name).read_text()); toks = {s['anchor_token'] for s in S if s['role'] == role}; rows = [w for w in src['windows'] if w['anchor_token'] in toks]; assert len(rows) == len(toks)
    d = {k: v for k, v in src.items() if k != 'windows'}; d['windows'] = rows; (IN / 'manifests' / name).write_text(json.dumps(d)); out[name] = dict(rows=len(rows), note='production manifest reduced to the sample rows (rows copied unchanged)')
(I / 'regen_inputs_check.json').write_text(json.dumps(out, indent=1)); print(json.dumps(out)[:900])
EOF
# same process environment as the production launcher (server_bootstrap.py:99): fixed hash seed, single thread
export AUTOBOT_PREP_INPUT_ROOT=$IN AUTOBOT_PREP_OUTPUT_ROOT=$I/regen AUTOBOT_PREP_TMP_DIR=$I/tmp PYTHONHASHSEED=20261013 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
$PY -B -c "
import json;S=json.load(open('$I/crossmachine_samples.json'))['samples']
print('\n'.join(sorted({s['role']+' '+s['vehicle_day'] for s in S})))" > $I/regen_units.txt
while read role day; do
  for mode in $role cache$role; do
    t0=$(date +%s.%N); nice -n 19 $PY -B $P/item1/prepare_mini_param.py $mode "$day" > $I/regen_${mode}_$(echo $day | tr -d '.|').log 2>&1 &
    pid=$!; echo "$pid,$(date -u +%FT%TZ),$(hostname),item4 regen $mode $day" >> $P/logs/pids.csv; wait $pid; echo "$mode $day rc=$? seconds=$(echo "$(date +%s.%N) - $t0" | bc)"
  done
done < $I/regen_units.txt
find $I/regen -type f | sort | head -40
