"""DenseTNT 29Q. PC bindings for the fresh 31B entry.
No CLI, no network, no send, no key reservation, no signature, no authority.
Authentication, actual window, independent review and private custody are external.
Use a clean 29N owner interpreter. Keep inputs, errors and all derived bytes private.
"""
import sys, time
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent
P=D.parent
ENTRY='2c5828ce78131424e8b029c23c2dc1733ca9a647899fb20668271ff23096e1bd'
FILES='27698d9e0ef9000c40e38cd3f14e0bebfe48daf350daa11630d183cbdadc3727'
WRAPPER='a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2'
ORDER='6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce'
CLAIMS='3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29'
PRECHECK='P12_DT_31B02_PC_PRECHECK'
CELL='DenseTNT'
KEY=(CELL,'control-supervise','P12_DT_31B02','P12_DT_31B_AUDIT02',2)
SLOT_PREFIX='DT31B2_SLOT DenseTNT control-supervise P12_DT_31B02 P12_DT_31B_AUDIT02 2 172800'
CODE_LINE='DT31B2_CODE '+ENTRY+' '+FILES+' '+WRAPPER
def require(ok,field):
    if not ok:raise ValueError(field)

for filename,identity in [('port_31b02.py',ENTRY),('software_p.json',FILES)]:
    path=P/filename
    require(path==path.resolve() and sha256(path.read_bytes()).hexdigest()==identity,'code')
sys.path.insert(0,str(P))
import port_31b02 as port
require(Path(port.__file__)==P/'port_31b02.py' and port.FILES==FILES and port.j.BASE==WRAPPER,'origin')
require(port.EXPECTED==KEY==port.dt.outgoing(port.index()) and
        (port.TIMEOUT,port.WALL,port.MAX_BYTES,port.MAX_INODES)==(172800,86400,67108864,64),'fixed')
require(port.dt.bridge.ORDER is port.dt.bridge.PROOF is None,'fresh-process')
bind_signed_install=port.dt.bridge.bind_signed_install
DiagnosticStop=port.DiagnosticStop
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
    require(cpu==10 and threads==16,"bound-team")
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
