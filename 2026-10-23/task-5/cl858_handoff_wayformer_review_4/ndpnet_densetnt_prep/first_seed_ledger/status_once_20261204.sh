set -eu
python3 -B - <<'PY'
import datetime,json,os,re,subprocess
from pathlib import Path
print('OBSERVATION',datetime.datetime.now().astimezone().isoformat())
print(subprocess.check_output(['nvidia-smi','--query-gpu=index,uuid,memory.used,memory.total,utilization.gpu','--format=csv,noheader'],text=True))
print(subprocess.check_output(['ps','-eo','pid,ppid,etime,args'],text=True).splitlines()[0])
for line in subprocess.check_output(['ps','-eo','pid,ppid,etime,args'],text=True).splitlines():
    if any(x in line for x in ['train_seed.py','seed_worker.py','seed_control.py supervise','run_serial.sh']): print(line)
nroot=Path('/home/thsxw/ndpnet_womd_prep_20261202/formal_06_07')
droot=Path('/home/thsxw/ndpnet_densetnt_dense_linux_20261202/serial_20261006_20261007')
for p in [nroot/'supervisor.log',droot/'formal_supervisor.log']:
    print('SUPERVISOR',str(p),p.read_text()[-12000:])
for seed in (20261006,20261007):
    p=nroot/str(seed)/'gpu_memory.jsonl'
    if p.exists():
        records=[json.loads(x) for x in p.read_text().splitlines()]
        print('NDP_MEMORY',json.dumps({'seed':seed,'mtime':datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(),'records':records[-3:]}))
    p=nroot/(str(seed)+'.log')
    if p.exists():
        with p.open('rb') as f:
            f.seek(max(0,p.stat().st_size-131072));tail=f.read().decode('utf-8','replace')
        updates=re.findall(r'ADAMW_UPDATED ([^\r\n]+)',tail)
        print('NDP_LOG',json.dumps({'seed':seed,'mtime':datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(),'last_update':updates[-1:] ,'tail':tail[-1600:]}))
    p=droot/('formal_'+str(seed)+'.log')
    if p.exists():
        epochs=[]
        with p.open(errors='replace') as f:
            for line in f:
                try:r=json.loads(line)
                except ValueError:continue
                if 'epoch' in r and 'seconds' in r:epochs.append(r)
        print('DENSE_EPOCHS',json.dumps({'seed':seed,'mtime':datetime.datetime.fromtimestamp(p.stat().st_mtime).astimezone().isoformat(),'epochs':epochs}))
    p=droot/('formal_'+str(seed)+'.complete.json')
    print('DENSE_COMPLETION',seed,p.read_text() if p.exists() else 'ABSENT')
PY