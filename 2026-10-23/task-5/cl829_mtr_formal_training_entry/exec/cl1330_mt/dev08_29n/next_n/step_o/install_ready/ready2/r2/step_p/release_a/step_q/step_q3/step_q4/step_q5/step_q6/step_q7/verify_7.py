from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
P={
 "169": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\mtr_binding.py",
  "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
 ],
 "171": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "172": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "173": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "186": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\mtr_binding.py",
  "b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "688": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\install_4.sh.in",
  "3625b0338f6b810e70f4289a937cd72ab5f4a7e25dfe61940fdccb3b617e3110"
 ],
 "689": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\readback_4.py",
  "330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b"
 ],
 "860": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CLOSURE_29Q7.md",
  "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
 ],
 "861": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CLOSURE_29Q7.txt",
  "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
 ],
 "870": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\route_7.py",
  "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
 ],
 "871": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\make_7.py",
  "0bfa4b43a365f334f25c155bbcc000731e37701c293725a5258fca1bc591e30b"
 ],
 "917": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\review\\03_s07_f3.worker.in",
  "efc137a256eaeb52a48709c5b3c2bcb09270a46fcf72e15104df056a76383ec4"
 ],
 "3201": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "6618": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q6\\runtime_q6.py",
  "a967a8080eb63541542a175e374ff1371e71d37c47f32b814e0d5a38140f01ee"
 ],
 "6619": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q6\\link06_q6.py",
  "3c76498a1fdc3c4d1d5b02e0c36b7605a7f9820d44a838cedbd0e11016147f97"
 ],
 "6622": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q6\\WORKER_LINK_Q6.in.json",
  "e7c177f56ed108abb2d58688203eb488c76169fd1a7195ba828f7e3f7d00491b"
 ],
 "7696": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\RELEASE_4.json",
  "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
 ],
 "7697": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\THREE_4.txt",
  "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
 ],
 "7814": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\installed\\HANDOFF_RB_12867.md",
  "6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"
 ],
 "7818": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\software_5.py",
  "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
 ],
 "7936": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\cl149_gate.py",
  "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
 ],
 "7937": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\PUBLICATION_6.json",
  "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
 ],
 "8517": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ],
 "8928": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ],
 "9812": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\current_q4.py",
  "49ee6204cba066f47951ea81549c2a4efdacd4f26fe59deee6b165501596145f"
 ],
 "9813": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\release_q4.py",
  "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
 ]
}

from types import ModuleType
import ast, base64, copy, json
self_pin()
P['plan']=[str((D/'PLAN_LINK7.md').relative_to(T)),sys.argv[2]]
P['proof']=[str((D/'CLAIMS_PLAN_LINK7.txt').relative_to(T)),sys.argv[3]]
plan=ticket('plan','proof')
ck('plan binds checker',sys.argv[1] in '\n'.join(plan),True)
ticket(860,861)
data={int(k):pin(k) for k in P if k.isdigit() and k not in ('860','861')}
def module(name,raw):
    x=ModuleType(name)
    x.__file__=str(D/(name+'.py'))
    if name=='link07_q7':
        # Match the Linux path grammar of this uninvoked worker on Windows.
        # This changes only the module-local Path binding, not the candidate bytes.
        import builtins, pathlib, types
        def linux_import(key, globals=None, locals=None, fromlist=(), level=0):
            if key=='pathlib' and fromlist==('Path',) and level==0:
                return types.SimpleNamespace(Path=pathlib.PurePosixPath)
            return builtins.__import__(key,globals,locals,fromlist,level)
        x.__builtins__=dict(vars(builtins),__import__=linux_import)
    exec(compile(raw,x.__file__,'exec',dont_inherit=True),vars(x))
    return x
def refusal(tag,call,expected):
    try:
        call()
    except ValueError as exc:
        ck('NEG '+tag,str(exc),expected)
    else:
        ck('NEG '+tag,'accepted',expected)
def put(name,raw):
    with (D/name).open('xb') as f:f.write(raw)
    ck('written '+name,sha((D/name).read_bytes()),sha(raw))
E=module('make_7',data[871])
R=module('route_7',data[870])
art=E.emit(data)
for name,b in art.items():
    if name.endswith('.py'):
        compile(b,name,'exec',dont_inherit=True)
    elif name.endswith('.json'):
        json.loads(b)
    print('EDITOR',name,len(b),sha(b))
c=json.loads(art['CONTACT_7.json'])
req=art['INSTALL_CL149_7.sh']
wire=req.decode('ascii')
ck('wire first line',wire.splitlines()[0],'nvidia-smi --help >/dev/null || exit 70')
code=wire.split("builtin printf '%s\\n' '",1)[1].split("' | /usr/bin/python3 -IBS -",1)[0]
tree=ast.parse(code)
settings={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
          and n.targets[0].id in ('NAMES','PARTS','SPEC','RELEASE','HOST')}
