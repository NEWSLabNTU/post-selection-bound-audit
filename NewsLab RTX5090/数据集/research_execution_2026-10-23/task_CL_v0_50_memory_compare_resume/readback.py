"""One bounded read-only SSH snapshot; persist existing evidence locally."""
import base64,json,subprocess,sys,time
from pathlib import Path
from deploy_once import SSH
HERE=Path(__file__).resolve().parent
REMOTE=r'''
import base64,hashlib,json,subprocess,time
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True).stdout
root=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/cl50_mem_a1')
names=['PREFLIGHT.json','config.json','service.json','CODE_COMMIT.json','LAUNCH.json','COMPATIBILITY_PASS.json','FINAL.json','SERVICE_NORMAL_STOP_REQUEST.json','SERVICE_STOP.json','controller.stdout','controller.stderr','service.stderr']
for phase in ('compatibility','comparison'):
 names += [phase+'/'+f for f in ('tokens.json','launch.json','wait.json','TIMEOUT.json','worker.stdout','worker.stderr','PHASE_RESULT.json','reports/checks.json','reports/result.json','reports/events.jsonl','reports/native.log')]
files={}
for name in names:
 p=root/name
 if not p.exists():continue
 st=p.stat()
 if st.st_size>16*1024**2:raise RuntimeError('bounded readback file too large '+name)
 b=p.read_bytes();files[name]={'base64':base64.b64encode(b).decode(),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'mtime_ns':st.st_mtime_ns}
procs={}
launch=json.loads((root/'LAUNCH.json').read_text())
for role in ('controller','service'):
 pid=launch[role]['pid'];p=Path('/proc')/str(pid)/'stat'
 procs[role]={'pid':pid,'expected_start_ticks':launch[role]['start_ticks'],'stat':p.read_text() if p.exists() else None}
print(json.dumps({'server_ns':time.time_ns(),'nvidia_smi':gpu,'files':files,'process_stat':procs}))
'''
def main():
    local=HERE/('readback_'+time.strftime('%Y%m%d_%H%M%S'));local.mkdir()
    cp=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -'],input=REMOTE.encode(),capture_output=True,timeout=90)
    (local/'SSH.stderr').write_bytes(cp.stderr)
    if cp.returncode:
        (local/'RAW.stdout').write_bytes(cp.stdout);print(cp.stderr.decode());raise SystemExit(cp.returncode)
    data=json.loads(cp.stdout);records=data.pop('files')
    for name,row in records.items():
        path=local/name;path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(base64.b64decode(row.pop('base64')))
    (local/'SNAPSHOT.json').write_text(json.dumps({**data,'files':records,'local_ns':time.time_ns()},indent=2))
    final=local/'FINAL.json'
    if final.exists():
        result=json.loads(final.read_text());print(json.dumps({'local':str(local),'status':result['status'],'error':result.get('error'),'ledger_unsettled':[r for r in result['ledger_final']['reservations'] if r['state'] in ('ACTIVE','HELD')]}))
    else:print(json.dumps({'local':str(local),'files':list(records),'processes':data['process_stat']}))
if __name__=='__main__':main()
