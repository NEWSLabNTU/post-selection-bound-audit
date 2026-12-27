"""Research-10 real 241 scheduler pane only. No command entry or authorization generation.
The original authenticated scheduling decision and allocation are upstream inputs.
The endorsement is an administrative act under the original account, not a digital signature.
"""
import os, time, stat, json, hashlib, threading, sys, socket
from pathlib import Path
OP='0379760996116e9553f28eda51748f8e61e8b555a3bbf360662b31e36bb03a24'
OWNER='d122b2bd59ac0bd005e3386bb8018a6f473dfa9786bf3196c0da6e73718230dd'
PID_AUTH='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
ROOT=Path('/home/thsxw/WF_O_LINK24/state')
USED=threading.Lock()
def need(ok):
    if not ok:raise RuntimeError('preserve allocation')
def sha(b):return hashlib.sha256(b).hexdigest()

def dispatch(module,authenticated_pin,assignment,anchor,decision,proofs):
    # authenticated_pin is delivered independently by the original custodian after
    # checking the actual order, 20 (or 22) proof meanings and reservation.
    need(USED.acquire(blocking=False) and threading.active_count()==1)
    need(socket.gethostname()=='newslab-server-241' and os.getuid()==os.geteuid()==1000090)
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    need(sha(Path(module.__file__).read_bytes())==OP and module.COORD==PID_AUTH and module.OWNER==OWNER)
    need(type(assignment) is bytes and sha(assignment)==authenticated_pin)
    a=json.loads(assignment)
    need(module.wire(a)==assignment and set(a)==set('authority pid boot owner run anchor decision start until site slot'.split()))
    need(a['pid']==os.getpid() and a['authority']==PID_AUTH and a['owner']==OWNER and a['run']==module.RUN)
    need(a['boot']==Path('/proc/sys/kernel/random/boot_id').read_text().strip())
    need(a['anchor']==sha(anchor) and a['decision']==sha(decision))
    d=json.loads(decision)
    need(a['site']==sha(proofs['site']) and a['slot']==sha(proofs['slot']))
    need(type(a['start']) is int and type(a['until']) is int)
    need(a['start']<=d['from_ns']<=time.time_ns()<d['until_ns']<=a['until'])
    ipc=module.sender()
    need(ipc.STATE==ROOT and ipc.pane(False)==os.getpid())
    st=ROOT.lstat()
    need(ROOT.resolve(strict=True)==ROOT and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o700)
    need(stat.S_ISDIR(st.st_mode))
    def live():
        need(os.getpid()==a['pid'] and ipc.pane(False)==os.getpid() and time.time_ns()<d['until_ns'])
        need(sha(assignment)==authenticated_pin)
    class Slot:
        authority=PID_AUTH
        parent=a['pid']
        until_ns=a['until']
        consumed=False
        def confirmed(self,run,owner,site,slot):
            need(not self.consumed and (run,owner,site,slot)==(a['run'],OWNER,a['site'],a['slot']))
            self.consumed=True
            live()
            need(ipc.publish('COORD_ALLOCATION',a)==authenticated_pin)
            return True
    lease=Slot()
    def check(body):
        live()
        need(lease.consumed and ipc.exact(ROOT/'COORD_ALLOCATION',authenticated_pin)==assignment)
        b=ipc.parse(body)
        need(b['role']==PID_AUTH and b['run']==a['run'] and b['owner']==OWNER)
        need(b['status']=='O_RECEIVED_ONLY' and b['downstream_release'] is False)
        need(b['decision']==a['decision'] and b['anchor']==a['anchor'] and b['slot']==a['slot'])
        need(b['producer']['leader']==a['pid'] and b['registration']==module.REG)
        need(b['release']==sha(proofs['release']) and len(set(b['exits']))==6)
        return dict(issuer=PID_AUTH,parent=os.getpid(),boot=a['boot'],order=authenticated_pin,
                    body=sha(body),verified=b['verified'],status='O_RECEIVED_ONLY')
    def sign_once(owner,body):
        need(owner is lease)
        endorsement=check(body)
        h=ipc.publish('COORD_ENDORSED',endorsement)
        return ipc.exact(ROOT/'COORD_ENDORSED',h)
    def verify_signed(owner,body,saved):
        need(owner is lease and ipc.wire(check(body))==saved)
        return ipc.exact(ROOT/'COORD_ENDORSED',sha(saved))==saved
    body,signed,pin=module.on_release(lease,anchor,decision,proofs,sign_once,verify_signed)
    need(verify_signed(lease,body,signed))
    # Only after readback of COORD_SIGNED. Failure cannot authorize HP07.
    done=ipc.publish('COORD_SETTLED',dict(allocation=authenticated_pin,returned=pin,body=sha(body)))
    return body,signed,pin,done
