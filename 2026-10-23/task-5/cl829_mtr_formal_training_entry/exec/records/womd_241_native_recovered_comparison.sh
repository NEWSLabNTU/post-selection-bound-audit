set -euo pipefail
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
cd -- "$root"
/usr/bin/timeout 180s /usr/bin/env -i PATH=/usr/local/cuda-12.8/bin:/usr/bin:/bin HOME="$root/home" TMPDIR="$root/tmp" XDG_CACHE_HOME="$root/cache" XDG_CONFIG_HOME="$root/cache" XDG_DATA_HOME="$root/cache" MPLCONFIGDIR="$root/cache" CUDA_VISIBLE_DEVICES= PYTHONPATH="$root/archive_entry_r2" OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 /home/thsxw/cl870_mtr_5090_short/venv/bin/python -B - <<'CL829_S5'
import json
from pathlib import Path

import torch

from compare_acceptance import file_ids, first_different, last_checkpoint, ordered_log, prefixed_state, state_distance

base = Path.cwd()
a, b, recovered = (base / name for name in ('native_a', 'native_b', 'native_b_recovery'))

def compare_log(name):
    left = ordered_log(a, name, 1)
    before = ordered_log(b, name, 1)
    after = ordered_log(recovered, name, 1)
    assert [row['epoch'] for row in left] == [1] * 8 + [2] * 8
    assert [row['epoch'] for row in before] == [1] * 8
    assert [row['epoch'] for row in after] == [2] * 8
    return first_different(left, before + after)

initial_a, initial_b = [torch.load(file_ids(run, 'initial_model_state.pt'), map_location='cpu', weights_only=True) for run in (a, b)]
sample_manifest_a = file_ids(a, 'sample_manifest.jsonl').read_bytes()
comparison = {
    'initial_model_equal': prefixed_state(initial_a) == prefixed_state(initial_b),
    'sample_manifest_equal': all(file_ids(run, 'sample_manifest.jsonl').read_bytes() == sample_manifest_a for run in (b, recovered)),
    'first_different_step_row': compare_log('step_log_rank0.jsonl'),
    'first_different_exposure_row': compare_log('exposure_rank0.jsonl'),
    'microbatches': [16, 16],
    'comparison_epoch': 2,
    'native_b_checkpoints': ['original_epoch_1', 'registered_recovery_epoch_2'],
}
assert comparison['initial_model_equal'] and comparison['sample_manifest_equal']
assert comparison['first_different_exposure_row'] is None
del initial_a, initial_b
names = json.loads(file_ids(a, 'parameter_names.json').read_bytes())
comparison.update(state_distance(last_checkpoint(a, 2)['state_dict'], last_checkpoint(recovered, 2)['state_dict'], names))
print('CL829_NATIVE_S5', json.dumps(comparison, sort_keys=True))
CL829_S5
