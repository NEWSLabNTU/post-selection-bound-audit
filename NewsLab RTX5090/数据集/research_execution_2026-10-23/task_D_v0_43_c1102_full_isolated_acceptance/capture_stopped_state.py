import json,subprocess
from pathlib import Path
SSH=['ssh','-i',r'C:\Users\12254\.ssh\id_ed25519','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o',r'UserKnownHostsFile=C:\Users\12254\.ssh\known_hosts','-o','HostKeyAlgorithms=ssh-ed25519','-o','ConnectTimeout=15','thsxw@10.4.42.243']
R=Path(__file__).resolve().parent
code=r'''
import json,subprocess,os,stat
from pathlib import Path
gpu=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True)
r=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation/d43_full_a1')
b=r/'regular/run/isolated-full151-plus1/scenes'
out={'date':subprocess.check_output(['date','--iso-8601=ns'],text=True).strip(),'nvidia_smi':gpu.stdout,'processes':{},'publication_entries':[],'production_accessed':False,'actions':'READ_ONLY_TEST_PATH_AND_OWNED_PROCESS_IDENTITIES'}
for pid in (576199,576217,576258,576270):
 p=Path('/proc',str(pid),'stat')
 try:out['processes'][str(pid)]={'stat':p.read_text()}
 except FileNotFoundError:out['processes'][str(pid)]={'state':'ABSENT'}
root=b/'recordings/000000'
if root.exists():
 for p in [root]+sorted(root.rglob('*')):
  s=p.lstat();out['publication_entries'].append({'path':p.relative_to(root).as_posix(),'mode':s.st_mode,'bytes':s.st_size,'allocated_bytes':s.st_blocks*512,'mtime_ns':s.st_mtime_ns,'ctime_ns':s.st_ctime_ns})
out['scene_file_count']=sum(1 for p in (root/'scenarios').glob('*.pkl'))
out['second_publication_root_exists']=(b/'recordings/000001').exists()
out['index_root_exists']=(b/'index').exists()
out['test_ledger_openers']=subprocess.run(['fuser',str(r/'regular/test.sqlite3'),str(r/'regular/test.sqlite3-wal'),str(r/'regular/test.sqlite3-shm'),str(r/'regular/s')],capture_output=True,text=True).__dict__
print(json.dumps(out))
'''
q=subprocess.run(SSH+['/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/bin/python -B -'],input=code.encode(),capture_output=True,timeout=60)
assert q.returncode==0,q.stderr.decode()
with (R/'STOPPED_STATE.json').open('xb') as f:f.write(q.stdout)
doc=json.loads(q.stdout);doc.pop('nvidia_smi');print(json.dumps(doc,indent=2))
