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
 "879": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\BASE_706.in.json",
  "4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"
 ],
 "880": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\IMPORT_706.in.json",
  "a6ab80a14618882d01480baea2586f930f82bc63c0ad0e08bc46222f66436842"
 ],
 "888": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\BASE_707.in.json",
  "13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"
 ],
 "889": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\IMPORT_707.in.json",
  "ee189ce9cf8b2dd04074364730314cdd8320b2f2361278cd9a5444f60a34b432"
 ],
 "952": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\STATIC1_12874.json",
  "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
 ],
 "994": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\link06_b.py",
  "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
 ],
 "995": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\link07_b.py",
  "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
 ],
 "996": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\WORKER_06B.in.json",
  "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
 ],
 "997": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\WORKER_07B.in.json",
  "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
 ],
 "1143": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\HANDOFF_MT_29L.md",
  "27def9dd918df87b97b8833d1a57c0e6293d6af50137342372e234e12096df2d"
 ],
 "1144": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\CLAIMS_HANDOFF_MT_29L.txt",
  "e0a2dd1c7f5680a8a151207279ae258ff58e6cb7df32ff013d4f93447e67ec90"
 ],
 "7937": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\PUBLICATION_6.json",
  "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
 ]
}
import json
self_pin()
for n,line in enumerate(ticket(1143,1144),1):
    if not line.startswith("SUPERSEDED-OK "):print('L',n,line)
for i in (879,888,880,889,996,997,952,7937):
    x=json.loads(pin(i))
    print('KEYS',i,list(x) if type(x) is dict else type(x))
    if i in (879,880,996):
        for k,v in x.items():
            print('T',i,k,str(v)[:230])
for i in (994,995):
    for n,s in enumerate(pin(i).decode('utf8').splitlines(),1):
        if s.startswith('def ') or 'h5py' in s or 'proof' in s or 'grant' in s:print('PY',i,n,s)
self_pin()
