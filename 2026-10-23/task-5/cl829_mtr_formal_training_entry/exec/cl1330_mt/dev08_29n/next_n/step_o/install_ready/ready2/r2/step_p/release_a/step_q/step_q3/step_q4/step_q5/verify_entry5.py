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
import ast, json, difflib, copy, types
from types import SimpleNamespace as NS, ModuleType
P={
 "275": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "570": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\software_p.py",
  "35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"
 ],
 "696": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\RELEASE_4.json",
  "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
 ],
 "697": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\THREE_4.txt",
  "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
 ],
 "698": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\INSTALL_CL131_29Q4.sh",
  "e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1"
 ],
 "703": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\PACK_READY_4.md",
  "1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408"
 ],
 "704": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CLAIMS_PACK_READY_4.txt",
  "b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e"
 ],
 "748": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\software_5.py",
  "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
 ],
 "5046": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prestart_admin_1228\\admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "5821": [
  "cl131_post_seed2_tools\\tools\\cl131\\__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "5823": [
  "cl131_post_seed2_tools\\tools\\cl131\\scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
 ],
 "5832": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "8517": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ]
}
self_pin()
P["plan"]=[str((D/"PLAN_ENTRY5.md").relative_to(T)),sys.argv[2]]
P["claim"]=[str((D/"CLAIMS_PLAN_ENTRY5.txt").relative_to(T)),sys.argv[3]]
plan=ticket("plan","claim")
ck("frozen",all(any(v in line for line in plan) for v in (P["748"][1],sys.argv[1])),True)
R={i:pin(i) for i in [570,275,8517,5046,5832,696,697,698,703,704,748,5821,5822,5823,7165,411,412,413,414]}
old=R[570].decode('utf-8-sig').splitlines()
new=R[748].decode('utf-8-sig').splitlines()
diff=''.join(difflib.unified_diff([x+'\n' for x in old],[x+'\n' for x in new],'software_p.py','software_5.py'))
with (D/'records/entry5.diff').open('xb') as f:f.write(diff.encode('utf-8'))
root='/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01'
prefix='\n'.join(old).rstrip().replace("BASE = '/home/thsxw/cl131/formal_s20261007/code/cl131/'",
              "BASE = '"+root+"/cl131/'").replace('seed in (20261006, 20261007, 20261008)','seed == 20261006')
