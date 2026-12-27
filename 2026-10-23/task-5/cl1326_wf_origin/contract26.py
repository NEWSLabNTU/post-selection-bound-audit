"""Shared O only. The original registrar owns the authenticated order and exclusion.
Production ABI: /home/thsxw/WF_COORD26/registrar.py in the existing WFO1307a01
server 503573, distinct single pane session WF-O-CL1307-a01-coord, leader exec
PY -I -B /home/thsxw/WF_COORD26/registrar.py. No replacement of PID 503574.
Registrar verifies independent external order and layout pins, loads bridge26.py
by reviewed digest with __file__ set. No REGISTRAR25 or SCHEDULE25 write by caller.
Call bridge26.on_slot(layout=layout_sha, anchor=anchor_bytes, decision=decision_bytes,
originals=originals, authenticate=authenticate, assign=assign, order=order_sha).
authenticate('WF-O',anchor_bytes,decision_bytes,originals) -> True under original authority.
assign(leader,anchor_bytes,decision_bytes) -> (assignment_pin, assignment_bytes).
leader is the actual registrar pane {pid,tick,boot,argv}; only pid is late-bound.
Return (body,reply,RETURN25_sha) only on verified settlement. No retry.
Layout is canonical {relative_file:sha} of operator files plus registrar.py.
Event outside layout. Decision constructed via project(facts, originals, entry, layout)
where entry=FILES.json SHA, layout=final layout SHA. No fields imply MTR acceptance.
"""
import hashlib,json

OWNER='04c3c07a98faf65ed54323183f77b3aeed9a528babd7ce99a7372b5d06c012f8'
CLAIMS='60ef3d8e97a1d93d95f6a097e6976714b288f17bb2dab1859654fa62fe239660'
OP='01a27483-73bf-7a93-9cc9-e91ebdeb2a23'
COORD='01a279ce-2ada-7b43-a86a-dfd5b1985e6f'
GPU='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f'
RUN='WF-O-CL1307-a01'
REG='268392968dcac2bd166c2daad269da563fec6fdc3a5b773429ad78f0c87c67d5'
READY='b05445bc83edebc55f64d3eb84fb62bec45a6959e6071d30dd80c14c8daf02d7'
OFF='cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49'
MAN='ada8ae62927a476b2893e9330c3920c449c2e9fe515e4c707ada18cf4e240976'
PREP='2956760debc5e922077720e9fe27b5f38a349116714d41b2c5051601cc25b7e0'
PROOFS=set('review pc_off slot custody peaks runtime operator isolation order code independent restricted_output site shared'.split())
FIELDS=set('from_ns until_ns seconds budget vram accepted'.split())
ACCEPT=set('private limits operator runtime unused code independent restricted_output site shared sole_issuer no_hp_delay mtr_science_preserved'.split())

def need(x):
    if not x:raise ValueError('shared O hold')
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def sha(b):
    need(type(b) is bytes and b)
    return hashlib.sha256(b).hexdigest()
def counts(v,keys,zero=()):
    need(type(v) is dict and set(v)==set(keys.split()))
    need(all(type(x) is int and (x>=0 if k in zero else x>0) for k,x in v.items()))
def project(facts,originals,entry,layout):
    need(set(facts)==FIELDS and set(originals)==PROOFS)
    pins={k:sha(v) for k,v in originals.items()}
    need(pins['pc_off']==OFF and facts['accepted']==dict.fromkeys(ACCEPT,True))
    need(all(v is True for v in facts['accepted'].values()))
    b,s,v=facts['budget'],facts['seconds'],facts['vram']
    counts(b,'disk memory inodes fd other_ram other_disk other_inodes reserve seconds',
           ('other_ram','other_disk','other_inodes'))
    counts(s,'load forward readback io handover gap')
    counts(v,'wf_mib growth_mib reserve_mib')
    need(b['disk']>=10*2**30 and b['inodes']>=18000)
    need(sum(s.values())-s['gap']<=b['seconds']<=s['gap'])
    need(all(type(facts[k]) is int and facts[k]>0 for k in ('from_ns','until_ns')))
    need(facts['from_ns']+10**9*b['seconds']<facts['until_ns'])
    return wire(dict(facts,decision='APPROVED_ONCE',priority='SHARED_O',issuer='server-241',
        op=OP,registrar=COORD,host='newslab-server-241',gpu=GPU,run=RUN,owner=OWNER,claims=CLAIMS,
        registration=REG,ready=READY,prepared=PREP,manifest=MAN,layout=layout,entry=entry,
        pc_disabled=True,downstream_release=False,proofs=pins))
def anchor_for(decision):
    p=json.loads(decision)['proofs']
    return wire(dict(authority=COORD,run=RUN,registration=REG,ready=READY,decision=sha(decision),
                     shared=p['shared'],slot=p['slot'],order=p['order']))
def assignment_fields(decision,anchor,boot,start,until):
    d=json.loads(decision)
    need(type(start) is int and type(until) is int and 0<start<=d['from_ns']<d['until_ns']<=until)
    return dict(authority=COORD,boot=boot,owner=OWNER,run=RUN,anchor=sha(anchor),
                decision=sha(decision),start=start,until=until,site=d['proofs']['site'],slot=d['proofs']['slot'])
