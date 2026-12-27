"""Dedicated 241 scheduling parent. Original HP07 only. Isolated tmux."""
import os,sys,stat,resource,time,hashlib,subprocess,json,socket,types,traceback
from pathlib import Path
D=Path(__file__).parent
BASE=Path('/home/thsxw/cl131/cl1005_multiobj/heldout')
U=1000090
RUN='HP07-a05'
G=2**30
def need(b):
    if not b:raise RuntimeError('HP07 preserve')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_uid==U)
    need(st.st_nlink==1 and stat.S_IMODE(st.st_mode)==0o400)
    b=p.read_bytes()
    need(p.lstat().st_ctime_ns==st.st_ctime_ns and sha(b)==h)
    return b
def private(p):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISDIR(st.st_mode) and st.st_uid==U and stat.S_IMODE(st.st_mode)==0o700)
def load(key,b,path):
    x=types.ModuleType(key)
    x.__file__=str(path)
    exec(compile(b,str(path),'exec',dont_inherit=True),vars(x))
    return x
def fresh(o):
    prior=BASE/'HP07-a01.coord'
    private(prior)
    read(prior/'P','403cfc555a1c2846cf6b3a627cd65a61568000905f09b435816145b153690ab1')
    read(prior/'PA','821eaaae4364584365720ecb8a72bd00749adf401637c6250defb74db55ae432')
    read(BASE/'HP07-a01.slot24','01ade0b7277152ee553cdf62048df002d7c32688a292f256003cb71e44466f3a')
    need(set(os.listdir(prior))=={'P','PA'})
    need(not os.path.lexists(BASE/'pair1303'/'HP07-a01'))
    need(not os.path.lexists(BASE/'pair1303'/'HP07-a01.bound'))
    need(sha(Path('/usr/bin/unshare').read_bytes())=='9f41a192393e7a05b843ae51bd187a76e09482392d37275d796f8881db97dde6')
    failed=BASE/'HP07-a02.coord'
    private(failed)
    read(failed/'P','148c70afa8b4f5eab4a5d608d9edf46810a780c92ebb0e52b58bdeb8b4990db8')
    read(failed/'PA','56b38f94fd5649f535e3365c8290810d27bc43cde76398b190eea68cf451254a')
    need(set(os.listdir(failed))=={'P','PA'})
    read(BASE/'HP07-a02.slot24','732c54fdd87c58bbf8499d7cf27c78e9cc63188eaa80dab4c70e7a8e6a5e832e')
    old=BASE/'pair1303_a02'
    root=old/'HP07-a02'
    private(old);private(root)
    for name,h in [('HP07-a02.exit','9d9fe5819cd8f891d8e5db496b2e4dac0faa78d5e6a1fe8be65f940b7348c3f6'),('HP07-a02.bound','ad33a24736c41169f9f5c50515d21a9781fdf48e3181e7cc74af7f4c2894fc68'),('HP07-a02/stop','92381f35bdb56f0c51e255ff9d9f436baaaf5d527c70ed1c365c45a74c0b45db')]:
        p=old/name
        st=p.lstat()
        need(st.st_uid==U and stat.S_ISREG(st.st_mode) and st.st_size<=4096 and st.st_nlink==1 and p.resolve()==p)
        need(sha(p.read_bytes())==h and p.lstat().st_ctime_ns==st.st_ctime_ns)
    need(not any(os.path.lexists(root/x) for x in ('cpu.closed','pending.pc','admin.closed')))
    need(not any(os.path.lexists(old/('HP07-a02.lease%d'%s)) for s in (20261006,20261007,20261008)))
    need(not any(Path('/proc',str(pid)).exists() for pid in (2373652,2373660,2373678,2373687)))
    prior3=BASE/'HP07-a03.coord'
    private(prior3)
    need(set(os.listdir(prior3))=={'P','PA'})
    read(prior3/'P','a641fda236fa3f526faffbbe69a5500a45090948e8b0c488989efe8916e249fc')
    read(prior3/'PA','908595d64a301d1952c408e34749b5e6f874ee0db9dfcf431c3cc73e43c2f569')
    read(BASE/'HP07-a03.slot24','462e7ca9b53a62215bb4dd40b5a4c11170d1908f26749d21fbd1edfa53c35382')
    old3=BASE/'pair1303_a03'
    root3=old3/'HP07-a03'
    private(old3);private(root3)
    for name in ('HP07-a03.exit','HP07-a03.bound','HP07-a03/stop'):
        p=old3/name
        st=p.lstat()
        need(st.st_uid==U and stat.S_ISREG(st.st_mode) and 0<st.st_size<=4096 and st.st_nlink==1 and p.resolve()==p)
        if name.endswith('.exit'):need(json.loads(p.read_bytes())[3]==80)
        if name.endswith('.bound'):
            v=json.loads(p.read_bytes())
            need(v[1]=='300423827359cbdc8d444f932b5b9b7957c00d28b50e88b53eae4c3a3fd2bcb4' and v[3][0]==2881374)
        need(p.lstat().st_ctime_ns==st.st_ctime_ns)
    need(not any(os.path.lexists(root3/x) for x in ('cpu.closed','pending.pc','admin.closed')))
    need(not any(os.path.lexists(old3/('HP07-a03.'+k+str(i)+s)) for i in range(20261006,20261009) for k,s in [('lease',''),('claim',''),('gpu','_0'),('gpu','_1')]))
    need(not any(Path('/proc',str(pid)).exists() for pid in (2881340,2881348,2881367,2881374)))
    prior4=BASE/'HP07-a04.coord'
    private(prior4)
    need(set(os.listdir(prior4))=={'P','PA'})
    read(prior4/'P','006cb12807a50271fadecd5d93e436a57c0f31c25065fcdf3db374cd60966723')
    read(prior4/'PA','bda1198b49a7648d8e6c6c6f76d8fd4df321e0d94846af9c43bb5e99c5a90d77')
    read(BASE/'HP07-a04.slot24','5b1b01002a2e90b4a68a185ce67723453364f81375677bdb7b9f2d634e53356e')
    old4=BASE/'pair1303_a04'
    root4=old4/'HP07-a04'
    private(old4);private(root4)
    for name,pin4 in (('HP07-a04.exit','2eabed69c8cd205ea2eebf4dd6eb17a4ba04ac05b018384d242ffed7d2200242'),
                      ('HP07-a04.bound','7c1a67b1de06fb17b6ac99fb52f3929de9fdd13b979e6edbe424d2106ae0c6a0'),
                      ('HP07-a04/stop','2286ac249d4f2d09fc7133650a79234620ad745649b4bf9d39a1d7b36bde1130'),
                      ('HP07-a04/cpu.closed','39743504e7b69bf0d1eec27617bf31dc8f00d9dbdf80b48536c53ab22784f1dd'),
                      ('HP07-a04.lease20261006','4c555e8440ecdbe4dcb1b115ce4497d7058926f0bcf3cbcfa5820682d6abf704')):
        p=old4/name
        st=p.lstat()
        need(st.st_uid==U and stat.S_ISREG(st.st_mode) and 0<st.st_size<=4096 and st.st_nlink==1 and p.resolve()==p)
        need(sha(p.read_bytes())==pin4)
        if name.endswith('.exit'):need(json.loads(p.read_bytes())[3]==80)
        if name.endswith('.bound'):
            v=json.loads(p.read_bytes())
            need(v[1]=='6306cebedb53ad9e097675ed74ad04bb6f215be8a565fbf54260e27824b24880' and v[3][0]==34327)
        need(p.lstat().st_ctime_ns==st.st_ctime_ns)
    need(not any(os.path.lexists(root4/x) for x in ('pending.pc','admin.closed')))
    need(not any(os.path.lexists(old4/('HP07-a04.'+k+str(i)+s)) for i in range(20261006,20261009) for k,s in [('lease',''),('claim',''),('gpu','_0'),('gpu','_1')] if (k,i)!=('lease',20261006)))
    need(not any(Path('/proc',str(pid)).exists() for pid in (33189,33197,33589,34327,297593,1076597,1125190)))
    uid=o['site_identity']['gpu_uuid']
    need(Path('/proc/sys/kernel/random/boot_id').read_text().strip()==o['boot'])
    for w in ('HP07-a05.code','HP07-a05.coord','HP07-a05.slot24','pair1303_a05/HP07-a05'):
        need(not os.path.lexists(BASE/w))
    if os.path.lexists(BASE/'pair1303_a05'):
        private(BASE/'pair1303_a05')
        need(not any((BASE/'pair1303_a05').iterdir()))
    def query(x):
        return subprocess.check_output(['/usr/bin/nvidia-smi','-i','0','--query-'+x,
            '--format=csv,noheader,nounits'],timeout=10).decode('ascii').strip()
    uuid,driver,free=query('gpu=uuid,driver_version,memory.free').split(', ')
    need(uuid==uid and driver=='610.57.04' and int(free)*1048576>=27*G)
    need(query('compute-apps=pid')=='')
    need(Path('/sys/module/nvidia/version').read_text().strip()==driver)
    for n,path in [('python',sys.executable),('nvidia-smi','/usr/bin/nvidia-smi'),('bwrap','/usr/bin/bwrap')]:
        need(sha(Path(path).read_bytes())==o['site_identity']['binaries'][n])
    for n in ('user/max_user_namespaces','kernel/unprivileged_userns_clone'):
        need(int((Path('/proc/sys')/n).read_text())>0)
    for n in ('nvidia0','nvidiactl','nvidia-uvm'):
        need(stat.S_ISCHR((Path('/dev')/n).lstat().st_mode))
    for l in (resource.RLIMIT_AS,resource.RLIMIT_DATA,resource.RLIMIT_FSIZE):
        need(resource.getrlimit(l)[0]==resource.RLIM_INFINITY)
    need(resource.getrlimit(resource.RLIMIT_NOFILE)[0]>=1024 and len(os.listdir('/proc/self/fd'))<32)
    mem=int(next(line for line in Path('/proc/meminfo').read_text().splitlines() if line.startswith('MemAvailable:')).split()[1])*1024
    cg=next(line[3:] for line in Path('/proc/self/cgroup').read_text().splitlines() if line.startswith('0::/'))
    root=Path('/sys/fs/cgroup')
    need('..' not in Path(cg).parts)
    d=root/cg.lstrip('/')
    while d!=root:
        for n in ('memory.high','memory.max'):
            if (d/n).exists():
                v=(d/n).read_text().strip()
                if v!='max':mem=min(mem,int(v)-int((d/'memory.current').read_text()))
        d=d.parent
    need(mem>=112*G)
    # No other same-account compute. Never query cmdline or iterate study trees.
    lines=subprocess.check_output(['/usr/bin/ps','-u',str(U),'-o','pid=,ppid=,comm='],timeout=10).decode().splitlines()
    for l in lines:
        pid,par,comm=l.split(None,2)
        if comm.startswith(('python','torchrun','srun','sbatch')):
            if int(pid)==os.getpid():continue
            need((pid,par)==('503574','503573'))
            need(int(Path('/proc/503574/stat').read_text().rsplit(')',1)[1].split()[19])==14415758)
    return dict(ts=time.time_ns(),k6=0,mem=mem,gpu=uid,free=int(free),driver=driver)

