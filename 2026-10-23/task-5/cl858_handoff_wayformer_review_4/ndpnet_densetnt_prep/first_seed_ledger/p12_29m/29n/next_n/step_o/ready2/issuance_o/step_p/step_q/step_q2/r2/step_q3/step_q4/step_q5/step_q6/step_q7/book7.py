"""Same-process allocator handoff. No acquisition of a frame or release authority."""
import time,json
from hashlib import sha256
from pathlib import Path
SCOPE='b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe'
PUBLIC='55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b'
FRAME='b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858'
BOOK='49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181'
ISSUE='fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2'
START=1798558920000000000
END=1798561800000000000
def need(test):
    if not test:raise ValueError('book')
def verify_public(raw):
    need(sha256(raw).hexdigest()==PUBLIC)
    quote=json.loads(raw)
    quote['row']=tuple(quote['row'])
    r=quote['resources']
    need(quote['admitted_ns']==START and quote['cpu']==23 and quote['row'][:3]==('NDPNet',86400,32<<30)
         and quote['row'][4]==END and quote['last_check_ns']==END-1 and quote['expires_ns']==END+86400*10**9
         and (r['tasks'],r['threads'],r['scratch'],r['inodes'])==(8,8,192<<20,384))
    return quote
def compare(same,registered,actual,now):
    need(START<=now<END and same(registered,actual))
def connect(F,Q,frame,registered):
    # Caller authenticated all modules before loading them at their reviewed paths.
    B=F.B
    for m,pin in ((F,FRAME),(B,BOOK),(Q,ISSUE)):
        p=Path(m.__file__)
        need(p.is_absolute() and p.resolve(strict=True)==p and sha256(p.read_bytes()).hexdigest()==pin)
    need(Q.PINS['B']==F.BOOK_PIN==BOOK and frame.number==12866 and frame.end==END)
    signed=verify_public(registered)
    plan,quote=Q.open_plan(B,frame,attempt='P12_ND_29Q06',admitted_ns=START,evidence=SCOPE,additional=())
    compare(Q.same,signed,quote,time.time_ns())
    return plan,quote
def after_debit(F,Q,plan,decision,independent_echo,registered):
    # No self-echo. Original decision and authenticated response from the allocator only.
    compare(Q.same,verify_public(registered),independent_echo,time.time_ns())
    return Q.handover(F.B,plan,decision,independent_echo)
