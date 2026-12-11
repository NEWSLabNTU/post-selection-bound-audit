python3 -B - <<'PY'
from pathlib import Path
import json,base64,hashlib
r=Path('/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/runtime/cache_compare_v1_attempt2')
names=['comparison.json','run_receipt.json','old.log','cached.log']
for k in ['old_output','cached_output']:
 names.extend(k+'/'+n for n in ['predictions.sqlite','rehearsal.json','receipt.json','input_trace.json','timing.json'])
print(json.dumps({n:{'sha256':hashlib.sha256((r/n).read_bytes()).hexdigest(),'base64':base64.b64encode((r/n).read_bytes()).decode()} for n in names}))
PY
