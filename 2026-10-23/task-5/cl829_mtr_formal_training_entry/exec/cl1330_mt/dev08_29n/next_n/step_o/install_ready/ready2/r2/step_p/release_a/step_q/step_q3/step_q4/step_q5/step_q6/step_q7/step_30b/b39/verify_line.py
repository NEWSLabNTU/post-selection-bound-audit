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
 "22": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "23": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "24": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "170": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "171": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "172": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "281": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "818": [
  "cl100_f3_scorer\\ego_scorer.py",
  "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5"
 ],
 "832": [
  "cl63_serial_driver\\dev_inputs\\build_dev_inputs.py",
  "d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442"
 ],
 "870": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\route_7.py",
  "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
 ],
 "885": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\link06_q7.py",
  "11f896add4c5b45ff22c954da7213008bd8c661dd745197d1856f294ac91f6c6"
 ],
 "886": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\WORKER_706.in.json",
  "66141db8fe9752786b7d4faf91ecd6c53552cf39959d5df6d6ab0081537db7a4"
 ],
 "891": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\entry_707.py",
  "dd3db7681bfcb619a5fbdc51166e41f36b5d90c5b4cbd7f12d144dbdd6bea49a"
 ],
 "895": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\link07_q7.py",
  "6ae64d0d06aefcf7a9ed6741443c5ed58df233bd80af9652d410bd9767a61fec"
 ],
 "896": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\WORKER_707.in.json",
  "ff1e1cc50b7d072b6fb314d76993c1f69b40a5760185463fa348b9cbfc81cddf"
 ],
 "897": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\CONTACT_7.json",
  "0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44"
 ],
 "913": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\extract_schema.py",
  "02a8df1fd9bb14122d7f955892de1ceca578d9500cfa6325a517147b562cad75"
 ],
 "930": [
  "cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_PREP_30B.md",
  "b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8"
 ],
 "931": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_PREP_30B.txt",
  "00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e"
 ],
 "952": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\STATIC1_12874.json",
  "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
 ],
 "953": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\trace_b.py",
  "49b64a66c37ae792a4c9241db68e963bc2fc6f3bed245df4fc3edf438047f73d"
 ],
 "954": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\trace_b.txt",
  "9b4a747a90749cfcd1174a72c27bc7f2db3b1845fa508337983a16698822cb9d"
 ],
 "955": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\guard_line.py",
  "319aa228e70f390a10dc68a00971fdf1a51c4ae06722d55c510051d4b8b3506e"
 ],
 "956": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\make_b.py",
  "cf54e30ad7cf792c66e59aca6563db4a45446ea7348ad1a351902d2d4020fa15"
 ],
 "957": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\scope_b.txt",
  "1c17d07548384e8ef5f337934bda383e971c2e607ce38b0908fa155ecce79a5c"
 ],
 "958": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\toy_b.py",
  "177286260bd5f1d9907929ae3049284e6389935d6166c2f38efdddd8d2589785"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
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
 ]
}
import ast, json, types
self_pin()
def plan():
    a=(D/'PLAN_LOCAL39.md').read_bytes()
    b=(D/'CLAIMS_PLAN_LOCAL39.txt').read_bytes()
    ck('plan',sha(a),sys.argv[2])
    ck('proof',sha(b),sys.argv[3])
    proof=b.decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    ck('bound plan','draft sha256 after fill: '+sha(a) in proof,True)
plan()
raw={i:pin(i) for i in map(int,P)}
def mod(name,buf):
    obj=types.ModuleType(name)
    exec(compile(buf,name,'exec',dont_inherit=True),vars(obj))
    return obj
maker=mod('make_b.py',raw[956])
toy=mod('toy_b.py',raw[958])
before=json.loads(raw[897])
rb=json.loads(raw[952])
ck('handover',(rb['kind'],rb['number'],rb['authorization'],rb['history']),
   ('STATIC1_ONLY',12874,False,'UNVERIFIED'))
ck('source/release',[rb['source'],rb['release']],[sha(raw[7936]),sha(raw[7937])])
ck('same accession',[rb['request'],rb['stdout']],[before['request'],before['output']])
ck('same in both',[(sha(raw[i])==sha(raw[j])) for i,j in ((24,171),(22,172),(23,170))],[True]*3)
ck('reader entry',raw[24].decode().splitlines()[90].strip(),'with open_access(req, purpose, unlock, groups, primary) as reader:')
ck('boundary',raw[24].decode().splitlines()[79:81],["    es, eligibility, asm, wid_map = assemble(formal, req['cache'], inputs, **options)","    a1 = pinned(req['a1'])"])
s03=toy.literal(raw[913],'pin')
ck('two authorized S03 references', [x for x in raw[235].decode().splitlines() if x.endswith('/S03_INPUTS.json') and '  bundle_s' in x],
   [s03+'  bundle_s'+n+'/candidate_01/S03_INPUTS.json' for n in ('06','07')])
