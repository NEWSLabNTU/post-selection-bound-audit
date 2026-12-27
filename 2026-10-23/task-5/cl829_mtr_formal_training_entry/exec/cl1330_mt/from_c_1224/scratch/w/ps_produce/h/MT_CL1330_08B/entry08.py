"""Started once by job.sh with -IB. Verifies every program byte and the ticket before any of them is imported."""
import os,sys,hashlib,json,re,socket
from pathlib import Path
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h')
JOB=HOME/'MT_CL1330_08B'
UID=1000090
def need(ok):
    if not ok:raise ValueError('08B entry')
def sha(b):return hashlib.sha256(b).hexdigest()
def checked(p,h):
    s=p.stat()
    need(p.resolve(strict=True)==p and p.is_file() and s.st_uid==UID and s.st_nlink==1 and not s.st_mode&0o022)
    b=p.read_bytes();need(sha(b)==h);return b
def run(listing,approved):
    need(sys.flags.isolated and sys.dont_write_bytecode and os.environ.get('CUDA_VISIBLE_DEVICES')=='')
    need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==UID)
    need(Path(__file__).resolve()==JOB/'entry08.py' and JOB.resolve(strict=True)==JOB)
    names=set()
    for line in checked(JOB/'FILES',listing).decode().splitlines():
        h,n=line.split('  ')
        need(re.fullmatch('[A-Za-z0-9_]+[.]py',n) and n not in names)
        checked(JOB/n,h);names.add(n)
    need({p.name for p in JOB.iterdir() if p.suffix=='.py'}==names)
    authority=json.loads(checked(JOB/'authority.json',approved))
    need(authority['implementation']==listing)
    need(not any(os.path.lexists(JOB/n) for n in ('EXIT','HOLD','COMMON_STOP')))
    need(os.statvfs(HOME).f_bavail*os.statvfs(HOME).f_frsize>=2**30)
    sys.path.insert(0,str(JOB))
    from recover08 import recover
    return recover(authority,approved)
if __name__=='__main__':
    try:sealed,row=run(*sys.argv[1:])
    except BaseException as e:
        print('HELD',type(e).__name__,flush=True);sys.exit(1)
    if sealed is None:
        print('NOT_APPLICABLE',row,flush=True);sys.exit(3)
    print('SEALED 08B',sealed,flush=True)
