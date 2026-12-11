from pathlib import Path
import time,sys,subprocess
r=Path('/root/autodl-tmp/wf_risk_cd_gpu_v3');deadline=time.monotonic()+21600
while time.monotonic()<deadline:
 if (r/'results/complete.json').exists():break
 time.sleep(10)
else:raise TimeoutError('Acquisition not complete; final audit not dispatched')
subprocess.run([sys.executable,str(r/'final_audit.py')],check=True)
subprocess.run([sys.executable,str(r/'packet.py')],check=True)
