set -euo pipefail
date -Iseconds
du -x -B1 --max-depth=3 /mnt/evo/thsxw/unitraj_av2_v1/data /mnt/evo/thsxw/womd_train
/usr/bin/python3 -I -S -B - <<'CL829_CANDIDATES'
import json,os,shutil,stat
from datetime import datetime,timezone
from pathlib import Path
roots=[Path('/mnt/evo/thsxw/unitraj_av2_v1/data'),Path('/mnt/evo/thsxw/womd_train')]
inventories=[]
for root in roots:
    files=[]; links=[]; inodes={}; others=[]; errors=[]
    for directory,dirs,names in os.walk(root,followlinks=False):
        for name in [*dirs,*names]:
            path=Path(directory)/name
            try:
                row=path.lstat()
                if stat.S_ISLNK(row.st_mode): links.append({'path':str(path),'target':os.readlink(path)})
                elif stat.S_ISREG(row.st_mode):
                    key=f'{row.st_dev}:{row.st_ino}'
                    item=inodes.setdefault(key,{'nlink':row.st_nlink,'inside_links':0,'allocated_bytes':row.st_blocks*512,'logical_bytes':row.st_size})
                    item['inside_links']+=1
                    files.append({'relative':str(path.relative_to(root)),'bytes':row.st_size,'allocated_bytes':row.st_blocks*512,
                                  'device':row.st_dev,'inode':row.st_ino,'nlink':row.st_nlink,'mtime_ns':row.st_mtime_ns,'uid':row.st_uid})
                elif not stat.S_ISDIR(row.st_mode): others.append(str(path))
            except OSError as exc: errors.append({'path':str(path),'error':str(exc)})
    inventories.append({'root':str(root),'root_canonical':root.resolve(strict=True)==root,'file_count':len(files),
                        'logical_bytes':sum(item['logical_bytes'] for item in inodes.values()),
                        'allocated_unique_file_bytes':sum(item['allocated_bytes'] for item in inodes.values()),
                        'external_hardlink_inode_count':sum(item['nlink']>item['inside_links'] for item in inodes.values()),
                        'symlinks':links,'special_paths':others,'errors':errors,'files':files})
print('CL829_EVO_CANDIDATES',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),
      'evo_free_bytes':shutil.disk_usage('/mnt/evo/thsxw').free,
      'home_free_bytes':shutil.disk_usage('/home/thsxw').free,'inventories':inventories},sort_keys=True))
CL829_CANDIDATES