ck('only one new module',settings,dict(NAMES=('cl149_gate.py',),PARTS=tuple(R.ROOT.strip('/').split('/')),
   SPEC={'cl149_gate.py':[len(data[7936]),sha(data[7936])]},RELEASE=sha(data[7937]),HOST=R.HOST))
ck('wire no shell escape or old package',("'" in code,'@@' in code,E.A_ROOT in code,'O_EXCL' in code,
   'O_NOFOLLOW' in code,'os.mkdir(' in code,'got==b' in code),(False,False,False,True,True,True,True))
ck('payload only',base64.b64decode(ast.literal_eval(tree.body[-1].exc.args[0].args[0]),validate=True)==data[7936],True)
ck('wire hash',(c['request'],c['output'],c['source'],c['publication'],c['authorization']),
   (sha(req),sha(art['EXPECTED_7.txt']),R.SOURCE,R.PUB,False))
ck('wire frame literal','lines=["MT241-Q7 STATIC1 "+RELEASE,"/"+"/".join(PARTS)]' in code,True)
# Only static composition of both profiles. The 06 adapter is never invoked.
for tag,step in [('06','01_s06_f3'),('07','03_s07_f3')]:
    p=c['slots'][step]
    code=art[p['entry']]
    tree=ast.parse(code)
    constants={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
               and n.targets[0].id in ('LOCKS','MANIFEST','STEP','ENTRY_PIN')}
    ck('static entry '+tag,(constants['STEP'],constants['MANIFEST'],constants['ENTRY_PIN']),
       (step,p['manifest'],sha(data[171])))
    support=dict(art,**{'entry_current_o.py':data[8517],'witness.py':data[3201],'route_7.py':data[870]})
    ck('static locks '+tag,constants['LOCKS'],{k:sha(support[k]) for k in p['pins']})
    checks=[ast.unparse(a.func) for f in tree.body if isinstance(f,ast.FunctionDef) and f.name=='connect'
            for a in ast.walk(f) if isinstance(a,ast.Call)]
    ck('static wire '+tag,('route.check_site' in checks,'route.lineage07' in checks,
       'keeper.lineage07' in checks,'monitor.prepare' in checks,list(constants['LOCKS'])[-1]),
       (True,tag=='07',tag=='07',True,'route_7.py'))
    worker=json.loads(art[p['worker_template']])
    prefix=p['bundle']+':'+R.ROOT+':'+E.A_ROOT
    ck('static worker '+tag,(worker['step'],worker['status'],worker['keeper_pin'],worker['worker_sha256'],
        'PYTHONPATH='+prefix+' ' in worker['worker_template'],sha(code) in worker['worker_template'],
        p['entry'] in worker['worker_template']),(step,'PC_UNISSUED',None,None,True,True,True))
    proj=json.loads(art[p['import_projection']])
    mods=proj['runtime']['modules']
    ck('static mapped '+tag,(len(mods),mods['cl149_gate'],mods['mtr_binding']['sha256'],p['seed'],
        proj['scope']['step'],proj['deployment'],proj['imports']['binding']),
       (21,dict(path=R.FILE,real=R.FILE,sha256=R.SOURCE),sha(data[169 if tag=='06' else 186]),
        R.STEPS[step],step,None,None))
# Install is not run. A fixture supplies the independent input of the new 07 mapping.
def token(word):return sha(('synthetic-only-'+word).encode())
step='03_s07_f3'
slot=c['slots'][step]
SW=module('software_707',art['software_707.py'])
O=module('release_707',art['release_707.py'])
L=module('link07_q7',art['link07_q7.py'])
B=module('current_707',art['current_707.py'])
base=art['BASE_707.in.json']
package,three=data[7696],data[7697]
scope=dict(step=step,seed=20261007,purpose='minimum_usability_gate')
ck('POS 07 slot',(L.SCOPE,B.SCOPE,B.FIXED['inner'],B.GATE,SW.GATE,O.GATE),
    (scope,scope,sha(art['INNER_707.json']),R.FILE,R.FILE,R.FILE))
ck('POS 07 projection',O.template(base,package,three)==json.loads(art['IMPORT_707.in.json']),True)
ck('POS 07 original binding',L.MANIFEST,'f18456724ebc63acce030785282a577a134416d0d43a15081afb0ca16c83956a')
ck('POS 07 control',str(L.CONTROL),E.SITE+'/dev0607_control/03_s07_f3')
ck('POS 07 own input',str(L.BUNDLE) in json.loads(data[917])['UNISSUED_SCRIPT'],True)
ck('POS 07 source gate alias','gate.scoring is self.seen' in art['software_707.py'].decode(),True)
out=art['EXPECTED_7.txt']
meta=dict(n=970001,host=R.TARGET,request_sha256=sha(req),stdout_sha256=sha(out),stderr_sha256=sha(b''),rc=0)
def static(number):
    return R.readback({k:c[k] for k in ('request','source','publication')},req,data[7936],data[7937],
                      number,meta,0,out,b'')
