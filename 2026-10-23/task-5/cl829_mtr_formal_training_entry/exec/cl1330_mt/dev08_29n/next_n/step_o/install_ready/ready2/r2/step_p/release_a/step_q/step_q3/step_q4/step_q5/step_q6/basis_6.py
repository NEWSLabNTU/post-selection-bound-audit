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
 "746": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\ticket_5.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "800": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_LINK_29Q6.md",
  "d9cbe60ee4892f7b6f3cee0ba2287b7ea1881c38f13a3c2260ed71642daee520"
 ],
 "801": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_LINK_29Q6.txt",
  "00d1723c367b541329592fd06a35aa4b57c1643b230dc22efe121840936d24d9"
 ],
 "802": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\intake_link6.py",
  "63507b7bbe64682baaca0de073dda79683036a346cb0cee909b3cb8c5bdb9ecf"
 ],
 "803": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\records\\intake_link6.txt",
  "cdd7e21dc385fa49941b5047cf0c0f0d0d08f9ee4c80ae8b680618470347871a"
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
 "7175": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\HANDOFF_29P.md",
  "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
 ],
 "7176": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\CLAIMS_HANDOFF_29P.txt",
  "a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3"
 ],
 "7668": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_RELEASE_ISOLATED_29Q4.md",
  "b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38"
 ],
 "7669": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt",
  "2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2"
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
 ]
}
self_pin()
for k in (800,7175,7816,7668):
    lines=ticket(k,k+1)
    for j,l in enumerate(lines,1):
        if l.startswith('```claims'):break
        if k==7175 or k==7668 or ('门' in l and k==7816):print('BASIS',k,j,l)
for k in (802,803,7012,7013,7014,7015,7818,7819,5):
    pin(k)
b=pin(746)
with (D/'ticket_6.py').open('xb') as f:f.write(b)
ck('unchanged launcher',sha((D/'ticket_6.py').read_bytes()),sha(b))
self_pin()
print('BASIS COMPLETE')
