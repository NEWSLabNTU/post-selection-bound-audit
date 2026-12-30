from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y:raise SystemExit(1)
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
import json
source={
 "13": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "730": [
  "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "735": [
  "cl1329_keyan11\\b2_1226\\deliv\\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md",
  "c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9"
 ],
 "736": [
  "cl1329_keyan11\\b2_1226\\deliv\\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt",
  "7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f"
 ],
 "737": [
  "cl1329_keyan11\\b2_1226\\deliv3\\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md",
  "bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470"
 ],
 "738": [
  "cl1329_keyan11\\b2_1226\\deliv3\\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt",
  "ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3"
 ],
 "740": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md",
  "4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3"
 ],
 "741": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt",
  "14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f"
 ],
 "759": [
  "cl1329_keyan11\\four_tables_28f\\table2.py",
  "347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30"
 ],
 "772": [
  "cl1329_keyan11\\four_tables_28f\\HANDOFF_T2_28F.md",
  "e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1"
 ],
 "773": [
  "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_T2_28F.txt",
  "d05c6e7f80fdf99183d72a702a50dafaaa3102ede16c2937caf80ef161577f0c"
 ],
 "795": [
  "cl1329_keyan11\\four_tables_28f\\extensions.py",
  "92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe"
 ],
 "806": [
  "cl1329_keyan11\\four_tables_28f\\HANDOFF_MORE_28F.md",
  "9bf5ba4a184e858e8ea5b6dd36ece8d45839a1e43d5a032aa2a39318baf19a5b"
 ],
 "807": [
  "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_MORE_28F.txt",
  "3329250f2286a86efc96cdbda8e7ef4615877ffad28c2a9c0961f90d8356e2d7"
 ],
 "830": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_28g.json",
  "31b63d4daaf216aafe7df69118657959d90471c9d0065d87b90d058cd17f0324"
 ],
 "831": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_THREE_WOMD_ORIGINAL_28G.md",
  "d0239b3a233f16962b1505a4d6035143b35b32855ab4ac0f1add960673192336"
 ],
 "832": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_THREE_WOMD_ORIGINAL_28G.txt",
  "19649cbf857e16f1502e340349500e5988f854fb8a150f7b75cbbd89f2c79001"
 ],
 "850": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "851": [
  "cl1329_keyan11/deep_1225/sec4/deep_sec4_01.py",
  "e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"
 ],
 "852": [
  "cl1329_keyan11/b2_1226/item4b_run01.template.sh",
  None
 ],
 "853": [
  "cl1329_keyan11/b2_1226/b2_k115_01.py",
  None
 ],
 "854": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  None
 ],
 "855": [
  "cl1329_keyan11/b2_1226/look_item4b_02.sh",
  None
 ],
 "856": [
  "cl1329_keyan11/four_tables_28f/gate_f.py",
  "43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569"
 ],
 "1800": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "13152": [
  "cl1329_keyan11\\b2_1226\\pc_fallback_same_windows_1226\\columns.py",
  "c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976"
 ]
}
validated={}
for k,(f,h) in source.items():
    if k in ('13','830','831','832','1800'):continue
    path=T/f
    if h:validated[int(k)]=read(path,h)
    else:
        ck('tool C'+k,path.is_file(),True)
        print('C'+k,'SHA256',hashlib.sha256(path.read_bytes()).hexdigest())
for k in [735,737,740,772,806]:
    c=validated[k+1]
    ck('binding C'+str(k),c[1],'draft sha256 after fill: '+source[str(k)][1])
    ck('tail',c[-1],'RESULT: PASS')
print('RESULT: PASS')
