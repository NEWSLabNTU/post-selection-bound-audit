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
 "5806": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "5807": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ],
 "5830": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/assign_29n.json",
  "66f653b88c30a5f9b5e687d1923bf4ec49bba56113c45834a22fa227fd5928c4"
 ],
 "5833": [
  "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
  "c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"
 ],
 "5842": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/REQUEST_DENSE_29N_01.sh",
  "20aca6c90f3f45960ad17b88a4ddea18fed96296d7ffcdb65292cd0a486486b6"
 ],
 "5844": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/HANDOFF_P09_RELAY_29N.md",
  "bc67e9cfc8d2ea042605de38d5c2311da462244d6ab6d37306d7e3d60e98f8d2"
 ],
 "5845": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/CLAIMS_HANDOFF_P09_RELAY_29N.txt",
  "4af8d349c05fd763540b49e155a65d3503c08d8843e91ee5cf39657ac8ee2cd8"
 ],
 "5846": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/records/first.txt",
  "2d5b316c0ba17e4d1a2b0b88bf76298433227a4e276265251321ed0390cbb481"
 ],
 "5859": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/review_29n_dt_r2.txt",
  "0d86fcdf044f66c71563bcac5d02c225b91c4f11e964a06eb0b5783d84595eb1"
 ],
 "5862": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_DENSE_ADMIN_ORDER_29N_r2.md",
  "ca642a347765ef12558d821572c8bddcc11b1716e5c6831e9abc891e7432517c"
 ],
 "5863": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_DENSE_ADMIN_ORDER_29N_r2.txt",
  "7036c206a1aa34e0855e7df1163302c317161405296bc4b47f3c98fc8fb39620"
 ],
 "5864": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/HANDOFF_NDP_P12_29N.md",
  "70a122f51cf79af64e27f4e28a25a269f7a2c58d186db0d33813393ceaf10096"
 ],
 "5865": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/CLAIMS_HANDOFF_NDP_P12_29N.txt",
  "61ba66ff66f796479c2cfa9bcac28e4bdf902cd5366590088399f4f13493a2e7"
 ],
 "5866": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/preflight_n.py",
  "7f3c7cf34e13693d77ea02b1e5a8dbbf8a4890d40d754df883221fa505fe514b"
 ],
 "5867": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/PORT_N.md",
  "485124311137838ae4d0f51598b3d75302382efd4279b8210f9aa65296ca7960"
 ],
 "5868": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n/HANDOFF_P06_LATER_29N.md",
  "9251f094ffac77b3fcc34c5d386a23cceef38ae5cbd91066c612d88731414d5c"
 ],
 "5869": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n/CLAIMS_HANDOFF_P06_LATER_29N.txt",
  "59444d83ac27bdd70fdafdc74db9ca1a1d4b3aa520ff917af7614fe2056eecbc"
 ],
 "5870": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n/later.py",
  "6b2d304b49ea644e16f20030b98093d57a9265d1670db434ad019f7310215d9b"
 ],
 "5871": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n/records/first.txt",
  "2f0458dfc68d4050d129bac4148b8bec5a4d2ef3c2b13cd67b943badda482e65"
 ],
 "5872": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/CAPACITY_29N_r2.md",
  "023d111790f4622fd746e0fe590745e0248c8a324b401bffa0915af6de809cd3"
 ],
 "5873": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/CLAIMS_CAPACITY_29N_r2.txt",
  "2204fb9c781feb380361397e1c7e534f77b4476e8963ccadd0b8125386a43bca"
 ],
 "5874": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/limits.py",
  "8c93ca9d867f3ae70802747355a1f4dc9b6d6e4b11aab49af5152d6332a0c1d2"
 ],
 "5875": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/records/limits.txt",
  "e831d97b58dd75d7508b4f4165ce5638953a7f38adb6843e48b7542811750702"
 ],
 "5876": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/workspace29j.py",
  "9a3884a3d7f94abeee7560063501b6a8ac25fc43f7048a4f5390c421e85cdc2f"
 ],
 "5877": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m/29n/records/work01.txt",
  "1af276d03a7ea52861eb124834c3bc9618934a5e7c5ebbbbcd14d135d257194f"
 ],
 "5878": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "5879": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_BIND_AND_PREP_29N.txt",
  "d5696f6f4cf82a1d0365e4faf484eedbe0adcff98cee331ad13ac43b4f387fbb"
 ],
 "5886": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECOVERY_PC_PRIMARY_29N_r2.md",
  "a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709"
 ],
 "5887": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt",
  "01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288"
 ],
 "5888": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/records/first.txt",
  "b0fd9dc40a0609b4fd271e3936bbfa3bae599b800152fb1f2722f27068bd03b6"
 ],
 "5889": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/records/finish_scan.post",
  "2528e7c278280d919a3b561fb29a3f3ce0cd24b4ac37b39c76b0d1101e78760d"
 ],
 "5890": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12820_10.4.42.241/meta.json",
  "92a78f17e0e0624e70809fdcd9a3b8c1277cc7dcc8fc03615efc06cdee100b5f"
 ],
 "5891": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12820_10.4.42.241/stdout.txt",
  "d885ac52809305cd2564f2ca266f9ea303179e67a9a242b9e490404b9c87cdb7"
 ],
 "5892": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12820_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5893": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12820_10.4.42.241/request.txt",
  "dc9e0f09b6ddb92eb768648add2012030f88ff177a3c08cf6af9eaeffb290938"
 ],
 "5895": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12821_10.4.42.241/stdout.txt",
  "e81dd80c1be0f4418365f14dd0bfa06b8cd8cd36f3e9806fea962b93906f56de"
 ],
 "5899": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12822_10.4.42.241/stdout.txt",
  "a49923a5eb7dd6c27e2129dea7cfd26e1d3506f215c5036225630e4c32a2110b"
 ],
 "5903": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/P12_scope_29K_12.txt",
  "0a4a4133371d6ebb98ac4af9c1f4fbc05dd92bd9289558720a23d9c95384cd76"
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
 "5914": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/check_n.py",
  "7df336e6936fba3bc546d6076a2f1dcd530c3abd19a442024c1ac3405ecf3898"
 ],
 "5915": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/records/check_n.txt",
  "4d91eff5321831041a000c4c57ab0146aa7d9c2e07c7cbd052bdffc7e5c7cc29"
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

