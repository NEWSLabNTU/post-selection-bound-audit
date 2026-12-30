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
 "687": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\ticket_4.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "708": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\PLAN_ENTRY4.md",
  "f4dbee41dd3e0bbd52c2e0355ce92e77084ff055439c20a2de6fe978baa87a93"
 ],
 "709": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CLAIMS_PLAN_ENTRY4.txt",
  "9e97f42e34d73e90397c94eabe2fbf7191e7d6c992d1b6c56602bc030bd4bac9"
 ],
 "714": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\records\\entry4.diff",
  "09ab90bdf5e50577da3c0af8a5f69b84641d3d0d99f20f101eb04576578d6443"
 ],
 "715": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\ENTRY_CONTACT_4.json",
  "33ccb250c8a6fe88dba4cedc5e77dc7f7beeac14e2ad805e472ef1d9d986f61b"
 ],
 "721": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\HANDOFF_STOP_4.md",
  "aa61ceccf814b45172c194ef3e410afa8c2a422052853026c96fe012622cf846"
 ],
 "722": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CLAIMS_HANDOFF_STOP_4.txt",
  "43c9e5eeae643e27f19d6c6bae13bf30516377d0aa161996df5f52a3f5ef8652"
 ],
 "740": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_ENTRY_FIX_29Q5.md",
  "263c0758a79c20baa70d7f6c4ce6409cbf893f3dbe5d4a567f0ca9e58ca66ab2"
 ],
 "741": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_ENTRY_FIX_29Q5.txt",
  "d2bb81bb4186a7a79408d639f9bc323d8c508cd86357143617157755aaa5db94"
 ],
 "742": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\intake_fix5.py",
  "a05980ade37d247ce1e87cfabe0f717bfe14f940b4ce9547d1564f401748518e"
 ],
 "743": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\records\\intake_fix5.txt",
  "92c2c8f65de9a367220cfc023d5ebe60a52dbde43a5507ddc08e100e8c0fa28b"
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
 "7708": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\PACK_READY_4.md",
  "1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408"
 ],
 "7709": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CLAIMS_PACK_READY_4.txt",
  "b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e"
 ],
 "7725": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\records\\verifyentry4.txt",
  "3f76664e8339407ba841a54788f3e6d642dc2fbeed5ba6daf4d40c8cc0b2419e"
 ],
 "7726": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\software_4.py",
  "5461156c59b6ac73c4a34ddd2806826e3b8aa93d991e2002effee73457daa316"
 ],
 "7727": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\verify_entry4.py",
  "4550d4a9a432d1a020c47eda3e436d7b921db7001a100732de0be903ec170e79"
 ],
 "7730": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_8_INSTALL_29Q5_r3.md",
  "8dce800aa7736a1e5def2943051682ec0af73aa8317fe24c7777cb366bea4329"
 ],
 "7731": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_8_INSTALL_29Q5_r3.txt",
  "c9cb2eb9f0fd4c1cb31f9ce9bfd757a1382b5f302b6db58c12528571abf51d2e"
 ]
}
self_pin()
for k in (740,7708,7730,708,721):
    ticket(k,k+1)
for k in (742,743,7012,7013,7014,714,715,5):pin(k)
for k,lines in [(7726,(49,50,111,263,264,265,279)),(7727,(167,179,214)),(7725,range(80,110))]:
    raw=pin(k)
    for j,x in enumerate(raw.decode('utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig').splitlines(),1):
        if j in lines:print('ORIGINAL',k,j,x)
b=pin(687)
with (D/'ticket_5.py').open('xb') as f:f.write(b)
ck('same gate launcher',sha((D/'ticket_5.py').read_bytes()),sha(b))
self_pin()
print('INTAKE COMPLETE')
