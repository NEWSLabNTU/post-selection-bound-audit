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
def previous():
    # This failed parent is immutable. Never accept its previous WAIT as eligibility.
    base=HOME/'MT_CL1330_ORDER_HIGH_07'
    code=HOME/'MT_CL1330_ORDER_HIGH_07_code'
    arm=base/'formal'
    for p,h in (
        (code/'FILES','f103d4e107232e9b6147450159c84213bf0ae628666fd1ab3a82085ae0d09aed'),
        (code/'grant.json','73d7b93c43d9664bfe3ed748991ece5bb5a9a193f44f5992c08b3142dee18f1e'),
        (arm/'START','531d98bc5dfa96b4ad36256c8b4f495d570bcc1fa9dc090c7dad23cdf5d35de9'),
        (arm/'produce.exit','36a18634e27edff448b58ca2a6baf6dd866986eaf9cb8969d424f23dc0c7cd94'),
        (base/'HOLD','8e79dbe96a43d052e59e2dd3a47ba2caf2a7be56b6850c7f5fcb2f7bb790c8f0')):
        read(p,h)
    need(read(code/'EXIT')==read(base/'EXIT')==b'1\n')
    for p in (base/'CLOSED',base/'DEFERRED',base/'certificate',arm/'PRODUCED',
              arm/'HOST_CHECK_RECEIPT.json',arm/'verify.exit',arm/'CLOSED',
              HOME/'MT_CL1330_ORDER_HIGH_08',HOME/'MT_CL1330_ORDER_HIGH_08_code'):
        need(not os.path.lexists(p))
    for name in ('R3_07','R3_07_code','R3_08','R3_08_code'):
        need(not os.path.lexists(HOME/('MT_CL1330_ORDER_HIGH_'+name)))
def guard(s,g):
    need(g['from_ns']<=time.time_ns()<g['until_ns'])
    for old in ('MT_CL1330_ORDER_HIGH_07','MT_CL1330_ORDER_HIGH_07_code'):
        need(not os.path.lexists(HOME/old/'COMMON_STOP'))
    folders=[D,dest(s)]
    if s=='06':
        folders.extend(HOME/p for p in ['cl1284_mtr06_gpu0','cl1286_mtr06_gpu0',PREV[s][0],'MT_CL1330_06','mtr_formal_241/mt_cl1308_a02'])
    else:folders.extend([HOME/PREV['07'][0],HOME/'MT139-CL1311-08-a01'])
    for old in ('MT139-CL1311-07-a01','MT139-CL1311-07-a01.CL1330','MT139-CL1311-07-a01.CL1324','MT139-CL1311-07-a01.CL1330_08'):
        need(not os.path.lexists(HOME/old/'COMMON_STOP'))
    for p in folders:
        need(not os.path.lexists(p/'COMMON_STOP') and not os.path.lexists(p/'HOLD'))
def physical(s):
    code=RUN['06']/'code' if s=='06' else A/'shared/code'
    w=code/'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work'
    for p,h in [(code/'derived/womd_throughput_gpu0.py','f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2'),
                (w/'entry.py','3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe'),
                (w/'editor.py','048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259'),
                (w/'mtr_adapter.py','34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5')]:
        read(p,h)
    if s=='06':
        read(HOME/PREV[s][0]/'START',PREV[s][-1])
        need(read(HOME/'MT_CL1330_06/EXIT')==b'0\n')
        need(read(HOME/'MT_CL1330_06/receipt').splitlines()[-1]==b'SEALED 06 c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908')
        for path,h in [('cl1284_mtr06_gpu0','0e916b6be685ef2753d3de280a8629c3f1d5a42f22e52c807fb8fe20ea3a5f8d'),
                       ('cl1286_mtr06_gpu0','3fd10a2726a2214d04a66b22b9f53b950f306ca6a967cba73bfe3cb4261b22af')]:
            need(read(HOME/path/'EXIT.txt',h).split()[:2]==[b'EXIT',b'0'])
    else:
        if s=='08':read(RUN[s]/'s08_parts.py','75411eec6de669b5282a5db2f2a150a8b995459bb00e21e640c40c774c010e21')
        read(RUN[s]/('production_s'+s+'.py'),{'07':'102ff3e833be49e947eeb1ad59d338b9908711fb19ed6dcb8d4ff0dd8ff8f9d0',
            '08':'87bd678a70908c7746c4c765e61e425669dc51e99ba075635aa6b8dc96717c60'}[s])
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

import os,subprocess
from pathlib import Path
def need(ok):
    if not ok:raise ValueError("cpu")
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
    ready=cap*sums['id']>=2*100*len(data)
    ready=ready and not all(r[keys.index('si')]+r[keys.index('so')]>0 for r in data)
    return dict(ready=ready,capacity=cap,load=os.getloadavg()[0],interval_sums=sums)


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

def resident():
    active()
    rows=subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-compute-apps=pid,used_gpu_memory',
        '--format=csv,noheader,nounits'],text=True,timeout=10).splitlines()
    v,=[int(line.split(',')[1]) for line in rows if line.split(',')[0].strip()=='3217429']
    active()
    need(0<v<=12288)
    return v

def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()

def go():
    need(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server139')
    need(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and sys.argv==['-'])
    g=dict(from_ns=1797784341835774059,until_ns=1798473540000000000)
    previous();guard('08',g)
    no(D);no(dest('08'))
    physical('08')
    need((RUN['08']/'s07').resolve(strict=True)==A)
    read(NEXT/'START.json',START)
    read(NEXT/'code/env.sha256','a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034')
    need((A/'runtime/bin/python').resolve(strict=True)==A/'runtime/bin/python3.10')
    read(A/'runtime/bin/python3.10','181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
    cpu=current_cpu()
    if os.path.lexists(NEXT/'EXIT'):
        need(read(NEXT/'EXIT')==b'0\n' and (NEXT/'CLOSED.json').is_file())
        phase='exit0_pending_full_verification';used=None
    elif any(os.path.lexists(NEXT/n) for n in ('certificate_produce.exit','CLOSED.json','certificate_original_readback.task')):
        phase='transition';used=None
    else:
        used=resident()
        phase='active'
    uid,driver,free=map(str.strip,subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-gpu=uuid,driver_version,memory.free','--format=csv,noheader,nounits'],text=True,timeout=8).split(','))
    need((uid,driver)==GPU['08'])
    st=os.statvfs(HOME)
    avail=available30()
    if used is not None:active()
    no(D);no(dest('08'));guard('08',g)
    return dict(old_exit=1,old_hold=True,unused=True,environment=True,c_phase=phase,c_mib=used,available=avail,net_after24=avail-24*G,
                free_mib=int(free),gpu=uid,driver=driver,cpu=cpu,bytes=st.f_bavail*st.f_frsize,inodes=st.f_favail,fd=resource.getrlimit(resource.RLIMIT_NOFILE)[0],time_ns=time.time_ns())
try:print(json.dumps(go(),sort_keys=True))
except BaseException as e:
    print(type(e).__name__,sys.exc_info()[2].tb_lineno);sys.exit(47)
