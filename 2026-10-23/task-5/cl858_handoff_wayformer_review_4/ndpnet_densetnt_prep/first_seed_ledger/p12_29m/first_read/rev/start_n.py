"""Reviewable in-domain parent/child adapter. No file writes, grants or local provider."""
from pathlib import Path
from hashlib import sha256
import sys
D=Path(__file__).resolve().parent
T=D.parents[5]
ENGINE='71a06ca4a5a3fde0debfd84e5e610124d157228d6d2fc4756cd19c09bed67680'
def need(ok,k):
    if not ok:raise ValueError(k)
def module():
    need(sys.flags.isolated and sys.dont_write_bytecode and 'engine' not in sys.modules,'fresh')
    p=D/'engine.py'
    need(sha256(p.read_bytes()).hexdigest()==ENGINE,'engine')
    sys.path.insert(0,str(D))
    import engine
    need(Path(engine.__file__).resolve()==p,'path')
    return engine

def child(acquire):
    """The reviewed owner entry calls raise SystemExit(start_n.child(acquire))."""
    need(sys.argv[1:]==['--p12-meter-worker','NDPNet'] and callable(acquire),'args')
    return module().worker(acquire)

def mechanism(acquire,admission,*,channels):
    """Use only the admitted in-process call and the prestarted team."""
    return module().mechanism(acquire,admission,channels=channels)

def parent(absolute_entry,entry_digest):
    """Called once after admission by the existing controller, never by a worker."""
    p=Path(absolute_entry)
    need(p.is_absolute() and p.suffix=='.py' and p.resolve()==p and T in p.parents,'entry')
    need(sha256(p.read_bytes()).hexdigest()==entry_digest,'entry-digest')
    return module().supervise(p,entry_digest)

def render(provider_digest):
    """Return inert UTF-8 source for the owner to bind in its own review.
    The approved software-only provider exposes acquire as a context factory.
    Deploy the reviewed source beside this file and the immutable provider.
    """
    need(type(provider_digest) is str and len(provider_digest)==64 and
         all(x in '0123456789abcdef' for x in provider_digest),'provider-digest')
    startup=sha256(Path(__file__).read_bytes()).hexdigest()
    return f'''from hashlib import sha256
from pathlib import Path
import sys
if __name__ != "__main__" or sys.argv[1:] != ["--p12-meter-worker","NDPNet"] or not (sys.flags.isolated and sys.dont_write_bytecode):
    raise SystemExit(2)
d=Path(__file__).resolve().parent
for name,h in (("start_n","{startup}"),("provider_n","{provider_digest}")):
    p=d/(name+".py")
    if name in sys.modules or p.resolve()!=p or sha256(p.read_bytes()).hexdigest()!=h:
        raise SystemExit(2)
sys.path.insert(0,str(d))
import start_n,provider_n
if Path(start_n.__file__).resolve()!=d/"start_n.py" or Path(provider_n.__file__).resolve()!=d/"provider_n.py":
    raise SystemExit(2)
raise SystemExit(start_n.child(provider_n.acquire))
'''.encode('utf8')
