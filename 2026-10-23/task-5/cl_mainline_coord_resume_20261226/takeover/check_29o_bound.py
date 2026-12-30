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
 "6251": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_29n_cg_direction.json",
  "be0b87c0a60734103e13516c0522b29a2f63cda05a8421ba8761dfc5c8ca9b12"
 ],
 "6252": [
  "cl_mainline_coord_resume_20261226\\takeover\\ENGINE_29O_CG_DIRECTION_AND_KEEPER.md",
  "927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4"
 ],
 "6253": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt",
  "d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44"
 ],
 "6281": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6285": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\HANDOFF_JOIN_N_r2.md",
  "18c0920268835a97a38941bf5cabd6a34cc6f15644f18ee4d9daa67d6af5ad9b"
 ],
 "6286": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\CLAIMS_HANDOFF_JOIN_N_r2.txt",
  "a8dca0eee002778ce2a1801c510673d1e81ae077dd7bb1325bf343e8773d5002"
 ],
 "6287": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\PLAN_O.md",
  "e8454c0e1988e6f7b79f5735d123ee5639f8d165f4038b6c1a036a4941c38a90"
 ],
 "6294": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\runtime\\joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6295": [
  "cl_mainline_coord_resume_20261226\\takeover\\DEV08_ASSEMBLE_29O.md",
  "b2424b6ca5cb1149a2b665ec572017151fee8b5cebcaa4422cac18b2203ad6a6"
 ],
 "6296": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DEV08_ASSEMBLE_29O.txt",
  "341f76768b824fcf7b3e064f7d5c172ae81d4dbd7c40b3825e2524def3f20f93"
 ],
 "6297": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_08_29o.json",
  "339f15fb54ffd3c254c401e18c11e535765fc16e84ed37fe6fb40c48215a63fc"
 ],
 "6298": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\join_o.py",
  "3056cbf09641521f86c7ff765fa9e2972e716fbf3570938a95f93db19dc3689f"
 ],
 "6299": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\check_o.py",
  "e2bd93a7516672f757e7087ee6af5e8a0af8996064d8238ba067bda88491e7f4"
 ],
 "6300": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\records/o.txt",
  "a62f3ef334ceffdcfee8bdfa649cc89d723d875d48f9798488ce0e52ea6e4bc4"
 ],
 "6301": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/HANDOFF_DENSE_29N.md",
  "73714deff258d36a7833680250272305875fee3ec3b519ea023bc1b0a0c6b7ce"
 ],
 "6302": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/CLAIMS_HANDOFF_DENSE_29N.txt",
  "f3c42ef0f937c81bd584db6c7ff4af30fd8bf1e0b8c717e3fbd1a159feeaf9a8"
 ],
 "6303": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/SOFTWARE.tsv",
  "739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231"
 ],
 "6304": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\p12_29m\\29n\\next_n\\launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6306": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\p12_29m\\29n\\next_n\\render_n.py",
  "0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790"
 ],
 "6307": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\p12_29m\\29n\\next_n\\REQUEST_DENSE_ENTRY_29N.json",
  "4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218"
 ],
 "6308": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\p12_29m\\29n\\joint_n\\fit_r3\\meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "6309": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\HANDOFF_29O.md",
  "e9439793c4b294e3d5443de28a8f14d11136f5ac52ee20b5613920ab17203136"
 ],
 "6310": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\CLAIMS_HANDOFF_29O.txt",
  "05df29e3462ce265cd2bff1d779ce4c47abd1286d83008a4b4d93d0438a5d4da"
 ],
 "6311": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\records/verify_engine_o.txt",
  "8d07a445b9c8c1bcde492a9ab60601ff670b8f3787c9fd0ea8710d339a9d23f6"
 ],
 "6312": [
  "cl1329_keyan11\\primary_29a\\p12_29h\\link_h\\29i\\29k\\29n\\next_n\\step_o\\records/verify_budget_o.txt",
  "f92c2d626177b98a31b098387c47411d1c87f8102b3604bfca8180c744d12f83"
 ],
 "6315": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\HANDOFF_JOIN_O.md",
  "fbece5183c1f260262707176bcbcb3ef4b32b941ecdc00fb1814ef66f73e7f61"
 ],
 "6316": [
  "cl_mainline_coord_resume_20261226\\takeover\\mtr_join3_29m\\next_n\\step_o\\CLAIMS_HANDOFF_JOIN_O.txt",
  "d301e8899fd92dbb3fa70d0f2ce7248d840aaae533d90f3996c251351fa19eef"
 ],
 "6321": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_DT_INSTALL_PREP_29O_r4.md",
  "b2e73b9f469a9ec91e2b52e9bbe4ee3f4d374e6f61cc19f01f9305add5a92985"
 ],
 "6322": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_DT_INSTALL_PREP_29O_r4.txt",
  "55250d95a9dc8c80320616dabf11e95028b4f0a81af7886c59bd69c0ea8921c3"
 ],
 "6323": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/issued_dt29o.json",
  "992a9641b9b62ddb62ef6bf5989135454ec60dae60f612a506248118b91f4f53"
 ],
 "6324": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json",
  "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
 ],
 "6325": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/accept_soft_n.txt",
  "f47ef5d5fd0d92ed002060c75397eeafd12c51e33e4d1161e64957af31de73f2"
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