ck("original methods with two changes",'\n'.join(new).split('# Independent eight-file release,')[0].rstrip()==prefix,True)
def compact(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
def pair(x):
    b=compact(x)
    return b,sha(b)
def bad(label,reason,func,*args,**kwargs):
    answer='accepted'
    try:func(*args,**kwargs)
    except ValueError as e:answer=str(e)
    ck('NEG '+label,answer,reason)

S=ModuleType('software_5')
exec(compile(R[748],'software_5.py','exec',dont_inherit=True),S.__dict__)
names=('cl131','cl131.common','cl131.scoring','cl131.cache_build','cl131.native_rows','cl131.ledger',
       'cl131.semantics','cl131.model_adapter')
raws=dict(zip(names,[R[i] for i in [5821,5822,5823,7165,411,412,413,414]]))
rows={}
for n in names:
    path=root+'/cl131/'+('__init__' if n=='cl131' else n.split('.')[1])+'.py'
    rows[n]={'path':path,'real':path,'sha256':sha(raws[n])}
ck('POS 3+5',S.anchor_4(R[696],R[697]),rows)
bad('release','A package',S.anchor_4,R[696]+b' ',R[697])
bad('old projection','core projection',S.anchor_4,R[696],R[5832])
fixed,=[ast.literal_eval(n.value) for n in ast.parse(R[275]).body if isinstance(n,ast.Assign)
         and isinstance(n.targets[0],ast.Name) and n.targets[0].id=='FIXED']
ck('original three slot',fixed['three'],sha(R[5832]))
ck('original admin',fixed['admin'],sha(R[5046]))
old3,=[json.loads(x.split(' ',1)[1]) for x in R[5832].decode('utf-8-sig').splitlines()
       if x.startswith('INDEPENDENT_LOCAL_3 ')]
ck('three versions', {k:v['sha256'] for k,v in old3.items()},{k:rows[k]['sha256'] for k in names[:3]})
ck('all three relocated',all(rows[k]['path']!=old3[k]['path'] for k in names[:3]),True)
for k,patterns in [(8517,('api.addaudithook(on_exec)','need(write_once(record)==record,','args=original_args()',
                  "kind='ENTRY_BEFORE_CLI_29O'","if frame.f_lineno==149:")),
                 (275,("binding=sha(encode(bundle))","reference=pin","'fixed modules'"))]:
    lines=R[k].decode('utf-8-sig').splitlines()
    for p in patterns:
        hit=[j for j,l in enumerate(lines,1) if p in l]
        ck(str(k)+' '+p+' matches',len(hit),1)
        print('CONSUMER',k,hit[0],p)
next_three={**fixed,'three':sha(R[697])}
spec=dict(kind='P06_CL131_ISOLATED_HANDOFF',origin='PC_CANDIDATE',host=S.HOST,
          existing_fixed=fixed,proposed_fixed=next_three,prior_review_sha256=sha(R[275]),
          prior_entry_sha256=sha(R[8517]),release_sha256=sha(R[696]),installer_sha256=sha(R[698]),
          companion_code_sha256=sha(R[748]),import_root=root,core=list(names[:3]),companion=list(names[3:]),
          gate_role='cl149_gate',env_owner='118',software_owner='241',authorization=False)
with (D/'ENTRY_CONTACT_5.json').open('xb') as f:f.write(compact(spec))
ck('saved contact',sha((D/'ENTRY_CONTACT_5.json').read_bytes()),sha(compact(spec)))
# Fixtures are only test data for the API. No software under review is run or imported.
fakegate=b'# inert fixture for the external module\n'
raws['cl149_gate']=fakegate
host='newslab-server-241'
gatepath='/home/thsxw/cl131/cl149_gate/cl149_gate.py'
files={**rows,'cl149_gate':dict(path=gatepath,real=gatepath,sha256=sha(fakegate))}
role='SOFTWARE_ONLY_NO_DATA'
seed=20261006
attempt=sha(b'fixture attempt')
pub=dict(origin='INDEPENDENT_CURRENT_RELEASE',scope=role,module='cl149_gate',file='cl149_gate.py',
         cl131_manifest=S.MANIFEST,sha256=sha(fakegate),size=len(fakegate),imports=[])
site=dict(release=pair(pub)[1],host=host,seed=seed,attempt=attempt,scope=role,files=files,
          imports_reviewed_before_entry=True,other_dependencies_covered_by_original_runner=True)
doc=dict(gate_source=fakegate,imports=b'fixture-safety',deployment=b'fixture-location')
scope=dict(step='01_s06_f3',seed=seed,purpose='minimum_usability_gate')
env=dict(scope=scope,origin='INDEPENDENT_CURRENT_29O',runtime=dict(host=host,modules={k:files[k] for k in (*names[:3],'cl149_gate')}))
bundle=dict(scope=scope,runtime=env['runtime'],alias='/fixture/alias',native={})
dep=pair(bundle)[1]
ref=dict(**bundle,origin=env['origin'],documents={k:sha(b) for k,b in doc.items()},deployment=dep,
         imports=dict(binding=dep,reviewed_before_entry=True,scope=role),history='UNVERIFIED')
checked=dict(reference=pair(ref)[1],environment=env,env_pin=pair(env)[1],history=ref['history'],
             alias=ref['alias'],native=ref['native'],authorization=False)
issued=dict(scope=scope,reference=checked['reference'])
def review(site=site,ref=ref,checked=checked,docs=doc,seed=seed):
    return S.approved_4(R[696],R[697],pair(pub),pair(site),docs,ref,checked,attempt=attempt,seed=seed)
a=review()
ck('POS approved roles',(a['authorization'],a['deployment'],a['bound']['companion']),
   (False,dep,{n:rows[n] for n in names[3:]}))
bad('scope','seed',review,seed=20261008)
bad('unreviewed imports','dependencies',review,site=dict(site,imports_reviewed_before_entry=False))
bad('different delivery','installed mapping',review,site=dict(site,files={**files,'cl131':old3['cl131']}))
bad('import record','review documents',review,docs=dict(doc,imports=b'different'))
bad('different approval','approved environment',review,checked=dict(checked,reference=sha(b'another')))
bad('binding','current review',review,ref=dict(ref,imports=dict(ref['imports'],binding=sha(b'z'))))
class Probe:
    def __init__(self):
        self.interpreter=NS(path=['/fixture/bundle',root,'/fixture/gate'],modules={})
        self.source_map={v['path']:raws[k] for k,v in files.items()}
    def real(self,p):return p
    def source(self,p):return self.source_map[p]
    def identity(self):return (310,309,host,'/fixture/bin/python','fixture')
def start(probe):
    return S.Entry4(a,checked,issued,probe,attempt=attempt)
p=Probe()
p.interpreter.path[1]=S.LEGACY
bad('legacy path','isolated path',start,p)
p=Probe()
p.source_map[rows['cl131.cache_build']['path']]+=b' '
bad('preload change','before bytes',start,p)
def events(fault=''):
    p=Probe()
    e=start(p)
    table=p.interpreter.modules
    for n,v in files.items():
        fn=v['path']
        obj=ModuleType(n)
        obj.__file__=fn
        obj.__spec__=NS(origin=fn,name=n)
        table[n]=obj
        b=raws[n]
        if n=='cl131.common' and fault=='code':b=b'fixture = 3\n'
        if n=='cl131.ledger' and fault=='omit':continue
        # Compile only. Send synthetic event to the callback. Never execute these code objects.
        e.on_event('exec',(compile(b,fn,'exec',dont_inherit=True),))
    g=table['cl149_gate']
    g.CB=table['cl131.cache_build']
    g.NR=table['cl131.native_rows']
    stub=lambda:None
    for slot in S.SLOTS:setattr(g,slot,stub)
    g.CB.read_manifest=stub
    g.NR.load_scene_bytes=stub
    g.NR.unpickle_scene=stub
    table['cl131.common'].canonical_json=stub
    table['cl131.common'].check_split=stub
    table['cl131.scoring'].H5Truth=stub
    table['__main__']=NS(gate=g)
    table['f3_inputs']=NS(gate=g,canonical_json=stub)
    table['access_io']=NS(check_split=stub,H5Truth=stub)
    return e,p
raw=compact(dict(kind='ENTRY_BEFORE_CLI_29O',pid=310,parent=309,attempt=issued,host=host,
                 env_pin=checked['env_pin'],authorization=False))
def finish(fault):
    global writes
    writes=[]
    e,p=events(fault)
    table=p.interpreter.modules
    if fault=='path':table['cl131.common'].__spec__.origin=old3['cl131.common']['path']
    if fault=='alias':table['cl149_gate'].CB=table['cl131.common']
    if fault=='post':p.source_map[rows['cl131.scoring']['path']]+=b'z'
    if fault=='pid':p.identity=lambda:(410,309,host,'/fixture/bin/python','fixture')
    def keep(x):
        writes.append('companion')
        return b'wrong' if fault=='receipt' else x
    def original(x):
        writes.append('original')
        return x
    answer=e.before_write(raw,keep,original)
    return e,answer
obj,t=finish('ok')
proof=json.loads(obj.record)
ck('POS before CLI',(t==raw,writes,proof['entry'],proof['result']['observed'],proof['authorization']),
   (True,['companion','original'],sha(raw),list(names)+['cl149_gate'],False))
for fault,reason in [('code','exec version'),('omit','exec coverage'),('path','object'),('alias','gate dependencies'),
                     ('post','after bytes'),('pid','same process'),('receipt','companion readback')]:
    bad(fault,reason,finish,fault)
    ck('no original record '+fault,writes,['companion'] if fault=='receipt' else [])
# Delta only. Keep the old fixtures intact and change one field in a separate context.
def change_source(value, *, initial=False):
    global writes
    writes=[]
    alt=dict(a,bound=dict(a['bound'],gate_source=value))
    if initial:
        return S.Entry4(alt,checked,issued,Probe(),attempt=attempt)
    e,p=events()
    e.keys=(alt,checked,issued)
    def keep(x):
        writes.append('companion')
        return x
    def original(x):
        writes.append('original')
        return x
    return e.before_write(raw,keep,original)
same=bytes(bytearray(fakegate))
ck('POS immutable source',(change_source(same)==raw,writes,a['bound']['gate_source'] is fakegate),
   (True,['companion','original'],True))
ck('POS exact snapshot',(type(obj.fixed[0]) is bytes,obj.fixed[0]==fakegate,
   json.loads(obj.fixed[1])[0]['bound']['gate_source']),
   (True,True,dict(type='bytes',length=len(fakegate),sha256=sha(fakegate))))
flip=fakegate[:-1]+bytes([fakegate[-1]^1])
for label,value,reason,initial in [
        ('drift before snapshot',flip,'gate source digest',True),
        ('drift same length',flip,'gate source digest',False),
        ('truncation',fakegate[:-1],'gate source digest',False),
        ('bytearray before snapshot',bytearray(fakegate),'gate source type',True),
        ('bytearray after snapshot',bytearray(fakegate),'gate source type',False),
        ('text after snapshot',fakegate.decode('ascii'),'gate source type',False)]:
    bad(label,reason,change_source,value,initial=initial)
    ck('no writer '+label,writes,[])
ck('program stable',sha((T/P['748'][0]).read_bytes()),sha(R[748]))
self_pin()
print('RESULT: PASS')
