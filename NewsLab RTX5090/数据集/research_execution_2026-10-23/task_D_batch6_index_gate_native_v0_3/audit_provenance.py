"""Read only small provenance objects in the already inventoried isolation roots."""
import json,subprocess,time
from pathlib import Path
from audit_readonly import SSH,PY,H
BODY=r'''
import hashlib,json,subprocess,time
from pathlib import Path
P=Path('/mnt/disk1/thsxw/unitraj_av2_v1/isolation')
g=subprocess.run(['nvidia-smi'],capture_output=True,text=True,check=True,timeout=30)
roots=['task_D_held_preserving_gate_recovery_v0_12_tests_attempt1','task_D_autobot_close_and_rehearsal_v0_18_20261024','task_D_missing_root_close_recovery_v0_9','task_D_v0_22_c17_20261024_1405','task_D_v0_24_binding_20261024']
out={'server_ns':time.time_ns(),'gpu':g.stdout,'files':[]}
for name in roots:
 root=P/name
 selected=set(root.glob('**/plan.json'))|set(root.glob('**/RESULT.json'))|set(root.glob('**/FINAL_RESULT.json'))|set(root.glob('**/COLD_BACKUP_MANIFEST.json'))|set(root.glob('**/BACKUP*.json'))
 for sub in ('code','tests','package/code','package/tests'):
  selected|=set((root/sub).glob('*.py'))
 for p in sorted(selected):
  if p.is_symlink() or not p.is_file() or p.stat().st_size>2097152:continue
  if '/package/upstream/' in str(p) and p.suffix=='.py':continue
  b=p.read_bytes();out['files'].append({'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'text':b.decode('utf-8')})
print(json.dumps(out),flush=True)
'''
def main():
 d=H/'provenance';d.mkdir()
 start=time.time_ns()
 with (d/'stdout.json').open('xb') as fo,(d/'stderr').open('xb') as fe:
  p=subprocess.Popen(SSH+[PY+' -B -'],stdin=subprocess.PIPE,stdout=fo,stderr=fe)
  try:p.communicate(BODY.encode(),timeout=180)
  except subprocess.TimeoutExpired:
   (d/'UNCERTAIN.json').write_text(json.dumps({'ssh_pid':p.pid,'no_signal':True}));return
 (d/'META.json').write_text(json.dumps({'start_ns':start,'finish_ns':time.time_ns(),'exit_code':p.returncode}))
 if p.returncode:print((d/'stderr').read_text());return
 x=json.loads((d/'stdout.json').read_text());print(json.dumps({'files':[{'path':e['path'],'sha256':e['sha256']} for e in x['files']]}))
if __name__=='__main__':main()