ins=R.encode(static(meta['n']))
refusal('old install number',lambda:static(12867),'number')
attempt=token('07-attempt')
files=SW.anchor_4(package,three)
files['cl149_gate']=dict(path=R.FILE,real=R.FILE,sha256=R.SOURCE)
review=dict(host=R.HOST,scope=R.ROLE,step=step,seed=20261007,attempt=attempt,
    release=R.PUB,files=files,installation=sha(ins),static8=sha(data[7814]),gate_reviewed=True,
    imports_reviewed_before_entry=True,other_dependencies_covered_by_original_runner=True)
def site(d):
    buf=R.encode(d)
    return R.site(SW,package,three,ins,sha(ins),buf,sha(buf),step=step,attempt=attempt)
loc=site(review)
R.check_site(json.loads(loc),step,attempt)
refusal('foreign site step',lambda:R.check_site(dict(json.loads(loc),step='01_s06_f3'),step,attempt),'site scope')
refusal('review missing',lambda:site(dict(review,gate_reviewed=False)),'review')
refusal('prior install review',lambda:site(dict(review,installation=token('other'))),'review')
def joined(seed,nonce=attempt):
    return SW.bind(data[7936],data[7937],R.PUB,loc,sha(loc),seed=seed,attempt=nonce)
linked=joined(20261007)
origin=O.location(O.eight(package,three),O.gate(SW,data[7936],data[7937],R.PUB),loc,sha(loc),R.PUB,step,attempt)
ck('POS 07 origin and gate mapping',({**linked['core'],**linked['companion']}==origin['files'],
   linked['history'],linked['authorization'],linked['seed']),(True,'UNVERIFIED',False,20261007))
refusal('06 used for 07',lambda:joined(20261006),'seed')
refusal('foreign attempt mapping',lambda:joined(20261007,token('06-attempt')),'site')
# New 07 scoring alias only. Compare compile events, without importing or evaluating any inspected source.
from types import SimpleNamespace
def observe07(wrong=False):
    bodies={k:('synthetic_dependency='+repr(k)+'\n').encode() for k in SW.NAMES}
    bodies['cl149_gate']=data[7936]
    rows={k:dict(origin['files'][k],sha256=sha(bodies[k])) for k in SW.NAMES}
    mockbound=dict(seed=20261007,attempt=attempt,core={k:rows[k] for k in SW.CORE+('cl149_gate',)},
                   companion={k:rows[k] for k in SW.CHILD})
    sources={rows[k]['path']:v for k,v in bodies.items()}
    mods={}
    probe=SimpleNamespace(identity=lambda:(74,72,R.HOST),interpreter=SimpleNamespace(modules=mods),
                          real=lambda v:v,source=sources.__getitem__)
    w=SW.LoadWitness(mockbound,probe,attempt)
    for k,raw in bodies.items():
        m=mods[k]=ModuleType(k)
        m.__file__=rows[k]['path']
        m.__spec__=SimpleNamespace(origin=m.__file__,name=k)
        w.observe(compile(raw,m.__file__,'exec',dont_inherit=True))
    gate=mods['cl149_gate']
    common=mods['cl131.common']
    common.canonical_json=common.check_split=mods['cl131.scoring'].H5Truth=object
    mods['__main__']=SimpleNamespace(gate=gate)
    mods['f3_inputs']=SimpleNamespace(gate=gate,canonical_json=common.canonical_json)
    mods['access_io']=SimpleNamespace(check_split=common.check_split,H5Truth=mods['cl131.scoring'].H5Truth)
    gate.CB,gate.NR=mods['cl131.cache_build'],mods['cl131.native_rows']
    gate.scoring=ModuleType('cl131.scoring') if wrong else mods['cl131.scoring']
    for key in SW.SLOTS:setattr(gate,key,object)
    gate.CB.read_manifest=gate.NR.load_scene_bytes=gate.NR.unpickle_scene=object
    return w.finish(attempt)
seen=observe07()
ck('POS 07 same object',(seen['seed'],seen['attempt'],seen['observed'],seen['authorization']),
   (20261007,attempt,list(SW.NAMES),False))
