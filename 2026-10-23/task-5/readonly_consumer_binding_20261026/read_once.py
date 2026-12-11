"""Single SSH read; local evidence only. Never retry or import collected code."""
import base64
import datetime
import hashlib
import json
from pathlib import Path
import subprocess
import time

HERE=Path(__file__).resolve().parent
CANDIDATE=HERE.parent/'task_D_order_compare_kernel_candidate_v0_2'
SSH=[r'C:\Windows\System32\OpenSSH\ssh.exe','-i',r'C:\Users\12254\.ssh\id_ed25519',
     '-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
     '-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts',
     '-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
REMOTE='/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -I -S -'
FP='SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc'

def sha(data): return hashlib.sha256(data).hexdigest()
def put(name,value):
    p=HERE/name;p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f: f.write(value if isinstance(value,bytes) else (json.dumps(value,ensure_ascii=False,indent=2)+'\n').encode())

def main():
    put('START.json',{'local_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
         'time_ns':time.time_ns(),'authorized_scope':'one read-only installed source/metadata retrieval',
         'approval_message':'Sentinel_03ef5023514081918b10a73d82197b95',
         'vpn_and_review_message':'Sentinel_347c4247c31481918e06ea73e4c8e6e0',
         'V1_V8_executed':False,'scientific_execution_authorized':False})
    keygen=r'C:\Windows\System32\OpenSSH\ssh-keygen.exe'
    found=subprocess.run([keygen,'-F','10.4.42.243','-f',r'C:\Users\12254\.ssh\known_hosts'],capture_output=True,timeout=5)
    fingerprint=subprocess.run([keygen,'-l','-f','-'],input=found.stdout,capture_output=True,timeout=5)
    put('HOST_FINGERPRINT.json',{'lookup_exit':found.returncode,'fingerprint_exit':fingerprint.returncode,
        'stdout':fingerprint.stdout.decode(),'stderr':fingerprint.stderr.decode(),'expected':FP})
    if found.returncode or fingerprint.returncode or FP not in fingerprint.stdout.decode(): raise RuntimeError('host fingerprint mismatch')
    plan_raw=(CANDIDATE/'comparison/plan.json').read_bytes()
    if sha(plan_raw)!='c9247777267e35152667be13237d31ed1959e697e28197e18902ce22150c5cfe':raise RuntimeError('comparison plan SHA')
    plan=json.loads(plan_raw); prefix=plan['unitraj_root']+'/'
    expected={r['path'][len(prefix):]:r['sha256'] for r in plan['external_sources'] if r['path'].startswith(prefix)}
    source=(HERE/'collect_remote.py').read_text(encoding='utf-8')
    payload=('EXPECTED_JSON='+repr(json.dumps(expected))+'\n'+source).encode()
    compile(payload,'<readonly-source-stdin>','exec')
    put('INPUT_BINDINGS.json',{'plan_sha256':sha(plan_raw),'source_root':plan['unitraj_root'],
        'expected':expected,'stdin_sha256':sha(payload),'collector_sha256':sha((HERE/'collect_remote.py').read_bytes()),
        'ssh_argv':SSH+[REMOTE]})
    started=time.time_ns()
    # No retry; timeout reports uncertainty and does not signal remote processes.
    child=subprocess.Popen(SSH+[REMOTE],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    put('SSH_STARTED.json',{'pid':child.pid,'started_ns':started})
    try: out,err=child.communicate(payload,timeout=120)
    except subprocess.TimeoutExpired as exc:
        put('TIMEOUT.json',{'pid':child.pid,'time_ns':time.time_ns(),'state':'UNKNOWN','signals_sent':[]})
        raise
    put('stdout.raw',out);put('stderr.raw',err)
    put('SSH_EXIT.json',{'exit_code':child.returncode,'started_ns':started,'finished_ns':time.time_ns(),
        'stdout_bytes':len(out),'stderr_bytes':len(err),'stdout_sha256':sha(out),'stderr_sha256':sha(err)})
    if len(out)>4*1024**2: raise RuntimeError('readback wire bound')
    data=json.loads(out)
    for row in data['files']:
        rel=Path(row['local_name'])
        if rel.is_absolute() or '..' in rel.parts:raise RuntimeError('invalid receipt path')
        raw=base64.b64decode(row.pop('data_b64'),validate=True)
        if len(raw)!=row['bytes'] or sha(raw)!=row['sha256']:raise RuntimeError('readback hash mismatch')
        put('originals/'+rel.as_posix(),raw)
    put('READBACK.json',data)
    manifest={p.relative_to(HERE).as_posix():sha(p.read_bytes()) for p in sorted(HERE.rglob('*')) if p.is_file()}
    put('FILES.json',manifest)
    print(json.dumps({'status':data['status'],'ssh_exit':child.returncode,'files':len(data['files']),
        'source_files':data['source_file_count'],'bytes':data['total_file_bytes'],'error':data.get('error')}))
    return child.returncode

if __name__=='__main__':raise SystemExit(main())