for j in [6252,6285,6295,6301,6309,6315,6321]:pair(j)
for k in (6297,6323):
    a=json.loads(v[k])
    check('issued pair '+str(k),all(pins[str(i)][1] in a['prompt'] for i in (k-2,k-1)),True)
    check('execution turn '+str(k),bool(json.loads(a['result'])['turnId']),True)
for k,h in [(6315,'fbece5183c1f260262707176bcbcb3ef4b32b941ecdc00fb1814ef66f73e7f61'),(6316,'d301e8899fd92dbb3fa70d0f2ce7248d840aaae533d90f3996c251351fa19eef'),(6301,'73714deff258d36a7833680250272305875fee3ec3b519ea023bc1b0a0c6b7ce'),(6302,'f3c42ef0f937c81bd584db6c7ff4af30fd8bf1e0b8c717e3fbd1a159feeaf9a8')]:
    check('return '+str(k),pins[str(k)][1],h)
for k in [6300,6311,6312,6325]:
    check('result '+str(k),'RESULT: PASS' in v[k].splitlines(),True)
for k in [6311,6312]:
    check('exit '+str(k),v[k].strip().splitlines()[-1],'exit observed 0 expected 0')
for k in [6298,6299,6300]:
    check('MTR handoff pin '+str(k),pins[str(k)][1] in v[6315],True)
r=v[6300].splitlines()
check('two supports',r.count('common support observed (4, 3, 3) expected (4, 3, 3)'),2)
for i in range(3):check('draw seq '+str(i),r.count('frozen draws certificate/20261006/'+str(i)+'/ observed True expected True'),1)
for tag in ['all ceilings','unrelated endpoint outputs','formal and independent seed bytes']:
    check(tag,r.count(tag+' observed True expected True'),1)
for m in ['H','H_nat','H_C','AM']:
    for g in ['20261006','20261007','20261008','average']:
        z=str(g in ('20261006','average'))
        check('depend '+m+' '+g,r.count('dependent amount '+m+' '+g+' observed '+z+' expected '+z),1)
        check('ratio '+m+' '+g,r.count('ratio undefined '+m+' '+g+' observed None expected None'),int(z=='True'))
check('P06 internal count','COUNT distinct observed 85 expected 85' in v[6325].splitlines(),True)
p=json.loads(v[6324])
check('request only',p['status'],'REQUEST_ONLY_NO_RELEASE')
check('install files',len(p['installation']),9)
t=json.loads(v[6307])
check('no live authority',(t['authority'],t['issued']),(None,False))
tab=[s.split('\t') for s in v[6303].splitlines()]
check('software list',(len(set(x for x,n,h in tab)),sum(int(n) for x,n,h in tab),sum(x.endswith('.py') for x,n,h in tab)),(56,418877,55))
for x,n,h in tab:
    path=Path(x)
    check('confined '+x,not path.is_absolute() and '..' not in path.parts and path.resolve()==Path.cwd()/x and (path.suffix=='.py' or path.name=='basis.json'),True)
    b=path.read_bytes()
    check('file '+x,(len(b),sha(b)),(int(n),h))
check('launcher',t['launch'],['launch_dense.py',pins['6305'][1]])
check('common supervisor',t['template']['meter'],pins['6308'][1])
check('entry signature',pins['6305'][1] in v[6306],True)
check('binding in schedule',pins['6308'][1] in v[6304],True)
for k in [6281,6282,6294]:
    check('common pinned '+str(k),pins[str(k)][1] in v[6304],True)
check('static upper bound for 9', (32-6-7-2)*(1<<30)-16029416030,2224194978)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
