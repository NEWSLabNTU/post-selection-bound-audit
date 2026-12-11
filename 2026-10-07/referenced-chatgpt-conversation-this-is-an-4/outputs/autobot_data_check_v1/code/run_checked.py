import os,sys,subprocess,json,time
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');name=sys.argv[1];args=sys.argv[2:]
env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='20261013',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',CUBLAS_WORKSPACE_CONFIG=':4096:8',WANDB_MODE='disabled')
with (N/'logs'/f'{name}.log').open('wb') as f:
 p=subprocess.Popen(['nice','-n','19','/root/miniconda3/envs/autobot_v1/bin/python','-B',*args],cwd=N,env=env,stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT)
 with (N/'logs/pids.jsonl').open('a') as pf:pf.write(json.dumps(dict(name=name,pid=p.pid,start=time.time(),command=args))+'\n')
 rc=p.wait()
(N/'logs'/f'{name}_EXIT.json').write_text(json.dumps(dict(pid=p.pid,returncode=rc,end=time.time())))
print('EXIT',name,rc,flush=True);sys.exit(rc if rc>=0 else 128-rc)
