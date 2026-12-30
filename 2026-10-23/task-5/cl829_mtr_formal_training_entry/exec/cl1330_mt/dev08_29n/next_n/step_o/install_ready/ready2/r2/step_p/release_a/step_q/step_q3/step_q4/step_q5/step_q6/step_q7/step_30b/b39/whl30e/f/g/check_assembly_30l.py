"""30L / 1, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1248": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/RUNTIME_06H.json",
    "a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1308": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/READY_06_I.json",
    "dd7876efcda30d2ce124f2cb8600397086e1f4a1d04db677099cad7d62c8c987"
  ],
  "1397": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "1460": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/assemble06_l.py",
    "773c069cce16c5bf933a12c81d44f888c10b63241d162461bb65324ab812192d"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "6110": [
    "cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py",
    "c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"
  ],
  "6123": [
    "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py",
    "aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"
  ],
  "6129": [
    "cl1332_mtr_nuplan_118/primary_29a/entry29.py",
    "f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"
  ],
  "6731": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py",
    "18a78166cee2dc9224acb6900d4d7a31b46b9a89263ad9c4e597159ceada439e"
  ],
  "6732": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py",
    "ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99"
  ],
  "8705": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "8864": [
    "cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py",
    "6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"
  ],
  "8912": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py",
    "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
  ],
  "9148": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/issue06_k.py",
    "66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22"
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
import ast, inspect, json, types
D=Path(__file__).resolve().parent
def signed():
    ck('self',h(Path(__file__).read_bytes()),sys.argv[1])
    ck('plan',h((D/'PLAN_ASSEMBLY_30L.md').read_bytes()),sys.argv[2])
    b=(D/'CLAIMS_PLAN_ASSEMBLY_30L.txt').read_text(encoding='utf-8-sig').splitlines()
    ck('ticket',h((D/'CLAIMS_PLAN_ASSEMBLY_30L.txt').read_bytes()),sys.argv[3])
    ck('plan binding',[l for l in b if l.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+sys.argv[2]])
    ck('plan gate',b[-1],'RESULT: PASS')
signed()

def refused(tag, fn, reason):
    got='returned'
    try:fn()
    except ValueError as ex:got=str(ex)
    ck(tag,got,reason)


from types import SimpleNamespace as Box
raw=read(1460)
m=types.ModuleType('assemble06_l')
exec(compile(raw,'assemble06_l.py','exec',dont_inherit=True),vars(m))
ck('entry pin',m.ENTRY_SHA,PINS['9148'][1])
ck('entry name',m.ENTRY,PINS['9148'][0])
ck('lock parser pin',m.WRITER_SHA,PINS['8912'][1])
root=Path.cwd()
k=m.source(root)
allow={PINS[str(i)][0]:i for i in (281,6110,8864,6129,6123,8705,6732,6731,3322,3206,1248,1397,1302,1308,1182,1216)}
def fetch(p):
    i=allow[p]
    print('FETCH',i)
    return Path(p).read_bytes()

s=k.Sources(root,fetch)
desk=s.load(6110)
rx=s.load(8864)
roles=s.load(6129).ROLES
fixed=dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate')
ck('this use only',m.SCOPE,fixed)
ck('costs',m.estimate(desk,fixed,{'origin':'unit'}),
    dict(scope=fixed,origin='unit',duration_ns=23760000000000,
         cost={'primary':268435456,'backup':268435456,'control':67108864}))
ck('longer approved duration',m.estimate(desk,fixed,dict(origin='unit',duration_ns=99999999999999))['duration_ns'],99999999999999)
refused('one cost field',lambda:m.estimate(Box(budget=lambda key:dict(desk.budget(key),control=67108865)),fixed,{'origin':'unit'}),'f3 terms')
# Empty identities, incomplete evidence, no real authority, no operational input.
locked=dict(scope=fixed['step'],reservation=False,source=m.WRITER_SHA,pc_head={'unit':'pc'})
batch=dict(authority=dict(custodian=None,pc_log_id=None,origin='not a receipt'),
           station_head={'unit':'other'},station_log={'real':None},
           costs=dict(origin='example',charges_complete=False,charges=[]),
           runtime_origin='origin',independent={},estimate={'origin':'budget'},
           proof={'group':'unit'},now_ns=None)
view=Box(vol=Box(desk=desk,receiver=rx,row={'previous':'custodian_initial'},entry=Box(ROLES=roles)),
         runtime={'host':None,'python':{'path':None}},s=s)
pre=m.intake(view,json.dumps(locked).encode(),batch)
ck('separate head sources',[pre['initial']['body'][name] for name in ('pc_head','station_head')],
    [{'unit':'pc'},{'unit':'other'}])
ck('cost underived',pre['costs']['body'],{'charges_complete':False,'charges':[]})
ck('independent empty',pre['independent'],{})
ck('no environment substitution',pre['expected']['body'],view.runtime)
ck('route',[(pre[x]['kind'],pre[x]['recipient'],pre[x]['scope']) for x in ('initial','costs','expected')],
    [(key,rx.RECEIVER,fixed) for key in ('initial','costs','runtime_expected')])
inspect.signature(k.First06.layout).bind(None,None,**pre)
ck('layout pin source',pre['proof'] is batch['proof'],True)
refused('reservation flag before exchange',lambda:m.once(root,fetch,dict(locked,reservation=True),None,batch,None),'lock source')
refused('wrong use',lambda:m.head(dict(locked,scope='other')),'lock source')
refused('different writer',lambda:m.head(dict(locked,source='other')),'lock source')

# No real admission. The deliberately incomplete object below has one null field.
# Only final_arguments is evaluated, never a handoff or a log operation.
view.scope={'fiction':None}
view.initial=pre['initial']['body']
view.admission=b'{"owner_pin":null}'
a={'reviewed_request_pin':None}
dummy={x:x.encode() for x in roles}
last=dict(proof={'group':'unit','refs':{'keeper':{'projection':None}},'fresh_at_handoff':False},
          keeper={},initial_sha256=None,row_pin=None,env_pin=None,previous_pin=None,
          readback=dummy,received={},checks={},current={'unit':'now'},now_ns=None)
z=m.final_arguments(view,pre,a,last)
inspect.signature(k.First06.handoff).bind(None,**z)
ck('direct raw readback',z['readback']==dummy and z['received'] is last['received'],True)
ck('unissued freshness',z['reviewed']['fresh_at_handoff'],False)
ck('history fields only',sorted(z['historical']),sorted(('path','size','mtime_s')))
ck('current separate',z['current'],{'unit':'now'})
ck('same estimate only with new scope',z['estimate'],dict(pre['estimate'],scope=view.scope))
ck('original independent source',z['environment'],dict(scope=view.scope,origin='origin',runtime=view.runtime))
refused('wrong cohort',lambda:m.final_arguments(view,pre,a,dict(last,proof=dict(last['proof'],group='other'))),'different batch')
refused('missing role',lambda:m.receipt_bytes({n:b for n,b in dummy.items() if n!='spec'},roles),'readback roles')
refused('digest cannot be bytes',lambda:m.receipt_bytes(dict(dummy,worker='text'),roles),'readback bytes')
t=ast.parse(raw)
body=next(n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='stages')
calls=sorted((n for n in ast.walk(body) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute)
              and isinstance(n.func.value,ast.Name) and n.func.value.id=='f'),key=lambda n:n.lineno)
ck('single original sequence',[n.func.attr for n in calls],['layout','request','compile','issue','handoff'])
for n in calls:
    d={x.arg:None for x in n.keywords if x.arg}
    if n.func.attr=='layout':d=pre
    if n.func.attr=='handoff':d=z
    bound=inspect.signature(getattr(k.First06,n.func.attr)).bind(None,*([None]*len(n.args)),**d)
    ck(n.func.attr+' exact arguments',bool(bound.arguments),True)
ck('one observation',[n.lineno for n in ast.walk(body) if isinstance(n,ast.Name) and
   n.id=='observation' and isinstance(n.ctx,ast.Load)],[calls[0].lineno])
events=sorted((n for n in ast.walk(body) if isinstance(n,ast.Yield)),key=lambda n:n.lineno)
ck('ordered events',[n.value.elts[0].value for n in events],['use','admit','approve','readback'])
ck('request use',[(item.arg,item.value.slice.value) for item in calls[1].keywords],
   [(x,x) for x in ('verified_buffers','approved_gate_ref','issue_pin','reviewed_site_body','reviewed_site_pin')])
ck('after exit retained only',body.body[-1].value.elts[1].attr,'close')
ck('no direct side effects',[n.lineno for n in ast.walk(t) if isinstance(n,ast.Call) and
    (getattr(n.func,'id','') or getattr(n.func,'attr','')) in
    ('publish','settle','receive','collect','launch','Popen','run','system','write_bytes','open','checkout')],[])
ck('original after',h(Path(m.ENTRY).read_bytes()),PINS['9148'][1])
ck('new source after',h((D/'assemble06_l.py').read_bytes()),PINS['1460'][1])
signed()
print('DONE offline projections, use adjacency, stage bindings and single-change refusals only.')
