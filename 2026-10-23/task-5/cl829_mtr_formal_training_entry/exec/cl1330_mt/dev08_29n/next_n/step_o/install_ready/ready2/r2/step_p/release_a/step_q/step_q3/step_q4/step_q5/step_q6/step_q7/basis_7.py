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
 "806": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\ticket_6.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "860": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CLOSURE_29Q7.md",
  "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
 ],
 "861": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CLOSURE_29Q7.txt",
  "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
 ],
 "862": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\intake_link7.py",
  "f108aa6636895a4d706bd669f241fc5380061664290a9805e403bfa9fb594e24"
 ],
 "863": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\records\\intake_link7.txt",
  "a0f15ddbefe939414213d67d8a81e8681df1e30dd2f4216c475c8e263ac51463"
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
 "7814": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\installed\\HANDOFF_RB_12867.md",
  "6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"
 ],
 "7815": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\installed\\CLAIMS_HANDOFF_RB_12867.txt",
  "c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de"
 ],
 "7816": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\HANDOFF_FIX_5.md",
  "b9269b3a4815ae6f8cce603b307335a95345222aa34797365dd699f3bc1922ba"
 ],
 "7817": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\CLAIMS_HANDOFF_FIX_5.txt",
  "f46ee77b48c0feb7dd51457cc6be34ce33f61756c6ea053e597166c1bd05a3f1"
 ],
 "7818": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\software_5.py",
  "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
 ],
 "7819": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\ENTRY_CONTACT_5.json",
  "223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137"
 ],
 "7930": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q6\\HANDOFF_P06_LINK_29Q6.md",
  "920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"
 ],
 "7931": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q6\\CLAIMS_HANDOFF_P06_LINK_29Q6.txt",
  "fd63ffe742c598e047cc37697428953eee27dc0d4510c14cd3285927423a5b2a"
 ],
 "7934": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\HANDOFF_CL149_6.md",
  "5c282dd766831a18eadb04d3ce5667003ffd4b9d54040dc7a28610744af49906"
 ],
 "7935": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\CLAIMS_HANDOFF_CL149_6.txt",
  "edbd77abb39aa09c110e8d9c193e219f7ba24eed1bafeb10c69923bb29861709"
 ],
 "7936": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\cl149_gate.py",
  "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
 ],
 "7937": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\PUBLICATION_6.json",
  "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
 ]
}
self_pin()
for k in (860,7930,7814,7934,7816):
    lines=ticket(k,k+1)
    for j,l in enumerate(lines,1):
        if l.startswith('```claims'):break
        if k!=860 or j in (1,2,3,4,6,8):
            print('BASIS',k,j,l)
for k in (862,863,7012,7013,7014,7936,7937,5,7818,7819):
    pin(k)
b=pin(806)
with (D/'ticket_7.py').open('xb') as f:f.write(b)
ck('unchanged launcher',sha((D/'ticket_7.py').read_bytes()),sha(b))
self_pin()
print('BASIS COMPLETE')
