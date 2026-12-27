set -eu
date -Is
state=$(/usr/bin/python3 -IBS - c07 58513d13abcbe0995cb686b2d72ab74beee01c4732a4590fe15d8536c1614641 <<'RECEIPT'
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
case "$state" in *CLOSED*)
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
;;
esac

case "$state" in *'"hold": false'*'"state": "PENDING"'*)
set -eu
date -Is
test "$(id -u)" = 1000090
test "$(hostname)" = newslab-server-241
if tmux has-session -t '=MT_CL1330_TRACE_06' 2>/dev/null; then exit 46; fi
df -B1 /home/thsxw
df -i /home/thsxw
ulimit -n
/usr/bin/python3 -IBS - <<'ADMIN'
import os,sys,json,hashlib,stat,subprocess,re,time
from pathlib import Path
def need(x):
 if not x:raise ValueError("admin")
HOME=Path('/home/thsxw')
REQUEST='bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb'
OWNER='aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2'
ORIG={
'06':('newslab-server-241','06','cl1286_mtr06_gpu0.CL1330','CAUSE','cl1286_mtr06_gpu0/diagnostics',
'233e5b9e8a2b7833fa4b20bbe09bbb382655519aa7bb696d419faeaa9cb49a11','c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908'),
'07':('newslab-server139','07B','MT139-CL1311-07-a01.CL1330_07B','SUPPLEMENT','MT139-CL1311-07-a01/audit/diagnostics',
'a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e','654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46')}
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def sha(b):return hashlib.sha256(b).hexdigest()
def stamp(v):return v.st_dev,v.st_ino,v.st_size,v.st_mtime_ns,v.st_ctime_ns
def read(p,pin=None):
    need(p.resolve(strict=True)==p)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
        st=os.fstat(f.fileno())
        need(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_size<64*2**20)
        b=f.read()
        need(len(b)==st.st_size and stamp(st)==stamp(os.fstat(f.fileno()))==stamp(p.lstat()))
    if pin is not None:need(sha(b)==pin)
    return b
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

ROOT=HOME/'mtr_formal_241/mt_cl1308_a02'
CODE='49b326e92f26eac1f89745b1a117ce8c0f844988b774b79fd9bdf82bc614189a'
SCHEDULE='26721788fdd340de0a22f3f48a265f41dfd369f89fc65feb87ecd57fc39f1e07'
SHARING='078a92eb40468cede1318855dbf75a6d752f25d52586754dd71891079aee3561'
G=2**30
def absent(*args):return all(not os.path.lexists(p) for p in args)
def live(tag):
    pane=subprocess.check_output(['/usr/bin/tmux','list-panes','-t','MT_CL1308_a02_'+tag,'-F','#{pane_pid}'],text=True,timeout=10).strip()
    need(pane.isdigit())
    pending=[int(pane)]
    tree={}
    while pending:
        pid=pending.pop()
        r=Path('/proc')/str(pid)
        if pid in tree:continue
        need(r.stat().st_uid==os.getuid())
        fields=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
        need((str(pid)==pane or int(fields[1]) in tree) and fields[0] not in (b'X',b'Z'))
        tree[pid]=int(fields[19])
        pending+=list(map(int,(r/'task'/str(pid)/'children').read_text().split()))
    return int(pane),tree
def stage(v,initial):
    need(absent(ROOT/'TRAINING_HOLD',ROOT/'HOLD.json',ROOT/'PRECHECK.json',ROOT/'COMMON_STOP'))
    current=v['tag']
    for tag in ('p06','c06','p07','c07','p08','c08'):
        kind='predict' if tag[0]=='p' else 'pair'
        folder=ROOT/('202610'+tag[1:]+'_'+kind)
        need(absent(folder/'HOLD.json',folder/'COMMON_STOP'))
        g=ROOT/(folder.name+'.grant.json')
        if tag!=current:
            if not absent(g):need(read(ROOT/(tag+'.exit'))==b'0\n' and (folder/'CLOSED.json').is_file())
            else:need(v['training_bytes'] and absent(folder))
            continue
        issued=json.loads(read(g,v['grant']))
        start=json.loads(read(folder/'START.json',v['start']))
        req=start['request']
        need(issued['run']==req['run']==v['run'] and issued['source']==CODE)
        need(issued['seed']==req['seed']==int('202610'+tag[1:]) and issued['role']==req['role']==kind)
        need(start['grant']==sha(enc(dict(request=req,release=v['grant']))))
        need(time.time_ns()<v['until_ns'])
        if v['training_bytes']:need(issued['expires_ns']>=v['until_ns'])
        if kind=='predict':
            priority=json.loads(read(ROOT/(str(req['seed'])+'.GPU0.priority.json'),issued['priority_sha']))
            need(priority['priority_proof']==SCHEDULE and priority['sharing']==SHARING)
            need(priority['gpu']=='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f' and priority['exclusive'] is False)
            need(start['admission']['priority']==issued['priority_sha'])
            need(priority['mode']=='group_idle' or (priority['mode']=='shared' and
                  priority['peak_mib']+priority['margin_mib']<=v['predict_mib'] and priority['host_bytes']==8*G))
        if not v['training_bytes']:
            need(tag=='c08' and read(ROOT/'c08.exit')==b'0\n')
            e=read(folder/'EXIT.json')
            close=json.loads(read(folder/'CLOSED.json',v['training_closed']))
            need(json.loads(e)['codes']==[0] and json.loads(e)['start']==v['start'])
            need(close['exit_sha256']==sha(e) and req['ego']==36854 and req['cut_atol']==req['value_atol']==0)
            need(read(ROOT/'c08.receipt').splitlines()[1:]==[b'BEGIN',b'CLOSED '+v['training_closed'].encode()])
            continue
        if not absent(folder/'EXIT.json'):
            need(not initial)
            z=json.loads(read(folder/'EXIT.json'))
            need(z['start']==v['start'] and z['codes']==([0,0] if kind=='predict' else [0]))
        if not absent(ROOT/(tag+'.exit')):
            need(not initial and read(ROOT/(tag+'.exit'))==b'0\n' and (folder/'CLOSED.json').is_file())
