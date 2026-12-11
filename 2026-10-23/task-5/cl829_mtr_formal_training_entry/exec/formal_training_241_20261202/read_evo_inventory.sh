set -euo pipefail
date -Iseconds
nvidia-smi --query-gpu=index,uuid,memory.used,memory.free,utilization.gpu --format=csv,noheader,nounits
vmstat 1 2
/usr/bin/python3 -I -S -B - <<'CL829_EVO_INVENTORY'
import hashlib,json,os,shutil,subprocess
from datetime import datetime,timezone
from pathlib import Path
root=Path('/home/thsxw/mtr_formal_241')
config=root/'formal_preparation_20261202/final/MTR_WOMD_S20261006_FINAL.json'
fields=json.loads(config.read_bytes())['fields']
frozen_binding=fields['frozen_root_record']['value']
frozen_raw=Path(frozen_binding['path']).read_bytes()
assert hashlib.sha256(frozen_raw).hexdigest()==frozen_binding['sha256']
frozen={row['root_id']:row for row in json.loads(frozen_raw)['roots']}
destination=Path('/mnt/evo/thsxw/mtr_formal_241_evo_20261202')
mounts=[]
for path in (Path('/mnt/evo/thsxw'),Path('/home/thsxw/cl722_supp06_20261129/products')):
    resolved=path.resolve(strict=True)
    mount=json.loads(subprocess.check_output(['findmnt','-J','-T',str(resolved),'-o','TARGET,SOURCE,FSTYPE']))
    item={'path':str(path),'resolved_path':str(resolved),'mount':mount,
          'disk_usage':dict(zip(('total','used','free'),shutil.disk_usage(resolved))),
          'writable':os.access(resolved,os.W_OK),'device_id':resolved.stat().st_dev}
    source=mount['filesystems'][0]['source'].split('[')[0]
    if source.startswith('/dev/'):
        item['devices']=json.loads(subprocess.check_output(['lsblk','-J','-s','-o','NAME,TYPE,MODEL,SIZE,ROTA,TRAN',source]))
    mounts.append(item)
files=[]
for row in fields['train_roots']['value']:
    for name,key in (('0.h5','artifact_sha256'),('file_list.pkl','file_list_sha256')):
        path=Path(row['h5_dir'])/name
        assert path.resolve(strict=True)==path and path.is_file()
        relative=path.relative_to('/home/thsxw/cl722_supp06_20261129/products')
        item={'root_id':row['root_id'],'source':str(path),'destination':str(destination/'products'/relative),
              'bytes':path.stat().st_size,'expected_sha256':frozen[row['root_id']][key]}
        files.append(item)
run=root/'runs/cl829-mtr-womd-s20261006-a0001/runs/b7e5a1cd197f4354bc32b67d9f6978ff'
def tail(path):
    if not path.is_file(): return None
    with path.open('rb') as stream:
        stream.seek(max(0,path.stat().st_size-8192))
        rows=stream.read().splitlines()
    return rows[-1].decode() if rows else None
checkpoints=[{'path':str(path),'bytes':path.stat().st_size} for path in (run.parent.parent/'checkpoints').glob('**/*.ckpt')]
lineages=[{'path':str(path),'last_row':tail(path),'bytes':path.stat().st_size} for path in run.parent.parent.glob('**/RUN_LINEAGE*') if path.is_file()]
requests=root/'control/cl829-mtr-womd-s20261006/requests'
pending=[]
for marker in requests.glob('*.archive_request.json.ready'):
    request=marker.with_name(marker.name.removesuffix('.ready'))
    ack=requests.parent/'acks'/request.name.replace('.archive_request.','.archive_ack.')
    if not ack.exists(): pending.append({'path':str(request),**json.loads(marker.read_bytes())})
print('CL829_EVO_INVENTORY',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),
      'mounts':mounts,'destination_proposal':str(destination),'destination_exists':destination.exists(),
      'file_count':len(files),'total_bytes':sum(row['bytes'] for row in files),'files':files,
      'last_step':tail(run/'step_log_rank0.jsonl'),'last_timing':tail(run/'timing_rank0.jsonl'),
      'checkpoints':checkpoints,'lineages':lineages,'pending_archives':pending,
      'exit_present':(root/'formal_training_20261202/s20261006/exit.json').exists()},sort_keys=True))
CL829_EVO_INVENTORY
