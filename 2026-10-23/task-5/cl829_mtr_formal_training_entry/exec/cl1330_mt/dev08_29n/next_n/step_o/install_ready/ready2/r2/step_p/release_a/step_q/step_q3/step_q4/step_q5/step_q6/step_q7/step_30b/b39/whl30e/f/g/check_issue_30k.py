"""30K / 2, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "281": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
    "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
  ],
  "916": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py",
    "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1192": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1248": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/RUNTIME_06H.json",
    "a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"
  ],
  "1280": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/close06_i.py",
    "5d53bd106245d087bcea4fb540fb1370386e82d5f2c53e1b9c013b7903676c65"
  ],
  "1301": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/pack_30i.py",
    "1427f064b03ce303bc0ccfb1ce5714cc7d46be961ee5b793f286b33b6ada53c0"
  ],
  "1302": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/material_30i.py",
    "8105687ec553985f4f0fa8f90e0d39e8ec69d2bcad59e80607ddecdd82a3ac18"
  ],
  "1308": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/READY_06_I.json",
    "dd7876efcda30d2ce124f2cb8600397086e1f4a1d04db677099cad7d62c8c987"
  ],
  "1310": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/c06/custody/reference.json",
    "ac280e3f3b9cde2a53af9c9f12f552d374624203f3b4229d6bbdff2507265eef"
  ],
  "1354": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/join_30j.py",
    "1c25925351b40ce7654ed2b0ca9d2036d4070cf5b0fa4c0b9c8abc96fe606b4c"
  ],
  "1397": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "1438": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/issue06_k.py",
    "66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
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
  "9068": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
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
    ck('plan',h((D/'PLAN_ISSUE_30K.md').read_bytes()),sys.argv[2])
    b=(D/'CLAIMS_PLAN_ISSUE_30K.txt').read_text(encoding='utf-8-sig').splitlines()
    ck('ticket',h((D/'CLAIMS_PLAN_ISSUE_30K.txt').read_bytes()),sys.argv[3])
    ck('plan binding',[l for l in b if l.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+sys.argv[2]])
    ck('plan gate',b[-1],'RESULT: PASS')
signed()

def refused(tag, fn, reason):
    got='returned'
    try:fn()
    except ValueError as ex:got=str(ex)
    ck(tag,got,reason)

raw=read(1438)
mod=types.ModuleType('issue06_k')
exec(compile(raw,'issue06_k.py','exec',dont_inherit=True),vars(mod))
ck('embedded path/pin set',mod.PINS=={k:v for k,v in PINS.items() if k!='1438'},True)
tree=ast.parse(raw)
cls=next(n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='First06')
defs={n.name:n for n in cls.body if isinstance(n,ast.FunctionDef)}
ordinary={PINS[str(k)][0]:k for k in (281,916,6110,6123,8705,8864,6129,6732,6731,3322,3323,3206,1248,1397,1302,1308,1280,1182)}
seen=[]
def get(path):
    if path not in ordinary:raise AssertionError('outside ordinary software')
    seen.append(path)
    print('FETCH',ordinary[path])
    return Path(path).read_bytes()
f=mod.First06(Path.cwd(),get)
ck('unissued first', (f.state,f.vol.row['step'],f.vol.row['seed'],f.vol.row['purpose']),
    ('new','01_s06_f3',20261006,'minimum_usability_gate'))
ck('scope',len(f.ready['files']),27)
ck('late roles',sorted(f.ready['unissued_control']),sorted(('custody/site.json','custody/admission.json',
    'request.json','worker.sh','start.spec.json')))
ck('source probe vs row',f.ready['files']['start_probe.py'],f.vol.row['probe_bytes_sha256'])
ck('import source',f.vol.desk.sha is f.s.load(281).sha,True)
ck('reconciliation source',f.s.load(1280).DESK,PINS['916'][1])
ck('reconciliation prepare',f.s.load(1280).PREPARE,PINS['281'][1])
ck('reconciliation holder',f.s.load(1280).KEEPER,PINS['9068'][1])
bad=mod.Sources(Path.cwd(),lambda name:b'changed')
refused('changed software',lambda:bad.raw(1397),'source 1397')
# Verify only new call-site compatibility. No real receipts, grant, request, site or old runs.
def call(method,attr):
    c=[n for n in ast.walk(defs[method]) if isinstance(n,ast.Call) and
       isinstance(n.func,ast.Attribute) and n.func.attr==attr]
    ck(method+'.'+attr+' count',len(c),1)
    return c[0]
for method,attr,fn in [
 ('layout','receive',f.vol.receiver.receive),('layout','receive_first',f.vol.receive_first),
 ('request','prepare',f.entry.prepare),('request','site',f.material.site),
 ('compile','materialize',f.material.materialize),('handoff','final_inputs',f.observe.final_inputs),
 ('handoff','review_first',f.vol.review_first),('close','settle',f.s.load(1280).settle)]:
    c=call(method,attr)
    kw={node.arg:None for node in c.keywords if node.arg}
    if any(k.arg is None for k in c.keywords):
        kw.update(dict.fromkeys(('issue_pin','reviewed_site_body','reviewed_site_pin')))
    bound=inspect.signature(fn).bind(*[None for n in c.args],**kw)
    ck(method+'.'+attr+' arguments bound',bool(bound.arguments),True)
ck('sources consumed once',len(seen),len(set(seen)))
ck('launch before close',[a.arg for a in defs['handoff'].args.kwonlyargs if a.arg in
    ('r','final_head','claim','entry','confirm','witness_exit','private_copy')],[])
ck('non-business imports',sorted(set(z.name for z in ast.walk(tree) if isinstance(z,ast.alias)
    and z.name in ('subprocess','socket','paramiko','ssh','h5py','scoring_entries','access_io'))),[])
refused('early follow-up',lambda:f._take('issued'),'sequence')
ck('hold retained',f.state,'stopped')
# Fictional byte roles only. None of the following is an operational request or authority.
fixed={'unit'+str(i):str(i).encode() for i in range(26)}
fixed['start_probe.py']=b'opaque test probe'
late={n:('fiction '+n).encode() for n in f.ready['unissued_control']}
inventory=dict(files={k:h(v) for k,v in fixed.items()},unissued_control=list(late))
launch=b'not a script'
ad=h(b'unissued unit')
all_files={**fixed,**late}
review=mod.encode(dict(scope=mod.BASE,issue=ad,files={k:h(v) for k,v in all_files.items()},
                       launch=h(launch),authorization=False))
def merged(a=fixed,b=late,c=launch):
    return mod.released_files(inventory,a,b,review,c,ad)
ck('32 distinct roles',merged()==all_files,True)
refused('one static byte',lambda:merged(a=dict(fixed,unit0=b'0 ')),'software bytes')
refused('one late byte',lambda:merged(b={**late,'worker.sh':b'changed'}),'release inventory')
refused('launcher',lambda:merged(c=launch+b' '),'release inventory')
# Check only the new table projection with non-operational tokens and an incomplete shape.
q=mod.encode(dict(a1=None,groups=None,log=None,backup=None,destination=None,
                  unlocks={mod.BASE['purpose']:None}))
a=mod.encode(dict(request=h(q),scope=mod.BASE,issue_pin=None,owner_pin=None,desk_pin=None,
                  reference=None,site=None,station=None,keeper_pin=None))
v=mod.encode(dict(scope=mod.BASE,issue=h(a),launch=h(launch),files={'request.json':h(q)}))
binding=mod.render_binding({'unit':1},{},q,a,v)
ck('no forward claims',sorted(json.loads(binding)),sorted(
    'scope original_row issue_pin owner_pin desk_pin reference site expected_station admission files launch keeper_pin targets a1 groups gate'.split()))
refused('one binding input',lambda:mod.render_binding({'unit':1},{},q+b' ',a,v),'binding chain')
six=mod.pins(all_files,launch,binding)
objects={'launch':launch,'bindings':binding,'request':late['request.json'],'worker':late['worker.sh'],
         'spec':late['start.spec.json'],'probe':fixed['start_probe.py']}
ck('six actual roles',mod.read_six(objects,dict(objects),six)==six,True)
for name in objects:
    refused('one readback '+name,lambda:mod.read_six(objects,{**objects,name:objects[name]+b' '},six),
            'same issue bytes')
refused('independent pin',lambda:mod.read_six(objects,dict(objects),dict(six,spec=h(b'wrong'))),'actual six')
# In-memory dummy rows only, never copied from a log. No original log IO or settlement.
prior=b'unit\r\n'
before={'last':0,'length':len(prior),'prefix':h(prior)}
p='minimum_usability_gate'
def tail(event='closed',n=1):
    rows=[dict(event=ev,formal_sha256='unit',number=n,purpose=p,split='dev',timestamp='fake')
          for ev in ('reserved_before_open',event)]
    return ('\n## 第 1 条（CL829 MTR，minimum_usability_gate）\n'+
            ''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows)).encode()
def suffix(data,old=before):
    head={'last':1,'prefix':h(data),'length':len(data)}
    return mod.journal_tail(old,head,data,1,'unit')
ck('suffix only',suffix(prior+tail())==tail(),True)
refused('prefix change',lambda:suffix(prior+tail(),dict(before,prefix=h(b'other'))),'journal identity')
refused('ending',lambda:suffix(prior+tail('interrupted_after_open')),'journal event')
x=tail().replace(b'"number": 1',b'"number": 2',1)
refused('reservation number',lambda:suffix(prior+x),'journal event')
refused('extra line',lambda:suffix(prior+tail()+b'\n'),'only one completed append')
ck('close ordering',call('close','settle').lineno >
   next(n.lineno for n in ast.walk(defs['close']) if isinstance(n,ast.Call)
        and isinstance(n.func,ast.Name) and n.func.id=='journal_tail'),True)
ck('program after',h((D/'issue06_k.py').read_bytes()),PINS['1438'][1])
signed()
print('DONE: original ordinary definitions and new structure checks only; no live gate, issue, launch or log operation.')