BOOT='a11acd87-d3ec-4314-b818-3d5377592b66'
def effective_cpu():
    base=Path('/sys/fs/cgroup')
    sub,=[v[4:] for v in Path('/proc/self/cgroup').read_text().splitlines() if v.startswith('0::/')]
    p=base/sub
    need(p.resolve(strict=True)==p and (base==p or base in p.parents))
    limit=len(os.sched_getaffinity(0))
    while True:
        if (p/'cpu.max').is_file():
            q,n=(p/'cpu.max').read_text().split()
            if q!='max':limit=min(limit,int(q)/int(n))
        if p==base:return limit
        p=p.parent

def current_cpu():
    rows=subprocess.check_output(['/usr/bin/vmstat','-n','1','4'],text=True,
        env=dict(LC_ALL='C',PATH='/usr/bin:/bin'),timeout=12).splitlines()
    cap=effective_cpu()
    keys=rows[1].split()
    data=[list(map(int,row.split())) for row in rows[3:]]
    need(len(data)==3 and all(len(r)==len(keys) for r in data))
    sums={k:sum(r[keys.index(k)] for r in data) for k in ('id','wa','si','so','bi','bo')}
    need(cap*sums['id']>=2*100*len(data))
    need(not all(r[keys.index('si')]+r[keys.index('so')]>0 for r in data))
    return dict(capacity=cap,load=os.getloadavg()[0],interval_sums=sums)

def leaf_bytes(pid,tick):
    r=Path('/proc')/str(pid)
    def identity():
        st=(r/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(r.stat().st_uid==os.getuid() and st[0] not in (b'Z',b'X') and int(st[19])==tick)
        need(not (r/'task'/str(pid)/'children').read_text().strip())
    def sizes(name,keys):
        fields={}
        with (r/name).open('rt') as stream:
            for line in stream:
                k,_,tail=line.partition(':')
                if k not in keys:continue
                v,u=tail.split()
                need(k not in fields and v.isdigit() and u=='kB')
                fields[k]=int(v)*1024
        return [fields[k] for k in keys]
    identity()
    anon,swap=sizes('status',('RssAnon','VmSwap'))
    private,pss=sizes('smaps_rollup',('Anonymous','Pss_Anon'))
    identity()
    return conservative(anon,swap,private,pss)
def conservative(anon,swap,private,pss):
    if swap or not 0<=pss<=private:return 0
    return max(0,min(anon,2*pss-private))
def own(v):
    # The independently bound slot identifies eligible leaves. No scan for extra processes.
    leaves=v.get('leaves',[])
    if not leaves or v['training_bytes']==0:return {}
    need(len(leaves)<=(2 if v['tag'][0]=='p' else 1))
    need(len({pid for pid,tick in leaves})==len(leaves))
    need(all(type(x) is int and x>0 for row in leaves for x in row))
    vals={}
    boot=Path('/proc/sys/kernel/random/boot_id')
    if boot.read_text().strip()!=BOOT:return {}
    pane,tree=live(v['tag'])
    need(pane==v['pane'])
    for pid,tick in leaves:
        if pid==pane or tree.get(pid)!=tick:continue
        try:vals[pid]=leaf_bytes(pid,tick)
        except (OSError,KeyError,ValueError,IndexError):continue
    a,b=live(v['tag'])
    need(a==pane and boot.read_text().strip()==BOOT)
    return {pid:vals[pid] for pid,tick in leaves if pid in vals and b.get(pid)==tick}
def allocations(v,credit30):
    # The externally authenticated slot binds the release receipt and residual commitments.
    # A missing PID, a time limit or a zero credit never releases the 94 GiB.
    returned=v.get('k6_return')
    other=v['other_unfunded_bytes']
    need(type(other) is int and other>=0)
    if returned is None:
        credit=credit30(dict(boot=BOOT,k6_tick=31464776,credit_anon=True))
        need(0<=credit<=70*G)
        return 94*G+other,credit
    need(returned['decision']=='RETURNED' and returned['boot']==BOOT and
         returned['pid']==3654495 and returned['tick']==31464776 and
         returned['released_bytes']==94*G and returned['t1_reconciled'] is True)
    need(re.fullmatch('[a-f0-9]{64}',returned['terminal_sha']) and
         re.fullmatch('[a-f0-9]{64}',returned['release_sha']))
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==BOOT)
    try:Path('/proc/3654495').stat()
    except ProcessLookupError:pass
    except FileNotFoundError:pass
    else:raise ValueError('K6 release conflict')
    return other,0
