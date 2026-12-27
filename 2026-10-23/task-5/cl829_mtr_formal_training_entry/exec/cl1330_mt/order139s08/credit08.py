"""One reserved directory per seed. No polling, deletion or restart."""
import os,sys,json,stat,hashlib,time,socket,subprocess,re,resource
from pathlib import Path
D=Path("/home/thsxw/MT_CL1330_ORDER_HIGH_S08_08_code")
HOME=Path('/home/thsxw')
G=1<<30
A=Path('/var/tmp/thsxw_mtr_womd07_139_20261210')
RUN={'06':HOME/'mtr_formal_241/throughput06_20261206','07':A,'08':Path('/var/tmp/thsxw_mtr_womd08_139_20261212')}
GPU={'06':('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f','610.57.04'),
     '07':('GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6','580.105.08')}
GPU['08']=GPU['07']
PREV={'06':('cl1286_mtr06_gpu0.CL1330','CAUSE','233e5b9e8a2b7833fa4b20bbe09bbb382655519aa7bb696d419faeaa9cb49a11'),
      '07':('MT139-CL1311-07-a01.CL1330_07B','SUPPLEMENT','a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e')}
OWNER='cbb2d4af1b3b9fc1ffedebf3adc8f334366c72a0b473f23607e683e6d9bfd06b'
REQUEST='e3216f88cb7dfcb873d9c3f1eceb885f61eb1e10dc7e80fb789e5b7882ea2d1e'
def need(ok):
    if not ok:raise ValueError('hold')
def dest(s):return HOME/('MT_CL1330_ORDER_HIGH_S08_'+s)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def enc(x):return (json.dumps(x,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def read(p,pin=None):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid())
    raw=p.read_bytes()
    if pin is not None:need(sha(raw)==pin)
    return raw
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

import os,subprocess
from pathlib import Path

NEXT=HOME/'MT139-CL1311-08-a01'
START='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27'
def no(p):need(not os.path.lexists(p))
BOOT='b35a1891-b2cd-4c17-b713-602f9e4d28bc'
def active():
    need(boot()==BOOT)
    for n in ('HOLD','COMMON_STOP','EXIT','CLOSED.json','certificate_produce.exit',
              'certificate_produce.done','certificate_original_readback.task'):
        no(NEXT/n)
    need(json.loads(read(NEXT/'PARENT'))==4021607 and json.loads(read(NEXT/'certificate_produce.pid'))==3217429)
    need(json.loads(read(NEXT/'certificate_produce.task'))==dict(stage='certificate_produce',parent=4021607,start=START))
    read(NEXT/'formal.json','0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439')
    for pid,tick in ((4021607,1141562446),(3217429,1142361740)):
        p=Path('/proc')/str(pid)
        need(p.stat().st_uid==1000090)
        z=(p/'stat').read_bytes().rsplit(b')',1)[1].split()
        need(z[0] not in (b'Z',b'X') and int(z[19])==tick and (pid==4021607 or int(z[1])==4021607))

def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()


def group(pid):
    path=Path('/proc')/pid
    need(path.stat().st_uid==1000090)
    v=(path/'cgroup').read_bytes()
    need(v.startswith(b'0::/') and len(v.splitlines())==1)
    return v
def point():
    active()
    groups=[group(i) for i in ['4021607','3217429','self']]
    need(groups[0]==groups[1])
    def sizes(name,keys):
        z={}
        with (Path('/proc/3217429')/name).open() as f:
            for line in f:
                k,_,item=line.partition(':')
                if k not in keys:continue
                v,u=item.split()
                need(v.isdigit() and u=='kB' and k not in z)
                z[k]=int(v)*1024
        return [z[k] for k in keys]
    anon,swap=sizes('status',('RssAnon','VmSwap'))
    total,pss=sizes('smaps_rollup',('Anonymous','Pss_Anon'))
    active();need(0<=pss<=total and swap==0)
    return groups,[anon,swap,total,pss,max(0,min(anon,2*pss-total))]
def go():
    need(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server139')
    read(D/'grant.json','0e92d90f7a2215ca66b902b6562234f439d1234f94325b22f750324f08e4c5eb')
    read(NEXT/'START.json',START)
    def waiting():
        return not any(os.path.lexists(p) for p in [D/'EXIT',dest('08')/'formal/START',dest('08')/'HOLD',dest('08')/'EXIT'])
    if not waiting():return dict(skipped=True)
    if available30()>=40*G:return dict(naturally_enough=True)
    first,a=point()
    val=available30()
    last,b=point()
    need(first==last and waiting())
    same=first[0]==first[2]
    credit=min(a[-1],b[-1],24*G) if same else 0
    return dict(time_ns=time.time_ns(),confirmed_C_parent_same=True,same_as_admin=same,first=a,last=b,available=val,credit=credit,nominal=val-40*G,after=val-40*G+credit)
try:print(json.dumps(go()))
except BaseException as e:print(type(e).__name__,0);sys.exit(47)
