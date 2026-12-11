nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES=''
nice -n 19 python3 -B - <<'PY'
import json,pathlib
root=pathlib.Path('/mnt/evo/thsxw/womd_probe/converted')
rows=[json.loads(p.read_text()) for p in sorted(root.glob('*/conversion_stats.json'))]
print('CONVERSION_PROGRESS_JSON '+json.dumps(dict(completed_shards=len(rows),scenarios=sum(r['scenarios'] for r in rows),converted=sum(r['converted'] for r in rows),failures=sum(r['failures'] for r in rows),elapsed_seconds=sum(r['elapsed_seconds'] for r in rows),scenario_pickle_bytes=sum(r['scenario_pickle_bytes'] for r in rows))))
PY
