"""Prepare remote-only compute environment, verify caches, then execute protocol."""
from pathlib import Path
import subprocess,sys,time
root=Path(__file__).absolute().parent
subprocess.run([sys.executable,'-u',str(root/'cpu_environment.py')],check=True)
subprocess.run([sys.executable,'-u',str(root/'download_environment.py')],check=True)
subprocess.run([sys.executable,'-u',str(root/'hydrate.py')],check=True)
(root/'results').mkdir(exist_ok=True)
with (root/'results/gpu_usage.csv').open('w') as log:
    monitor=subprocess.Popen(['nvidia-smi','--query-gpu=timestamp,utilization.gpu,memory.used,power.draw','--format=csv','-l','5'],stdout=log)
    try:subprocess.run([sys.executable,'-u',str(root/'orchestrate.py')],check=True)
    finally:monitor.terminate();monitor.wait()
print('REMOTE_FULL_EXPERIMENT_COMPLETE',flush=True)
