"""Only deployment. Externally pin this script AND the archive before use."""
import hashlib,json,io,os,resource,socket,stat,sys,zipfile
from pathlib import Path

def check(v):
    if not v:raise ValueError('preserve')
def sha(b):return hashlib.sha256(b).hexdigest()
def stage(archive,expected,manifest):
    os.umask(0o077)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    home=Path('/home/thsxw')
    check(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    check(os.getuid()==os.geteuid()==1000090 and socket.gethostname()=='newslab-server-241')
    check(home.resolve()==home and stat.S_IMODE(home.stat().st_mode)==0o700 and home.stat().st_uid==os.getuid())
    check(sha(archive)==expected)
    base=home/'WF_CPU_CL1328'
    with zipfile.ZipFile(io.BytesIO(archive)) as z:
        raw=z.read('MANIFEST.json')
        check(sha(raw)==manifest)
        entries=dict(json.loads(raw),**{'MANIFEST.json':manifest})
        check(sorted(entries)==sorted(z.namelist()))
        check(all(not Path(k).is_absolute() and '..' not in Path(k).parts and sha(z.read(k))==h
                  for k,h in entries.items()))
        base.mkdir(mode=0o700)
        for key in ('wf24','state'):(base/key).mkdir(mode=0o700)
        for k,h in entries.items():
            data=z.read(k)
            with (base/k).open('xb') as f:
                check(f.write(data)==len(data))
                f.flush()
                os.fsync(f.fileno())
            check(sha((base/k).read_bytes())==h)
    check(not any(k.split('.')[0] in ('wf24','wf16') for k in sys.modules))
    sys.path.insert(0,str(base))
    from wf24 import site24 as t
    for p in (t.CODE,t.STATE,base,home):t.sync(p)
    t.runtime()
    t.cpu_unused()
    # This directory is dedicated to CPU. O has its own original root and lock.
    check(base==t.BASE)
    r=t.resources()
    check(r['disk']>len(archive)*3 and r['inodes']>150)
    check(t.verify_tree()==t.c.CODE)
    info=dict(manifest=manifest,archive=expected,site=t.snapshot('CPU'),issued=False)
    print(t.put(t.STATE/'prepared.json',info),flush=True)
if __name__=='__main__':
    check(len(sys.argv)==3)
    stage(sys.stdin.buffer.read(),*sys.argv[1:])
