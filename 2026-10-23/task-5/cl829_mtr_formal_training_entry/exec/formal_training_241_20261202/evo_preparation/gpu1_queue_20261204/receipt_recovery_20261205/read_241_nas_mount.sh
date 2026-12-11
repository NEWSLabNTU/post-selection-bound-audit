set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_NAS_READ'
import json,os,shutil
from pathlib import Path
from datetime import datetime,timezone
rows=[]
for line in Path('/proc/self/mountinfo').read_text().splitlines():
    left,right=line.split(' - ',1);a=left.split();b=right.split()
    if b[0] in ('fuse.sshfs','nfs','nfs4','cifs'):
        rows.append({'mount_id':a[0],'path':a[4],'options':a[5],'fstype':b[0],'source':b[1]})
print('CL829_NAS_MOUNTS',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'uid':os.getuid(),'mounts':rows,'sshfs':shutil.which('sshfs'),'sftp':shutil.which('sftp')},sort_keys=True))
for row in rows:
    if row['path']=='/home/thsxw/labdrive_home':
        p=Path(row['path']);u=shutil.disk_usage(p)
        print('CL829_OWNER_NAS',json.dumps({'path':str(p),'writable':os.access(p,os.W_OK),'source_device':Path('/home/thsxw/mtr_formal_241').stat().st_dev,'nas_device':p.stat().st_dev,'free_bytes':u.free,'total_bytes':u.total,'mtr_formal_exists':(p/'mtr_formal').is_dir()},sort_keys=True))
CL829_NAS_READ
