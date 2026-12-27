nvidia-smi --query-gpu=index,uuid,utilization.gpu --format=csv,noheader
set -eu
date -Is
hostname
id -un
/usr/bin/python3 -IBS - <<'PY'
"""Read only. Scope is own UID/primary GID, original private parents on 118 and 241."""
import ctypes,errno,json,os,pwd,socket,stat,subprocess
from pathlib import Path
PARENTS={'newslab-118-server':[('/home/thsxw','/dev/nvme0n1p2'),('/mnt/renegade/thsxw','/dev/nvme1n1p1')],
         'newslab-server-241':[('/home/thsxw/womd_recv_v1','/dev/sdb1')]}
def volume(p,device):
    dev,fs,opts=subprocess.check_output(['findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',p],text=True).split()
    path=Path(p)
    a=path.stat()
    mount=(path.resolve(strict=True)==path and stat.S_ISDIR(a.st_mode) and a.st_uid==os.getuid()
           and dev==device and fs=='ext4' and 'quota' not in opts and 'rw' in opts.split(',')
           and os.access(p,os.W_OK|os.X_OK) and a.st_dev==os.stat(dev).st_rdev)
    result=[]
    if mount:
        lib=ctypes.CDLL(None,use_errno=True)
        for kind,who in enumerate((os.getuid(),os.getgid())):
            ctypes.set_errno(0)
            rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
            result.append([rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'active'])
    v=os.statvfs(p)
    expected=[[-1,'ESRCH'],[-1,'ESRCH']]
    return dict(path=p,device=dev,fs=fs,options=opts,mount=mount,observed=result,expected=expected,
                site_criterion=mount and result==expected,available=v.f_bavail*v.f_frsize,
                free_inodes=v.f_favail,block=v.f_frsize)
def current():
    host=socket.gethostname()
    if pwd.getpwuid(os.getuid()).pw_name!='thsxw' or host not in PARENTS:raise ValueError('host')
    return [volume(p,d) for p,d in PARENTS[host]]
if __name__=='__main__':print(json.dumps(current(),sort_keys=True))

PY
date -Is
set -eu
date -Is; hostname; id -un
for p in /home/thsxw /mnt/renegade/thsxw; do
 df -B1 "$p"; stat -fc '%T %S %a %d' "$p"; findmnt -no FSTYPE,OPTIONS -T "$p"
done
if command -v quota >/dev/null; then quota -s || echo quota_rc=$?; else echo NO_QUOTA_TOOL; fi
nvidia-smi --query-gpu=index,uuid,name,memory.free,memory.used,utilization.gpu --format=csv
nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory --format=csv
for p in /home/thsxw/dense_B1_cl1306 /mnt/renegade/thsxw/dense_B1_cl1306 /mnt/renegade/thsxw/cl1148_ctrain/dense_B2_cl1306; do
 if test -e "$p" || test -L "$p"; then echo PRESENT "$p"; else echo ABSENT "$p"; fi
done
cd /home/thsxw/dense_subset118_20261214
ls done | cut -c1-8 |sort |uniq -c
awk '$2=="SEED_TOTAL" || $2=="JOB_END" || $2=="JOB_START" || ($2=="SHARD_RC" && $4!="rc=0"){print substr($0,1,93)}' job.log |tail -12
tail -5 job.log |cut -c1-64
date -Is
/usr/bin/python3 -IBS - <<'PY'
from pathlib import Path
import os,re,hashlib,json
root=Path('/home/thsxw/dense_subset118_20261214')
done=root/'done'
ids={f'{s}_t{i:02d}' for s in (20261006,20261007,20261008) for i in range(96)}
got={p.name for p in done.iterdir() if re.fullmatch(r'202610\d\d_t\d+',p.name) and p.is_file() and not p.is_symlink()}
print('markers',len(got),'exact',got==ids,'finished',(root/'FINISHED_288').is_file(),'parent696232_visible',Path('/proc/696232').exists())
raw=(root/'job.log').read_bytes()
print('joblog',hashlib.sha256(raw).hexdigest(),'lanes_end','JOB_END lanes rc 0 0 shards done 288 of 288 seeds read again 3 of 3' in raw.decode().splitlines()[-1])
for s in (20261006,20261007,20261008):
    ptr=done/f'total_{s}'
    if not ptr.is_file() or ptr.is_symlink():
        print(s,'no verified pointer')
        continue
    path=Path(ptr.read_text().split()[1])
    if path.resolve()!=path or path.parent.parent!=root/'sessions' or path.name!=f'TOTAL_{s}.json':
        print(s,'unconfirmed path')
        continue
    b=path.read_bytes()
    v=json.loads(b)
    print('total',s,hashlib.sha256(b).hexdigest(),v.get('seed')==s,v.get('exit'),not bool(v['bad']),not bool(v['files_that_differ']))
print('cpu',os.cpu_count(),'load',os.getloadavg())
PY
free -b | head -2
date -Is
