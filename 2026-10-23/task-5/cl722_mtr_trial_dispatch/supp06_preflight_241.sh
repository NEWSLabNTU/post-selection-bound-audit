set -euo pipefail
nvidia-smi -L
date -Ins
df -B1 --output=source,size,avail,target /home /mnt/evo
printf 'SUPP06_NEW_ROOT_241 %s\n' /home/thsxw/cl722_supp06_20261129
test ! -e /home/thsxw/cl722_supp06_20261129
printf 'SUPP06_SHELL_PYTHONHASHSEED %s\n' "${PYTHONHASHSEED-unset}"
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 ionice -c3 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B - <<'PY'
import collections, hashlib, json
from pathlib import Path

def read_jsonl(path):
    raw = path.read_bytes()
    return hashlib.sha256(raw).hexdigest(), [json.loads(line) for line in raw.splitlines()]

root = Path('/mnt/evo/thsxw/womd_train')
sha, rows = read_jsonl(root / 'cl211_logs/full_sample_identity_manifest.jsonl')
assert sha == '9ca2b31fb50cef415458f31f64dadc41100e7bc60faa5fb2fe25585d7232415c'
shards = collections.Counter(row['root_id'].removeprefix('training-') for row in rows)
assert len(shards) == 100 and sum(shards.values()) == 486484
for shard, count in sorted(shards.items()):
    assert len(shard) == 5 and shard.isdecimal()
    folder = root / 'converted_v2' / shard
    sources = ('conversion_stats.json', 'dataset_mapping.pkl', 'dataset_summary.pkl', 'raw_identity.jsonl')
    visible = [name for name in sources if (folder / name).is_file()]
    doc = json.loads((folder / 'conversion_stats.json').read_bytes()) if 'conversion_stats.json' in visible else {}
    print('SUPP06_WOMD_TRAIN_SOURCE', json.dumps({'shard': shard, 'identity_rows': count, 'converted': doc.get('converted'),
          'conversion_failures': doc.get('failures'), 'conversion_stop': doc.get('stop'), 'metadata_present': visible}, sort_keys=True), flush=True)

window = Path('/mnt/evo/thsxw/womd_eval/formal_v1/cache/WINDOWS.jsonl')
sha, rows = read_jsonl(window)
window_keys = {row['window_id'] for row in rows}
print('SUPP06_WOMD_EVAL_METADATA', json.dumps({'manifest': str(window), 'sha256': sha, 'rows': len(rows),
      'unique_windows': len(window_keys), 'same_as_scenario_id': all(row['window_id'] == row['scenario_id'] for row in rows),
      'input_log_present': (window.parent.parent / 'INPUT_PROCESS_ACCESS.jsonl').is_file()}, sort_keys=True), flush=True)
PY
date -Ins
