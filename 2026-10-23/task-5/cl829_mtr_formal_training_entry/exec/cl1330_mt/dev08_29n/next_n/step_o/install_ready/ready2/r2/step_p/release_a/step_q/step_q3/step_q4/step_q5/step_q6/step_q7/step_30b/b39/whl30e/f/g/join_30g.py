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
 "879": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\BASE_706.in.json",
  "4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"
 ],
 "880": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\IMPORT_706.in.json",
  "a6ab80a14618882d01480baea2586f930f82bc63c0ad0e08bc46222f66436842"
 ],
 "881": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\current_706.py",
  "144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"
 ],
 "882": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\release_706.py",
  "f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"
 ],
 "884": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\runtime_706.py",
  "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
 ],
 "888": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\BASE_707.in.json",
  "13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"
 ],
 "889": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\IMPORT_707.in.json",
  "ee189ce9cf8b2dd04074364730314cdd8320b2f2361278cd9a5444f60a34b432"
 ],
 "890": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\current_707.py",
  "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"
 ],
 "892": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\release_707.py",
  "9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f"
 ],
 "894": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\runtime_707.py",
  "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
 ],
 "952": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\STATIC1_12874.json",
  "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
 ],
 "994": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\link06_b.py",
  "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
 ],
 "995": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\link07_b.py",
  "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
 ],
 "998": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\CONTACT_B.json",
  "4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce"
 ],
 "1024": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\official.whl",
  "8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"
 ],
 "1026": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\REFERENCE_E.json",
  "22020d0df36f2d83f8925f6db9c13bf94e3f5208794b930b83f15fccdf277543"
 ],
 "1034": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\ROLES_E.json",
  "800942eb15304bfc1cafb6165662515753f806327c0a9a9f2906923621707508"
 ],
 "1035": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\INTERSECTION_E.json",
  "7990e2082dfca8788804a9914a07f9c039bf5946e15aafae01031ac6d722383e"
 ],
 "1122": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\H5PY_F.in.json",
  "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
 ],
 "1123": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\REQUIRED_F.json",
  "02b1905593b87799581219d664edfe1ec91b5e4c4673636e664fe240040d730a"
 ],
 "1134": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_LOAD_30G.md",
  "21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"
 ],
 "1135": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_LOAD_30G.txt",
  "a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9"
 ],
 "7189": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "7936": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\cl149_gate.py",
  "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
 ],
 "7937": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\PUBLICATION_6.json",
  "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
 ],
 "8391": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\h5py_release_adoption30e.txt",
  "e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6"
 ],
 "8491": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\P06_LOAD_F.sh",
  "8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c"
 ],
 "8492": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\receive_f.py",
  "be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"
 ],
 "8493": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\CONTACT_F.json",
  "f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"
 ],
 "8497": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\HANDOFF_P06_LOAD_30F.md",
  "ff286ff87018df6005e4b1da6bab40e7151bd555533aefb75a296f78f85f7080"
 ],
 "8498": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\CLAIMS_HANDOFF_P06_LOAD_30F.txt",
  "f0c56e65c69710f0d811607f244406c55b36d64c2b3b6ddd66f7ba2b103de853"
 ]
}
import json,ast,types,copy

