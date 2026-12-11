#!/usr/bin/env python3
import os,sys
from pathlib import Path
root=Path('/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_batch_0001_v0_7_attempt2')
logs=root/'logs'; logs.mkdir(parents=True,exist_ok=True)
pid=os.fork()
if pid: print(pid); raise SystemExit(0)
os.setsid(); pid2=os.fork()
if pid2: os._exit(0)
os.chdir(root); null=os.open('/dev/null',os.O_RDONLY); out=os.open(logs/'controller.stdout',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o644); err=os.open(logs/'controller.stderr',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o644)
os.dup2(null,0); os.dup2(out,1); os.dup2(err,2)
os.execv('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python',['python','-B',str(root/'package/code/run_first_batch.py')])
