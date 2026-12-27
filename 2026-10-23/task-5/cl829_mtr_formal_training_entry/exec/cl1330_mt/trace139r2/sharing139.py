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

JOINT='4e1317db361ede3bcc0a00908f2284fb99d6473b1d48db21f42afb49f6e0b232'
NOW=1797782323185479790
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
def sample():
    import resource
    c=resident();f=query();ram=available30()
    lines=subprocess.check_output(['/usr/bin/vmstat','-n','1','4'],text=True,
        env=dict(LC_ALL='C',PATH='/usr/bin:/bin'),timeout=12).splitlines()
    keys=lines[1].split()
    rows=[list(map(int,r.split())) for r in lines[3:]]
    need(len(rows)==3 and all(len(r)==len(keys) for r in rows))
    usage={k:[r[keys.index(k)] for r in rows] for k in ('id','wa','si','so','bi','bo')}
    disk=os.statvfs(HOME)
    need(os.access(HOME,os.W_OK|os.X_OK))
    return dict(run=old.RUN,start08=START,c_mib=min(c,resident()),issue08=ISSUE,boot=boot(),gpu=CARD,driver=DRIVER,
        free_mib=min(f,query()),ram=min(ram,available30()),space=disk.f_bavail*disk.f_frsize,
        inodes=disk.f_favail,fd=resource.getrlimit(resource.RLIMIT_NOFILE)[0],cores=effective_cpu(),
        load1=os.getloadavg()[0],epoch_ns=time.time_ns(),**usage)

def fits(a,ram=0,mib=0):
    need(a['gpu']==CARD and a['driver']==DRIVER)
    for k in ('id','wa','si','so','bi','bo'):
        need(len(a[k])==3 and all(type(x) is int and x>=0 for x in a[k]))
    return (0<a['c_mib']<=12288 and a['free_mib']>=12288+(12288-a['c_mib'])+mib and a['ram']>=40*G+ram and a['space']>G and a['inodes']>128 and a['fd']>=128
            and math.isfinite(a['cores']) and a['cores']*sum(a['id'])>=300
            and not all(i+o>0 for i,o in zip(a['si'],a['so'])) and sum(a['wa'])<300)

def ticket(raw,evidence,package,review):
    # Only this exact original four-sample observation. No new administrative or ledger read.
    s=json.loads(raw)
    need(sha(evidence)==JOINT and digest(package) and digest(review))
    fixed=dict(seed='07',run=old.RUN,resource_sha=JOINT,package=package,budget_sha=review,sample_sha=SAMPLE,
               sample_mib=6718,margin_mib=5570,trace_mib=12288,trace_bytes=16*G,upper_bound=False,
               continuous_window=True,cpu_io_ok=True,throughput_ok=True,priority_clear=True,
               start08=START,issue08=ISSUE,boot=BOOT,epoch_ns=NOW,from_ns=NOW,until_ns=NOW+2400*10**9,
               reserve_ns=600*10**9,parent_pid=4021607,parent_tick=1141562446,c_pid=3217429,c_tick=1142361740,
               windows=731,actions=438340,c_mib=6444,c_budget_mib=12288,c_bytes=24*G)
    for k in ('other_unfunded_bytes','other_unfunded_mib'):
        need(type(s[k]) is int and s[k]>=0);fixed[k]=s[k]
    need(raw==enc(fixed) and 51094290432>=40*G+s['other_unfunded_bytes']
         and 25656>=12288+(12288-6444)+s['other_unfunded_mib'])
    return s

def live(s,initial):
    old_locks()
    active()
    if initial:
        a=sample()
        need(fits(a,s['other_unfunded_bytes'],s['other_unfunded_mib']))
    else:
        # The 07 reservation is now in use. Do not charge it again.
        query()
    active()
    now=time.time_ns()
    need(s['from_ns']<=now and now+(s['reserve_ns'] if initial else 1)<=s['until_ns'])
    if initial:return a
