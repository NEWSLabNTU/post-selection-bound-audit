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
 "6429": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/preflight/WIRE.txt",
  "c91c6b46e02d1958c8a5b73a25426dddbcf7e2c4f54b34bde9c54d886aaaf380"
 ],
 "6574": [
  "cl_mainline_coord_resume_20261226\\takeover\\DT_SW_INSTALL_29O.md",
  "4259d1817075a28480b5e0af5fbf1532636abf651e618f81556d1d4d66c7617b"
 ],
 "6575": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DT_SW_INSTALL_29O.txt",
  "baaad26dd63c34362ba44c0be58c23e4def35f2808269430e91cd9466ce5802d"
 ],
 "6585": [
  "cl_mainline_coord_resume_20261226\\takeover\\ND_SW_ONCE_29O_r2.md",
  "c063aa54e8c367821309e4097d33a471cb2ead1145799b8bd13d714f6c33476b"
 ],
 "6586": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ND_SW_ONCE_29O_r2.txt",
  "3979829913416e8fa3350ba1109d3040ecf047219ebdfc3229314a27576e8456"
 ],
 "6626": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/PARENT_ONLY.tsv",
  "48d9d928ee00a8eb78f76ee7865bc8336fe7b6149a370ad0000cb0a9f5e9bea9"
 ],
 "6627": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "6628": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "6639": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/DT_ADMIN_CONFIRM_29O.json",
  "1d3fe9e5e803cf952ae1e69e3c2cdc76f2fdcebd13c114a54f8d8c6333fd8633"
 ],
 "6640": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_PRIVATE_CONTROL_READY_29O.md",
  "2671b80d67d47afe6bd5e5c4cb4b59d8f718ad99d54d5a11cdb08cdd67cdb283"
 ],
 "6641": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_PRIVATE_CONTROL_READY_29O.txt",
  "b9ae3bef7ddb447f5241d7b1c225efab0b9073738e8fc481a9f612f87e5ffd6d"
 ],
 "6642": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/ND_ADMIN_CONFIRM_29O.json",
  "29bce53ea9c4eaa1769ece281214a7e868ca44d047b96a9dde77db00d1cf012c"
 ],
 "6655": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/RECEIPT_ND_SW01.md",
  "b83e69d7d716681d54b239f34e63b7cfcc23261a8ee7e7274bb9657df94d2c6a"
 ],
 "6656": [
  "cl858_handoff_wayformer_review_4\\ndpnet_densetnt_prep\\first_seed_ledger\\p12_29m\\29n\\next_n\\step_o/ready2/CLAIMS_RECEIPT_ND_SW01.txt",
  "968a26abc2777fa84ef312422aa2e1337f587e767e6c7243726c424237c84b70"
 ],
 "6672": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/HANDOFF_DT_29O_r2.md",
  "265f71110e954ca5754b9ee537289b33817291949fcc40732263243e44555e23"
 ],
 "6673": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/CLAIMS_HANDOFF_DT_29O_r2.txt",
  "ab39863f835e954f7f5fe5f8d43028441964baf0b4504cf297b19f0b675df98e"
 ],
 "6676": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
  "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
 ],
 "6677": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/LOAD_AND_CHARGE.txt",
  "35f1bf07dd6d1cbfd602e56b137d3e55d1314d3070322946ef0ac0296e813986"
 ],
 "6678": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/admin_charge.py",
  "c9c6a5366b9a2d1e095a918b0a7951c7b9696e34848fd2351e9ab8214bb82047"
 ],
 "6679": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/records/check_ready.txt",
  "57d4e6c9ac3446b4639766823e8cd844e0605ca7570146ef3a4a0398066ea497"
 ],
 "6680": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/PLAN_READY2.md",
  "3a2519e482558c09883c7f88dc0301b979d4ee21c476d34cd78a7ad051c97cc3"
 ],
 "6681": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/CLAIMS_PLAN_READY2.txt",
  "f0aa8fe7889eb8c1ebb3905c761f4c61ed1fce1f1b4b89c9e084146bd1791e19"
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

for j in [6574,6585,6627,6640,6655,6672,6680]:pair(j)
import base64
for a,handoff,notice,code,count in [(6574,6672,6639,"P12_DT_INSTALL_29O01","56"),(6585,6655,6642,"ND29O-SW01","55")]:
    check(code+' index',[code in v[q] for q in (a,handoff,notice)],[True]*3)
    check(code+' authority',pins[str(a)][1] in v[handoff],True)
    check(code+' receipt links',pins[str(a+1)][1] in v[handoff],True)
    check(code+' install count',count in v[notice],True)
    check(code+' zero', '0' in v[notice] and '交还' in v[notice],True)
check("custody",v[6672].count("SOFTWARE_READ_BACK")>=1,True)
check("parent",len(v[6676].encode()),27471)
check("parent pin",pins['6676'][1] in v[6677],True)
parts={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(v[6676]).body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in {'_BILL','_MEMBERS'}}
def triple(row):
    typ,file,h=row.split('\t')
    return file,h
wanted=[triple(row) for row in v[6626].splitlines()[1:]]
check("three",[len(parts[x]) for x in ('_BILL','_MEMBERS')],[3,3])
actual=[]
for (file,size,h),enc in zip(parts['_BILL'],parts['_MEMBERS']):
    d=base64.b64decode(enc,validate=True)
    check(file,(len(d),sha(d)),(size,h))
    actual.append((file,h))
check("independent",sorted(actual),sorted(wanted))
check('parent no main',v[6676].count('return U.parent(*args)'),1)
check('test',('RESULT: PASS' in v[6679],v[6679].strip().splitlines()[-1]),(True,'exit observed 0 expected 0'))
for name,n in [('NDPNet',4*16384+524288),('DenseTNT',8*(2**20-1))]:
    check(name+' bound',name+" scope observed {'logical_bytes': "+str(n) in v[6679],True)
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
