import os,socket,json,subprocess,time
from pathlib import Path
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
N=Path('/root/autodl-tmp/autobot_train_v1');assert json.loads((N/'A1/result.json').read_text())['passed']
body='''#!/bin/bash
set -euo pipefail
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || exit 91
N=/root/autodl-tmp/autobot_train_v1
PY=/root/miniconda3/envs/autobot_v1/bin/python
export PYTHONHASHSEED=20261013 PYTHONDONTWRITEBYTECODE=1 WANDB_MODE=disabled CUDA_VISIBLE_DEVICES= CUBLAS_WORKSPACE_CONFIG=:4096:8 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
run(){
 name=$1; shift
 nice -n 19 "$PY" -B "$N/code/expected_order.py" "$name" "$@" > "$N/logs/order_${name}.log" 2>&1 &
 child=$!
 printf '%s,%s,%s\n' "$child" "$(date -u +%FT%TZ)" "$name" >> "$N/logs/child_pids.csv"
 if wait "$child"; then printf '%s PASS\n' "$name" >> "$N/logs/A4_status.txt"; else rc=$?; printf '%s FAIL %s\n' "$name" "$rc" >> "$N/logs/A4_status.txt"; exit "$rc"; fi
}
run autobot autobot none
run gate_lr1e-3 gate 0.001
run gate_lr3e-4 gate 0.0003
run noagent_lr1e-3 noagent 0.001
run noagent_lr3e-4 noagent 0.0003
date -u +%FT%TZ > "$N/A4/COMPLETE.txt"
'''
(N/'code/run_A4.sh').write_text(body)
env=os.environ.copy()
with (N/'logs/A4_driver.log').open('wb') as f:p=subprocess.Popen(['nohup','bash',str(N/'code/run_A4.sh')],cwd=N,stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,start_new_session=True,env=env)
(N/'logs/pids.jsonl').open('a').write(json.dumps(dict(name='A4_driver',pid=p.pid,time=time.time()))+'\n');print('A4_DRIVER_PID',p.pid)
with (N/'logs/materials.log').open('wb') as f:q=subprocess.Popen(['nohup','nice','-n','19','/root/miniconda3/envs/autobot_v1/bin/python','-B',str(N/'code/materials.py')],cwd=N,stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,start_new_session=True,env=env)
(N/'logs/pids.jsonl').open('a').write(json.dumps(dict(name='materials_driver',pid=q.pid,time=time.time()))+'\n');print('MATERIALS_PID',q.pid)
