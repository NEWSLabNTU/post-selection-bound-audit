"""Bounded read-only Linux compatibility preflight; no ledger mutations."""
import datetime,json,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
code=r'''
import hashlib,json,os,subprocess,time
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
out={'server_date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':gpu.stdout,'uid':os.getuid(),'euid':os.geteuid(),'processes':[]}
for pid in (1722555,1722791):
    p=Path('/proc',str(pid));r={'pid':pid,'exists':p.exists()}
    if not r['exists']:out['processes'].append(r);continue
    r['proc_owner_uid']=p.stat().st_uid
    status=(p/'status').read_text();r['uids']=[int(x) for x in next(x for x in status.splitlines() if x.startswith('Uid:')).split()[1:]]
    r['comm']=(p/'comm').read_text().strip()
    r['identity_stat']=(p/'stat').read_text()
    for field in ('cmdline','cwd','fd'):
        try:
            if field=='cmdline':r[field]={'readable':True,'bytes':len((p/field).read_bytes())}
            elif field=='cwd':os.readlink(p/field);r[field]={'readable':True}
            else:r[field]={'readable':True,'count':len(list((p/field).iterdir()))}
        except OSError as e:r[field]={'readable':False,'error':type(e).__name__,'errno':e.errno}
    out['processes'].append(r)
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1')
plan=json.loads((P/'code/task_D_continuation_v0_27/config/MACHINE_PLAN_V0_27.json').read_text())
cp=Path(plan['scheduler_config']['path']);out['production_config']={'path':str(cp),'sha256':hashlib.sha256(cp.read_bytes()).hexdigest()}
cfg=json.loads(cp.read_text());db=Path(cfg['ledger_path'])
out['service_stat']=Path('/proc/893054/stat').read_text()
out['service_cmdline']=Path('/proc/893054/cmdline').read_bytes().replace(b'\0',b' ').decode()
out['openers']={str(p):subprocess.run(['fuser',str(p)],capture_output=True,text=True).__dict__ for p in []}
out['openers']={}
for p in (db,Path(str(db)+'-wal'),Path(str(db)+'-shm'),Path(cfg['endpoint']['path'])):
    q=subprocess.run(['fuser',str(p)],capture_output=True,text=True);out['openers'][str(p)]={'exit_code':q.returncode,'stdout':q.stdout,'stderr':q.stderr}
print(json.dumps(out,sort_keys=True))
'''
args=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -']
start=datetime.datetime.now().astimezone().isoformat();p=subprocess.run(args,input=code.encode(),capture_output=True,timeout=60)
assert not (root/'PROC_PREFLIGHT_RAW.json').exists()
(root/'PROC_PREFLIGHT_RAW.json').write_bytes(p.stdout);(root/'PROC_PREFLIGHT_SSH.stderr').write_bytes(p.stderr)
(root/'PROC_PREFLIGHT_CAPTURE.json').write_text(json.dumps({'local_start':start,'local_end':datetime.datetime.now().astimezone().isoformat(),'ssh_exit':p.returncode},indent=2))
assert p.returncode==0,p.stderr.decode()
r=json.loads(p.stdout)
print(json.dumps({k:r[k] for k in ('server_date','uid','euid','processes','production_config','service_stat','openers')},indent=2))
