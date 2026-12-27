set -eu
date -Is
state=$(/usr/bin/python3 -IBS - p07 823ba9a82713c38d488862f57eec0d0a9c46802e1f652050811e076b82e0bd74 <<'RECEIPT'
"""Project only grant, timing, exit, digest and counts of the requested training stage."""
import os,json,sys,socket,hashlib
from pathlib import Path
def need(b):
 if not b:raise ValueError('status')
def sha(b):return hashlib.sha256(b).hexdigest()
def raw(p):
 need(p.is_file() and p.resolve(strict=True)==p and p.stat().st_uid==os.getuid() and p.stat().st_size<524288)
 return p.read_bytes()
def obj(p):return json.loads(raw(p))
def receipt(tag,digest):
 need(tag in ('p06','p07','p08','c06','c07','c08'))
 seed=int('202610'+tag[1:])
 predict=tag[0]=='p'
 role='predict' if predict else 'pair'
 root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
 stage=root/(str(seed)+'_'+role)
 g=root/(stage.name+'.grant.json')
 need(sha(raw(g))==digest)
 record=root/(tag+'.receipt');exit=root/(tag+'.exit')
 if not exit.exists():
  return dict(stage=tag,state='PENDING',started=(stage/'START.json').is_file(),hold=(stage/'HOLD.json').exists())
 rc=raw(exit)
 if rc!=b'0\n' or (stage/'HOLD.json').exists():
  return dict(stage=tag,state='HOLD',parent_exit=int(rc),started=(stage/'START.json').is_file(),codes=obj(stage/'EXIT.json')['codes'] if (stage/'EXIT.json').is_file() else None)
 notes=raw(record).splitlines()
 if notes[-1]==b'QUEUED':
  need(not os.path.lexists(stage))
  return dict(stage=tag,state='QUEUED')
 a=raw(stage/'START.json');s=json.loads(a)
 e=raw(stage/'EXIT.json');z=json.loads(e)
 b=raw(stage/'CLOSED.json');u=json.loads(b)
 need(notes[1:]==[b'BEGIN',b'CLOSED '+sha(b).encode()])
 need(z['start']==sha(a) and z['codes']==([0,0] if predict else [0]) and u['exit_sha256']==sha(e))
 q=s['request']
 need(q['seed']==seed and q['role']==role and q['run']=='MT-CL1308-a02' and q['ego']==36854 and q['cut_atol']==q['value_atol']==0)
 need(s['grant']==sha((json.dumps(dict(request=q,release=digest),sort_keys=True,separators=(',',':'))+'\n').encode()))
 need(s['time_ns']<z['time_ns'] and len(u['artifact'])==64 and not os.path.lexists(stage/'HOLD.json'))
 if predict:
  need(sha(raw(stage/'RUNTIME.json'))==u['runtime_sha256'] and obj(stage/'RUNTIME.json')['grant']==s['grant'])
  need(s['admission']['priority']==obj(g)['priority_sha'])
 else:need(q['prediction_close']==obj(g)['prediction_close'])
 return dict(stage=tag,state='CLOSED',start=sha(a),begin=s['time_ns'],end=z['time_ns'],parent_exit=0,codes=z['codes'],exit_sha=sha(e),closed=sha(b),runtime=u.get('runtime_sha256'),rows=q['ego'],grant=digest)
if __name__=='__main__':
 need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
 print(json.dumps(receipt(*sys.argv[1:]),sort_keys=True))
RECEIPT
)
echo "$state"
case "$state" in *CLOSED*)
set -eu
date -Is
test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd /home/thsxw/mtr_formal_241/mt_cl1308_a02
test "$(pwd -P)" = "$PWD"
test -c /dev/nvidia0 && test -c /dev/nvidiactl && test -c /dev/nvidia-uvm || exit 43
df -B1 .;df -i .;ulimit -n
cat /proc/loadavg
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

p=dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True)
c=credit30(p)
r=available30()
print('admit',time.time(),'ram',r,'credit',c,'net',r+c-94*2**30,'room_after_8',r+c-102*2**30)
PY
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits | wc -l
vmstat -n 1 4
date -Is
;;
esac
date -Is
if echo "$state" | grep -q PENDING;then
/usr/bin/python3 -IBS - <<'ACTIVE'
import os,subprocess
from pathlib import Path
def cmd(*args):return subprocess.check_output(args,text=True).strip()
def smi(q):return cmd('/usr/bin/nvidia-smi','-i','0','--query-'+q,'--format=csv,noheader,nounits')
def own():
    pid=cmd('tmux','list-panes','-t','MT_CL1308_a02_p07','-F','#{pane_pid}')
    assert pid.isdigit()
    pending=[int(pid)]
    tree={}
    while pending:
        p=pending.pop()
        r=Path('/proc')/str(p)
        if p in tree or r.stat().st_uid!=os.getuid():continue
        v=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
        if str(p)!=pid and int(v[1]) not in tree:continue
        tree[p]=int(v[19])
        pending.extend(map(int,(r/'task'/str(p)/'children').read_text().split()))
    return pid,tree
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

p=dict(boot='a11acd87-d3ec-4314-b818-3d5377592b66',k6_tick=31464776,credit_anon=True)

import hashlib,json
root=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a02')
tag='p07'
stage=root/('202610'+tag[1:]+'_predict')
def digest(b):return hashlib.sha256(b).hexdigest()
def safe(f):
 assert f.is_file() and f.stat().st_uid==UID and f.resolve()==f and f.stat().st_size<524288
 return f.read_bytes()
