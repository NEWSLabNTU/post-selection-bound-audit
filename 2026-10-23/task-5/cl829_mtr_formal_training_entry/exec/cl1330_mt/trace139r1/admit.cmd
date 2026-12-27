set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
/usr/bin/python3 -IBS - <<'ADMIN'
import sys,types
def module(name,src):
    m=types.ModuleType(name)
    sys.modules[name]=m
    exec(compile(src,name,'exec'),m.__dict__)
module('bound','def need(b):\n    if not b:raise ValueError("state")\nimport os,sys,socket,stat,time,json,hashlib\nfrom pathlib import Path\nHOME=Path(\'/home/thsxw\')\nREQUEST=\'bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb\'\nOWNER=\'aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2\'\nORIG={\n\'06\':(\'newslab-server-241\',\'06\',\'cl1286_mtr06_gpu0.CL1330\',\'CAUSE\',\'cl1286_mtr06_gpu0/diagnostics\',\n\'233e5b9e8a2b7833fa4b20bbe09bbb382655519aa7bb696d419faeaa9cb49a11\',\'c2619323bacfac3f697c637ffc86673c16ad6bc3177e6cc6605f3a3447568908\'),\n\'07\':(\'newslab-server139\',\'07B\',\'MT139-CL1311-07-a01.CL1330_07B\',\'SUPPLEMENT\',\'MT139-CL1311-07-a01/audit/diagnostics\',\n\'a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e\',\'654a5d13c017fb32d12a0d526986242200c3f680ff3a9c4a6f9adc31db67cc46\')}\ndef enc(x):return (json.dumps(x,sort_keys=True,separators=(\',\',\':\'),allow_nan=False)+\'\\n\').encode()\ndef sha(b):return hashlib.sha256(b).hexdigest()\ndef stamp(v):return v.st_dev,v.st_ino,v.st_size,v.st_mtime_ns,v.st_ctime_ns\ndef read(p,pin=None):\n    need(p.resolve(strict=True)==p)\n    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),\'rb\') as f:\n        st=os.fstat(f.fileno())\n        need(stat.S_ISREG(st.st_mode) and st.st_uid==os.getuid() and st.st_size<64*2**20)\n        b=f.read()\n        need(len(b)==st.st_size and stamp(st)==stamp(os.fstat(f.fileno()))==stamp(p.lstat()))\n    if pin is not None:need(sha(b)==pin)\n    return b\n')
module('terminal07','"""Administrative proof only. No request for the original terminal or any prediction."""\nimport hashlib,json,os,re\nfrom pathlib import Path\nHOME=Path(\'/home/thsxw\')\nRUN=\'MT139-CL1311-07-a01\'\nNEXT=\'MT139-CL1311-08-a01\'\nOLD=HOME/RUN\nV=HOME/(RUN+\'.CL1324\')\nB=HOME/(RUN+\'.CL1330_07B\')\nA=HOME/(RUN+\'.CL1330\')\nJOB=HOME/\'MT_CL1330_07B\'\nBASE=HOME/(RUN+\'.CL1330_08\')\nRES=BASE/\'reserved\'\nTRANSFER=\'d19ad556e7186c3d92715e74207e3aeffec5bdf3694fcb85a1e342e0040a425d\'\nAUTH=\'a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e\'\nPRIOR={\'START\':\'bd9b695bc51e120324cf2c15dd631fe5e076ebb7310cd8583a7cf4194c914fbf\',\'HOLD\':\'c6fa9d5b3e6a81eb934e23d0078de19ca9a4c88e8bb2cccbb26f9e82aeef7157\',\'EXIT\':\'4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865\'}\ndef need(ok):\n    if not ok:raise ValueError(\'exception not established\')\ndef sha(b):return hashlib.sha256(b).hexdigest()\ndef enc(z):return (json.dumps(z,sort_keys=True,separators=(\',\',\':\'),allow_nan=False)+\'\\n\').encode()\ndef read(p):\n    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid() and p.stat().st_nlink==1)\n    need(not p.stat().st_mode&0o022 and p.stat().st_size<=2**20)\n    return p.read_bytes()\ndef obj(p):\n    b=read(p);v=json.loads(b);need(enc(v)==b);return v\ndef guard():\n    for p in (OLD,V,V/\'reserved\',A,B,JOB,BASE,RES,BASE/\'journal\'):\n        need(not os.path.lexists(p/\'COMMON_STOP\'))\n    for p in (B,JOB,BASE,RES,BASE/\'journal\'):\n        need(not os.path.lexists(p/\'HOLD\'))\n    for p in (V/\'clearance.json\',HOME/(RUN+\'.CL1323\'),A/\'SUPPLEMENT\',OLD/\'CLOSED.json\'):\n        need(not os.path.lexists(p))\n    need({p.name for p in (V/\'reserved\').iterdir()}=={\'transfer\',\'HOLD\'})\n    for p,h in LOCKS.items():need(sha(read(p))==h)\nLOCKS={\n V/\'reserved/transfer\':TRANSFER,V/\'reserved/HOLD\':\'0564fd5f62777a5acf9995afee98abae83588e06a5d4dbbdd8934d88fe4e69bf\',\n OLD/\'HOLD\':\'297caca2f9d65eca6bf97e36f2e9377b73e65f02628e1312da4e8f80f271d80b\',\n OLD/\'EXIT\':PRIOR[\'EXIT\'],OLD/\'certificate_produce.exit\':\'19783fabdb64e8374c99b43d728c49aa158df6d6aee86059e6d96b8d212f82f6\',\n OLD/\'START.json\':\'fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf\',\n OLD/\'formal.json\':\'854c66e9de4145374dd93d775f4b46958e61619c661caf2a3edafa61a8c1e3c5\',\n OLD/\'release.json\':\'c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d\',\n A/\'START\':PRIOR[\'START\'],A/\'HOLD\':PRIOR[\'HOLD\'],HOME/\'MT_CL1330_07/EXIT\':PRIOR[\'EXIT\']}\n')
module('budget30',"import os,time\nfrom pathlib import Path\nUID=1000090\ndef available30():\n    value=int(next(row.split()[1] for row in Path('/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024\n    base=Path('/sys/fs/cgroup')\n    sub,=[row[4:] for row in Path('/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]\n    cur=base/sub\n    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')\n    while True:\n        for n in ('memory.max','memory.high'):\n            if (cur/n).exists():\n                x=(cur/n).read_text().strip()\n                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))\n        if cur==base:return value\n        cur=cur.parent\n\n")
"""139 only. Administrative handback and accounting. No worker, scoring or model input."""
import json,os,re,socket,sys,time,subprocess,math
from pathlib import Path
from bound import HOME,need,read,sha,enc,ORIG
from budget30 import available30
import terminal07 as old

