"""Original 241 domain only. The operator must independently authenticate both SHA pins."""
import csv, fcntl, hashlib, io, json, os, re, resource, shutil, socket, stat, subprocess, sys, time
from pathlib import Path

ROOT=Path('/home/thsxw/mtr_formal_241/mt_cl1308_a01')
CODE=ROOT/'code'
ENV=Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128')
PY=ENV/'bin/python'
HOST='newslab-server-241'
UID=1000090
RUN='MT-CL1308-a01'
OWNER='4ab66b753f2476a93af6e57ccc06f4f745ee8b97bbefb2358943383f0d14b3c6'
REQUEST='5da57a41ee7ff5f9ec80c85df4bab5a16e3c758658ca49962432dd8a2dc57b4a'

def require(v):
    if not v:raise ValueError('hold')

def digest(v):
    return type(v) is str and re.fullmatch('[0-9a-f]{64}',v) and len(set(v))>1

def local(p,mode,directory=False):
    st=p.lstat()
    require(p.resolve(strict=True)==p and st.st_uid==UID and stat.S_IMODE(st.st_mode)==mode)
    require(stat.S_ISDIR(st.st_mode) if directory else stat.S_ISREG(st.st_mode) and st.st_nlink==1)

def hashed(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1048576),b''):h.update(b)
    return h.hexdigest()

def check_code(package):
    local(CODE,0o500,True)
    manifest=CODE/'PACKAGE.tsv'
    local(manifest,0o400)
    require(hashed(manifest)==package)
    names={'PACKAGE.tsv'}
    for row in csv.DictReader(manifest.read_text().splitlines(),delimiter='\t'):
        n=row['file']
        require(re.fullmatch('[A-Za-z0-9_]+[.](py|tsv|sha256)',n) and n not in names)
        names.add(n)
        local(CODE/n,0o400)
        require(hashed(CODE/n)==row['sha256'])
    require(names=={p.name for p in CODE.iterdir()})
    deps=set()
    for line in (CODE/'runtime.sha256').read_text().splitlines():
        d,n=line.split('  ')
        require(n not in deps and Path(n).is_absolute() and hashed(Path(n))==d)
        deps.add(n)
    require(len(deps)==267 and str(PY) in deps)

