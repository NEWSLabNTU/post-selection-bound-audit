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
 "5": [
  "cl958_reviewer_tools_v6\\r3\\gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
 ],
 "866": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\ticket_7.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "930": [
  "cl_mainline_coord_resume_20261226\\takeover\\ENGINEERING_PREP_30B.md",
  "b15fe7c166ef0deacb9513308c6442f218681a38ea9e9da34a9e7138d551dbd8"
 ],
 "931": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ENGINEERING_PREP_30B.txt",
  "00350c1da232144a260c961a9df6ef024281d03f2a64844348daa44b3f1fae9e"
 ],
 "932": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\intake_30b.py",
  "b3b1ff79cdfca1c2293278109d32db772b74c0715871b53b2e2e5a1ec590809f"
 ],
 "933": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\records\\intake_30b.txt",
  "907b6db522c905048f894f188dacdb6cdd35ac9e51f5d09d891f9b86c15415d0"
 ],
 "7012": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "7014": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "7015": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "8150": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\HANDOFF_CL149_7.md",
  "b1be97780f61093f01aa143674f36f30e798aa74d15df19dc7efbe902fbf556d"
 ],
 "8151": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\CLAIMS_HANDOFF_CL149_7.txt",
  "9da8e507b5d831d4aefa5ede68fbc71395b6e9dd3a43f1e8e13385845e1a5ac5"
 ],
 "8152": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CLOSURE_29Q7.md",
  "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
 ],
 "8153": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CLOSURE_29Q7.txt",
  "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
 ],
 "8155": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CL149_INSTALL_30A.md",
  "9584d1df318e7a28eceb72cf368bbb8c6fc56ab034a9f3dd0e43125c4d826afc"
 ],
 "8156": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CL149_INSTALL_30A.txt",
  "23b636899d57508a0869ef19b95cebadeef77c837fd68be38527a0f78114b59d"
 ],
 "8193": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\records\\pointers7.txt",
  "039eaff34eedcdca9a7dfdb20004b53207e067e0e455796dc8cef1e708b4bbed"
 ]
}
self_pin()
for d,t in [(930,931),(8150,8151),(8155,8156),(8152,8153)]:
    for n,line in enumerate(ticket(d,t),1):
        if line.startswith('```claims'):break
        if d==930 and n in (6,7) or d==8152 and n in (5,7):continue
        if not line.startswith('SUPERSEDED-OK'):print('ORIGINAL',d,n,line)
for k in [7012,7013,7014,7015,8193,932,933,5]:pin(k)
gate=pin(866)
with (D/'ticket_b.py').open('xb') as f:f.write(gate)
ck('unchanged',sha((D/'ticket_b.py').read_bytes()),sha(gate))
self_pin()
print('BASIS COMPLETE')
