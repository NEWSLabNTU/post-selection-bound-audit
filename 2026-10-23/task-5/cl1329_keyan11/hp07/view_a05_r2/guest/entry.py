"""Original operator only. Use -I -B. The PC and operator authenticate both ledgers
and bind the actual invocation. No fallback grant. Fresh original domain only."""
import sys,os,json,resource,hashlib,stat
from pathlib import Path
def check(b):
    if not b:raise RuntimeError('LOCK')
def read(p,d):
    check(p.resolve(strict=True)==p and p.is_file())
    data=p.read_bytes()
    check(hashlib.sha256(data).hexdigest()==d)
    return json.loads(data)
def main():
    check(sys.flags.isolated and not sys.flags.optimize and sys.dont_write_bytecode)
    check(len(sys.argv)==3)
    base=Path(__file__).resolve().parent
    st=base.stat()
    check(st.st_uid==os.geteuid()!=0 and stat.S_IMODE(st.st_mode)==0o700)
    files=read(base/'files.json',sys.argv[1])
    record=read(base/'admission.json',sys.argv[2])
    check(record['entry']==str(base) and record['manifest']==sys.argv[1] and record['run']=='HP07-a05')
    check({str(p.relative_to(base)) for p in base.rglob('*') if not p.is_dir()}==set(files)|{'files.json','admission.json'})
    for rel,d in files.items():
        p=base/rel
        check(p.resolve(strict=True)==p and base in p.parents and stat.S_ISREG(p.stat().st_mode))
        check(hashlib.sha256(p.read_bytes()).hexdigest()==d)
    sys.path.insert(0,str(base))
    import hp07_fd
    hp07_fd.attach(control_fd,record,sys.argv[2])
    from cl1307_keyan10.hp.controller import execute
    proof=execute(record,base,files)
    check(len(bytes.fromhex(proof))==32)
    return ('HP07-a05 PENDING_PC '+proof+'\n').encode()
if __name__=='__main__':
    os.umask(0o077);resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    control_fd=os.dup(0)
    out=os.dup(1)
    os.register_at_fork(after_in_child=lambda:os.close(out))
    with open(os.devnull,'rb+') as f:
        for n in (0,1,2):os.dup2(f.fileno(),n)
    try:
        b=main();check(os.write(out,b)==len(b))
    except BaseException as exc:
        # Only a fixed pre-controller location. No exception message or values.
        try:
            tb=exc.__traceback__
            where=None
            while tb is not None:
                code=tb.tb_frame.f_code
                if code is main.__code__:
                    if tb.tb_lineno>28:break
                    where=('entry',tb.tb_lineno)
                elif where and code.co_filename==str(Path(__file__).parent/'hp07_fd.py') and code.co_name in ('attach','mounts','history','born'):
                    where=('bridge',tb.tb_lineno)
                tb=tb.tb_next
            else:
                if where:
                    os.write(out,('PRE %s %d'%where).encode('ascii'))
        finally:os._exit(80)
    os._exit(0)
