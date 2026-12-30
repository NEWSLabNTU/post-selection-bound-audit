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
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "687": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\ticket_4.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "691": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\verify_4.py",
  "191e252838cae795e3c7b9a1611d727278d619f1a947d1f744d1f7e1570f2c2c"
 ],
 "692": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\PLAN_PACK4.md",
  "c8e9202bf980a63b6d19f4c4b22b78c656eb08377276c22c243869e2032e607c"
 ],
 "693": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CLAIMS_PLAN_PACK4.txt",
  "147c5060a0d28950f3a6f100fe6fd8f8748b327f7fa68d58b04236e76f764ffd"
 ],
 "702": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\records\\verify4.txt",
  "b04a4627b5247d2b9491379e9cb824c0a3bd0d6cae2dc84393ad090b069fc6ba"
 ],
 "730": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_8_INSTALL_29Q5_r3.md",
  "8dce800aa7736a1e5def2943051682ec0af73aa8317fe24c7777cb366bea4329"
 ],
 "731": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_8_INSTALL_29Q5_r3.txt",
  "c9cb2eb9f0fd4c1cb31f9ce9bfd757a1382b5f302b6db58c12528571abf51d2e"
 ],
 "732": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\intake_29q5.py",
  "8945feead0bf68c9cf896e495505b84f06c5247142040cd08aa7b0f2431f8f9e"
 ],
 "733": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\records\\intake_29q5.txt",
  "d42fd872bb9e9e6e2a9f939cec9a7139c3912f39d53d7be662a06c2c24c18655"
 ],
 "5821": [
  "cl131_post_seed2_tools\\tools\\cl131\\__init__.py",
  "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "5823": [
  "cl131_post_seed2_tools\\tools\\cl131\\scoring.py",
  "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"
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
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7189": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "7668": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_RELEASE_ISOLATED_29Q4.md",
  "b32a1c18171232d85de1908313a1e15434505debc62b0e7a8a8d749476bd9b38"
 ],
 "7669": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt",
  "2c72a77cc789c52c1d2ca6c175279ba2ec45ad92bb64eb949e24a8b86c93d9d2"
 ],
 "7695": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\INSTALL_CL131_29Q4.sh",
  "e71a41d0580a722937fe457a60af5e02c5af38e156e304f9a84dff211eae38a1"
 ],
 "7696": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\RELEASE_4.json",
  "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
 ],
 "7697": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\THREE_4.txt",
  "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
 ],
 "7708": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\PACK_READY_4.md",
  "1fef9fa2a2d1796c5fea841215cd4d1208aeb04ea87e4cf172b77ba817132408"
 ],
 "7709": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CLAIMS_PACK_READY_4.txt",
  "b032d85af2db12743f248c8e837e5ff893d998e28717a5d90f4015ff2ede6e2e"
 ],
 "7719": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CONTACT_4.json",
  "9b13e68288e729edefabbbacd76b2f367dc9c7f3677ee81c1fb1f545ed02af14"
 ],
 "7720": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\CL131_A_8.zip",
  "84e84f090e53b91a885dff522db28a31123905d7545a926fdd3af7cb0945f3e7"
 ],
 "7721": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\readback_4.py",
  "330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b"
 ],
 "7722": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\EXPECTED_4.txt",
  "5c9bfd09404a6da340b1f3215acdd96b5c85060592c9e819dea5d4e65d206940"
 ]
}
self_pin()
for i in (730,7668,7708,692):
    ticket(i,i+1)
for i in [732,733,5,691,702,7012,7013,7014,7015,7189,7695,7696,7697,7719,7720,7721,7722,5821,5822,5823,7165,411,412,413,414]:
    pin(i)
b=pin(687)
with (D/'ticket_rb.py').open('xb') as f:f.write(b)
ck('unchanged launcher',sha((D/'ticket_rb.py').read_bytes()),sha(b))
self_pin()
print('ADMIN READY')
