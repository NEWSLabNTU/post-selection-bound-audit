"""Original-operator P12 timing command. A reviewed pack is required, it cannot approve itself.
Install the isolated Wayformer tree at the supplied package root. Current directory must be
a fresh private administrative directory, separate from the unmodified read-only source tree.
"""
import hashlib
import importlib
import json
import os
from pathlib import Path
import re
import stat
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
WF='cl1328_wf_origin/p12_29h/fit_h/29i/'
NEW=WF+'29k/'
NEXT='cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/'
SUP=NEXT+'supervisor/supervise_p12_open.py'
METER=NEXT+'measured_next.py'
SCOPE='P12-29K-Wayformer-WOMD-simulation-only'
CHILD=['--p12-meter-worker','Wayformer']
APPROVED='WF29K_REVIEWED_RELEASE'
CALLER='WF29K_PARENT_PID'
THREADS=('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS','BLIS_NUM_THREADS','VECLIB_MAXIMUM_THREADS')
STAGE='WF_29K_RUNTIME.tsv'
LOG='WF_29K_OPEN.tsv'
KEYS=('terminal','worker_exit','stages','sample_misses','unmeasured','failed_stages')
H=lambda b:hashlib.sha256(b).hexdigest()


def require(ok):
    if not ok:
        raise RuntimeError('WF_METER')


def package(approved):
    require(type(approved) is str and re.fullmatch('[a-f0-9]{64}',approved))
    require(str(HERE)==str(ROOT/NEW) and Path(sys.argv[0])==HERE/'worker_wf_k.py')
    f=HERE/STAGE
    require(f.resolve(strict=True)==f and f.is_file())
    b=f.read_bytes()
    require(H(b)==approved)
    rows=b.decode('utf8').splitlines()
    require(rows[0]==SCOPE+'\tC4513\tno-F\tadmin-only')
    codes={}
    for row in rows[1:]:
        rel,pin=row.split('\t')
        p=ROOT/rel
        require(str(p.relative_to(ROOT))==rel and all(x not in ('','.','..') for x in rel.split('/'))
                and p.suffix=='.py' and p.resolve(strict=True)==p and p.is_file() and rel not in codes
                and H(p.read_bytes())==pin)
        codes[rel]=pin
    require(len(codes)==37 and 'cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/fast30p/bound30p.py' in codes and codes[SUP]=='ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e'
            and codes[NEW+'sealed_k.py']=='6a02f293a1793321ba5dc26b78db9e5f4e6032181ef6830681315fc0842004ee'
            and codes[WF+'next/owner_c4513.py']=='5000dfed05edad06883e5eff1b743b1b02624d8e900136ad22900451886467c5'
            and codes[WF+'next/owner_next_r2.py']=='c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8'
            and METER in codes and NEW+'worker_wf_k.py' in codes)
    return codes


def context():
    import pwd,resource,socket
    need=os.getuid()
    require(sys.platform=='linux' and sys.flags.isolated and sys.dont_write_bytecode
            and not sys.flags.optimize and sys.executable.startswith('/')
            and socket.gethostname()=='newslab-server-241'
            and need==os.geteuid()!=0 and pwd.getpwuid(need).pw_name=='thsxw'
            and resource.getrlimit(resource.RLIMIT_CORE)[0]==0
            and os.environ.get('CUDA_VISIBLE_DEVICES')==''
            and all(os.environ.get(k)=='1' for k in THREADS))
    n=os.environ['P12_WORKERS']
    require(n.isascii() and n.isdecimal() and n==str(int(n)) and int(n)>0)
    cur=Path.cwd()
    st=cur.stat()
    require(st.st_uid==need and stat.S_IMODE(st.st_mode)==0o700 and
            cur!=ROOT and ROOT not in cur.parents and cur not in ROOT.parents)


def modules(codes):
    sys.path[:0]=[str(ROOT/'cl1328_wf_origin'),str(ROOT/WF/'next'),str(ROOT/NEXT/'supervisor')]
    s=importlib.import_module('supervise_p12_open')
    require(Path(s.__file__).resolve()==ROOT/SUP and Path(s.meter.__file__).resolve()==ROOT/METER
            and s.meter.CUSTODY==[NEW+'sealed_k.py',codes[NEW+'sealed_k.py']])
    return s


class Journal:
    """Owner-only append to one new administrative file. No data or messages from exceptions."""
    def __init__(self,stream):
        self.stream=stream
        self.n=0

    def __call__(self,state,role):
        require(state in ('request','verified','complete','phase','failed','returned') and role in
                ('manifest','ledger-code','reference-code','stage','excluded','history-index','seal',
                 'ledger-header','ledger-index','history','trajectory','read','worker','imports','consume'))
        if state=='request':self.n+=1
        line=f'{self.n}\t{state}\t{role}\n'.encode('ascii')
        require(self.stream.write(line)==len(line))


