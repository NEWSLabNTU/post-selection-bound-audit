"""Dispatch sealed experiment only after successful immutable staging gates."""
from pathlib import Path
import json,time,subprocess,sys
r=Path('/root/autodl-tmp/wf_risk_cd_gpu_v3');deadline=time.monotonic()+10800
while time.monotonic()<deadline:
 p=r/'transfer_complete.json'
 if p.exists():
  data=json.loads(p.read_text());assert data['passed'];break
 time.sleep(10)
else:raise TimeoutError('Staging did not finish; no gain queries dispatched')
assert json.loads((r/'teacher_manifest.json').read_text())['passed'] and json.loads((r/'C_GATE.json').read_text())['passed']
with open(r/'run.log','a') as log:subprocess.run([sys.executable,str(r/'run.py')],stdout=log,stderr=subprocess.STDOUT,check=True)