START='4dbec96c9242c625f652c0002c60dd5d6c5bc5b371f27e04dbaccc48c1f24f27'
ISSUE='8cf7b14a80564bf96f09443c68cb69ee30629acb707691d7be18f4d6edc3d463'
REL='1f340a2439735e9e20aeab8c2b31e211f93349a957fd9cdefda49bf7892d4699'
SAMPLE='6210857aa18ffef9b71a87e8d1bb4872b9e9871601abd7058bd9b7f134cf3d62'
CARD='GPU-e60def5c-10c0-7af4-fe88-85515bcea7f6'
DRIVER='580.105.08'
TRACE=HOME/'MT_CL1330_TRACE_07'
DIAG=HOME/'MT_CL1330_DIAG_07'
NEXT=HOME/old.NEXT
G=1<<30
def digest(s):return type(s) is str and re.fullmatch('[a-f0-9]{64}',s)
def no(p):need(not os.path.lexists(p))
def old_locks():
    old.guard()
    for d in (DIAG,old.OLD/'audit',old.OLD/'audit/diagnostics',NEXT,TRACE):
        no(d/'COMMON_STOP')
    no(old.OLD/'cold/certificate/RUNTIME_END.json')
    no(NEXT/'HOLD')
    no(TRACE/'HOLD')
    read(old.B/'START',old.AUTH)
    need(read(old.JOB/'EXIT')==b'0\n' and read(old.JOB/'receipt').splitlines()[-1]==b'SEALED 07B '+ORIG['07'][-1].encode())
    for n,h in [('START','6606b0b9cf64fe9ac96fdbd87ed5e11ba2427e4354107f4758f7f8f916c6cb9a'),
                ('EXIT','97b912eb4a61df5f806ca6239dde3e1a4f51ad20aced1642cbb83dc510a5fa6b'),
                ('HOLD','b98b799a64d4c0bc1b589f4c7b443dbd8c95f9862f604fb613e937d6aaa3eaf7'),
                ('CLOSED','6579ddf1fcc1b3ffbf1a94e54ddaf232f0650fed2deda7cea6c4e115942392f1')]:
        read(DIAG/n,h)
    read(old.RES/'issue08.once',ISSUE)
    read(NEXT/'START.json',START)
    read(NEXT/'release.json',REL)

