"""DenseTNT 29Q. PC bindings for the existing, unchanged 29P entry.
No CLI, no network, no send, no key reservation, no signature, no authority.
Authentication, actual window, independent review and private custody are external.
Use a clean 29N owner interpreter. Keep inputs, errors and all derived bytes private.
"""
import sys, time
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
P=D.parent
ENTRY='0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94'
FILES='60606f0cfea9e2369ace39a183e5c5bd057b11ece2a743670bcff05d2772071c'
WRAPPER='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
ORDER='7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e'
CLAIMS='96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84'
PRECHECK='P12_DT_29P01_PC_PRECHECK'
CELL='DenseTNT'
KEY=(CELL,'control-supervise','P12_DT_29P01','P12_DT_29O_AUDIT01',2)
SLOT_PREFIX='DT29P_SLOT DenseTNT control-supervise P12_DT_29P01 P12_DT_29O_AUDIT01 2 172800'
CODE_LINE='DT29P_CODE '+ENTRY+' '+FILES+' '+WRAPPER
def require(ok,field):
    if not ok:raise ValueError(field)

for filename,identity in [('port_p.py',ENTRY),('software_p.json',FILES)]:
    path=P/filename
    require(path==path.resolve() and sha256(path.read_bytes()).hexdigest()==identity,'code')
sys.path.insert(0,str(P))
import port_p as port
require(Path(port.__file__)==P/'port_p.py' and port.FILES==FILES and port.j.BASE==WRAPPER,'origin')
require(port.EXPECTED==KEY==port.dt.outgoing(port.index()) and
        (port.TIMEOUT,port.WALL,port.MAX_BYTES,port.MAX_INODES)==(172800,86400,67108864,64),'fixed')
require(port.dt.bridge.ORDER=='4259d1817075a28480b5e0af5fbf1532636abf651e618f81556d1d4d66c7617b' and
        port.dt.bridge.PROOF=='baaad26dd63c34362ba44c0be58c23e4def35f2808269430e91cd9466ce5802d','install-prefix')
desk=port.dt.desk

def prior_only(*,doc,proof,order_pin,proof_pin):
    """Only under a separately authenticated original-account PC precheck order.
    Verify that order and its actual lifetime directly before this call. No business
    ticket, allocator input or site access. Never report private journal fields.
    """
    port.z.flags()
    require(order_pin!=ORDER and proof_pin!=CLAIMS,'separate-authority')
    scope=port.page(doc,proof,order_pin,proof_pin)
    require(PRECHECK in scope.split(),'purpose')
    with port.x.locked() as (root,user):
        port._prior(root,user)
    return PRECHECK,'PREFIX_CONFIRMED_AT_CHECK_ONLY'

def offer(*,generation,placement,ref,cpu,threads,admitted_ns,last_check_ns,expires_ns,
          frsize,other_bytes,other_inodes,scratch,inodes,
          owner_costs_checked,deployment_bound,observer_bound):
    """One original Offer, no second booking. Caller documents all three facts.
    Use the actual committed increase, which can exceed the net quote within caps.
    """
    p=desk.p
    demand=port.dt.increment(frsize=frsize,other_bytes=other_bytes,other_inodes=other_inodes)
    require(type(scratch) is int and demand['scratch']<=scratch<=port.MAX_BYTES and
            type(inodes) is int and demand['inodes']<=inodes<=port.MAX_INODES,'increment')
    require(owner_costs_checked is True and deployment_bound is True and observer_bound is True,'unconfirmed')
    return p.Offer(cell=CELL,generation=generation,placement=placement,ref=ref,cpu=cpu,threads=threads,
        scratch=scratch,inodes=inodes,admitted_ns=admitted_ns,last_check_ns=last_check_ns,
        expires_ns=expires_ns,roles=p.ROLES[CELL],coverage=p.PROOFS[CELL],work_bound_bytes=30<<30,
        owner_costs_checked=owner_costs_checked,deployment_bound=deployment_bound,observer_bound=observer_bound)

def for_issuer(*,choice,echo,python_pin,grant):
    """Canonical bytes for issuer review, no signature or self-approval."""
    return port.dt.canonical(choice=choice,echo=echo,python_pin=python_pin,grant=grant,now_ns=time.time_ns())

def terms(*,choice,echo,python_pin,grant,approved,control_pin,frsize,other_bytes,other_inodes):
    """Use independently approved bytes and pin, never an echo of this call."""
    require(type(approved) is bytes and port.sha(approved)==control_pin,'control')
    return dict(choice=choice,echo=echo,python_pin=python_pin,grant=grant,approved=approved,
                control_pin=control_pin,frsize=frsize,other_bytes=other_bytes,other_inodes=other_inodes)

def arguments(*,terms,doc,proof,order_pin,proof_pin,annex_pin,ack_pin,request_pin):
    """Construct the named arguments for the original port.on_shift only.
    Independent dispatch, authenticated delivery and unspent admission are mandatory.
    Does not call the issuer or the transport. Never persist returned terms here.
    """
    require(order_pin!=ORDER and proof_pin!=CLAIMS,'separate-authority')
    release=dict(doc=doc,proof=proof,order_pin=order_pin,proof_pin=proof_pin,entry_pin=ENTRY,
                 annex_pin=annex_pin,ack_pin=ack_pin,request_pin=request_pin)
    port.window(port.slot(release),terms['echo'],time.time_ns())
    return dict(terms=terms,release=release)
