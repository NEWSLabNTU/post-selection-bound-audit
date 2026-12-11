set -euo pipefail
date -Iseconds
/usr/bin/python3 -I -S -B - <<'CL829_NAS_TRANSPORT'
import json,os
from pathlib import Path
from datetime import datetime,timezone
root=Path('/home/thsxw/mtr_formal_241');mount='/home/thsxw/labdrive_home'
allowed={'reconnect','ServerAliveInterval','ServerAliveCountMax','ConnectTimeout','ConnectionAttempts','sshfs_sync','delay_connect','cache','cache_timeout','attr_timeout','entry_timeout','negative_timeout','BatchMode'}
processes=[]
for p in Path('/proc').iterdir():
    if not p.name.isdecimal():continue
    try:
        if p.stat().st_uid!=os.getuid():continue
        name=(p/'comm').read_text().strip()
        if name not in ('sshfs','ssh'):continue
        args=[x.decode('utf8','replace') for x in (p/'cmdline').read_bytes().split(b'\0') if x]
        if not any(mount==x or '140.112.28.100' in x for x in args):continue
        options=[]
        for i,a in enumerate(args):
            value=args[i+1] if a=='-o' and i+1<len(args) else a[2:] if a.startswith('-o') else ''
            for item in value.split(','):
                if item.split('=',1)[0] in allowed:options.append(item)
        processes.append({'pid':int(p.name),'name':name,'timeout_reconnect_options':options})
    except (OSError,PermissionError,ProcessLookupError):continue
mounts=[]
for line in Path('/proc/self/mountinfo').read_text().splitlines():
    a,b=line.split(' - ',1);left=a.split();right=b.split()
    if left[4]==mount:mounts.append({'id':left[0],'path':left[4],'fstype':right[0],'source':right[1],'options':left[5]})
work=root/'formal_training_nas_20261205';status=[]
for seed in (20261006,20261007,20261008):
    w=work/('s'+str(seed));launch=w/'launch.json'
    if not launch.is_file():status.append({'seed':seed,'launched':False});continue
    record=json.loads(launch.read_bytes());out=root/'runs'/record['run_identity'];runs=list((out/'runs').glob('*'))
    item={'seed':seed,'launch':record,'exit':json.loads((w/'exit.json').read_bytes()) if (w/'exit.json').is_file() else None}
    if len(runs)==1:
        for field,name in [('last_event','run_events.jsonl'),('last_step','step_log_rank0.jsonl')]:
            p=runs[0]/name
            if p.is_file():
                with p.open('rb') as f:f.seek(max(0,p.stat().st_size-8192));lines=f.read().splitlines()
                item[field]=lines[-1].decode('utf8','replace') if lines else None
        end=runs[0]/'run_end_record.json';item['end_record']=json.loads(end.read_bytes()) if end.is_file() else None
    status.append(item)
print('CL829_NAS_TRANSPORT',json.dumps({'observed_utc':datetime.now(timezone.utc).isoformat(),'mounts':mounts,'processes':processes,'training':status,'serial_exit':json.loads((work/'serial_exit.json').read_bytes()) if (work/'serial_exit.json').is_file() else None},sort_keys=True))
CL829_NAS_TRANSPORT
