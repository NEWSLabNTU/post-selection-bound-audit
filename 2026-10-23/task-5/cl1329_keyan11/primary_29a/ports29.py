from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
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
 "12": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/records/first16.txt",
  "6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f"
 ],
 "16": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py",
  "6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"
 ],
 "17": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/account16.py",
  "0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde"
 ],
 "18": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/PLAN_R16.tsv",
  "bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097"
 ],
 "26": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/readback16_28b.py",
  "5535412e5da8d36a86773f0a2a9f3f756e8baf85829f0c6a3072512eb52dc9a8"
 ],
 "181": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md",
  "7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752"
 ],
 "182": [
  "cl_mainline_second_use_20261226/CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt",
  "67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19"
 ],
 "183": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md",
  "5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9"
 ],
 "184": [
  "cl_mainline_second_use_20261226/CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt",
  "e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60"
 ],
 "185": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md",
  "437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"
 ],
 "186": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md",
  "a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"
 ],
 "187": [
  "cl_mainline_second_use_20261226/DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md",
  "f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519"
 ],
 "260": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/HANDOFF_R16_READBACK_28B.md",
  "86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402"
 ],
 "261": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/CLAIMS_HANDOFF_R16_READBACK_28B.txt",
  "95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af"
 ],
 "500": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py",
  "e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"
 ],
 "503": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/run28c.py",
  "3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df"
 ],
 "520": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/HANDOFF_STUDENT_28C.md",
  "f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975"
 ],
 "521": [
  "cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/CLAIMS_HANDOFF_STUDENT_28C.txt",
  "8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69"
 ],
 "1611": [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 "1624": [
  "cl1329_keyan11/four_tables_28g/cells_g.py",
  "e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8"
 ],
 "2900": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29A_r2.md",
  "d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046"
 ],
 "2901": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29A_r2.txt",
  "1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c"
 ],
 "2902": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "2903": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md",
  "a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b"
 ],
 "2904": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md",
  "12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d"
 ],
 "2905": [
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_STUDENT_AND_AUX_28C.md",
  "a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73"
 ],
 "2906": [
  "cl1329_keyan11/primary_29a/zero_main.py",
  "dd72ce46f76a0994971b3d93816d59d60ed2c0adecb5fb5ff6ca94d16d835524"
 ],
 "2907": [
  "cl1329_keyan11/primary_29a/records/zero_main.txt",
  "de3baf350fce7b6ef128eb10a78ade35e1418a441df508eaaeb5ef0cfa1cc573"
 ],
 "2908": [
  "cl1329_keyan11/primary_29a/sources29.py",
  "8a8ea28dab3c5f49767e187cd4c3d322342652d8f439d2610639a307df717191"
 ],
 "2909": [
  "cl1329_keyan11/primary_29a/records/sources29.txt",
  "d7b54545f7569bc2982238d9f56c1f90286c661123f88ec60db5561341ce6315"
 ],
 "2910": [
  "cl1329_keyan11/primary_29a/entry29.py",
  "8c1dddf6395d78e0e123c45c42d57f4f5b51b52392ec366e82698d4394d8ea41"
 ],
 "2911": [
  "cl1329_keyan11/primary_29a/records/entry29.txt",
  "6a526663a3c72d413a58713eefd967dc6fb2bc6c9f0712c7c56040fbb4e902aa"
 ]
}
def doc(i):
    p,h=ref[str(i)]
    return pair(T/p,h,ref[str(i+1)][1])
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
base=(T/ref['16'][0]).parent
for i in (12,18):
    for j,s in enumerate(raw(i),1):
        if j<=3 or '16.py' in s and j<=14:print(i,j,s[:520])
for name in ('launch16.py','accept16.py','exact16.py','oracle16.py'):
    p=base/name
    ck(name+' ordinary',p.is_file(),True)
    b=p.read_bytes()
    print('source',name,hashlib.sha256(b).hexdigest())
    for j,s in enumerate(b.decode('utf-8-sig').splitlines(),1):
        if name=='launch16.py' or s.startswith(('def ','class ','from ','import ')) or name=='accept16.py' and any(t in s for t in ('raw(','adapt(','learn(','def ','pack(','save','fit(')):print(name,j,s)
for i,u,v in ((1611,261,511),(1624,94,181),(185,155,169)):
    for j,s in enumerate(raw(i),1):
        if u<=j<=v and not any(t in s for t in ('/home','/data','/mnt','/root','/srv')):print(i,j,s)
print('RESULT: PASS')
