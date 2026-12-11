from pathlib import Path
import time,json,subprocess
r=Path('/root/autodl-tmp/wf_risk_cd_gpu_v3');deadline=time.monotonic()+21600
with (r/'GPU_OBSERVATION.jsonl').open('a') as f:
 while time.monotonic()<deadline:
  gpu=subprocess.run(['nvidia-smi','--query-gpu=name,utilization.gpu,memory.used','--format=csv,noheader'],capture_output=True,text=True).stdout.strip();processes=subprocess.run(['nvidia-smi','--query-compute-apps=pid,process_name,used_gpu_memory','--format=csv,noheader'],capture_output=True,text=True).stdout.strip();f.write(json.dumps(dict(UTC=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),GPU=gpu,compute_processes=processes))+'\n');f.flush()
  if (r/'results/complete.json').exists():break
  time.sleep(1)