def run():
    private(D);private(BASE);private(Path('/home/thsxw'))
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==U)
    need(os.getenv('TMUX_PANE') and sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    files=json.loads(read(D/'files.json',sys.argv[1]))
    raw={k:read(D/k,h) for k,h in files.items()}
    d=json.loads(raw['decision.json'])
    need(d['authority']=='01a279ce-2ada-7b43-a86a-dfd5b1985e6f' and d['admit']==RUN)
    need(d['valid_from']<=time.time_ns()<d['issue_by'])
    need(d['successor']==sha(raw['OWNER.txt'])=='0b4e0e47b8ce3954847cb97e57fbfb92e7c5b9c9f8ff861f400090dc8c91f27c')
    need(sha(raw['clearance'])==d['clearance'] and d['clearance_from']<=time.time_ns()<=d['clearance_by'])
    need(d['handback']=='b3ff53f3af27b24166812ebafb216ca5c2410538208f50e258fb705a18d4c614')
    o=json.loads(raw['offer29.json'])
    h=json.loads(raw['holder29.json'])
    need(h['offer']==sha(raw['offer29.json']) and h['authority']==d['authority'])
    need(h['known_reported_source_conflicts']==d['source_conflicts']==0)
    cm={k:raw[n+'_r2.json'] for k,n in [('device','device29'),('environment','environment29'),('inputs','inputs_evidence29')]}
    need(h['common']=={k:sha(v) for k,v in cm.items()})
    o['common_sha256']=h['common']
    need(o['ruling']==d['ruling'] and all(json.loads(x)['boot']==d['boot'] for x in cm.values()))
    for line in raw['FILES.tsv'].decode().splitlines():
        pin,path=line.split()
        p=(BASE if path.startswith(RUN) else Path('/home/thsxw'))/path
        private(p.parent)
        read(p,pin)
    r,i,a,s=[load(n,raw[n+'.py'],D/(n+'.py')) for n in ('receive29','inputs29','origin29','schedule29')]
    need(sys.executable==r.PY)
    k=r.module('hp25.py','3b24e1b102145b066f8e3b3aed9b400df04b557680f011bb9e872cb0c1809600')
    k=k.code(k.SRC,k.PIN)
    start=time.time_ns()
    live=fresh(o)
    s.file_once(D,'live',s.wire(live))
    site,p,cost,allocation=s.assemble(o,d,start,os.getpid(),live,sha(raw['decision.json']))
    disk=dict(unreflected=d['disk_extra'],site_net_caps=d['disk_remaining'])
    proof=i.disk_record(site,p,**disk)
    pin=s.file_once(D,'commitments',proof)
    auth,retain,judge=s.callbacks(D,k,site,p,cost,allocation,cm,o,proof,lambda:fresh(o))
    args=a.assemble(offer=raw['offer29.json'],holder=raw['holder29.json'],common=cm,live_site=site,
        live_schedule=p,allocation=allocation,other_ram={'incremental_reserve':p['concurrent']},
        costs=cost,inputs=i,a01=raw['a01'],a02=raw['a02'],commitments_pin=pin,
        authenticate=auth,retain=retain,adjudicate=judge,**disk)
    result,close=r.receive(**args)
    need(result['state']=='ACCOUNTED_ONLY')
    s.file_once(D,'settled',s.wire(dict(close=close,pid=os.getpid(),when=time.time_ns())))
if __name__=='__main__':
    try:run()
    except BaseException as exc:
        print(type(exc).__name__,[(Path(x.filename).name,x.lineno,x.name) for x in traceback.extract_tb(exc.__traceback__)],flush=True)
        raise SystemExit(1)