def box():
    cmd=['/usr/bin/nice','-n','19','/usr/bin/ionice','-c3','/usr/bin/bwrap',
         '--unshare-all','--die-with-parent','--new-session','--ro-bind','/usr','/usr',
         '--symlink','usr/lib','/lib','--symlink','usr/lib64','/lib64','--proc','/proc',
         '--dev','/dev','--clearenv','--ro-bind',str(ENV),str(ENV),'--ro-bind',str(CODE),'/pkg',
         '--chdir','/pkg']
    for k,v in dict(PATH='/usr/bin',CUDA_VISIBLE_DEVICES='',OPENBLAS_NUM_THREADS='1',
                    OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',HDF5_PLUGIN_PATH='/nonexistent').items():
        cmd+=['--setenv',k,v]
    return cmd

def invoke(cmd):
    return subprocess.run(cmd,cwd='/',env={'PATH':'/usr/bin'},close_fds=True,
            stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).returncode

def accept_release(package,release,scope):
    p=ROOT/'release.json'
    local(p,0o400)
    require(hashed(p)==release)
    data=p.read_bytes()
    rec=json.loads(data)
    fixed=dict(run=RUN,host=HOST,root=str(ROOT),role='origin',package=package,scope=scope,
               owner=OWNER,request=REQUEST,review_result='PASS')
    proofs={'review_sha256','capacity_sha256','isolation_sha256','immutable_sha256','exclusive_sha256'}
    require(set(rec)==set(fixed)|proofs|{'expires','free_bytes','memory_bytes'})
    require(all(rec[k]==v for k,v in fixed.items()) and all(digest(rec[k]) for k in proofs))
    require(len({rec[k] for k in proofs})==len(proofs))
    require(all(type(rec[k]) is int and rec[k]>0 for k in ('expires','free_bytes','memory_bytes')))
    require(data==cpu.pack(rec) and time.time()<rec['expires'])
    require(shutil.disk_usage(ROOT).free>=rec['free_bytes'])
    memory=next(s for s in Path('/proc/meminfo').read_text().splitlines() if s.startswith('MemAvailable:'))
    require(int(memory.split()[1])*1024>=rec['memory_bytes'])

def finish(private,package,receipt):
    require({p.name for p in private.iterdir()}=={'candidate.json','identity.private','roster.private'})
    for p in private.iterdir():local(p,0o600)
    b=(private/'candidate.json').read_bytes()
    result=json.loads(b)
    n=result['ego']
    require(type(n) is int and 0<n<=48379)
    exact=dict(run=RUN,inputs=407,roots=100,converted=48379,members=486484,excluded=507,
               ego=n,projection=hashed(private/'identity.private'),roster=hashed(private/'roster.private'),
               package=package)
    require(b==cpu.pack(exact))
    closed=cpu.create(ROOT/'CLOSED.json',cpu.pack(dict(**exact,exit_sha256=receipt,exit=0)))
    print(RUN,'241 origin 0',n,closed,flush=True)

def main():
    global cpu
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    require(os.getuid()==os.geteuid()==UID and socket.gethostname()==HOST)
    require(sys.flags.isolated and sys.dont_write_bytecode and Path(sys.executable)==PY)
    require(Path(__file__)==CODE/'launch_cpu.py' and len(sys.argv)==3)
    package,release=sys.argv[1:]
    require(digest(package) and digest(release))
    local(ROOT,0o700,True)
    lock=os.open(ROOT,os.O_DIRECTORY|os.O_RDONLY|os.O_NOFOLLOW)
    fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
    require({p.name for p in ROOT.iterdir()}=={'code','release.json'})
    check_code(package)
    sys.path.insert(0,str(CODE))
    import cpu_origin as cpu
    def table(n):
        return list(csv.DictReader(io.StringIO((CODE/n).read_text(encoding='utf-8-sig')),delimiter='\t'))
    _,inputs=cpu.spec(table('BINDINGS.tsv'),table('ROOTS.tsv'),table('IDENTITY241.tsv'))
    scope=cpu.sha(cpu.pack({str(p):d for p,d in inputs.items()}))
    # Probe the same isolated interpreter with no input or output directory attached.
    require(invoke(box()+[str(PY),'-IB','/pkg/cpu_origin.py','probe',package])==0)
    accept_release(package,release,scope)
    start=cpu.create(ROOT/'START.json',cpu.pack(dict(run=RUN,host=HOST,package=package,
                     role='origin',release=release,scope=scope,time_ns=time.time_ns())))
    try:
        private=ROOT/'origin'
        private.mkdir(mode=0o700)
        cpu.syncdir(ROOT)
        cmd=box()+['--bind',str(private),'/out','--ro-bind',str(ROOT/'START.json'),'/start.json']
        nodes=set()
        for p in sorted(inputs):
            require(p.resolve(strict=True)==p)
            st=p.lstat()
            node=(st.st_dev,st.st_ino)
            require(stat.S_ISREG(st.st_mode) and st.st_size>0 and node not in nodes)
            nodes.add(node)
            cmd+=['--ro-bind',str(p),str(p)]
        rc=invoke(cmd+[str(PY),'-IB','/pkg/cpu_origin.py',package,start])
        receipt=cpu.create(ROOT/'EXIT.json',cpu.pack(dict(start=start,exit=rc,time_ns=time.time_ns())))
        require(rc==0)
        check_code(package)
        finish(private,package,receipt)
    except BaseException:
        cpu.create(ROOT/'HOLD.json',cpu.pack(dict(start=start,time_ns=time.time_ns())))
        raise

if __name__=='__main__':
    try:main()
    except BaseException:sys.exit(72)
