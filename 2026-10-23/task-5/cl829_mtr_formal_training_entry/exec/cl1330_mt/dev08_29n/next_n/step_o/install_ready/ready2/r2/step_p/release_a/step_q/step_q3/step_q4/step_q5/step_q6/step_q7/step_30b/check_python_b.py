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
 "930": [
  "cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_PREP_30B.md",
  "b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8"
 ],
 "931": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_PREP_30B.txt",
  "00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e"
 ],
 "955": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\guard_b.py",
  "8a134ba10eb68ad122dbdac4ca7cff7e8e6f183fc928184e4d68b449ce779f21"
 ],
 "956": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\make_b.py",
  "cf54e30ad7cf792c66e59aca6563db4a45446ea7348ad1a351902d2d4020fa15"
 ],
 "958": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\toy_b.py",
  "177286260bd5f1d9907929ae3049284e6389935d6166c2f38efdddd8d2589785"
 ],
 "959": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\verify_b.py",
  "42114e2b7758b66d517919e203c9b2a809ec15f820f5be2ca94acd202cb0c748"
 ],
 "960": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\PLAN_PREOPEN_B.md",
  "dcb9f7dc5e4ab56f0e0d7268434f06995cf9faeac10646642dc856d06a959e01"
 ],
 "961": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\CLAIMS_PLAN_PREOPEN_B.txt",
  "faccf792ee025cbdb0455ab7b52b4ec2a5e0be63cc5723ae5fe944890554cd97"
 ],
 "963": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\verify_b.txt",
  "8dd7d479ca80f501bfcc02126d8249378b55acf699d09a7ecce226d607eecbd5"
 ],
 "973": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\records\\raw_diag_b.txt",
  "b729980c3b939cd00f95c00575679efd92d23bcbcc186037ae15834d40210c10"
 ],
 "8150": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\HANDOFF_CL149_7.md",
  "b1be97780f61093f01aa143674f36f30e798aa74d15df19dc7efbe902fbf556d"
 ],
 "8151": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\CLAIMS_HANDOFF_CL149_7.txt",
  "9da8e507b5d831d4aefa5ede68fbc71395b6e9dd3a43f1e8e13385845e1a5ac5"
 ]
}
import os,shutil,subprocess
self_pin()
ticket(930,931)
ticket(8150,8151)
ticket(960,961)
for i in (955,956,958,959,963,973):pin(i)
print('Local python:',sys.executable,sys.version)
print('co_lines available:',hasattr((lambda:0).__code__,'co_lines'),'candidate uses co_lines')
for name in ('py','python','python3','python3.10','python3.11','python3.12','python3.13','python3.14'):
    print('PATH',name,shutil.which(name))
launcher=shutil.which('py')
if launcher and 'windowsapps' not in launcher.lower():
    q=subprocess.run([launcher,'-0p'],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    print('local Python registrations',q.stdout.decode('utf-8','replace'),q.stderr.decode('utf-8','replace'))
    ck('launcher list rc',q.returncode,0)
self_pin()