for j in [5806,5844,5862,5864,5868,5872,5878,5886,5912]:pair(j)
check("dispatch recipients",sorted(x['role'] for x in json.loads(v[5830])),sorted(["auxdt","auxnd","pkenv","hwritec","hreda","hlink","hsource"]))
check("assigned",len(set(x['turn']['threadId'] for x in json.loads(v[5830]))),7)
check("s06 before s07","前一次对完账再开下一次" in v[5833].splitlines()[62],True)
def receipt(base,n,src):
    m=json.loads(v[base])
    for key,exp in [('n',n),('host','10.4.42.241'),('rc',0),('request_sha256',pins[str(src)][1]),('stdout_sha256',pins[str(base+1)][1]),('stderr_sha256',sha(b''))]:
        check(key,m[key],exp)
    check('recorded script',v[base+3]==v[src],True)
    check('empty',v[base+2],'')
    print('TIMES',m['start'],m['end'])
    return json.loads(v[base+1])
a=receipt(5890,12820,5842)
expected=dict(job='P12-DenseTNT-29N',scope='admin-only',close=True,software=True,regular={k:True for k in (['cache','features','native']+[str(i)+'.'+k for i in (20261006,20261007,20261008) for k in ['index','manifest','stream']])},provenance_verified=False,opened_members=0)
check('projection only',a==expected,True)
check('no body not inferred',dict(a,opened_members=1)==expected,False)
check('local 51','51 start(): local function defined 25' in v[5889],True)
check('scan count','role count observed= 57 expected= 57' in v[5889],True)
check('independent replay record count',sum(" observed " in l for l in v[5846].splitlines()),207)
check('handoff cold',v[5846].strip().splitlines()[-1],"RESULT: PASS")
check('nd synthetic',v[5888].strip().splitlines()[-1],"RESULT: PASS")
check('ND denies','denied opens observed 0 expected 0' in v[5888],True)
check('later steps',v[5871].strip().splitlines()[-1],"END SYNTHETIC 02 03 04")
for x in ["low observed ['HOLD:capacity', None, 1] expected ['HOLD:capacity', None, 1]","excess observed HOLD:rate.evo expected HOLD:rate.evo"]:
    check(x[:5],v[5871].count(x),3)
check('GAPS',set(x.split('\t')[0] for x in v[5911].strip().splitlines()[1:]),set('C1 C2 C3 C4 C5 G1 S1 S2 S3 S4 R1'.split()))
check('dev08 local',v[5915].strip().splitlines()[-1],'29N PC PASS 2 projections 16 negative cases 11 requests')
check('old pair', [json.loads(v[k])['state'] for k in (5895,5899)],['RUNNING','RUNNING'])
check('WF read',json.loads(v[5899])['journal']['last'],['complete','read'])
check('producer check',v[5903].strip().splitlines()[-1],"ACCEPTED_CHECK 175")
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
