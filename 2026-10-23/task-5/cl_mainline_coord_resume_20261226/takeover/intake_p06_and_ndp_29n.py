from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5834": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh",
  "35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45"
 ],
 "5840": [
  "cl_mainline_coord_resume_20261226\\takeover\\CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "5841": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ],
 "5909": [
  "cl_mainline_coord_resume_20261226\\takeover\\CAPACITY_FIXTURE_29N.md",
  "84e127626b496a3200c448b0294529b46b68f69662da344bf59a2437cbcae3e1"
 ],
 "5910": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CAPACITY_FIXTURE_29N.txt",
  "e001298d1ba819d4fd9cce453b41f5b0c4b65ed8bf8cdb58bd1c8b2f31d644c5"
 ],
 "5911": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/GAPS_08.tsv",
  "bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"
 ],
 "5912": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/PLAN_08_29N.md",
  "557275ea03188f5f0df3bba117ca26e4f1eaaad21f4130b7753acd0e02764234"
 ],
 "5913": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/CLAIMS_PLAN_08_29N.txt",
  "7c760ad46f2a5562434accbc8443e00e8947c272ad819566f07dd9610950bbd1"
 ],
 "5915": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/records/check_n.txt",
  "4d91eff5321831041a000c4c57ab0146aa7d9c2e07c7cbd052bdffc7e5c7cc29"
 ],
 "5918": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/PLAN_ADMIN.md",
  "7a7685669df3fd048ef3c411b8a1711ade55c92530cf17628eea4afbfa080269"
 ],
 "5920": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/records/admin.txt",
  "21ff1825995bf562713a111532d1cc5aa203b6dec655288ea44ab9964dceab23"
 ],
 "5927": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ],
 "5928": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt",
  "f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"
 ],
 "5930": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/check_mode_29n.txt",
  "e88f31ad8ac191fe542b4dd96e8a1f85aabbd7eec6953bfef21b6c30db785f7a"
 ],
 "5939": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/p09_probe_29n.txt",
  "368ba0544e345a4833548fe48dc339b7d0b1f9fa818674cdcc700a885ac949c2"
 ],
 "5940": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/meta.json",
  "fbd362fc0d2f806fb63c4267e6b9c1ccfcd686c928d34c21cb847749ec406b8e"
 ],
 "5941": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stdout.txt",
  "9fc306f978b9e74a133fce54a2fb3c3d75512c8304f1d550a94a0ff947256c9e"
 ],
 "5942": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5943": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12823_10.4.42.241/request.txt",
  "acad3b9c9c346c0d0cb61e755b6445323ce169b70f4b408df1ad2fdd45aab90a"
 ],
 "5946": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/CURRENT_PLAN.md",
  "caa2a7e5b08b689fd1d081529d344647adf5d690a8eb225f911f4b53780af2ab"
 ],
 "5947": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/current29n.py",
  "e6c7ee16219222e9bae68e2fe404d8f62a4a28a4892becd33ed854c1433b4800"
 ],
 "5948": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/records/current01.txt",
  "de6c2f9a26a38a4afafe5e74a95f0afef54dc2523ab0c6158e7199a5ba7ee6df"
 ],
 "5949": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/HANDOFF_DEV08_PC_29N.md",
  "42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"
 ],
 "5950": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/CLAIMS_HANDOFF_DEV08_PC_29N.txt",
  "d03d8af699aca6e3deae1e0196cb7d963cc3f46a484089fc47e968af6372adc1"
 ],
 "5951": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/REQUEST_241_NDP_ADMIN.sh",
  "34fa55a99f61002d80669e6d8207c9e9fff25a656c9068c4edd75835ec3bed93"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [5840,5909,5927,5949,5912]:pair(j)
m=json.loads(v[5940])
for key,exp in [('n',12823),('host','10.4.42.241'),('rc',0),('request_sha256',pins["5834"][1]),('stdout_sha256',pins["5941"][1]),('stderr_sha256',sha(b''))]:
    check(key,m[key],exp)
check('request',v[5943]==v[5834],True)
check('empty',v[5942],'')
print("MEASURED",m['start'],m['end'])
r=json.loads(v[5941])
check("capacity",r['kind'],'P06_CAPACITY_29N_ONLY')
check('drives',r['distinct'],True)
check('extra',[r['extra'],r['positive_extra'],r['unresolved']],[[],0,2])
check('none released',[r[x] for x in ('commitment_clearance','quota_clearance','authorization')],[False]*3)
for k in ('home','evo'):
    a=r[k]
    check('two samples',len(a['available_bytes']),2)
    check('upper',a['upper_bytes'],min(a['available_bytes']))
    check('inodes',a['upper_inodes'],min(a['available_inodes']))
    check('raw rate',a['bytes_per_hour_ceil'],-(-a['written_sectors']*512*3600*10**9//r['interval_ns']))
    check('unknown',[s['status'] for s in a['uid_quota']],['UNVERIFIED']*2)
    print(k,a['available_bytes'],a['available_inodes'])
free=[r[k]['upper_bytes'] for k in ('home','evo')]
print('raw alone without other charges',466392012930-sum(free))
for i in (31788548096,21289803776):
    margin=free[1]-10**11-46000000000-268435456-i
    check('07 early reserve gap in worksheet',str(margin) in v[5948],True)
    print('evo signed margin',margin)
check('post threshold','490014367744' in v[5948],True)
check('one-by-one',len(v[5911].strip().splitlines()),12)
check('NDP original','CL1268 to CL1169: original manifests / payloads / R9 checkpoints / sizes observed 3 expected 3' in v[5920],True)
check('NDP acceptance',v[5920].strip().splitlines()[-1],'RESULT: PASS')
q=v[5951]
check("first",q.splitlines()[0],"nvidia-smi --help >/dev/null 2>&1 || exit 71")
check("only body",q.splitlines().count('PY'),1)
for n in ast.parse(v[3895]).body:
    if isinstance(n,ast.Assign) and n.targets[0].id in ('DENY','RM'):
        rx=re.compile(ast.literal_eval(n.value.args[0]))
        check(n.targets[0].id,rx.findall(q),[])
        check('reject dangerous command',bool(rx.search('sudo' if n.targets[0].id=='DENY' else 'rm x')),True)
tree=ast.parse('\n'.join(q.splitlines()[2:-1]))
z=[ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='read']
check("nd sources",sorted(z),sorted(['read(REF, True)','read(MARK, True)','read(path, False)']))
check("no data", "not body or path in (REF,MARK)" in q and "if not body:return sig(s)" in q,True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