def worker(s,codes,approved,log):
    # The original operator authorizes this exact executable scope and derivation by digest.
    # These observations attach to the live worker. They are not a new grant.
    z=importlib.import_module('owner_next_r2')
    link=importlib.import_module('owner_c4513')
    k=importlib.import_module('p12_29h.fit_h.29i.29k.sealed_k')
    require(Path(link.__file__).resolve()==ROOT/WF/'next/owner_c4513.py'
            and Path(z.__file__).resolve()==ROOT/WF/'next/owner_next_r2.py'
            and Path(k.__file__).resolve()==ROOT/NEW/'sealed_k.py'
            and Path(k.c.__file__).resolve()==ROOT/WF/'custody_i.py'
            and k.PURPOSE==SCOPE and s.LABELS==z.SECTIONS and k.wf is s.meter.w.wf_modules()[0])
    for rel,h in z.PROGRAMS.items():
        if rel not in (METER,WF+'port_i.py',WF+'entry_i.py'):
            require(codes[rel]==h)
    pid,exe=k.process()
    parent=os.getppid()
    def take_verified():
        require(os.getppid()==parent and parent>1 and str(parent)==os.environ[CALLER]
                and k.process()==(pid,exe) and os.environ[APPROVED]==approved)
        return dict(scope=SCOPE,pid=pid,executable=exe,manifest=k.R['manifest_pin'],lock=k.w.CODE_LOCK,
                    build=k.R['build'],complete_no_label=k.policy(),journal=log,release=approved)
    def retain(result):
        # Owner.__call__ verifies all four original results. Do not persist or export them.
        require(tuple(result)==z.COUNT and log.n==20+4*k.wf.COUNTS[2])
        log('complete','consume')
        return True
    owner_read=link.Owner((z,k,k.Keeper,s),take_verified,retain)
    def owner(run):
        # C4513 already isolated stdout/stderr. Spawn before any source or meter thread.
        with s.meter.wf_parallel.prestart(workers=int(os.environ['P12_WORKERS'])):
            owner_read(run)
    return s.worker('Wayformer',owner)


def child():
    approved=os.environ[APPROVED]
    require(str(os.getppid())==os.environ[CALLER] and os.getppid()>1)
    fd=os.open(LOG,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
    with os.fdopen(fd,'wb',buffering=0) as stream:
        info=os.fstat(stream.fileno())
        require(info.st_uid==os.getuid() and stat.S_ISREG(info.st_mode)
                and info.st_nlink==1 and stat.S_IMODE(info.st_mode)==0o600)
        log=Journal(stream)
        step='imports'
        try:
            log('phase',step)
            codes=package(approved)
            s=modules(codes)
            step='worker'
            log('phase',step)
            rc=worker(s,codes,approved,log)
            log('returned' if rc==0 else 'failed',step)
            return rc
        except BaseException:
            log('failed',step)
            return 1
        finally:
            os.fsync(stream.fileno())


def run(approved):
    require(APPROVED not in os.environ and CALLER not in os.environ)
    codes=package(approved)
    s=modules(codes)
    os.environ[APPROVED]=approved
    os.environ[CALLER]=str(os.getpid())
    receipt=s.supervise('Wayformer',HERE/'worker_wf_k.py')
    require(type(receipt) is dict and tuple(receipt)==KEYS)
    return receipt


def main():
    context()
    if sys.argv[1:]==CHILD:
        return child()
    require(len(sys.argv)==3 and sys.argv[1]=='--meter-approved')
    # A dedicated administrative stdout. Never pass through Python prints or native chatter.
    fd=os.dup(1)
    with open(os.devnull,'wb') as sink:
        os.dup2(sink.fileno(),1)
        os.dup2(sink.fileno(),2)
    with os.fdopen(fd,'wb') as admin:
        result=run(sys.argv[2])
        admin.write(json.dumps(result,separators=(',',':'),allow_nan=False).encode('ascii')+b'\n')
        return 0 if result['terminal']=='ok' else 1


if __name__=='__mp_main__':
    # Numerical children inherit neither the reader nor its audit hook under spawn.
    import parts_30p, owner_next_r2
    sys.addaudithook(owner_next_r2._audit)

if __name__=='__main__':
    try:rc=main()
    except BaseException:rc=1
    raise SystemExit(rc)
