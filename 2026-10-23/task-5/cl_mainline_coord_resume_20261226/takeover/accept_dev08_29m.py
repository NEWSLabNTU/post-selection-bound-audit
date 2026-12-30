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
 "5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "5521": [
  "cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt",
  "facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69"
 ],
 "5525": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "5526": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_08_HELDOUT_29M.md",
  "7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff"
 ],
 "5527": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt",
  "e790d9afb351eb60b725a18eea5f577d33f17e52fd0fa33a87a292b393529ebe"
 ],
 "5656": [
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json",
  "0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c"
 ],
 "5657": [
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json",
  "6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db"
 ],
 "5666": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/review_dev08_and_AB_29m.txt",
  "482db70c123eeaccd7a3b7709769ce527875b9572ef6a5fe2c336a8d6908575c"
 ],
 "5680": [
  "cl1332_mtr_nuplan_118/dev08_29m/HANDOFF_DEV08_29M.md",
  "41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"
 ],
 "5681": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_HANDOFF_DEV08_29M.txt",
  "69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"
 ],
 "5682": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md",
  "fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"
 ],
 "5683": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_F3_29M.txt",
  "53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"
 ],
 "5684": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_SCORE_29M.md",
  "75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea"
 ],
 "5685": [
  "cl1332_mtr_nuplan_118/dev08_29m/CLAIMS_REQUEST_DEV08_SCORE_29M.txt",
  "9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148"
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

for j in [5520,5526,5680,5682,5684]:pair(j)

for i in (5656,5657,5682,5683,5684,5685):
    check('handoff binding '+str(i),pins[str(i)][1] in v[5680],True)
for i,scope in [(5682,'minimum_usability_gate'),(5684,'scoring')]:
    check('no release '+str(i),v[i].splitlines()[2],'Action: none')
    check('scope '+str(i),all(s in v[i].splitlines()[3] for s in ('20261008',scope)),True)
check('no disguised approval',all('PC_ONLY_INCOMPLETE' in v[i] for i in (5656,5657)),True)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
