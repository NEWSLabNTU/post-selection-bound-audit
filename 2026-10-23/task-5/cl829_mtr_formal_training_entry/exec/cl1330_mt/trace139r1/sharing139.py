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

def ticket(raw,evidence,package,review):
    s=json.loads(raw);a=json.loads(evidence)
    need(raw==enc(s) and evidence==enc(a) and a['state']=='READY')
    need(digest(a['closed08']) and a['start08']==START and a['issue08']==ISSUE and a['run']==old.RUN)
    need(digest(package) and digest(review))
    fixed=dict(seed='07',resource_sha=sha(evidence),package=package,budget_sha=review,sample_sha=SAMPLE,
               sample_mib=6718,margin_mib=5570,trace_mib=12288,trace_bytes=16*G,upper_bound=False,
               continuous_window=True,cpu_io_ok=True,throughput_ok=True,priority_clear=True)
    for k in ('run','start08','closed08','issue08','boot','epoch_ns'):fixed[k]=a[k]
    need(type(a['epoch_ns']) is int and a['epoch_ns']>0)
    fixed.update(from_ns=a['epoch_ns'],until_ns=a['epoch_ns']+2400*10**9,reserve_ns=600*10**9)
    for k in ('other_unfunded_bytes','other_unfunded_mib'):
        need(type(s[k]) is int and s[k]>=0);fixed[k]=s[k]
    need(raw==enc(fixed) and fits(a,s['other_unfunded_bytes'],s['other_unfunded_mib']))
    return s

def live(s,initial):
    need(boot()==s['boot'])
    if initial:
        a=sample(s['closed08'])
        need(fits(a,s['other_unfunded_bytes'],s['other_unfunded_mib']))
    else:
        # The approved reservation is in use. Verify device identity without charging it twice.
        query()
    need(returned()==s['closed08'])
    now=time.time_ns()
    need(s['from_ns']<=now and now+(s['reserve_ns'] if initial else 1)<=s['until_ns'])
    if initial:return a
