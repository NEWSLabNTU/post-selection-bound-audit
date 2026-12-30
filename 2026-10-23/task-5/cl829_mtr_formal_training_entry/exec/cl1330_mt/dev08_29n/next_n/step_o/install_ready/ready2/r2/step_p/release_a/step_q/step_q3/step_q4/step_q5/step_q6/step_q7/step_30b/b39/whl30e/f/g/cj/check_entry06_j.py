"""30J / 2, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "158": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
    "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1350": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "1351": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt",
    "2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1381": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md",
    "bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"
  ],
  "1397": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "5822": [
    "cl131_post_seed2_tools/tools/cl131/common.py",
    "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
  ],
  "7073": [
    "cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/CLAIMS_SIGNATURE_A_NUPLAN_2.txt",
    "bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"
  ],
  "8922": [
    "cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json",
    "78570e0a5f3dcf912e959798b430d9b71e818fe648ae93f34f8946a5cfc77e67"
  ]
}
def ck(what,got,want):
    print(what,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise SystemExit(1)
def h(b):return sha256(b).hexdigest()
def read(i):
    name,pin=PINS[str(i)]
    p=Path(name)
    ck(str(i)+' '+name,p.is_file(),True)
    b=p.read_bytes()
    ck(str(i)+' sha256',h(b),pin)
    return b
def doc(i,j):
    b=read(j).decode('utf-8-sig').splitlines()
    ck(str(j)+' last',b[-1],'RESULT: PASS')
    line='draft sha256 after fill: '
    ck(str(j)+' binding',[x for x in b if x.startswith(line)],[line+PINS[str(i)][1]])
    read(i)

import ast, copy, json
D=Path(__file__).resolve().parent
def signed():
    ck('self',h(Path(__file__).read_bytes()),sys.argv[1])
    ck('plan',h((D/'PLAN_GATE_ENTRY_J.md').read_bytes()),sys.argv[2])
    b=(D/'CLAIMS_PLAN_GATE_ENTRY_J.txt').read_text(encoding='utf-8-sig').splitlines()
    ck('ticket',h((D/'CLAIMS_PLAN_GATE_ENTRY_J.txt').read_bytes()),sys.argv[3])
    ck('plan binding',[l for l in b if l.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+sys.argv[2]])
    ck('plan gate',b[-1],'RESULT: PASS')
signed()

def reject(label, action, reason):
    observed='returned'
    try:
        action()
    except ValueError as exc:
        observed=str(exc)
    ck(label, observed, reason)

code=read(1397)
tree=ast.parse(code)
def command(name, **kwargs):
    ns=dict(__name__=name,**kwargs)
    exec(compile(code,'enter_request06_j.py','exec',dont_inherit=True),ns)
    return ns

m=command('__local_check__')
first={'step':'01_s06_f3','seed':20261006,'purpose':'minimum_usability_gate'}
ck('pinned originals',m['SOURCES'],{k:PINS[k] for k in ('1215','1216','1235','1302','1350','1351','1354','8922')})
ck('registration identity',m['PLAN'],PINS['158'][1])
ck('A receipt identity',m['SIG_RECEIPT'],PINS['7073'][1])
ck('common identity',m['COMMON'],PINS['5822'][1])
ck('A identity in administrative order',m['SIGNATURE'] in read(1381).decode('utf-8-sig'),True)
source=read(1354)
api=m['load_join']({PINS['1354'][0]:source}.__getitem__)
ck('join scope',api.FIRST,first)
reject('join changed one byte',lambda:m['load_join'](lambda key:source+b' '),'join source')
calls=[c for c in ast.walk(tree) if isinstance(c,ast.Call)]
links=[c for c in calls if isinstance(c.func,ast.Attribute) and c.func.attr=='join06']
ck('one existing join',[(c.func.value.id,c.args[0].id,[k.arg for k in c.keywords]) for c in links],
   [('join','once',['verified_buffers','primary','log','gate'])])
ck('no direct business operations',[c.lineno for c in calls if
    (getattr(c.func,'id','') or getattr(c.func,'attr','')) in
    ('open','read_bytes','write_bytes','system','start','Popen','run','launch','materialize','check_split','print','request')],[])

# Non-issuing shape only. No filesystem target, permit document, unlock phrase or actual request.
ref=dict(path='/unit/nonfile',sha256=h(b'opaque shape without a document'))
ck('reference shape',m['checked_reference'](ref)==ref,True)
for field,value,reason in [
    ('path','../relative','gate path'),('sha256','0'*64,'gate digest'),('extra',True,'gate reference')]:
    reject('reference '+field,lambda:m['checked_reference'](dict(ref,**{field:value})),reason)
for k,pin in list((k,v[1]) for k,v in m['SOURCES'].items())+[(k,m[k]) for k in ('SIGNATURE','COMMON','SIG_RECEIPT','PLAN')]:
    reject('substitution '+k,lambda:m['checked_reference'](dict(ref,sha256=pin)),'administrative substitution')
seen=[]
reject('command stops before fetch',lambda:command('__p06_request__',fetch=seen.append,
    verified_buffers=None,primary=None,log=None,gate=dict(ref,sha256=PINS['8922'][1])),
    'administrative substitution')
ck('no access on substitution',seen,[])

# Only verify the new readback against a deliberately incomplete, non-runnable memory object.
a,g=h(b'a'),h(b'g')
purpose=first['purpose']
fixed=dict(seed=first['seed'],plan=PINS['158'][1],formal={},a1_identity='unit')
b=dict(step=first['step'],fixed=fixed,parents=dict(home='/x',evo='/y'))
t={'UNISSUED_TEMPLATE':dict(a1={},groups={},formal={},identities_sha256='unit',
                            split='dev',unlocks={purpose:'@GATE@'})}
slots=dict(a1_sha256=a,groups_sha256=g,primary='home',log='/unit/log',gate=ref)
shape=dict(a1={'sha256':a},groups={'sha256':g},formal={},identities_sha256='unit',
           split='dev',unlocks={purpose:ref},log='/unit/log',
           destination='/x/01_s06_f3',backup='/y/01_s06_f3')
wire=json.dumps(shape,sort_keys=True,separators=(',',':')).encode()+b'\n'
owner=PINS['8922'][1]
def checked(who=owner,fields=slots,raw=wire,bind=b,template=t):
    return m['readback']((who,fields,raw),'home','/unit/log',ref,copy.deepcopy(template),bind)
ck('shape byte identity',checked()==(owner,slots,wire),True)
reject('owner',lambda:checked(who=PINS['1350'][1]),'owner link')
reject('slot',lambda:checked(fields=dict(slots,log='/unit/other')),'original slots')
reject('seed',lambda:checked(bind=dict(b,fixed=dict(fixed,seed=20261007))),'registered first')
reject('plan',lambda:checked(bind=dict(b,fixed=dict(fixed,plan=m['SIGNATURE']))),'registered first')
reject('split',lambda:checked(template={'UNISSUED_TEMPLATE':dict(t['UNISSUED_TEMPLATE'],split='other')}),'first template')
reject('file digest',lambda:checked(fields=dict(slots,a1_sha256='0'*64)),'file pin')
reject('backup parent',lambda:checked(bind=dict(b,parents={'home':'/x'})),'volume keys')
reject('request byte',lambda:checked(raw=wire[:-1]),'request bytes')
ck('entry after',h((D/'enter_request06_j.py').read_bytes()),PINS['1397'][1])
signed()
print('DONE local new glue only. No business call, real request, credential creation, dispatch or repeat rehearsal.')
