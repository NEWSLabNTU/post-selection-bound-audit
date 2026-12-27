set -eu
date -Is
test "$(hostname)" = newslab-server-241
test "$(id -un)" = thsxw
cd /home/thsxw
test "$(pwd -P)" = /home/thsxw
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.total,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i 0 --query-compute-apps=used_memory --format=csv,noheader,nounits | awk 'END{print "apps", NR}'
ulimit -n
/usr/bin/python3 -IBS - <<'PY'
import os,time
from pathlib import Path
UID=1000090
def available30():
    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('/sys/fs/cgroup')
    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent

def credit30(p):
    proc=Path('/proc/3654495')
    try:
        def current():
            z=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
            return (proc.stat().st_uid==UID and z[0] not in (b'Z',b'X') and int(z[19])==p['k6_tick']
                    and Path('/proc/sys/kernel/random/boot_id').read_text().strip()==p['boot'])
        if not current():return 0
        banks={}
        for f in (proc/'fd').iterdir():
            if os.readlink(f)!='/memfd:k6-rows (deleted)':continue
            v=f.stat()
            if v.st_size!=9686609744 or v.st_uid!=UID or os.readlink(f)!='/memfd:k6-rows (deleted)':return 0
            banks[v.st_dev,v.st_ino]=min(v.st_size,v.st_blocks*512)
        if len(banks)!=3 or not current():return 0
        credit=sum(banks.values())
        if p.get('credit_anon') is not True:return credit
        if p['boot']!='a11acd87-d3ec-4314-b818-3d5377592b66' or p['k6_tick']!=31464776:return 0
        # Anonymous RSS excludes the shmem banks. VmRSS is only a ceiling.
        status={}
        for z in (proc/'status').read_text().splitlines():
            key,_,tail=z.partition(':')
            if key not in ('RssAnon','VmRSS','VmSwap'):continue
            v=tail.split()
            if key in status or len(v)!=2 or v[1]!='kB' or not v[0].isdigit():return 0
            status[key]=int(v[0])*1024
        if status['VmSwap'] or not 0<=status['RssAnon']<=status['VmRSS']<=32*2**30:return 0
        if not current():return 0
        return min(70*2**30,credit+status['RssAnon'])
    except (OSError,KeyError,ValueError):return 0


from hashlib import sha256
print('boot',Path('/proc/sys/kernel/random/boot_id').read_text().strip())
a=available30()
k=credit30(dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True))
print('available',a,'k6credit',k,'after94',a+k-94*2**30)
for s in ('MT_CL1330_ORDER_HIGH_06','MT_CL1330_ORDER_HIGH_06_code','cl1284_mtr06_gpu0/HOLD','cl1286_mtr06_gpu0/HOLD','cl1286_mtr06_gpu0.CL1330/HOLD','cl1286_mtr06_gpu0.CL1330/COMMON_STOP'):
 print(s,os.path.lexists(s))
for s in ('cl1284_mtr06_gpu0/EXIT.txt','cl1286_mtr06_gpu0/EXIT.txt','cl1284_mtr06_gpu0/produce84.py','cl1286_mtr06_gpu0/produce86.py','mtr_formal_241/throughput06_20261206/code/derived/womd_throughput_gpu0.py','mtr_formal_241/throughput06_20261206/code/derived/entry.py','mtr_formal_241/throughput06_20261206/code/derived/editor.py','mtr_formal_241/throughput06_20261206/code/derived/mtr_adapter.py'):
 p=Path.cwd()/s
 if p.is_file() and p.resolve()==p:
  v=p.read_bytes()
  print(s,sha256(v).hexdigest(),v.split()[:2] if s.endswith('EXIT.txt') else len(v))
 else:print(s,'unverified')
for s in ('cl870_mtr_5090_short/venv/bin/python','mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209','cl1286_mtr06_gpu0.CL1330/CAUSE','cl1286_mtr06_gpu0.CL1330/fingerprints'):
 p=Path.cwd()/s
 print(s,p.exists(),p.resolve()==p)
PY
vmstat 1 4
/usr/bin/python3 -IBS - <<'CAP'
import os
from pathlib import Path
b=Path('/sys/fs/cgroup')
sub,=[r[4:] for r in Path('/proc/self/cgroup').read_text().splitlines() if r.startswith('0::/')]
cur=b/sub
assert cur.resolve(strict=True)==cur and (cur==b or b in cur.parents)
aff=len(os.sched_getaffinity(0))
m=aff
while True:
 if (cur/'cpu.max').is_file():
  q,p=(cur/'cpu.max').read_text().split()
  if q!='max':m=min(m,int(q)/int(p))
 if cur==b:break
 cur=cur.parent
print('affinity',aff,'quota_effective',m,'load',*os.getloadavg())
CAP
if command -v quota >/dev/null; then quota -s || true;else echo QUOTA_UNAVAILABLE;fi
date -Is

findmnt -no SOURCE,FSTYPE,OPTIONS -T /home/thsxw
/usr/bin/python3 -IBS - <<'LIMIT'
import os,ctypes,subprocess
p='/home/thsxw'
dev=subprocess.check_output(['findmnt','-no','SOURCE','-T',p],text=True).strip()
v=os.statvfs(p)
print('statvfs',v.f_bavail*v.f_frsize,v.f_favail,'write_traverse',os.access(p,os.W_OK|os.X_OK))
lib=ctypes.CDLL(None,use_errno=True)
class Quota(ctypes.Structure):
 _fields_=[(x,ctypes.c_uint64) for x in ('bhard','bsoft','used','ihard','isoft','files','btime','itime')]+[('valid',ctypes.c_uint32)]
for kind,who in enumerate((os.getuid(),os.getgid())):
 q=Quota()
 rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.byref(q))
 print('Q_GETQUOTA',kind,rc,ctypes.get_errno() if rc else 0)
 if rc==0:print('quota',kind,q.bhard*1024,q.bsoft*1024,q.used,q.ihard,q.isoft,q.files,q.valid)
LIMIT
date -Is
