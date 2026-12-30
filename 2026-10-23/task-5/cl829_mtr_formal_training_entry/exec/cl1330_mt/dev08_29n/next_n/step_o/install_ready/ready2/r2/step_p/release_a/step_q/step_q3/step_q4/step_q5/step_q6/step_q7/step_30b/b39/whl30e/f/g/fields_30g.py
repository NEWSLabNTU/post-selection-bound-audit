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
 "881": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\current_706.py",
  "144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"
 ],
 "888": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\BASE_707.in.json",
  "13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"
 ],
 "889": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\IMPORT_707.in.json",
  "ee189ce9cf8b2dd04074364730314cdd8320b2f2361278cd9a5444f60a34b432"
 ],
 "890": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\current_707.py",
  "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"
 ],
 "1217": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_28h\\mtr_projection_h.py",
  "8d1113f0663d6bc5777d701fcc2b4ec96155c4742012dfbfc77f26204f5417b8"
 ],
 "1219": [
  "cl1329_keyan11\\range_a04_28d_distance\\summary_d1.py",
  "98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36"
 ],
 "1220": [
  "cl1329_keyan11\\range_a04_28e\\counts_e.py",
  "b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb"
 ],
 "1221": [
  "cl1329_keyan11\\range_a04_28h\\route_h.py",
  "88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44"
 ],
 "1223": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\connect_l.py",
  "314e50834aacff8767ba41727ed45f06446906271e0d9f9eaf3397b0e0a927ab"
 ],
 "1227": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\range_a04_29l\\wiring_l.py",
  "f58f6c80f0af0a12a694f2ef598359c4f317c833d9294e680ce391d305755527"
 ]
}
import json
self_pin()
for i in (879,888,880,889):
    x=json.loads(pin(i))
    rt=x['runtime']
    print(i,rt['versions'],rt['modules'].get('h5py'),x['documents']['h5py'],x['deployment'],x['imports'],x['scope'])
    print(i,'native',list(x['native']),'peer',x['peer'])
for i in (881,890,1217,1219,1220,1221,1223,1227):
    for n,line in enumerate(pin(i).decode('utf-8-sig').splitlines(),1):
        if i in (1223,1227) or re.search('^def |^class |^    return .*json.dumps',line):
            print(i,n,line)
self_pin()
