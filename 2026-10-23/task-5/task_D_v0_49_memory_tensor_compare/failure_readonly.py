"""Exact failed import source and current test residuals; no import of h5py."""
import base64,json,subprocess,time
from pathlib import Path
from deploy_once import SSH
HERE=Path(__file__).resolve().parent
REMOTE=r'''
import base64,hashlib,json,subprocess,time
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True).stdout
root=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d49_mem_a1')
path=Path('/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/platform.py')
raw=path.read_bytes();lines=raw.decode().splitlines()
rows=[]
for p in [root,*sorted(root.rglob('*'))]:
 st=p.lstat()
 rows.append({'path':str(p.relative_to(root)),'size':st.st_size,'allocated_bytes':st.st_blocks*512,'mode':st.st_mode,'mtime_ns':st.st_mtime_ns})
procs={}
for pid in (2322945,2322946,2322947):
 p=Path('/proc')/str(pid)/'stat';procs[str(pid)]=p.read_text() if p.exists() else None
print(json.dumps({'server_ns':time.time_ns(),'nvidia_smi':gpu,'platform':{'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),
 'source_base64':base64.b64encode(raw).decode(),'relevant_lines':[{'line':i+1,'text':v} for i,v in enumerate(lines) if 725<=i+1<=765]},
 'test_tree':rows,'allocated_total':sum(r['allocated_bytes'] for r in rows),'process_stat':procs,'remote_mutations':False}))
'''
cp=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -'],input=REMOTE.encode(),capture_output=True,timeout=90)
(HERE/'FAILURE_READONLY.stderr').write_bytes(cp.stderr)
if cp.returncode:print(cp.stderr.decode());raise SystemExit(cp.returncode)
r=json.loads(cp.stdout);source=base64.b64decode(r['platform'].pop('source_base64'))
(HERE/'platform.py.source').write_bytes(source)
(HERE/'FAILURE_READONLY.json').write_text(json.dumps(r,indent=2))
print(json.dumps({'allocated_total':r['allocated_total'],'processes':r['process_stat'],'platform':r['platform']}))