refusal('07 foreign scoring object',lambda:observe07(True),'gate dependencies')
# Hand-created software-only proof, no real grant or local/remote launcher.
inner=json.loads(art['INNER_707.json'])
proj=json.loads(art['IMPORT_707.in.json'])
rt=proj['runtime']
ck('POS 07 own inner',all(rt['modules'][k]==v for k,v in inner['inner'].items()),True)
ck('POS 07 gate import slot',len(inner['inner']),15)
members={E.path_for(k):v['sha256'] for k,v in inner['inner'].items()}
members.update({'mock_'+str(i):token('m'+str(i)) for i in range(9)})
worker=b'NOT A COMMAND: 07 synthetic'
spec=dict(control=str(L.CONTROL),bundle=str(L.BUNDLE),mode='f3',split='dev',step=step,seed=20261007,
          issue='dummy07',request=token('request07'),manifest=L.MANIFEST,formal=dict(sha256=token('dummy')),
          expected_runtime=rt,members=members)
encoded=R.encode(spec)
proof=R.encode(dict(schema='launcher-pre-entry-v1',issue='dummy07',step=step,seed=20261007,mode='f3',
     request=spec['request'],worker=sha(worker),spec=sha(encoded),formal=spec['formal']['sha256'],
     bundle=str(L.BUNDLE),manifest=L.MANIFEST,members=[dict(relative=k,expected=v,actual=v)
     for k,v in sorted(members.items())],runtime=rt,launcher_pid=72,probe_pid=73,time_ns=1))
mock={'worker.sh':worker,'start.spec.json':encoded,'attempt/START.json':proof}
t=L.ticket(['./link07_q7.py',sha(proof),'72',token('keeper')],74,72)
issued=dict(reference=token('ref07'),scope=scope,parent=72,request_path=L.REQUEST,
            request=spec['request'],worker=sha(worker),start=sha(proof),issue_pin=attempt)
grant=dict(issued=issued,issue='dummy07',spec=sha(encoded),keeper_pin=t['keeper_pin'],inputs={},payload=b'',documents={})
checked=dict(environment=dict(scope=scope,runtime=rt),reference=issued['reference'])
def bind(g):
    return L.bind(t,g,checked,mock.__getitem__,R.encode)
ck('POS 07 actual bind',bind(grant)==issued,True)
refusal('06 request path',lambda:bind(dict(grant,issued=dict(issued,request_path=L.REQUEST.replace(step,'01_s06_f3')))),'link')
refusal('06 seed',lambda:bind(dict(grant,issued=dict(issued,scope=dict(scope,seed=20261006)))),'link')
refusal('parent identity',lambda:bind(dict(grant,issued=dict(issued,parent=75))),'link')
refusal('foreign start',lambda:bind(dict(grant,issued=dict(issued,start=token('start06')))),'link')
keys=('issue_pin','request','start','worker','reference','site')
prior=[dict(step=name,seed=20261006,station=810001+i,desk_receipt=token(name),reconciled=True,
        **{k:token(name+k) for k in keys}) for i,name in enumerate(('01_s06_f3','02_s06_score'))]
claim=dict(ticket=t,issue='dummy07',issued=issued,fresh=True,exclusive=True,station=810003,prior=prior,site=sha(loc))
def sequence(x):
    return R.lineage07(grant,t,sha(loc),x)
ck('POS distinct reserved 07',sequence(claim),attempt)
refusal('07 already consumed',lambda:sequence(dict(claim,fresh=False)),'checkout')
refusal('07 number repeated',lambda:sequence(dict(claim,station=810002)),'sequence')
refusal('07 non-exclusive',lambda:sequence(dict(claim,exclusive=False)),'checkout')
refusal('07 missing previous',lambda:sequence(dict(claim,prior=prior[:1])),'prior count')
bad=copy.deepcopy(claim)
bad['prior'][1]['reconciled']=False
refusal('07 unconfirmed second reconciliation',lambda:sequence(bad),'prior identity')
for k in keys:
    bad=copy.deepcopy(claim)
    bad['prior'][1][k]=sha(loc) if k=='site' else issued[k]
    refusal('07 borrowing '+k,lambda:sequence(bad),'reused identity')
ck('statement unchanged',sha((D/'PLAN_LINK7.md').read_bytes()),sys.argv[2])
ck('original source unchanged',sha((T/P['7936'][0]).read_bytes()),R.SOURCE)
ck('editor unchanged',sha((D/'make_7.py').read_bytes()),P['871'][1])
ck('bridge unchanged',sha((D/'route_7.py').read_bytes()),P['870'][1])
self_pin()
for name,raw in art.items():put(name,raw)
print('SCOPE REVIEW',len(art),'generated artifacts')
print('REVIEW REQUEST',sha(req),'mapping',sha(art['CONTACT_7.json']))
print('PASS PC 07 synthetic only')