def headroom(v,available30,credit30):
    stage(v,True)
    before=own(v)
    reserved,credit=allocations(v,credit30)
    ram=available30()
    after=own(v)
    stage(v,True)
    actual=min(v['training_bytes'],sum(min(x,after.get(i,0)) for i,x in before.items()))
    required=reserved+v['training_bytes']+v['trace_bytes']-credit-actual
    need(ram>=required)
    return dict(ram=ram,credit=credit,training_credit=actual,reserved=reserved,required=required)

dst=HOME/'MT_CL1330_TRACE_06'
need(absent(dst))
job=HOME/'MT_CL1330_06';prev=HOME/ORIG['06'][2];diag=HOME/'MT_CL1330_DIAG_06'
for r in (job,prev,diag,HOME/ORIG['06'][4],(HOME/ORIG['06'][4]).parent,HOME/'cl1284_mtr06_gpu0',HOME/'cl1286_mtr06_gpu0'):
 need(absent(r/'COMMON_STOP'))
need(absent(job/'HOLD',prev/'HOLD',diag/'HOLD'))
need(read(job/'EXIT')==b'0\n' and read(job/'receipt').splitlines()[-1]==b'SEALED 06 '+ORIG['06'][-1].encode())
read(prev/'START',ORIG['06'][-2])
read(diag/'START','5ec9dee6261216dd14d8afc7480222e1399d5c732b7aadbf209a1eb322b37e55')
read(diag/'CLOSED','0469664ce58e8d1e0da2c26bf5000a16197523a2806b16a5f8e9a36cceb1e627')
need(read(diag/'EXIT')==b'0\n')
print('unused no_hold original_admin_ok')
for tag in ('p06','c06','p07'):
 folder=ROOT/('202610'+tag[1:]+('_predict' if tag[0]=='p' else '_pair'))
 need((ROOT/(folder.name+'.grant.json')).is_file() and read(ROOT/(tag+'.exit'))==b'0\n')
 print(tag,sha(read(folder/'CLOSED.json')))
folder=ROOT/'20261007_pair'
grant='58513d13abcbe0995cb686b2d72ab74beee01c4732a4590fe15d8536c1614641'
g=json.loads(read(ROOT/'20261007_pair.grant.json',grant))
need(g['schedule']==SCHEDULE and g['sharing']==SHARING)
a=read(folder/'START.json')
print('c07',grant,sha(a),json.loads(a)['time_ns'],g['expires_ns'])
if not absent(ROOT/'c07.exit',folder/'EXIT.json'):
 print('HANDOFF');sys.exit()
pane,tree=live('c07')
leaves=[[i,t] for i,t in tree.items() if i!=pane and not Path('/proc',str(i),'task',str(i),'children').read_text().strip()]
print('pane',pane,'leaves',leaves)
v=dict(run='MT-CL1308-a02',tag='c07',start=sha(a),grant=grant,pane=pane,leaves=leaves if len(leaves)==1 else [],training_bytes=8*G,trace_bytes=10*G,other_unfunded_bytes=0,until_ns=g['expires_ns'])
stage(v,True)
print('stage_ok',time.time_ns())
print('cpu',current_cpu())
before=own(v);print('before',before);credit=credit30(dict(boot=BOOT,k6_tick=31464776,credit_anon=True));ram=available30();after=own(v)
used=min(8*G,sum(min(x,after.get(i,0)) for i,x in before.items()))
print('after',after,'ram',ram,'k6',credit,'own',used,'net',ram+credit+used-112*G)
stage(v,True)
print('epoch',time.time_ns())
ADMIN
nvidia-smi -i 0 --query-gpu=uuid,driver_version,memory.free,utilization.gpu --format=csv,noheader
nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader,nounits | wc -l
date -Is

;;
esac