def ticket():
 bind='823ba9a82713c38d488862f57eec0d0a9c46802e1f652050811e076b82e0bd74'
 assert digest(safe(root/(stage.name+'.grant.json')))==bind
 x=safe(stage/'START.json')
 msg=json.loads(x)
 q=msg['request']
 assert q['run']=='MT-CL1308-a02' and q['seed']==int('202610'+tag[1:]) and q['role']=='predict'
 assert msg['grant']==digest((json.dumps(dict(request=q,release=bind),sort_keys=True,separators=(',',':'))+'\n').encode())
 assert not any(os.path.lexists(f) for f in (stage/'HOLD.json',stage/'EXIT.json',root/(tag+'.exit')))
 return digest(x)
def worker():
 token=ticket()
 a,b=own()
 row=smi('gpu=uuid,driver_version,memory.used,memory.free,utilization.gpu')
 assert row.startswith('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 610.57.04, ')
 apps=smi('compute-apps=pid,used_gpu_memory').splitlines()
 live=[(i,b[i],m) for i,m in (map(int,s.split(',')) for s in apps) if i in b]
 (pid,tick,mib),=live
 print('GPU',row,'count',len(apps))
 print(tag+'_pane',a,'worker',pid,'tick',tick,'used_mib',mib)
 boot=Path('/proc/sys/kernel/random/boot_id')
 assert boot.read_text().strip()==p['boot']
 def leaf(i):
  return not (Path('/proc')/str(i)/'task'/str(i)/'children').read_text().strip()
 def rss(i):
  r=Path('/proc')/str(i)
  def identity():
   st=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
   assert r.stat().st_uid==UID and st[0] not in (b'Z',b'X') and int(st[19])==b[i] and leaf(i)
  def sizes(f,names):
   fields={}
   with (r/f).open('rt') as stream:
    for line in stream:
     k,_,s=line.partition(':')
     if k not in names:continue
     v,u=s.split()
     assert k not in fields and v.isdigit() and u=='kB'
     fields[k]=int(v)*1024
   return [fields[k] for k in names]
  try:
   identity()
   anon,swap=sizes('status',('RssAnon','VmSwap'))
   private,pss=sizes('smaps_rollup',('Anonymous','Pss_Anon'))
   identity()
   assert 0<=pss<=private and not swap
   return [anon,swap,private,pss,max(0,min(anon,2*pss-private))]
  except (KeyError,OSError,ValueError,AssertionError):return None
 leaves=[i for i in b if leaf(i) and i!=int(a)]
 assert pid in leaves and 1<=len(leaves)<=2
 first={i:rss(i) for i in leaves}
 c=credit30(p)
 ram=available30()
 last={i:rss(i) for i in leaves}
 x,y=own()
 assert x==a and y[pid]==tick and ticket()==token and boot.read_text().strip()==p['boot']
 own_credit=0
 print('start',token,'boot',p['boot'],'RssAnon VmSwap Anonymous Pss_Anon private_min')
 for i in leaves:
  if y.get(i)==b[i] and first[i] is not None and last[i] is not None:
   v=min(first[i][-1],last[i][-1])
   own_credit+=v
   print('leaf',i,b[i],first[i],last[i],v)
  else:print('leaf_uncredited',i)
 own_credit=min(own_credit,8*2**30)
 print('credited_once',own_credit,'bank_only',credit30(dict(p,credit_anon=False)))
 after=ram+c-102*2**30
 print('epoch',time.time(),'ram',ram,'k6',c,'after8',after,'current_only',after+own_credit)
try:worker()
except (KeyError,OSError,ValueError,AssertionError,subprocess.SubprocessError):print('NO_CREDIT',available30(),credit30(p))

ACTIVE
df -B1 --output=avail,iavail /home/thsxw
cut -d' ' -f1-3 /proc/loadavg
vmstat -n 1 4
date -Is
fi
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

case "$state" in *CLOSED*)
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
;;
esac
set -eu
/usr/bin/python3 -IBS - <<'PY'
"""Q6 #10195 administrative sample only. No other process, file-backed credit or reassignment."""
import os,time,socket,json
from pathlib import Path
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
PID,TICK,PPID,UID=3296663,33203219,3296662,1000090
PLAN=14*2**30
R=Path('/proc')/str(PID)
def need(test):
    if not test:raise ValueError('unverified')
def identity():
    need(os.geteuid()==UID and socket.gethostname()=='newslab-server-241')
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    s=(R/'stat').read_bytes().rsplit(b')',1)[1].split()
    need(R.stat().st_uid==UID and s[0] not in (b'Z',b'X',b'x') and int(s[19])==TICK and int(s[1])==PPID)
def sample():
    mark=time.time_ns()
    try:
        identity()
        sizes={}
        for line in (R/'status').read_text().splitlines():
            k,_,v=line.partition(':')
            if k in ('Pid','PPid'):
                need(k not in sizes and v.strip().isdigit())
                sizes[k]=int(v)
            if k in ('RssAnon','VmRSS','VmSwap'):
                n,u=v.split()
                need(k not in sizes and n.isdigit() and u=='kB')
                sizes[k]=int(n)*1024
        identity()
        need(sizes['Pid']==PID and sizes['PPid']==PPID and 0<=sizes['RssAnon']<=sizes['VmRSS'] and 'VmSwap' in sizes)
        return dict(at_ns=mark,boot=BOOT,tick=TICK,**sizes)
    except (OSError,KeyError,ValueError,IndexError):
        return dict(at_ns=mark,unverified=True)
def result(first,last):
    credit=0
    if first.get('VmSwap')==last.get('VmSwap')==0:
        credit=min(PLAN,first['RssAnon'],last['RssAnon'])
    return dict(samples=[first,last],plan_bytes=PLAN,credit_once_bytes=credit,remaining_bytes=PLAN-credit)
if __name__=='__main__':
    a=sample()
    time.sleep(3)
    print(json.dumps(result(a,sample()),separators=(',',':')))
PY
