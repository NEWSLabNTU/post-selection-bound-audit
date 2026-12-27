"""CL1311. Site admission and worker-side checks on the one authorized host."""
import ctypes,errno,os,subprocess,shutil,csv,io,sys
from pathlib import Path
from pair139 import A,B,GPU,PREVIOUS,INPUT,need,env,four,digest,read,encode
from placement import capacity,ARRAY_BYTES
from evidence import sha_file

CODE=Path(__file__).resolve().parent
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h')
TMP=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/vt')
PY=A/'runtime/bin/python'
OWNER='102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae'
REQUEST='31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994'
CLAIMS='56196e83b018293be4a9e4fe8db412ed36bd4e577de4642bfaabeedb9d6cd580'
ENV='a6106c6bbf1976058069bb0b0988e22687c514b8eed60639eb2c000d013069f0'
def name(s):
    need(s in PREVIOUS)
    return 'MT139-CL1311-'+s+'-a01'
def base(s):return HOME/name(s)
def cmd(*args):
    return subprocess.check_output(args,text=True,env={'PATH':'/usr/bin:/bin','LC_ALL':'C'}).strip()
def stop_check(s):
    from terminal07 import A,B,V,JOB,BASE,RES
    for p in (base('07'),base(s),A,B,V,V/'reserved',JOB,BASE,RES,BASE/'journal'):
        if p not in (base('07'),A,V/'reserved'):need(not os.path.lexists(p/'HOLD'))
        need(p.is_dir() and p.resolve()==p and not os.path.lexists(p/'COMMON_STOP'))
    return True

def verify_package(s):
    need(CODE==base(s)/'code' and CODE.resolve()==CODE and Path(sys.executable)==PY)
    need(os.getuid()==os.geteuid()==HOME.stat().st_uid and cmd('id','-un')=='thsxw')
    for p in (CODE,base(s),HOME):
        need(p.resolve()==p and p.stat().st_uid==os.getuid() and p.stat().st_mode&0o077==0)
    files={f:h for h,f in (line.split('  ') for line in (CODE/'PACKAGE.sha256').read_text().splitlines())}
    need(set(files)|{'PACKAGE.sha256'}=={p.name for p in CODE.iterdir()})
    for f,h in files.items():
        p=CODE/f
        need(p.is_file() and p.resolve()==p and sha_file(p)==h)
    need(files['env.sha256']==ENV and files['BINDINGS.tsv']=='9bcc1d57cc7d5b704651687eb2eae8ba33bf601d972384db406d50621ed57600')
    need(files['AFTER06.tsv']=='aba579e4785d636af4fd66bd4d9547916ef2fe80fa6c3846a0cd50a9e25e1af4')
    need((files['OWNER_139_CL1311.txt'],files['REQUEST_139_CL1311.md'],files['CLAIMS_REQUEST_139_CL1311.txt'])==(OWNER,REQUEST,CLAIMS))
    return sha_file(CODE/'PACKAGE.sha256')

def verify_build(s):
    return 'f208903dc538c77177e906f5933be9fdfe742f4a1424e2b34203c8761b994bae';root=A if s=='07' else B
    need(A.resolve()==A and root.resolve()==root and INPUT.resolve()==INPUT)
    need(PY.resolve()==PY.with_name('python3.10') and (s=='07' or (B/'s07').resolve()==A))
    raw=(root/'production/formal/RUN_IDENTITY.json')
    need(raw.resolve()==raw and sha_file(raw)==PREVIOUS[s])
    pins={}
    for line in (CODE/'env.sha256').read_text().splitlines():
        h,f=line.split('  ')
        p=Path(f)
        if p.parent!=root and not any(a in p.parents for a in (INPUT,A/'runtime',A/'shared')):continue
        need(p not in pins and p.is_file() and any(a in p.resolve().parents for a in (A,root)))
        pins[p]=h
    need(len(pins)==20728+(s=='08'))
    subprocess.run(['/usr/bin/sha256sum','--quiet','-c','-'],input=''.join(h+'  '+str(p)+'\n' for p,h in pins.items()).encode(),check=True)
    pin,=[p for p in csv.DictReader(io.StringIO((CODE/'BINDINGS.tsv').read_text(encoding='utf-8-sig')),delimiter='\t') if p['seed']=='202610'+s]
    hist=read(raw)
    for k in ('anchors_sha256','entry_sha256','mtr_source_sha256','nms_source_sha256','checkpoint_sha256','run_config_sha256'):
        need(pin[k] in pins.values() and hist['model'][k]==pin[k])
    need(pin['membership']=='8312a6bd8bde59ea38fe1e0af7347cd0135e23fbe2dba45e08d7c5323300d49d')
    need(pins[Path(pin['formal_ledger_path'])]==pin['checkpoint_sha256'])
    cfg=read(root/('config_s'+s+('_a0008' if s=='07' else '_a0004')+'.json'))
    fields={k:v['value'] for k,v in cfg['fields'].items()}
    need(cfg['mtr']['order']['sha256']==pin['order'] and fields['run_identity']==pin['run_identity'])
    need(fields['seed']==fields['data_order_seed']==int(pin['seed']) and fields['max_epochs']==int(pin['epoch'])==40)
    need(all(env(s)[k]==v for k,v in fields['required_process_env'].items() if k!='CUDA_VISIBLE_DEVICES'))
    need(hist['model']['checkpoint']==pin['formal_ledger_path'] and hist['s4b']['verdict']=='pass')
    need(hist['input_sha256']==pins[INPUT/'INPUT.json'] and hist['selection_sha256']==pins[INPUT/'SELECTION.json'])
    need(hist['training_record']['tensor_receipt_sha256']==pins[Path(pin['formal_ledger_path']+'.tensor_digests.json')])
    need(all(h in pins.values() for h in hist['launch_code'].values()))
    return digest(encode({str(p):h for p,h in pins.items()}))