def canonical(x):
    return (json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n').encode()

def approved():
    plan=(D/'PLAN_JOIN_30G.md').read_bytes()
    receipt=(D/'CLAIMS_PLAN_JOIN_30G.txt').read_bytes()
    ck('plan',sha(plan),sys.argv[2])
    ck('receipt',sha(receipt),sys.argv[3])
    lines=receipt.decode('utf-8-sig').splitlines()
    ck('issued version',sys.argv[1] in plan.decode('utf-8-sig'),True)
    ck('proof',lines[-1],'RESULT: PASS')
    ck('plan pin',[x for x in lines if x.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+sha(plan)])

def assignment(source,key):
    vals=[ast.literal_eval(v.value) for v in ast.parse(source).body if type(v) is ast.Assign
          and len(v.targets)==1 and getattr(v.targets[0],'id',None)==key]
    ck('one constant '+key,len(vals),1)
    return vals[0]

def ref(k):
    return dict(file=P[str(k)][0].replace('\\','/'),sha256=sha(B[k]))

def save(name,raw):
    with (D/name).open('xb') as fd:
        fd.write(raw)
    ck('materialized '+name,sha((D/name).read_bytes()),sha(raw))
    return dict(file=name,sha256=sha(raw))

self_pin()
approved()
B={i:pin(i) for i in map(int,P)}
dispatch=B[1134].decode('utf-8-sig').splitlines()
for i in (8491,8492,8493,8391,8497,8498,7189):
    matches=[x.split(' | ')[-1] for x in dispatch if x.startswith('C'+str(i)+' | ')]
    ck('dispatch C'+str(i),matches,[sha(B[i])])
p=json.loads(B[8493])
ck('original command',p['command'],dispatch[6])
for k,i in [('request',8491),('receiver',8492),('wrapper',7189),('basis',998),('contract',1123)]:
    ck('contact '+k,p[k],sha(B[i]))
for k,w in [('REQUEST',sha(B[8491])),('WRAPPER',sha(B[7189])),('COMMAND',dispatch[6])]:
    ck('reader '+k,assignment(B[8492],k),w)
c=json.loads(B[1123])
embedded=assignment(B[8491].split(b'\n',4)[4].split(b'\n',1)[0],'CONTRACT')
ck('request contract',sha(canonical(embedded)),sha(B[1123]))
ck('receiver contract',sha(canonical(assignment(B[8492],'CONTRACT'))),sha(B[1123]))
authority=B[8391].decode('utf-8-sig').splitlines()
for tag,i in [('Roles',1034),('source',1026),('comparison',1035)]:
    refs=re.findall(r'\b'+tag+r' ([0-9a-f]{64})\b','\n'.join(authority))
    ck('adopted '+tag,refs,[sha(B[i])])
wheel=[x.split()[-2:] for x in authority if 'Release accepted for path and digest allowlist only.' in x]
ck('approved wheel',wheel,[[sha(B[1024]),str(len(B[1024]))]])
cat=json.loads(B[1034])
ck('package',cat['document'],sha(B[1024]))
ck('map',c['roster'],sha(B[1034]))
ck('adopted role',cat['role'],'h5py')
names=embedded['required']
ck('required count',len(names),20)
ck('unique ordered',names,sorted(set(names)))
ck('outside roster',sorted(set(names)-set(cat['available'])),[])
ck('conditional',sorted(set(cat['available'])-set(names)),p['conditional'])
ck('conditional count',len(p['conditional']),5)
for k in ('entry','available','host','version'):
    ck('published '+k,sha(canonical(c[k])),sha(canonical(cat[k])))
# Independent source = approved release map and package. Membership = order-bound request.
# No measured name, value, host frame or resulting output is used to define the projection.
value=dict(entry=cat['entry'],version=cat['version'],native={n:cat['available'][n] for n in names})
raw=canonical(dict(host=cat['host'],document=sha(B[1024]),origin='INDEPENDENT_RELEASE',
                   role='h5py',value=value))
outside=sha(raw)
for name,got in [('dispatch contract',embedded['projection']),('dispatch contact',p['h5py_pin_candidate']),
                 ('original role',sha(B[1122]))]:
    ck('projection '+name,got,outside)
ck('exact original role',B[1122]==raw,True)
b=json.loads(B[998])
ck('installed gate receipt',sha(B[952]),b['static1_only']['sha256'])
ck('gate edition',sha(B[7937]),b['publication'])
ck('gate source',sha(B[7936]),b['source'])
ck('publication->source',json.loads(B[7937])['sha256'],sha(B[7936]))
sides=[('01_s06_f3',879,880,881,882,884,994,'IMPORT_706_H5.in.json'),
       ('03_s07_f3',888,889,890,892,894,995,'IMPORT_707_H5.in.json')]
outputs={}
index=dict(authority=ref(1134),roster_receipt=ref(8391),roster=ref(1034),common=ref(8493),
           documents={'h5py':ref(1024),'gate_source':ref(7936)},
           proof={'h5py':ref(1122),'h5py_pin':outside,'publication':ref(7937),
                  'publication_pin':b['publication']},slots={},authorization=False,
           installed_observation=None,history='UNVERIFIED',scope='SOFTWARE_ONLY_NO_DATA')
for step,base,template,current,origin,runtime,entry,outname in sides:
    row=b['slots'][step]
    tag=step+' '
    for label,k in [('base',base),('projection_pin',template),('entry_pin',entry)]:
        ck(tag+label,sha(B[k]),row[label])
    for k in (current,origin,runtime):
        fname=Path(P[str(k)][0]).name
        ck(tag+fname,sha(B[k]),row['pins'][fname])
    ck(tag+'published entry',p['slots'][step]['entry_pin'],row['entry_pin'])
    ck(tag+'runtime',p['slots'][step]['runtime'],sha(B[runtime]))
    ck(tag+'previous',p['slots'][step]['required_previous'],row['required_previous'])
    # Approved original pure role verifier. This does not enter the worker.
    api=types.ModuleType('origin_' + step)
    exec(compile(B[origin],'release_'+step+'.py','exec',dont_inherit=True),vars(api))
    ck(tag+'prior',api.PRIOR,sha(B[base]))
    lib=api.build('h5py',raw,outside,B[1024],B[base])
    ck(tag+'accepted role',sha(canonical(lib)),sha(canonical(value)))
    prior=json.loads(B[base])
    old=json.loads(B[template])
    ck(tag+'scope',old['scope'],prior['scope'])
    ck(tag+'branch',old['scope']['step'],step)
    ck(tag+'host',old['runtime']['host'],cat['host'])
    ck(tag+'version vacant',old['runtime']['versions']['h5py'],None)
    ck(tag+'entry vacant',old['runtime']['modules']['h5py'],dict(lib['entry'],sha256=None))
    ck(tag+'wheel vacant',old['documents']['h5py'],None)
    slot='h5py.<required_extensions>'
    ck(tag+'native slot',[n for n in old['native'] if n.startswith('h5py.')],[slot])
    ck(tag+'native vacant',old['native'][slot],None)
    x=copy.deepcopy(old)
    x['documents']['h5py']=sha(B[1024])
    x['runtime']['versions']['h5py']=lib['version']
    x['runtime']['modules']['h5py']=lib['entry']
    x['native']={**{k:v for k,v in old['native'].items() if k!=slot},**lib['native']}
    back=copy.deepcopy(x)
    back['documents']['h5py']=old['documents']['h5py']
    back['runtime']['versions']['h5py']=old['runtime']['versions']['h5py']
    back['runtime']['modules']['h5py']=old['runtime']['modules']['h5py']
    back['native']={k:v for k,v in back['native'].items() if k not in lib['native']}
    back['native'][slot]=old['native'][slot]
    ck(tag+'every other field',sha(canonical(back)),sha(canonical(old)))
    ck(tag+'unissued',[x['deployment'],x['imports']['binding'],x['imports']['reviewed_before_entry']],[None]*3)
    outputs[outname]=canonical(x)
    index['slots'][step]=dict(seed=row['seed'],predecessor=row['required_previous'],
          base=ref(base),fixed_input=ref(template),origin=ref(origin),runtime=ref(runtime),entry=ref(entry),
          partial=dict(file=outname,sha256=sha(outputs[outname])),site=None,attempt=None,authority=None)
    print('WIRE',step,outname,sha(outputs[outname]))
outputs['ROLE_LINK_30G.json']=canonical(index)
for n in outputs:ck('vacant '+n,(D/n).exists(),False)
for n,buf in outputs.items():save(n,buf)
approved()
self_pin()
print('TWO PC PARTIALS ONLY')
