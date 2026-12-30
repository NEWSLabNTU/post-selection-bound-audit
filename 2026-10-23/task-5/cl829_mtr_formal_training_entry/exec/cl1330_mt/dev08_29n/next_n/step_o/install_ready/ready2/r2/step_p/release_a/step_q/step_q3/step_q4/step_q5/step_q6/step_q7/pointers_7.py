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
 "22": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "23": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "24": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "26": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "163": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\wfledger\\history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "167": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\wfledger\\scoring.py",
  "0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"
 ],
 "169": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\mtr_binding.py",
  "e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"
 ],
 "170": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "171": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "172": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\f3_inputs.py",
  "8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"
 ],
 "173": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "186": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\mtr_binding.py",
  "b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd"
 ],
 "234": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "279": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
 ],
 "280": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\rehearse_mtr.py",
  "f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"
 ],
 "281": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "688": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\install_4.sh.in",
  "3625b0338f6b810e70f4289a937cd72ab5f4a7e25dfe61940fdccb3b617e3110"
 ],
 "689": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\readback_4.py",
  "330b18bb6b04c733c98780fdb966636c4bb17cdb7f80a5979690a9df3577065b"
 ],
 "818": [
  "cl100_f3_scorer\\ego_scorer.py",
  "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5"
 ],
 "827": [
  "cl100_f3_scorer\\REPORT_CL_v1_01.md",
  "b2660d17b8c787970cfd0022ac81c29048f74eb72b26e48a69cc649b08f77e3e"
 ],
 "830": [
  "cl100_f3_scorer\\tests\\test_ego_scorer.py",
  "03f8bcd30f410229f06153e4b7b7c894f8e84ed9b202cb26d1339c6a222d73c6"
 ],
 "831": [
  "plan_2026-10-31_first_training\\f1_facts\\f1_city_facts.py",
  "f2b1dd20a1d8eb43c5d42335f0f83e30618557b7dd793dc4d277478042e4ee29"
 ],
 "832": [
  "cl63_serial_driver\\dev_inputs\\build_dev_inputs.py",
  "d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442"
 ],
 "913": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\extract_schema.py",
  "02a8df1fd9bb14122d7f955892de1ceca578d9500cfa6325a517147b562cad75"
 ],
 "916": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\desk.py",
  "8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"
 ],
 "917": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\review\\03_s07_f3.worker.in",
  "efc137a256eaeb52a48709c5b3c2bcb09270a46fcf72e15104df056a76383ec4"
 ],
 "3201": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\start_evidence_pc01\\witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "5046": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prestart_admin_1228\\admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "6618": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q6\\runtime_q6.py",
  "a967a8080eb63541542a175e374ff1371e71d37c47f32b814e0d5a38140f01ee"
 ],
 "6619": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q6\\link06_q6.py",
  "3c76498a1fdc3c4d1d5b02e0c36b7605a7f9820d44a838cedbd0e11016147f97"
 ],
 "6622": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q6\\WORKER_LINK_Q6.in.json",
  "e7c177f56ed108abb2d58688203eb488c76169fd1a7195ba828f7e3f7d00491b"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7696": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\RELEASE_4.json",
  "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
 ],
 "7697": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\THREE_4.txt",
  "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
 ],
 "7818": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\software_5.py",
  "b135741a0619cf0420f81050aa7308a40f4f7c4942621723c605c54c24b3d203"
 ],
 "7819": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\ENTRY_CONTACT_5.json",
  "223b7ed0ed8fbdeb3d75be138ea6573ff5ac6e076a1fe930cf810ac5e1d34137"
 ],
 "7936": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\cl149_gate.py",
  "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
 ],
 "7937": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\PUBLICATION_6.json",
  "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
 ],
 "8517": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ],
 "8928": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ],
 "9812": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\current_q4.py",
  "49ee6204cba066f47951ea81549c2a4efdacd4f26fe59deee6b165501596145f"
 ],
 "9813": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\release_q4.py",
  "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
 ]
}

import json
self_pin()
items={int(k):pin(k).decode('utf-8-sig') for k in P}
patterns={
    832:r'(^TARGET_FIELDS|timestamp|scenes.append|targets.append|vehicle_day|gzip|csv|manifest =)',
    831:r'csv|vehicle_day',
    913:r'S03|file-role|matched|parsed once',
    916:r'^def review|^def reconcile|archive|unused|in_flight|step.*seed',
    235:r'^[a-f0-9]{64}  bundle_s0[67]/candidate_01/(candidate_manifest\.json|[^/]+\.py|wfledger/.*\.py)$',
    281:r'STEPS|S03|^def candidate|previous',
    234:r'^C(33|35|36|53) \| sha ',
    279:r'PYTHONPATH',
    7818:r'GATE|seed.*20261006|^def |^class ',
    8517:r'01_s06|^def |frame.f_lineno',
    9812:r'^GATE|^SCOPE|^def |fixed modules',
    9813:r'^GATE|^STEPS|^ +.*03_s07|^def |first only',
    6618:r'01_s06|^def |^class |witness|issue_pin|prefix=',
    6619:r'01_s06|^def |^MANIFEST|^ENTRY_PIN|^LOCKS|issue_pin|confirmed',
    5046:r'^MODULES|^def runtime_reference|^def project',
    3201:r'^def |03_s07_f3|^ *require.spec..seed',
    917:r'.',688:r'^nvidia|^PARTS|^NAMES|^def |mkdir|fsync|O_NOFOLLOW|/usr/bin/python',
    689:r'^def |request_sha256|stderr|stdout',
    818:r'^def (load_eligibility|authority_mask)|timestamps_us|E\.ego',
    827:r'字段|时间戳|timestamps_us',
    830:r'timestamps81',
    7936:r'^def |metadata|timestamps_us|matched|model_timestamps_sha256',
    169:r'^SEED =',186:r'^SEED ='
}
for i in [22,23,24,26,163,167,170,171,172,173,280,411,7165]:
    patterns[i]=r"read_matched|matched\b|timestamps_us|metadata.*(?:ts|time)|^def (unpickle_scene|load_scene_bytes|read_manifest|read_window_list)|\.csv|csv\.|gate\.|\bS03\b|^if __name__|cli.parse_args"
for i,p in patterns.items():
    count=0
    for n,line in enumerate(items[i].splitlines(),1):
        if re.search(p,line):
            print('SRC',i,n,line)
            count+=1
    print('LOCATION',i,'pattern',repr(p),'rows',count)
for i in (4063,8928,6622):
    obj=json.loads(items[i])
    print('KEYS',i,tuple(obj))
    if i==4063:print('INNER',list(obj['inner']))
    if i==6622:print('TEMPLATE',obj['worker_template'])
self_pin()
print('END SOURCE')
