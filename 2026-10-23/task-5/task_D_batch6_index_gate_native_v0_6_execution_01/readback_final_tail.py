"""Collect existing checker stderr and post-exit physical allocation, read-only."""
import base64,hashlib,json,subprocess,time
from pathlib import Path
from readback_once import SSH,ROOT
H=Path(__file__).resolve().parent
body=r'''
import base64,hashlib,json,subprocess,time
from pathlib import Path
r=Path(__ROOT__)
gpu=subprocess.run(['nvidia-smi'],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=30)
p=r/'autobot_sample/checker.stderr';b=p.read_bytes()
paths=[r,*r.rglob('*')]
print(json.dumps({'server_ns':time.time_ns(),'nvidia_exit_code':gpu.returncode,'nvidia_stdout':gpu.stdout,'nvidia_stderr':gpu.stderr,'checker_stderr':{'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'base64':base64.b64encode(b).decode()},'post_exit_allocated_bytes':sum(p.lstat().st_blocks*512 for p in paths),'physical_measurement_entries':len(paths),'root':str(r)}))
'''
out=H/'final_tail'
if out.exists():raise RuntimeError('output exists')
out.mkdir();start=time.time_ns()
p=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=body.replace('__ROOT__',repr(ROOT)).encode(),stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=90)
(out/'ssh.stdout').write_bytes(p.stdout);(out/'ssh.stderr').write_bytes(p.stderr)
(out/'PROCESS.json').write_text(json.dumps({'start_local_ns':start,'finish_local_ns':time.time_ns(),'exit_code':p.returncode},indent=2))
if p.returncode:raise SystemExit(p.returncode)
d=json.loads(p.stdout);b=base64.b64decode(d['checker_stderr'].pop('base64'));assert hashlib.sha256(b).hexdigest()==d['checker_stderr']['sha256']
(out/'checker.stderr').write_bytes(b);(out/'READBACK.json').write_text(json.dumps(d,indent=2))
print(json.dumps({'post_exit_allocated_bytes':d['post_exit_allocated_bytes'],'checker_stderr_sha256':d['checker_stderr']['sha256'],'checker_stderr':b.decode(errors='replace'),'exit_code':p.returncode}))
