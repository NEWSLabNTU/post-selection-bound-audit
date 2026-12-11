import os,socket,json,time
from pathlib import Path
assert socket.gethostname()=='autodl-container-cf62499659-e84c6e05'
N=Path('/root/autodl-tmp/autobot_train_v1');assert not N.exists();N.mkdir()
for d in ['source','code','logs','snapshots','A1','A4','A5','A6']: (N/d).mkdir()
roots=['/root/autodl-tmp/autobot_prep_v1','/root/autodl-tmp/autobot_data_check_v1','/root/autodl-tmp/autobot_prepare_v1/cache','/root/autodl-tmp/autobot_cert_v1/repos','/root/miniconda3/envs/autobot_v1']
rows=[]
for root in roots:
 for p in Path(root).rglob('*'):
  if p.is_file():
   s=p.stat();rows.append(dict(path=str(p),bytes=s.st_size,mtime_ns=s.st_mtime_ns))
(N/'snapshots/before.json').write_text(json.dumps(rows));(N/'source/snapshot_roots.json').write_text(json.dumps(roots))
(N/'logs/pids.jsonl').write_text(json.dumps(dict(name='init',pid=os.getpid(),time=time.time()))+'\n')
(N/'PROGRESS.md').write_text('# Stage A\nInitialized; B not authorized.\n')
print('INITIALIZED',len(rows));print('ITEM1_FILES',[str(x) for x in Path('/root/autodl-tmp/autobot_prep_v1/item1').rglob('*') if x.is_file()])
