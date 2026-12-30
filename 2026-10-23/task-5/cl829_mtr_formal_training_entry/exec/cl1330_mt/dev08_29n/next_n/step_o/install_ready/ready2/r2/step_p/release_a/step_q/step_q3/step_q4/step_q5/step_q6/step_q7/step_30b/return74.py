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
 "870": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\route_7.py",
  "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
 ],
 "873": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\PLAN_LINK7.md",
  "561eaa564061a12897f5dc1aa188ff85e4b4fe140d1e790d663f0f7de96d9f4d"
 ],
 "874": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\CLAIMS_PLAN_LINK7.txt",
  "e58052d672a051285362d26b1c914d5e648e06ddfa5bbea9040fa47446d43407"
 ],
 "876": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\records\\verify_7.txt",
  "bfb640a7ad0ab634b64a2fccd582ab54cc32e08a994f48ee51e2678c5cd269b1"
 ],
 "877": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\INSTALL_CL149_7.sh",
  "6ca67fdfbe35ec9df901677704e89c5823699c6914c32301e565b98e6ee5694e"
 ],
 "878": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\EXPECTED_7.txt",
  "e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836"
 ],
 "939": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\intake_74.txt",
  "70c7eb8b9967c9d6ead728f50d2510aadcec1f70096afa365eca548b05c72bfa"
 ],
 "941": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\record_74.txt",
  "0fd457c76b34d9e7a0623b2971c05fd598ab0a6c27723b14680e1fc7e80c1a2d"
 ],
 "942": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12874_10.4.42.241\\meta.json",
  "de34b829e43d88e854c6ba1c388cc1244f7c944adca1e04036d3501c5a64dfde"
 ],
 "943": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12874_10.4.42.241\\request.txt",
  "f2cbc46ac95e503f2825b345ef1982ba6c1c86b37e3acd2a6186bca696957fe5"
 ],
 "944": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12874_10.4.42.241\\stdout.txt",
  "e3532836723c10b8a12bbf12bc1a10085af7627e544da496c8981037fb52c836"
 ],
 "945": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12874_10.4.42.241\\stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "7189": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "7936": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\cl149_gate.py",
  "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
 ],
 "7937": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\PUBLICATION_6.json",
  "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
 ],
 "8155": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CL149_INSTALL_30A.md",
  "9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc"
 ],
 "8156": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CL149_INSTALL_30A.txt",
  "23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d"
 ]
}
import json, types, datetime
self_pin()
plan,proof,outer=sys.argv[2:]
A=(D/'PLAN_RETURN74.md').read_bytes()
B=(D/'CLAIMS_PLAN_RETURN74.txt').read_bytes()
ck('plan',sha(A),plan)
ck('adjacent',sha(B),proof)
ck('gate',B.decode('utf-8-sig').splitlines()[-1],'RESULT: PASS')
ck('plan after fill',b'draft sha256 after fill: '+plan.encode() in B,True)
ticket(8155,8156)
ticket(873,874)
for k in (876,7189,939,941): pin(k)
M=json.loads(pin(942))
wire=pin(877)
archive=pin(943)
ck('original LF only',b'\r' not in wire,True)
ck('Windows text archive exact',archive==wire.decode('utf-8').replace('\n','\r\n').encode('utf-8'),True)
ck('posted request unchanged',M['request_sha256'],sha(wire))
ck('host/number',(M['host'],M['n']),('10.4.42.241',12874))
print('recorded interval',M['start'],M['end'],'local check',datetime.datetime.now().astimezone().isoformat())
ck('SSH exit',M['rc'],0)
ck('wrapper as handed, independent from meta',outer,'0')
out,err=pin(944),pin(945)
ck('stdout exact',out==pin(878),True)
ck('stderr size',len(err),0)
for k,b in [('stdout',out),('stderr',err)]:ck('meta '+k,M[k+'_sha256'],sha(b))
raw=pin(870)
route=types.ModuleType('route_7')
exec(compile(raw,'route_7.py','exec'),route.__dict__)
src,pub=pin(7936),pin(7937)
pins={k:P[str(i)][1] for k,i in [('request',877),('source',7936),('publication',7937)]}
ck('source length',len(src),8172)
result=route.readback(pins,wire,src,pub,12874,M,int(outer),out,err)
ck('receipt',(result['kind'],result['history'],result['authorization'],result['number']),('STATIC1_ONLY','UNVERIFIED',False,12874))
ck('identity',[result[x] for x in ('request','source','release','stdout')],[pins['request'],pins['source'],pins['publication'],sha(out)])
ck('unchanged plan',sha((D/'PLAN_RETURN74.md').read_bytes()),plan)
ck('unchanged proof',sha((D/'CLAIMS_PLAN_RETURN74.txt').read_bytes()),proof)
self_pin()
record=route.encode(result)
with (D/'STATIC1_12874.json').open('xb') as f:f.write(record)
ck('saved receipt',sha((D/'STATIC1_12874.json').read_bytes()),sha(record))
print('RESULT: PASS')
