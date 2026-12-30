"""Read only original software and existing PC synthetic evidence. No rebinding or calls."""
from pathlib import Path
import hashlib,ast
d=Path(__file__).resolve().parent
o=d.parent/'evidence_link_pc_1228/once28'
a=Path.cwd()/'cl_mainline_coord_resume_20261226/takeover'
def check(k,x,y):
    print(k,'expected',x,'observed',y,file=f,flush=True)
    if type(x)!=type(y) or x!=y:raise SystemExit(2)
def pin(p,h):
    b=p.read_bytes()
    check(p.name,h,hashlib.sha256(b).hexdigest())
    return b.decode()
with (d/'records/admin_review.txt').open('x',encoding='utf8',newline='\n') as f:
    once=pin(d/'records/once.txt','907eaa3c24f2aa205c556e2961e5eb3f9093375f0147db962d0745d32bb8be26')
    check('communication only completed',True,once.splitlines()[-1].startswith('TRANSPORT ONLY PASS') and '12756 ' in once)
    prev=pin(a/'READ_WF241_IDENTITY_ONLY_20261228_r3.md','c4fbf6d5bf04f5d640710b8c3937e9b6e23c1aa01929f473cce7a43560cd5e68')
    req=pin(o/'admin_once.sh','600d584fde48b2378b70ff16a5f892e81bebf3a963129b0ad21a7376866f3622')
    chk=pin(o/'pc_receipt.py','0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728')
    old=pin(o/'identity_live_r3.py','cab9fe05e161a3fecf8ec07a36cf94eaedef8c2307c1d0eba6eefed257754e21')
    tests=pin(o/'records/admin_test.txt','ccc4b5984652989e14eb6b439de61cb92e7e87ae8c029f9898a7c6a48a18997f')
    isolation=pin(o/'records/isolation.txt','04ce772cbe87150239e22659fe8bba8fc2ad1cfb469ef7f732935f006229f952')
    slots=pin(o/'records/slots_r3.txt','9a2bbc430984c2ca9866ba458b163b71d9daabcb67659a8082d10ee6263321d7')
    check('prior order historical only',True,'--timeout 160' in prev and 'IDENTITY' in prev)
    check('old bindings spent, must replace independently',True,all(s in old for s in ('identity_live_r3.txt','identity_slot_r3.json','identity_claim_r3.json','READ_WF241_IDENTITY_ONLY_20261228_r3')))
    check('one-use and count logic locations',True,all(s in old for s in ("path.open('xb')",'os.fsync','candidate=len(nums)+1','candidate not in nums','not os.path.lexists','sha(src.read_bytes())==request')))
    check('identity and no downstream',True,all(s in req for s in ("MODE='IDENTITY'","packet=emit(FixedReader(MODE))","downstream_release=False","len(rows)==3","overall='UNPROVEN'","present_files='NOT_CHECKED'","independent_history='UNPROVEN'")))
    check('pc acceptance restrictions',True,all(s in chk for s in ('issued_number','issued_sha','wrapper_exit==0',"m['rc']==0",'and not err',"ob['downstream_release'] is False","validate(ob['rows']) is True","'IDENTITY_STATUS_ONLY' if mode=='IDENTITY'")))
    check('existing admin result','PASS synthetic only 37',tests.splitlines()[-1])
    check('existing separation',True,all(x in isolation for x in ('only admin entries expected 29 observed 29','summary only path 0 expected HOLD observed HOLD','summary only path 1 expected HOLD observed HOLD','entered readers expected 0 observed 0')))
    check('existing numbering cases',True,slots.splitlines()[-1]=='SYNTHETIC PASS' and 'observed (4, True, False)' in slots and 'observed (4, False, False)' in slots)
    print('PC_ONLY. No slot, no program loaded, old PC supervisor cannot be run again. Await fresh administrative order.',file=f)
