"""PC-only source for a single administrative observation per original host.
No SSH, registration, file writes, or reader imports. After independent review of
the three incoming receipts, use only with a current assignment and exclusive slot.
The caller must reconcile these observations with the PC and original registers.
"""
import ast, hashlib, json
from pathlib import Path

A = Path(__file__).resolve().parent.parent
K = A/'join30'
P = A/'prep30_r4'
O = K/'outer30_r2'

def need(ok):
    if not ok:
        raise ValueError('pre-U hold')

def source(host, receipts, occupants):
    need(host in ('118','241'))
    need(set(receipts) == {'review','accepted_K6','T1_private'})
    need(len(set(receipts.values())) == 3)
    sha = lambda b: hashlib.sha256(b).hexdigest()
    for n,h in receipts.items():
        f = K/'evidence30'/n
        need(f.resolve(strict=True)==f and f.stat().st_nlink==1 and 0<f.stat().st_size<=1048576)
        need(sha(f.read_bytes())==h)
    need(not (K/'event30').exists() and not (P/'review_bytes.json').exists())
    need(host=='241' or not occupants)
    need(set(occupants)<=set(('j1','a02')) and len(set(occupants))==len(occupants))
    original=A.parent/'cl1324_dense'
    kit=(original/'KIT24.json').read_bytes()
    need(sha(kit)=='226815e53afcc73f20b171b9be0e05a497e851afe078311e4958c9bce7835e0a')
    fixed=(K/'outer30_r2.json').read_bytes()
    need(sha(fixed)=='eda33294a258ab7732027bd357c36e9c4294b4bc3a2b075e343be03eee7391ec')
    def constants(module):
        b=(O/module).read_bytes()
        need(sha(b)==json.loads(fixed)[module])
        for node in ast.parse(b).body:
            if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
                key=node.targets[0].id
                if key in ('PINS','PY','PYHASH','ROOT'):
                    yield key,ast.literal_eval(node.value)
    pc=dict(constants('pc24.py'))
    pins=dict(constants('dependencies24.py'))['PINS']
    py=pc['PY'][host]
    args=(host,pc['ROOT'][host],py,pc['PYHASH'][host],json.loads(kit),pins,tuple(occupants))
    return ("set -eu\numask 077\nulimit -c 0\nexport CUDA_VISIBLE_DEVICES='' OMP_NUM_THREADS=1 "
            "MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1\n"
            +py+" -IB - <<'ADMIN_T1'\nargs="+repr(args)+"\n"+BODY+"\nADMIN_T1\n").encode()