def validate_close(z):
    need(z['start']==START and z['status']=='ADMIN_CLOSED' and z['scientific_release'] is False)
    x=z['exception']
    need(x['production_only'] is True and x['science07']=='NOT_ACCEPTED' and x['common']=='UNRESOLVED')
    need(x['closed']==ORIG['07'][-1] and x['C_exit']==1 and x['C_end']=='UNKNOWN')
    arms=z['arms']
    need(set(arms)=={'formal','certificate'})
    for role,a in arms.items():
        need(a['counts']==[5858,3150786] and digest(a['runtime_end']))
        need(set(a['pins'])=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'})
        need(all(digest(h) for h in a['pins'].values()))
        p,q=a['stages']
        need(p['pid']!=q['pid'] and q['pins']==a['pins'] and p['pins']=={k:h for k,h in a['pins'].items() if k!='READBACK.json'})
        for e,phase in [(p,'produce'),(q,'original_readback')]:
            need(e['stage']==role+'_'+phase and type(e['rc']) is int and e['rc']==0 and e['runtime_end']==a['runtime_end'])
    need(arms['formal']['runtime_end']==arms['certificate']['runtime_end'])
    need(sha(enc(arms['formal']))=='0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439')

def returned():
    old_locks()
    if not os.path.lexists(NEXT/'EXIT'):return None
    need(read(NEXT/'EXIT')==b'0\n')
    raw=read(NEXT/'CLOSED.json')
    z=json.loads(raw)
    need(raw==enc(z))
    validate_close(z)
    for role,arm in z['arms'].items():
        need(read(NEXT/(role+'.json'))==enc(arm))
        for e in arm['stages']:
            need(read(NEXT/(e['stage']+'.exit'))==enc({k:e[k] for k in ('stage','pid','rc','begin','end','log')}))
    return sha(raw)

def boot():return Path('/proc/sys/kernel/random/boot_id').read_text().strip()
def query():
    row=subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-gpu=index,uuid,driver_version,memory.free',
        '--format=csv,noheader,nounits'],text=True,timeout=15).strip()
    i,g,d,f=map(str.strip,row.split(','))
    need((i,g,d)==('0',CARD,DRIVER))
    return int(f)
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
def sample(h):
    import resource
    f=query();ram=available30()
    lines=subprocess.check_output(['/usr/bin/vmstat','-n','1','4'],text=True,
        env=dict(LC_ALL='C',PATH='/usr/bin:/bin'),timeout=12).splitlines()
    keys=lines[1].split()
    rows=[list(map(int,r.split())) for r in lines[3:]]
    need(len(rows)==3 and all(len(r)==len(keys) for r in rows))
    usage={k:[r[keys.index(k)] for r in rows] for k in ('id','wa','si','so','bi','bo')}
    disk=os.statvfs(HOME)
    need(os.access(HOME,os.W_OK|os.X_OK))
    return dict(run=old.RUN,start08=START,closed08=h,issue08=ISSUE,boot=boot(),gpu=CARD,driver=DRIVER,
        free_mib=min(f,query()),ram=min(ram,available30()),space=disk.f_bavail*disk.f_frsize,
        inodes=disk.f_favail,fd=resource.getrlimit(resource.RLIMIT_NOFILE)[0],cores=effective_cpu(),
        load1=os.getloadavg()[0],epoch_ns=time.time_ns(),**usage)

def fits(a,ram=0,mib=0):
    need(a['gpu']==CARD and a['driver']==DRIVER)
    for k in ('id','wa','si','so','bi','bo'):
        need(len(a[k])==3 and all(type(x) is int and x>=0 for x in a[k]))
    return (a['free_mib']>=12288+mib and a['ram']>=16*G+ram and a['space']>G and a['inodes']>128 and a['fd']>=128
            and math.isfinite(a['cores']) and a['cores']*sum(a['id'])>=300
            and not all(i+o>0 for i,o in zip(a['si'],a['so'])) and sum(a['wa'])<300)

def observe():
    need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==1000090)
    no(TRACE)
    h=returned()
    if h is None:return dict(state='PENDING')
    a=sample(h)
    no(TRACE)
    need(returned()==h)
    return dict(a,state='READY' if fits(a) else 'DEFERRED')


try:
    result=observe()
except BaseException:
    result=dict(state='STOP')
sys.stdout.buffer.write(enc(result))
if result['state']=='STOP':sys.exit(1)
ADMIN
