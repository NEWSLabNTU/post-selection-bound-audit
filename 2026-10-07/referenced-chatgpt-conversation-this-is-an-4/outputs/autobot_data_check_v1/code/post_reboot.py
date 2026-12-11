import json,hashlib,shutil,time
from pathlib import Path
N=Path('/root/autodl-tmp/autobot_data_check_v1');P=Path('/root/autodl-tmp/autobot_prepare_v1');old=json.loads((N/'PRE_REBOOT_HANDOFF.json').read_text());out=[]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(8<<20),b''):h.update(b)
 return h.hexdigest()
for name,want in old['source_bindings'].items():
 got=sha(P/name);out.append(dict(path=name,sha256=got,equal=want==got));assert got==want
for name,rec in old['completed_checks'].items():
 got=sha(N/name);out.append(dict(path=name,sha256=got,equal=got==rec['sha256']));assert got==rec['sha256']
disk=shutil.disk_usage(P);result=dict(time=time.time(),all_equal=True,files=out,total_bytes=disk.total,free_bytes=disk.free,formal_training_started=False)
(N/'POST_REBOOT_CHECK.json').write_text(json.dumps(result,indent=1));print('POST_REBOOT_PASS',len(out),'total_GiB',disk.total/(1<<30),'free_GiB',disk.free/(1<<30))
