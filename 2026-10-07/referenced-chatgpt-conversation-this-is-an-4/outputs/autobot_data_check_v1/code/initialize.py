import os,sys,json,time,hashlib,shutil,subprocess
from pathlib import Path
sys.dont_write_bytecode=True
N=Path('/root/autodl-tmp/autobot_data_check_v1')
assert not N.exists(),'new directory exists: STOP'
host=sys.argv[1]
roots=[Path('/root/autodl-tmp/autobot_prepare_v1'),Path('/root/autodl-tmp/autobot_cert_v1/repos'),Path('/root/miniconda3/envs/autobot_v1')]
if host=='48329': roots.append(Path('/root/autodl-tmp/autobot_prep_v1'))
rows=[]
for root in roots:
 for p in root.rglob('*'):
  if p.is_file():
   st=p.stat();rows.append(dict(path=str(p),bytes=st.st_size,mtime_ns=st.st_mtime_ns))
N.mkdir();[(N/k).mkdir() for k in ['code','logs','snapshots','source','item1','item2','item3','item4','item5','item6','item7','item8','item9','item10','tmp']]
(N/'snapshots/before.json').write_text(json.dumps(rows))
(N/'source/snapshot_roots.json').write_text(json.dumps([str(x) for x in roots]))
(N/'logs/pids.jsonl').write_text('')
if host=='48329':
 P=Path('/root/autodl-tmp/autobot_prep_v1')
 for dirname in ['impl','item1/adapter']:
  shutil.copytree(P/dirname,N/dirname,dirs_exist_ok=True)
 for name in ['item1/prepare_mini_param.py','item1/prepare_mini_param_changes.json','item4/crossmachine_samples.json','item4/field_classification.csv','item4/field_classification.sha256','item4/item4_compare.py','item3/item3_5_revised_config_measurement.json','report.md']:
  dest=N/'source'/Path(name).name;shutil.copy2(P/name,dest)
print(json.dumps(dict(host=host,new_root=str(N),snapshot_files=len(rows),time=time.time())))
