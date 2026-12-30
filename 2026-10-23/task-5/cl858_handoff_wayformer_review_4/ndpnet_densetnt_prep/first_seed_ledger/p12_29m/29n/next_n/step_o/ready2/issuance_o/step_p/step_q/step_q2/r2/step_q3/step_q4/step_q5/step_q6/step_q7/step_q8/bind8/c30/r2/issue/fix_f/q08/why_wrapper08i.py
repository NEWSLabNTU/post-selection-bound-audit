"""Read-only classification. No call to the wrapper or target."""
import sys,json,hashlib,types
from pathlib import Path
def check(ok):
    if not ok:raise ValueError
def read(f,pin):
    check(f.resolve(strict=True)==f and f.stat().st_nlink==1)
    b=f.read_bytes()
    check(hashlib.sha256(b).hexdigest()==pin)
    return b
def diagnosis():
    top=Path(json.load(sys.stdin))
    w=top/'ssh_log.py'
    data=read(w,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    m=types.ModuleType('bound_admin')
    m.__file__=str(w)
    exec(compile(data,str(w),'exec',dont_inherit=True),vars(m))
    check(m.LOG==top/'ssh_log' and not list(m.LOG.iterdir()))
    mark=json.loads((top/'P12_ND_29Q08.consumed').read_bytes())
    check(mark[2:5]==['P12_ND_29Q08','P12_ND_29Q_AUDIT08',1])
    text=read(top/'request.sh',mark[8]).decode('utf8','replace')
    print('host_allowed','10.4.42.241' in m.HOSTS)
    print('denied_word',bool(m.DENY.search(text)))
    print('removal_refusal',any(not all(any(t.startswith(p) for p in m.ALLOWED_RM) for t in r.split()[1:] if not t.startswith('-')) for r in m.RM.findall(text)))
    print('log_empty',not list(m.LOG.iterdir()))
if __name__=='__main__':
    try:diagnosis()
    except BaseException as e:
        print('diagnosis stopped',type(e).__name__)
        sys.exit(1)