out=maker.make(raw,raw[955])
after=json.loads(out['CONTACT_B.json'])
ck('static linkage',after['static1_only'],dict(name='STATIC1_12874.json',sha256=sha(raw[952]),number=12874))
ck('control inputs',after['preopen'],dict(original=sha(raw[897]),guard=sha(raw[955]),activation=None))
ck('original global settings',all(after[k]==v for k,v in before.items() if k!='slots'),True)
ck('only two steps',sorted(after['slots']),['01_s06_f3','03_s07_f3'])
ck('scope',[after['authorization'],after['status']],[False,'PC_UNISSUED'])
def locks(b):return toy.literal(b,'LOCKS')
def linked(item,part):
    return item['entry_pin']==sha(part) and item['pins']==locks(part)
cases={
 'ok':('A1 boundary',(1,1,1,1,1,0)),
 'pin':('preopen S03',(0,0,0,0,0,0)),
 'module':('preopen module',(0,0,0,0,0,0)),
 'extra':('matched projection',(1,1,0,0,0,0)),
 'day':('vehicle-day binding differs',(1,1,0,0,0,0)),
 'all':('matched window missing from formal ledger',(1,1,0,0,0,0)),
 'key':('timestamps_us',(1,1,1,0,0,0)),
 'tail':('authority identity',(1,1,1,1,0,0))}
print('ORDER: S03,matched,scene,original comparison,A1 boundary,open_access')
for n,step,a,l,w,s,f,old in [('06','01_s06_f3',8517,885,886,24,22,'entry_current_o.py'),
                             ('07','03_s07_f3',891,895,896,171,172,'entry_707.py')]:
    prior=before['slots'][step]
    item=after['slots'][step]
    ck('all stable roles '+n,all(item[k]==v for k,v in prior.items() if k not in
       ('pins','entry','entry_pin','worker_template','template_pin')),True)
    ck('no live state '+n,[item[k] for k in ('permissions','attempt','actual_site')],[None]*3)
    name='before_'+n+'_b.py'
    adapter=mod(name,out[name])
    ck('guard origin '+n,[adapter.RUN_B,adapter.S03_B],[sha(raw[s]),s03])
    ck('insert '+n,out[name].endswith(b'\n\n'+raw[955]),True)
    cut=out[name][:-len(raw[955])-2].replace(b"arm_before_open(api, g, files['scoring_entries']['sha256'])",b'api.settrace(None)')
    ck('original control intact '+n,cut==raw[a],True)
    link=out[item['entry']]
    compile(link,item['entry'],'exec',dont_inherit=True)
    ck('adapter SHA '+n,item['pins'][name],sha(out[name]))
    ck('locks '+n,list(locks(link)),[name if k==old else k for k in locks(raw[l])])
    ck('link binding '+n,linked(item,link),True)
    ck('other link rejected '+n,linked(dict(item,entry_pin=sha(raw[l])),link),False)
    restore=link.replace(name.encode(),old.encode()).replace(item['pins'][name].encode(),sha(raw[a]).encode()).replace(item['entry'].encode(),prior['entry'].encode())
    ck('other code identical '+n,restore==raw[l],True)
    worker=out[item['worker_template']]
    ck('worker pin '+n,sha(worker),item['template_pin'])
    original=worker.replace(item['entry'].encode(),prior['entry'].encode()).replace(sha(link).encode(),sha(raw[l]).encode())
    ck('worker only link and SHA '+n,json.loads(original)==json.loads(raw[w]),True)
    for variant,want in cases.items():
        ck(('POS ' if variant=='ok' else 'NEG ')+n+' '+variant,
           toy.exercise(raw,adapter,item,s,f,variant),want)
plan()
for k in (955,956,958,7936,897,952):pin(k)
self_pin()
ck('outputs',len(out),8)
for name in out:ck('free '+name,(D/name).exists(),False)
for name,b in out.items():
    p=D/name
    with p.open('xb') as wr:wr.write(b)
    ck('saved '+name,sha(p.read_bytes()),sha(b))
print('RESULT: PASS')
