"""No generic disk opener. Reads only original approved role descriptors once.
The controller provides a same-lease capability, never raw credential bytes."""
from contextlib import contextmanager
from hashlib import sha256
from pathlib import Path
import sys
D=Path(__file__).resolve().parent
def need(t,k):
    if not t:raise ValueError(k)
class Intake:
    def __init__(self,custody):
        self.c=custody
        self.reference_bytes=custody.reference_bytes
        self.landing_bytes=custody.landing_bytes
        self.members=custody.members
        self.taken=set()
    @contextmanager
    def open_member(self,role,pin):
        need(role not in self.taken and self.members[role]['sha256']==pin and
             self.members[role]['isolated_no_label'] is True,'member')
        self.taken.add(role)
        with self.c.open_member(role,pin) as fd:
            need(not fd.writable() and fd.tell()==0,'mode')
            # Tables/manifests are hashed in reader_n. For the three unordered
            # streams hash the whole immutable handle, rewind, then read exact spans.
            if role.startswith('stream/'):
                h=sha256()
                while True:
                    b=fd.read(4<<20)
                    if not b:break
                    h.update(b)
                need(h.hexdigest()==pin and fd.seek(0)==0,'stream-pin')
            yield fd
    def counts(self):return self.c.counts()
    def retain_in_domain(self,results):self.c.retain_in_domain(results)
def install(start,authorized_open,*,admission=None,channels=None):
    @contextmanager
    def acquire():
        with authorized_open() as custody:
            yield Intake(custody)
    if admission is not None:
        return start.mechanism(acquire,admission,channels=channels)
    need(channels is None,'simulation-only')
    return start.child(acquire)

def mechanism(authorized_open,admission,*,channels):
    """The authorized holder provides first_read, retain and readback for this batch."""
    need(admission is not None and channels is not None,'admission')
    path=D/'start_n.py'
    need(sha256(path.read_bytes()).hexdigest()=='bd38ccdccbb6255cdd388c7607a76a755ca6b606c9dba4cbdf65aaa03889f38b','start')
    import start_n
    need(Path(start_n.__file__).resolve()==path,'start-origin')
    return install(start_n,authorized_open,admission=admission,channels=channels)

def entry(keeper_hash):
    """Return exact sole child source. Original approved keeper_n.acquire is the only dependency
    that cannot be signed or supplied by this build. No invocation or signing here."""
    need(type(keeper_hash) is str and len(keeper_hash)==64 and all(x in '0123456789abcdef' for x in keeper_hash),'keeper')
    locks=(('start_n','bd38ccdccbb6255cdd388c7607a76a755ca6b606c9dba4cbdf65aaa03889f38b'),
           ('owner_bridge',sha256(Path(__file__).read_bytes()).hexdigest()),('keeper_n',keeper_hash))
    return f'''import sys
from pathlib import Path
from hashlib import sha256
if __name__!='__main__' or not (sys.flags.isolated and sys.dont_write_bytecode) or sys.argv[1:]!=['--p12-meter-worker','NDPNet']:
    raise SystemExit(2)
d=Path(__file__).resolve().parent
locks={locks!r}
for name,h in locks:
    p=d/(name+'.py')
    if name in sys.modules or p.resolve()!=p or sha256(p.read_bytes()).hexdigest()!=h:
        raise SystemExit(2)
sys.path.insert(0,str(d))
import start_n,owner_bridge,keeper_n
if any(Path(sys.modules[name].__file__).resolve()!=d/(name+'.py') for name,_ in locks):
    raise SystemExit(2)
raise SystemExit(owner_bridge.install(start_n,keeper_n.acquire))
'''.encode('utf8')
