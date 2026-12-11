import os,sys,subprocess,json,time
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');env=os.environ.copy();env.update(PYTHONDONTWRITEBYTECODE='1',PYTHONHASHSEED='20261013',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',CUBLAS_WORKSPACE_CONFIG=':4096:8',WANDB_MODE='disabled')
name=sys.argv[1];cmd=['nice','-n','19','/root/miniconda3/envs/autobot_v1/bin/python','-B',*sys.argv[2:]]
with (N/'logs'/f'{name}.log').open('wb') as log:
 p=subprocess.Popen(cmd,env=env,cwd=N,stdin=subprocess.DEVNULL,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
with (N/'logs/pids.jsonl').open('a') as f:f.write(json.dumps(dict(pid=p.pid,name=name,time=time.time(),command=cmd))+'\n')
print(json.dumps(dict(pid=p.pid,name=name)))
