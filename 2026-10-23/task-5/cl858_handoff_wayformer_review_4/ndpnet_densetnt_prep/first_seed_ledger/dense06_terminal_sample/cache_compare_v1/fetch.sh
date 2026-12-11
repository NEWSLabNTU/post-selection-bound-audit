python3 -B - <<'PY'
from pathlib import Path
import json,base64,hashlib,subprocess
w=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203')
paths=['entry/predict_ledger_133.py','entry/shared_actions.py','entry/registered_pool.py','entry/scenario_descriptor_set.pb','sources/densetnt/formal/scenario_to_m2i.py']
print(json.dumps({s:{'sha256':hashlib.sha256((w/s).read_bytes()).hexdigest(),'base64':base64.b64encode((w/s).read_bytes()).decode()} for s in paths}))
print(subprocess.check_output(['nvidia-smi','--query-gpu=uuid,memory.free,memory.total,utilization.gpu','--format=csv,noheader'],text=True))
print(subprocess.check_output(['nvidia-smi','--query-compute-apps=pid,used_memory','--format=csv,noheader'],text=True))
PY
