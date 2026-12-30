from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4451": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4500": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ND_AND_ADMISSION_29O.md",
  "b66844944ecf7ecda859e0f6bbb09dff5cfb5a39027e583facd1620907164243"
 ],
 "4501": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_ND_AND_ADMISSION_29O.txt",
  "dfa728a0007b6c92ee4a1b2e513e30c6e5916024af54d2ceb114e4e57cb29abd"
 ],
 "4503": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/records/zero_admit_o.txt",
  "ee232d6155fd252e9bc7caa87e3ff618fab8fa4f61ef4d8e38b5db6b71cb8aa0"
 ],
 "4505": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/basis_a.txt",
  "1f5bb0f88421ed278d6390be7d0d85c805e1d63ccb0f2443ce928330b868023c"
 ],
 "4506": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/ADMIT_SCOPE.txt",
  "5549b5335629e1a0a5cc0c5189a5e0986ee62b75f07aa3a3887c0f2b7e4b4daa"
 ],
 "4507": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/admission_o.py",
  "a08f1e2988ab38b8cdad2d01934a92d59b0ab0c7781fa46ee97a3b51f8ce2ea4"
 ],
 "4508": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/writer_a_first.txt",
  "0c6a793b6b6e675d3909cf941a857777fd0ffc265d1bc97743a338b67280d0bb"
 ],
 "4509": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/writer_a_source.txt",
  "7369006fb52f0850377cd2e5c0cc2aec0e856c3fbb4757081928ec92de467e26"
 ],
 "4510": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/writer_diag_a.py",
  "5c260c3b5363472d2f9ab355e558b1afcd5d86254ba1fb193e8431b3959d96ea"
 ],
 "4511": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/writer_diag_a.txt",
  "997bc77517349c6553dec36fd40e7e38fe51a53aeb09791f46b071b9fe947d8d"
 ],
 "4518": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/STOP_ADMIT_O.md",
  "d873a0abcb7b0e23483f3351624ea026233cdfc87677e25b57b9f5d9fd7d4a73"
 ],
 "4519": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/CLAIMS_STOP_ADMIT_O.txt",
  "098173bea291be3df4a86880f0a88db7ce4b68d69ada0f78a6c942ed4cc147d1"
 ],
 "4521": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PREP_ENGINEERING_REPAIR_29O.md",
  "59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665"
 ],
 "4522": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt",
  "35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0"
 ],
 "4523": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/zero_repair_a.py",
  "9193549fe8898342b015fd0e3e98cc877bf5431e5cceabc773c0148191338ab1"
 ],
 "4524": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/preflight/records/zero_repair_a.txt",
  "26708e59d00ca1c12af4c6459a01c9cd450fa59af1b351835de553fa6eabe112"
 ],
 "4525": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/REPAIR_SCOPE.txt",
  "5b2e9fb60b2b23155e97cc96e470567ce616bd6d396ea30ba07ea8f24aa4087e"
 ],
 "4526": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/writer_repair_o.js",
  "61d10b2a1fd91030c0453968f3971e4ab1d1b1ae1c6ac6e36fa3dd5e7a712491"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "6196": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "6248": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/HANDOFF_NDP_NEXT_N.md",
  "eec37a7dc77b2c2bb06d3ed6e6a5281f248678c81f239090f573fa5d8c9bd450"
 ],
 "6249": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/CLAIMS_HANDOFF_NDP_NEXT_N.txt",
  "0ab8b4b780a63f10caf78b01afb3c68dee5ea6ff35d5bb7acf6b91d4701b72ed"
 ],
 "6250": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/REQUEST_NDP_BATCH_29N.json",
  "3db4d3e369672f315718adff067c7be4e26fe4baeef24a0e9a051656d395b494"
 ],
 "6252": [
  "cl_mainline_coord_resume_20261226/takeover/ENGINE_29O_CG_DIRECTION_AND_KEEPER.md",
  "927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4"
 ],
 "6253": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt",
  "d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44"
 ],
 "6281": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "6282": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "6283": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/owner_bridge.py",
  "737f3125ec8f109309ae7c8f16d1983f993b027c8af0d056ddaa6d50bfd93c9a"
 ],
 "6284": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/start_n.py",
  "f7dcd0694141700249d70029053f55b3f36d33ebdd396b84c6a71da4b7c325a0"
 ],
 "6294": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "6301": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/HANDOFF_DENSE_29N.md",
  "73714deff258d36a7833680250272305875fee3ec3b519ea023bc1b0a0c6b7ce"
 ],
 "6304": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CALLS_29O.txt",
  "36431f8aba244718a8ada56c9699f48663f2a6617ff7088f9a8defecea793959"
 ],
 "6305": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "6306": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/render_n.py",
  "0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790"
 ],
 "6307": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/REQUEST_DENSE_ENTRY_29N.json",
  "4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218"
 ],
 "6308": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "6309": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/HANDOFF_29O.md",
  "e9439793c4b294e3d5443de28a8f14d11136f5ac52ee20b5613920ab17203136"
 ],
 "6310": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/CLAIMS_HANDOFF_29O.txt",
  "05df29e3462ce265cd2bff1d779ce4c47abd1286d83008a4b4d93d0438a5d4da"
 ],
 "6330": [
  "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "6331": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
  "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import difflib
def bound(k):return pair(T/ref[str(k)][0],ref[str(k)][1],ref[str(k+1)][1])
new=bound(4521)
old=bound(4500)
for i in (4518,6309):bound(i)
pair(T/ref['6196'][0],ref['6196'][1],ref['4451'][1])
for i in ref:raw(i)
for x,y in ((6309,6309),(6310,6310),(6333,4500),(6334,4501),(6379,4518),(6380,4519),(6381,4508),(6382,4511)):
    line,=[s for s in new if s.startswith('C'+str(x)+' | ')]
    _,kind,path,h=line.split(' | ')
    ck('dispatch '+str(x),[kind,path[3:].replace(chr(92),'/'),h],['sha']+ref[str(y)])
old=raw(4509)
fixed=raw(4526)
q=chr(92)
a,b=old[1].split('U.TREE-margin,')
ck('affected escape pairs',b.count(q+q),4)
ck('only reprice quoting',fixed==[old[0],a+'U.TREE-margin,'+b.replace(q+q,q),old[2]],True)
diff='\n'.join(difflib.unified_diff(old,fixed,'writer_a_source.txt','writer_repair_o.js',lineterm=''))+'\n'
print(diff)
for p in (D/'PRECHECK_SCOPE.txt',D/'preflight_o.py',R/'writer.diff',R/'first.txt',R/'diagnostic.txt'):
    ck('vacant '+p.name,p.exists(),False)
for k,name in ((4508,'first.txt'),(4511,'diagnostic.txt')):
    p,h=ref[str(k)]
    with (R/name).open('xb') as f:f.write((T/p).read_bytes())
    read(R/name,h)
with (R/'writer.diff').open('xb') as f:f.write(diff.encode())
ck('diff readback',(R/'writer.diff').read_bytes()==diff.encode(),True)
print('diff SHA',hashlib.sha256((R/'writer.diff').read_bytes()).hexdigest())
print('RESULT: PASS')
