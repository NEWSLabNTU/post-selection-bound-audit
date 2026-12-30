"""30J / 2, only the incremental PC join; artificial buffers, never a real request."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "234": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
    "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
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
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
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
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "8855": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md",
    "dc000fe6b83ecfe66332234f0c457cbbc412149f95d6c36bc578bdeffd80a673"
  ],
  "8856": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_CONTROL_I.txt",
    "e55f727a7ec280f21da09766407d29094a7c2eb4d47a053aa99df402faae2b01"
  ],
  "8876": [
    "cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.txt",
    "e8fdc23c415069c8193872a8f71d7964a3d8ec8d1bf1ccc5481548adb03da2e6"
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

import ast,json,types
D=Path(__file__).resolve().parent
def signed():
    ck('self',h(Path(__file__).read_bytes()),sys.argv[1])
    ck('plan',h((D/'PLAN_JOIN_30J.md').read_bytes()),sys.argv[2])
    b=(D/'CLAIMS_PLAN_JOIN_30J.txt').read_text(encoding='utf-8-sig').splitlines()
    ck('ticket',h((D/'CLAIMS_PLAN_JOIN_30J.txt').read_bytes()),sys.argv[3])
    ck('plan binding',[l for l in b if l.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+sys.argv[2]])
    ck('plan gate',b[-1],'RESULT: PASS')
signed()
doc(8855,8856)
data={PINS[str(i)][0]:read(i) for i in (8922,1235,1350,1351,1302,1215,1216,1254,1255)}
src=read(1354)
mod=types.ModuleType('join_30j')
exec(compile(src,'join_30j.py','exec',dont_inherit=True),vars(mod))
for i in (8922,1235,1350,1351,1302,1215,1216,1254,1255):
    ck('fixed source '+str(i),mod.PINS[str(i)],PINS[str(i)])
fetch=data.__getitem__
def refuse(label,func,reason):
    try:func()
    except ValueError as e:got=str(e)
    else:got='unexpected acceptance'
    ck(label,got,reason)
first=mod.owner06(fetch)
ck('first source only',first,dict(scope=dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate'),
       owner_pin=PINS['8922'][1],application=PINS['1235'][1],notice=PINS['1350'][1]))
altered=dict(data)
altered[PINS['8922'][0]]+=b' '
refuse('one added byte to owner',lambda:mod.owner06(altered.__getitem__),'source 8922')
for k in ('owner_pin','application','notice'):
    refuse('wrong gate source '+k,lambda:mod.join06(fetch,verified_buffers={},primary=None,log=None,
           gate=dict(sha256=first[k])),'decision is not unlock')
for which,seed in [('06',20261006),('07',20261007)]:
    fixed=mod._target(which,fetch)
    ck('independent selection '+which,fixed['seed'],seed)
    ck('derived A1 only '+which,h(mod.wire(dict(identities_sha256=fixed['a1_identity'],windows=795))),
       sys.argv[4])
# Pure fictional source objects. No target paths, formal raw material, real unlock, workers or logging.
def canonical(x):
    return (json.dumps(x,separators=(',',':'),sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n').encode()
identity=h(b'toy ordered list')
N=2915
windows=[dict(window_id='w'+str(i),key=dict(recording_id='rec',anchor_us=i,center_id='c')) for i in range(N)]
scenes={('rec',i):dict(scenario_id=i) for i in range(N)}
names={'w'+str(i):'toy_'+str(i) for i in range(N)}
prov=b''.join(canonical(dict(scenario_id=i,center_objects_id='c',group_name='toy_'+str(i))) for i in range(N))
ms=h(b'toy scenes')
reg=canonical(dict(a1=identity,files=dict(scene_manifest=['scene',ms])))
dev=canonical(dict(provenance=dict(path='prov',sha256=h(prov))))
f=dict(full='toy',a1_identity=identity,formal=dict(path='f',sha256=h(b'toy index')),
       members={'S03_INPUTS.json':h(reg),'dev_bindings.json':h(dev)})
a=canonical(dict(identities_sha256=identity,windows=795))
g=canonical(names)
sample=dict(a1=('toy/A1.primary/A1.json',a),groups=('toy/groups.json',g),
        formal=('f',h(b'toy index'),windows),manifest=('scene',ms,scenes),provenance=('prov',prov),s03=reg,dev_bindings=dev)
ck('toy pair only',mod._bytes(f,**sample),dict(a1_sha256=h(a),groups_sha256=h(g)))
wrong=dict(names)
wrong['w0'],wrong['w1']=wrong['w1'],wrong['w0']
for role,value,reason in [
    ('a1',('other/A1.primary/A1.json',a),'pair paths'),
    ('groups',('other/groups.json',g),'pair paths'),
    ('a1',(sample['a1'][0],a[:-1]),'A1 bytes'),
    ('a1',(sample['a1'][0],canonical(dict(identities_sha256=identity,windows=794))),'A1 bytes'),
    ('s03',reg+b' ','source versions'),
    ('dev_bindings',dev+b' ','source versions'),
    ('formal',('f',h(b'wrong index'),windows),'formal'),
    ('manifest',('scene',h(b'wrong manifest'),scenes),'manifest'),
    ('provenance',('prov',prov+b' '),'provenance'),
    ('formal',('f',h(b'toy index'),windows[:-1]),'full unique'),
    ('groups',(sample['groups'][0],canonical(wrong)),'groups bytes'),
    ('groups',(sample['groups'][0],g+b' '),'groups bytes')]:
    refuse('one field '+role+' '+reason,lambda:mod._bytes(f,**dict(sample,**{role:value})),reason)
tree=ast.parse(src)
calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call)]
ck('no access or release calls',[n.lineno for n in calls if
    (getattr(n.func,'id','') or getattr(n.func,'attr','')) in
    ('open','read_bytes','write_bytes','system','start','Popen','run','launch','materialize','check_split')],[])
calls06=[n for n in calls if isinstance(n.func,ast.Subscript) and isinstance(n.func.value,ast.Name)
         and n.func.value.id=='namespace']
ck('request step and slots',[(ast.literal_eval(n.func.slice),ast.literal_eval(n.args[0]),
       n.args[1].id,[(kw.arg,kw.value.id) for kw in n.keywords]) for n in calls06],
       [('request','06','fetch',[(None,'slots')])])
ck('no operations on original source',h((D/'join_30j.py').read_bytes()),PINS['1354'][1])
signed()
print('DONE: new join only. Original validation, real buffers, approvals in executable form, station and issuance not run.')
