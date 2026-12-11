"""Read only bounded experiment evidence; save raw response locally."""
import datetime,hashlib,json,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parent
remote=r'''
import hashlib,json,os,subprocess,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d37_obs_a1')
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
paths=[P/n for n in ('controller.launch.json','controller.stdout','controller.stderr')]
for directory in ('reports','observer'):
    paths.extend(p for p in (P/directory).rglob('*') if p.is_file())
for name in ('config.json','plan.json','approval.json','scheduler.launch.json','scheduler.exit.json','scheduler.stdout','scheduler.stderr','final_status.json'):
    paths.append(P/'regular'/name)
work=P/'regular/run/isolated-tiny-01'
for name in ('dispatch.launch.json','dispatch.exit.json','dispatch.result.json','dispatch.stdout','dispatch.stderr','c_dispatch_spec.json','c_execution_view.json','c_runtime_batch.json','INDEX_VALIDATION_RECORD.json'):
    paths.append(work/name)
files={}
for p in sorted(set(paths)):
    if p.is_file():
        assert p.stat().st_size<2000000
        b=p.read_bytes();files[p.relative_to(P).as_posix()]={'text':b.decode('utf-8'),'sha256':hashlib.sha256(b).hexdigest()}
r={'server_time_ns':time.time_ns(),'server_date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':gpu.stdout,'files':files}
for kind,name in [('controller','controller.launch.json'),('scheduler','regular/scheduler.launch.json')]:
    if (P/name).exists():
        x=json.loads((P/name).read_text());s=Path('/proc',str(x['pid']),'stat')
        r[kind]={'expected':x,'stat':s.read_text() if s.exists() else None}
print(json.dumps(r,sort_keys=True))
'''
outdir=root/(sys.argv[1] if len(sys.argv)>1 else 'server_evidence');outdir.mkdir(exist_ok=False)
args=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243','/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -']
start=datetime.datetime.now().astimezone().isoformat()
p=subprocess.run(args,input=remote.encode(),capture_output=True,timeout=60)
(outdir/'RAW.json').write_bytes(p.stdout);(outdir/'SSH.stderr').write_bytes(p.stderr)
assert p.returncode==0,p.stderr.decode()
r=json.loads(p.stdout)
for rel,v in r['files'].items():
    target=outdir/'files'/rel;target.parent.mkdir(parents=True,exist_ok=True)
    data=v['text'].encode();assert hashlib.sha256(data).hexdigest()==v['sha256'];target.write_bytes(data)
(outdir/'CAPTURE.json').write_text(json.dumps({'local_start':start,'local_end':datetime.datetime.now().astimezone().isoformat(),'server_date':r['server_date'],'file_count':len(r['files'])},indent=2))
print(json.dumps({'server_date':r['server_date'],'file_count':len(r['files']), 'controller_stat':r['controller']['stat'], 'scheduler_stat':r.get('scheduler',{}).get('stat'), 'controller_stderr':r['files'].get('controller.stderr',{}).get('text'), 'final':json.loads(r['files']['reports/FINAL.json']['text']) if 'reports/FINAL.json' in r['files'] else None},indent=2))