def room30(p,now,free,busy,ram,credit,minimum,work):
    for k in ('from_ns','expires_ns','duration_ns','host_bytes'):
        if type(p[k]) is not int or p[k]<=0:return False
    if not (p['from_ns']<=now and now+p['duration_ns']<p['expires_ns']):return False
    if p['mode'] not in ('shared','exclusive','group_idle') or p['exclusive'] is not (p['mode']=='exclusive'):return False
    if busy and p['mode']!='shared':return False
    if p['cpu_io_ok'] is not True or p['priority_clear'] is not True:return False
    if p['mode']=='group_idle':
        if p['peak_mib'] is not None or p['margin_mib'] is not None or free<max(12288,minimum):return False
    elif not all(type(p[k]) is int and p[k]>0 for k in ('peak_mib','margin_mib')) or free<max(minimum,p['peak_mib']+p['margin_mib']):return False
    if not 0<=credit<=70*2**30:return False
    return ram>=p['host_bytes']+work-credit

def available30():
    value=int(next(row.split()[1] for row in Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/proc/meminfo').read_text().splitlines() if row.startswith('MemAvailable:')))*1024
    base=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/cg')
    sub,=[row[4:] for row in Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/proc/self/cgroup').read_text().splitlines() if row.startswith('0::/')]
    cur=base/sub
    if cur.resolve(strict=True)!=cur or not (cur==base or base in cur.parents):raise ValueError('cgroup')
    while True:
        for n in ('memory.max','memory.high'):
            if (cur/n).exists():
                x=(cur/n).read_text().strip()
                if x!='max':value=min(value,int(x)-int((cur/'memory.current').read_text()))
        if cur==base:return value
        cur=cur.parent

def assess30(p,query,uuid,initial):
    import time
    samples=[]
    for i in range(2):
        if i:time.sleep(1)
        row=query('--query-gpu=index,uuid,driver_version,memory.free,utilization.gpu')
        index,u,driver,free,util=map(str.strip,row.split(','))
        need((index,u,driver)==('0',uuid,'580.105.08'))
        busy=bool(query('--query-compute-apps=pid')) or int(util)>0
        now=time.time_ns()
        ram=available30()
        local=dict(p)
        if not initial:local['duration_ns']=1
        need(p['mode'] in ('shared','exclusive','group_idle'))
        need(room30(local,now,int(free),busy,ram,0,12288,0))
        samples.append([row,now,busy,ram])
    return dict(mode=p['mode'],samples=samples)

def gpu_idle(s,initial=False):
    if s=='08':
        path=HOME/'MT139-CL1311-07-a01.CL1330_08'/'reserved'
        data=read(path/'received')['resource']
        h=read(path/'approval.pins')['resource']
        need(digest(encode(data))==h and data['run']==name(s))
        if not initial:need(read(base(s)/'START.json')['site']['gpu']['resource_sha']==h)
        def query(arg):return cmd('nvidia-smi','-i','0',arg,'--format=csv,noheader,nounits')
        return dict(assess30(data['schedule'],query,GPU,initial),resource_sha=h)
    row=cmd('nvidia-smi','-i','0','--query-gpu=index,uuid,driver_version,memory.free,utilization.gpu','--format=csv,noheader,nounits')
    idx,u,driver,free,util=map(str.strip,row.split(','))
    need((idx,u,driver)==('0',GPU,'580.105.08') and int(free)>=12288 and int(util)==0)
    need(not cmd('nvidia-smi','-i','0','--query-compute-apps=pid','--format=csv,noheader,nounits'))
    return row

def disk(p,device,rot):
    dev,fs,opts=cmd('findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',str(p)).split()
    need(dev==device and fs=='ext4' and 'quota' not in opts and 'rw' in opts.split(','))
    need(cmd('lsblk','-no','ROTA',dev)==rot and os.access(p,os.W_OK|os.X_OK))
    lib=ctypes.CDLL(None,use_errno=True)
    for kind,who in enumerate((os.getuid(),os.getgid())):
        rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
        need(rc==-1 and ctypes.get_errno()==errno.ESRCH)
    need(os.statvfs(p).f_favail>=25000)
    return shutil.disk_usage(p).free


WD=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/wd/thsxw')
def validate_wd():
    need(WD.resolve(strict=True)==WD and WD.is_dir() and WD.stat().st_uid==os.getuid())
    need(not WD.stat().st_mode&0o022 and WD.parent.stat().st_uid==0 and WD.parent.stat().st_mode&0o1000)
    return disk(WD,'/dev/sdb1','1')

def wd_room(wd,home,a):
    return wd>=2*a+23_000_000_000 and home>=32_000_000_000

def private_path(p,dev):
    need(p.resolve(strict=True)==p and p.is_dir() and p.stat().st_uid==os.getuid())
    need(p.stat().st_mode&0o777==0o700 and p.stat().st_dev==dev)

def wd_paths(s):
    root=WD/name(s)
    return {'hot':root/'hot','cold':root/'cold','audit':base(s)/'audit'}

def verify_paths(s,plan):
    paths=wd_paths(s)
    need(s=='08' and plan['nvme'] is False and plan['input_nvme_verified'] is True)
    need(plan['paths']=={k:str(p) for k,p in paths.items()})
    private_path(WD/name(s),WD.stat().st_dev)
    for k,p in paths.items():
        dev=(HOME if k=='audit' else WD).stat().st_dev
        need(plan['devices'][k]==dev)
        private_path(p,dev)

def admit(s):
    top=base(s);disk=lambda *a:10**12;validate_wd=lambda:10**12
    need(not any(os.path.lexists(p) for p in (top/'START.json',top/'EXIT',top/'HOLD',top/'CLOSED.json',TMP/name(s),Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/wd/thsxw')/name(s))))
    build=verify_build(s)
    fast=disk(TMP,'/dev/nvme0n1p2','0')
    home=disk(top,'/dev/sda1','1')
    need(INPUT.stat().st_dev==TMP.stat().st_dev==(A/'runtime').stat().st_dev)
    wd=validate_wd()
    need(s=='08' and wd_room(wd,home,ARRAY_BYTES))
    box=WD/name(s)
    box.mkdir(mode=0o700)
    private_path(box,WD.stat().st_dev)
    nvme=False
    paths=wd_paths(s)
    plan=dict(nvme=nvme,paths={k:str(p) for k,p in paths.items()},placement_approved=True,
        devices={k:p.parent.stat().st_dev for k,p in paths.items()},input_nvme_verified=True,
        quota_remaining_by_device={str(p.stat().st_dev):v for p,v in ((TMP,fast),(top,home),(WD,wd))},
        quota_check='ext4 no quota options, user and group Q_GETQUOTA ESRCH',
        extra_peak_bytes={'hot':11_000_000_000,'cold':12_000_000_000,'audit':32_000_000_000})
    root=capacity(plan,INPUT,(A,B))
    stop_check(s)
    return root,dict(plan=plan,build=build,gpu=gpu_idle(s,True))

class Site:
    def __init__(self,s,role):
        self.s,self.role=s,role
        self.start=read(base(s)/'START.json')
        need(self.start['package']==verify_package(s))
        need(self.start['run']==name(s) and self.start['request']==REQUEST)
        stop_check(s)
        verify_paths(s,self.start['site']['plan'])
    def request_digest(self):return REQUEST
    def environment_digest(self,s):
        need(s==self.s)
        return self.start['site']['build']
    def attest(self,s,role,code,gpu,expected,pin):
        need((s,role,gpu)==(self.s,self.role,GPU) and expected==env(s))
        need(pin['seed']=='202610'+s and self.start['original']==PREVIOUS[s])
        return all(sha_file(CODE/k)==v for k,v in code.items() if (CODE/k).exists())
    def closed_formal(self,s,root,pins):
        return read(base(s)/'formal.json')['pins']==pins==four(root/'formal')
    def check_common_stop(self,s,role,k):
        need((s,role)==(self.s,self.role))
        return stop_check(s)
