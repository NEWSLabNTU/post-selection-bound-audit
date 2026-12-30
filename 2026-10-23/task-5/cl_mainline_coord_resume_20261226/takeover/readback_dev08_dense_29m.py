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
 "5525": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "5687": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/accept_dev08_29m.txt",
  "e9c5884bd3c508dfdc7e0a0aaf9d84dec5eb3bbd1fdc43f74dd9ef5eb81188cb"
 ],
 "5710": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_DEV08_ADAPTER_29M.md",
  "ee30113e8bb04fb744c20edeaaf7cdd1cc60b21e1e658de5ea2840e667fea876"
 ],
 "5711": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_DEV08_ADAPTER_29M.txt",
  "94d97aec453cb66951d69cf4423f0ee498612d7f95b8b00db5149d2046c67900"
 ],
 "5720": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/verify_m.py",
  "c3279501f6535ffe65fdb4d6b1e4e7d0bfb2b0a612d15e70c8c519c2226ba4e3"
 ],
 "5728": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_DENSE_NUMPY_29M_r2.md",
  "e433a47148f20972ef99f1c9c48c177350f1b51a849255b080b391b76881dda4"
 ],
 "5729": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_DENSE_NUMPY_29M_r2.txt",
  "9a00fdbacb98562c1cde109cd136ce4e46c0863d15600ec775f5bc27dcb2667e"
 ],
 "5734": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_STATUS_29M_r3.md",
  "5bf4e6f0f8a83023d5634e8f095bd71a6fd01dbe62c61f5d6e0e8e2e9ccf561c"
 ],
 "5735": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_STATUS_29M_r3.txt",
  "cbe81de41bdcbc86baa87c06c0234f006dde3ae3fc8f3a9d068627b47815599a"
 ],
 "5740": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/adapter08.py",
  "bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9"
 ],
 "5741": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/accept_adapter.py",
  "71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba"
 ],
 "5742": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/PLAN_ADAPTER_29M.md",
  "7b456c74a0468a256aa449320fe073f296e6aa7f1cc8d3986eede7e9ecb3652e"
 ],
 "5743": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/CLAIMS_PLAN_ADAPTER_29M.txt",
  "53414439b8d3679a51ef53817d2c5f678a5c3b8105de7592e68d0c77c609e42d"
 ],
 "5744": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/records/accept_adapter.txt",
  "ccef82c53a5a02f695245a0aa856135c829bc67b5ad579aa972039a35523f745"
 ],
 "5745": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/init_only.py",
  "bfe6b01c384c704c52b20a0a8e3350cf11649e308b9ba998d55ab3d93227727e"
 ],
 "5746": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/init_only.diff",
  "cfc12459a2777c2a434e927bad9556af00795ef908728211124fbc4cdc062d89"
 ],
 "5747": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/records/accept.post",
  "f4f56f02cc3d7f68235a92e6ce4de41a2aeab26ddffe0834a102b99f3c7c340c"
 ],
 "5748": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/records/accept.pre",
  "05e27debbdbb8efeb66ef101b15565156a049c43d7505c1e6cd3c8dd56d8ad42"
 ],
 "5749": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/numpy_init_01/plan.txt",
  "1dd1df71a782a9c01230caec474e6763f5afd562787df79f2c23a15e7b947bac"
 ],
 "5750": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_AB01_29M.md",
  "73b64c5bfc107c5ea7b4e69a5152be2b12e1754aa21d749a6552b148e4ff19b8"
 ],
 "5751": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_AB01_29M.txt",
  "c84992ebdca9c3ce34e3809fa8ef857c5e7749089cb1830d1fedd38fda4f1006"
 ],
 "5752": [
  "cl1329_keyan11/aux_29l_site/HANDOFF_WF01_29M.md",
  "4f291f2b82116e410c31dcb8603f7c6b51c3d7038084a0eca961c329048e3ecd"
 ],
 "5753": [
  "cl1329_keyan11/aux_29l_site/CLAIMS_HANDOFF_WF01_29M.txt",
  "fdf62bf1ae13d2aa4e8d1a22bf479a2323c5d91c23a2e9bdc0e4ca7e63628955"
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

for j in [5710,5728,5734,5742,5750,5752]:pair(j)

check("adapter source",pins['5740'][1] in v[5744],True)
check("checker source",pins['5741'][1] in v[5744],True)
check("08 outcome",v[5744].strip().splitlines()[-1],"RESULT: PASS")
for line in ["new refusal cases total and unique observed (52, 52) expected (52, 52)","F3 functions observed ('check_preconditions', 'settled') expected ('check_preconditions', 'settled')","SCORE functions observed ('check_preconditions', 'settled', 'access_gate') expected ('check_preconditions', 'settled', 'access_gate')","SCORE missing F3 observed stage inputs expected stage inputs"]:
    check(line,v[5744].splitlines().count(line),1)
for line in ["DENSE P12 ADAPTER PASS","SINGLE FAULTS PASS 49","unexpected audited events, selected pure functions and negative calls observed= 0 expected= 0","exit observed=0 expected=0","positive original calls observed= (15, 15, 1, 5, 1, 4) expected= (15, 15, 1, 5, 1, 4)"]:
    check(line,v[5747].splitlines().count(line),1)
check("unchanged Dense checker",all(pins['5720'][1] in v[i] for i in [5747,5748]),True)
check('Dense guard', "sys.addaudithook(audit)" in v[5720],True)
check('AB01',('12814' in v[5750] and 'A26' in v[5750] and '留缺' in v[5750]),True)
check('WF01',('12815' in v[5752] and 'A25' in v[5752] and 'A27' in v[5752]),True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