BODY=r'''
import ctypes,errno,hashlib,importlib.util,json,os,pwd,shutil,socket,stat,subprocess,sys,sysconfig,time
from pathlib import Path
h,target,py,ph,kit,pins,roles=args
def require(ok):
    if not ok:raise ValueError('T1 admin hold')
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
name=socket.gethostname()
require(name=={'118':'newslab-118-server','241':'newslab-server-241'}[h])
require(os.getuid()==os.geteuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw')
require(sys.flags.isolated and sys.dont_write_bytecode and __debug__ and sys.executable==py)
require(digest(Path(py).resolve(strict=True))==ph and sysconfig.get_config_var('SOABI')=='cpython-310-x86_64-linux-gnu')
tmux=Path('/usr/bin/tmux')
require(tmux.is_file() and os.access(tmux,os.X_OK))
base=Path(target).parent
ab=base/'DenseTNT_CL1312_AB'
for f in (base,ab):
    st=f.lstat()
    require(stat.S_ISDIR(st.st_mode) and f.resolve(strict=True)==f and st.st_uid==os.getuid())
require(stat.S_IMODE(ab.stat().st_mode)==0o700)
for n,hx in kit.items():
    f=ab/n
    st=f.lstat()
    require(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid() and
            f.resolve(strict=True)==f and digest(f)==hx)
for n,hx in pins.items():
    f=Path('/usr/lib/python3/dist-packages')/n
    require(f.resolve(strict=True)==f and digest(f)==hx)
np=Path(importlib.util.find_spec('numpy').origin).resolve(strict=True)
require(digest(np)=='6ae17b070c0f70a8e3cad89a510a256942e5a1f37ea5feb120cec167ed2a6236')
require(digest(np.parent/'_core/_multiarray_umath.cpython-310-x86_64-linux-gnu.so')==
        'c634eaf05367af02b815cf3d2020fbeee9b47426af1fe26cf3189e4798932dc5')
def volume():
    dev,fs,opts=subprocess.check_output(['findmnt','-no','SOURCE,FSTYPE,OPTIONS','-T',str(base)],text=True).split()
    mount=(dev=={'241':'/dev/sdb1','118':'/dev/nvme1n1p1'}[h] and fs=='ext4' and 'quota' not in opts
           and 'rw' in opts.split(',') and os.access(base,os.W_OK|os.X_OK) and base.stat().st_dev==os.stat(dev).st_rdev)
    result=[]
    if mount:
        lib=ctypes.CDLL(None,use_errno=True)
        for kind,who in enumerate((os.getuid(),os.getgid())):
            ctypes.set_errno(0)
            rc=lib.quotactl((0x800007<<8)|kind,dev.encode(),who,ctypes.create_string_buffer(256))
            result.append([rc,errno.errorcode.get(ctypes.get_errno()) if rc else 'active'])
    v=os.statvfs(base)
    return dict(device=dev,fs=fs,mount=mount,own_quota=result,net_known=mount and result==[[-1,'ESRCH']]*2,
                available=v.f_bavail*v.f_frsize,inodes=v.f_favail,block=v.f_frsize)
def mem():
    m={k:int(v.split()[0])*1024 for k,v in (l.split(':',1) for l in Path('/proc/meminfo').read_text().splitlines())}
    free=m['MemAvailable']
    root=Path('/sys/fs/cgroup')
    v2=[l[4:] for l in Path('/proc/self/cgroup').read_text().splitlines() if l.startswith('0::/')]
    limits=[]
    if len(v2)==1:
        cur=root/v2[0]
        require(cur.resolve(strict=True)==cur and (cur==root or root in cur.parents))
        while True:
            vals={}
            for key in ('memory.max','memory.high','cpu.max'):
                try:val=(cur/key).read_text().strip()
                except FileNotFoundError:
                    vals[key]=None
                    if h=='241':
                        require(cur==root or (key=='cpu.max' and 'cpu' not in (cur.parent/'cgroup.subtree_control').read_text().split()))
                    continue
                vals[key]=val
                if key!='cpu.max' and val!='max':
                    vals['current']=int((cur/'memory.current').read_text())
                    free=min(free,int(val)-vals['current'])
            limits.append(vals)
            if cur==root:break
            cur=cur.parent
    return dict(available=m['MemAvailable'],effective=free,limits=limits,swap=m['SwapTotal'],
                overcommit=Path('/proc/sys/vm/overcommit_memory').read_text().strip())
boot=Path('/proc/sys/kernel/random/boot_id').read_text().strip()
def process(role):
    pid,tick,cpu={'j1':(502502,43314870,1),'a02':(457032,40006568,23)}[role]
    proc=Path('/proc')/str(pid)
    def same():
        v=(proc/'stat').read_bytes().rsplit(b')',1)[1].split()
        return int(v[19])==tick and v[0] not in (b'X',b'Z')
    unknown=dict(confirmed=False,pid=pid)
    try:
        if boot!='a11acd87-d3ec-4314-b818-3d5377592b66' or not same():return unknown
        d={k:v.split() for k,v in (s.split(':',1) for s in (proc/'status').read_text().splitlines() if ':' in s)}
        if set(map(int,d['Uid']))!={os.getuid()} or os.sched_getaffinity(pid)!={cpu}:return unknown
        sizes={k:int(d[k][0])*1024 for k in ('VmHWM','VmRSS','RssAnon','VmSwap') if d[k][1]=='kB'}
        if not same() or not 0<=sizes['RssAnon']<=sizes['VmRSS']<=sizes['VmHWM'] or sizes['VmSwap']:return unknown
        return dict(confirmed=True,pid=pid,tick=tick,cpu=cpu,at_ns=time.time_ns(),**sizes)
    except (OSError,KeyError,IndexError,ValueError):return unknown
vol=volume()
rows=[list(map(int,s.split())) for s in subprocess.check_output(['/usr/bin/vmstat','1','4'],text=True,timeout=12).splitlines()[-3:]]
require(len(rows)==3)
cpu=sorted(os.sched_getaffinity(0))
at=time.time_ns()
other={r:process(r) for r in roles}
memory=mem()
end=time.time_ns()
print('PRE_U',json.dumps(dict(host=h,name=name,boot=boot,begin_ns=at,end_ns=end,
    cpus=cpu,vmstat=rows,load=os.getloadavg(),mem=memory,volume=vol,occupants=other,
    journal=[ab.stat().st_dev,ab.stat().st_ino],kit_count=len(kit),python_sha=ph,
    target_present=os.path.lexists(target),register_count=sum(n.startswith('DenseTNT-CL1330-T1') for n in os.listdir(ab))),
    sort_keys=True,allow_nan=False))
'''
