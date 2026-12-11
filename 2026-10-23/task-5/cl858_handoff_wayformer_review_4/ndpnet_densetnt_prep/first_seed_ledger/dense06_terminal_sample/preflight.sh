set -eu
date -Is
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
nvidia-smi --query-gpu=uuid,name,memory.used,memory.total,utilization.gpu --format=csv,noheader
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv,noheader
python3 -B - <<'PY'
import hashlib,json
from pathlib import Path
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
for rel,h in [('entry/predict_ledger_133.py','68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109'),('entry/shared_actions.py','36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a'),('native_v1/windows.jsonl','7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90')]:
 assert hashlib.sha256((w/rel).read_bytes()).hexdigest()==h; print('HASH_PASS',rel,h)
r=next(json.loads(x) for x in (w/'native_v1/windows.jsonl').read_text().splitlines() if json.loads(x)['outside'] and len(json.loads(x)['roster'])>2)
assert r['window_id']=='637f20cafde22ff8' and r['sdc_id']==2406 and r['roster'][1]==1584 and r['outside'][0]==1691
print('WINDOW',json.dumps(r))
assert not (w/'sample_densetnt_20261006_terminal').exists()
print('FRESH_OUTPUT')
PY
