#!/usr/bin/env bash
set -euo pipefail
umask 077
root=/mnt/evo/thsxw/womd_eval/formal_v1
cd "$root"
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
export MPLCONFIGDIR="$root/mplconfig" XDG_CACHE_HOME="$root/xdg_cache" TMPDIR="$root/tmp"
stage=conversion
trap 'rc=$?; if ((rc)); then (set -o noclobber; printf "exit=%s time=%s\n" "$rc" "$(date -Is)" > "STOP_${stage}"); printf "\n%s STOP %s rc=%s\n" "$(date -Is)" "$stage" "$rc" >> RUN_STATE.md; fi' EXIT

nvidia-smi
sha256sum --check --strict STAGE_A_SCRIPTS.sha256
mkdir "$MPLCONFIGDIR" "$XDG_CACHE_HOME" "$TMPDIR"
conversion_python=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python
native_python=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
nice -n 19 "$conversion_python" -B - <<'PY'
import json
import shutil
import time
from pathlib import Path

import convert_shards_cl250 as converter

started = time.monotonic()
converter.tf.config.set_visible_devices([], 'GPU')
assert not converter.tf.config.list_physical_devices('GPU')
sizes = {n: (converter.RAW / f'validation.tfrecord-{n:05d}-of-00150').stat().st_size
         for n in converter.SHARDS}
results = []
for n in converter.SHARDS:
    # CL196 measured 4.09 GB output for 5.28 GB of raw data.
    estimate = 2 * sizes[n] + 100_000_000
    assert shutil.disk_usage('/mnt/evo').free - estimate >= 70_000_000_000, 'disk floor before shard'
    results.append(converter.convert_shard(n))
    assert shutil.disk_usage('/mnt/evo').free >= 70_000_000_000, 'disk floor after shard'

summary = dict(shards=len(results), elapsed_seconds=time.monotonic()-started,
               **{k: sum(row[k] for row in results)
                  for k in ('raw_bytes', 'scenarios', 'converted', 'failures', 'output_bytes')})
with Path('CONVERSION_SUMMARY.json').open('x') as f:
    json.dump(summary, f, indent=2)
with Path('DONE_conversion').open('x') as f:
    f.write(converter.sha(Path('CONVERSION_SUMMARY.json'))+'  CONVERSION_SUMMARY.json\n')
PY
printf '\n%s DONE conversion\n' "$(date -Is)" >> RUN_STATE.md

stage=windows
nvidia-smi
test "$(df -B1 --output=avail /mnt/evo | tail -1)" -ge 71000000000
nice -n 19 "$native_python" -B window_candidates_cl250.py
nice -n 19 "$native_python" -B verify_native_tensors_cl250.py
python3 -B - <<'PY'
import json
from pathlib import Path

identity_keys = set('scenario_id sdc_id sdc_type timestamps track_ids track_id_counts '
                    'sdc_current_valid sdc_history_valid_count converted_file'.split())
window_keys = set('scenario_id superset_index sdc_id N context_occupancy L context outside'.split())
candidate_keys = set('track_id object_type rank current_valid current_distance '
                     'sorting_distance history_valid_frames'.split())
identities = set()
for path in sorted(Path('converted').glob('*/raw_identity.jsonl')):
    with path.open() as f:
        for line in f:
            row = json.loads(line)
            assert set(row) == identity_keys and row['scenario_id'] not in identities
            identities.add(row['scenario_id'])
assert identities
windows = set()
with Path('stage0/windows.jsonl').open() as f:
    for index, line in enumerate(f):
        row = json.loads(line)
        assert set(row) == window_keys and row['superset_index'] == index
        assert row['scenario_id'] in identities and row['scenario_id'] not in windows
        assert all(set(obj) == candidate_keys for obj in row['context'] + row['outside'])
        windows.add(row['scenario_id'])
assert len(windows) >= 200
with Path('WINDOW_SCHEMA_CHECK.json').open('x') as f:
    json.dump(dict(population='superset', raw_identity_keys=sorted(identity_keys),
                   windows_keys=sorted(window_keys), candidate_keys=sorted(candidate_keys),
                   identities=len(identities), windows=len(windows)), f, indent=2)
PY
(set -o noclobber; sha256sum CONVERSION_SUMMARY.json WINDOW_SCHEMA_CHECK.json stage0/windows.jsonl \
    stage0/crosscheck_200.json stage0/tensor_crosscheck_summary.json > DONE_windows)
printf '\n%s DONE windows and native 200-window cross-check\n' "$(date -Is)" >> RUN_STATE.md
