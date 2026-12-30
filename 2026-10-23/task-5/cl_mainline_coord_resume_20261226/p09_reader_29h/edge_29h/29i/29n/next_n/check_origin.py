"""Only the new verifier contract and static permit provenance. No attachment."""
import ast
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import sys
from types import SimpleNamespace as NS

HERE = Path(__file__).resolve().parent
I, T5 = HERE.parents[1], HERE.parents[5]
WF = T5/'cl1331_wf_nuplan_142'
REG = T5/'cl_mainline_coord_resume_20261226/takeover/reg29i'
CHANNEL = T5/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_wf_channel/r2'
sys.path[:0] = list(map(str,[HERE,HERE.parent,I/'29n2',I/'29j',I/'critical',I/'claim',
                              I/'next_r2',I.parent,REG,WF/'primary_29a',WF/'evidence_link_pc_1228']))
import origin_n
import registry29i as registry
import relay29n as relay
import service_link as link
from file29 import Stop


def check(key, actual, expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if actual != expected:
        raise AssertionError(key)


def rejected(label, function, why):
    try:
        function()
    except Stop as exc:
        check(label,str(exc),why)
        return
    raise AssertionError(label)


def fields(name, func, obj):
    body = ast.parse((CHANNEL/name).read_bytes())
    node, = (x for x in body.body if isinstance(x,ast.FunctionDef) and x.name==func)
    return {n.slice.value for n in ast.walk(node) if isinstance(n,ast.Subscript)
            and isinstance(n.value,ast.Name) and n.value.id==obj and isinstance(n.slice,ast.Constant)}


phase = (CHANNEL/'phase.py').read_text('utf8')
bridge = (CHANNEL/'bind241_r4.py').read_text('utf8')
expected = {'scope','phase','owner','signed_at','item13_sha256','inventory_sha256',
            'truth_join','attempt','required_free_bytes','required_inodes','batch','accepted_comparison'}
check('R2 referenced permit keys',sorted(expected-fields('phase.py','_run','permit')),[])
for text in ("permit['scope']=='Wayformer-nuPlan-7b'", "permit['truth_join'] is False",
             "permit['attempt']==1", "object_pairs_hook=unique", "ROOT/'authority'/(stage+'.json')"):
    check('R2 '+text, text in phase,True)
for text in ("a['truth_join'] is False", "verb='send_history' if stage=='project' else 'receive_'+stage",
             'self._service.verified_transfer_for_this_process()'):
    check('transfer '+text,text in bridge,True)
proposal = json.loads((WF/'evidence_link_pc_1228/REQUESTS.json').read_bytes())
check('proposal',(proposal['state'],proposal['authority']),('PROPOSAL_ONLY',None))
receipt = json.loads((WF/'primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/accepted.json').read_bytes())
check('installation only',(receipt['state'],receipt['count'],receipt['rc'],receipt['wrapper_rc']),
      ('SOFTWARE_ONLY',56,0,0))

# Fixed inert input from the previous fixture inventory. No live issue or controller.
data = (HERE.parent/'ready_n/records/fiction.bin').read_bytes()
digest = '98628ab7198bb4609428311c499acb8ad4a066bf939be2de281518ab4dd392a9'
check('artificial input',sha256(data).hexdigest(),digest)
b = link.Binding(link.DOMAIN,'unit',1,'p','k','d',tuple((s,'v') for s in link.SYSTEMS),
                 (('a','v'),),tuple((e,'v') for e in link.EXTERNAL),'w','r')
a = registry.Activation('unit',b,HERE,1,2,5,10)
issue = relay.Issue(a,None,'fixture',None,None)
row = origin_n.Registration(issue,None,'unit','primary',True,False)
live = registry.Snapshot(a,'primary',True,False)
state = NS(rows=((digest,row),), current=(digest,live), reads=0, now=5)


def clearance():
    state.reads += 1
    return state.current


def make(pin):
    return origin_n.bind(reference='unit',coordinator='c',principal='r',approval_sha256=pin,
                         registrations=lambda:('c',state.rows),clearance=clearance,
                         clock=lambda:state.now)


v = make(digest)
def candidate():
    return v(data,'unit')


name, entries = candidate()
check('same registration, no mint',(name,len(entries),entries[0] is row),('c',1,True))
rejected('raw changed',lambda:v(data+b' ','unit'),'control bytes')
rejected('wrong reference',lambda:v(data,'another'),'foreign control')
rejected('missing trusted pin',lambda:make(None),'missing origin binding')
for bad, reason in [((), 'original count'), (((digest,row),)*2,'original count'),
                    ((('0'*64,row),),'registration origin')]:
    state.rows = bad
    rejected('original '+reason,candidate,reason)
state.rows = ((digest,row),)
for bad, reason in [(None,'missing original clearance'),(('0'*64,live),'missing original clearance'),
                    ((digest,replace(live,activation=replace(a,inode=3))),'different clearance'),
                    ((digest,replace(live,purpose='prior')),'different purpose'),
                    ((digest,replace(live,revoked=True)),'no live permission')]:
    state.current = bad
    rejected('independent '+reason,candidate,reason)
state.current = (digest,live)
state.now = 10
rejected('clearance expiry',candidate,'inactive')
check('fresh clearance',state.reads,7)
for item, reason in [(dict(scope='Wayformer-nuPlan-7b',phase='apply',truth_join=False),'phase permit'),
                     (dict(state='SOFTWARE_ONLY'),'administrative record'),
                     (dict(state='PROPOSAL_ONLY'),'administrative record')]:
    raw = json.dumps(item).encode()
    refused = make(sha256(raw).hexdigest())
    rejected('excluded '+reason,lambda:refused(raw,'unit'),reason)
print('RESULT: PASS')
