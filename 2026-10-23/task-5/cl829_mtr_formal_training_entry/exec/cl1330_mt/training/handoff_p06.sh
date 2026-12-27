set -eu
date -Is
state=$(/usr/bin/python3 -IBS - p06 2fc9dd4d3b915f236665a84913f0429d4474bd8e97553564acc5b15e52ccdebe <<'RECEIPT'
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
vmstat 1 2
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
    pid=cmd('tmux','list-panes','-t','MT_CL1308_a02_p06','-F','#{pane_pid}')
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
try:
 a,b=own()
 row=smi('gpu=uuid,driver_version,memory.used,memory.free,utilization.gpu')
 apps=smi('compute-apps=pid,used_gpu_memory').splitlines()
 c,d=own()
 assert a==c
 print('GPU',row,'count',len(apps))
 for line in apps:
  p,m=map(int,line.split(','))
  if p in b and b[p]==d.get(p):print('p06_pane',a,'worker',p,'tick',b[p],'used_mib',m)
except (OSError,ValueError,AssertionError,subprocess.SubprocessError):print('NO_STABLE_SAMPLE')
ACTIVE
fi
