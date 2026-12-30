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
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "281": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prepare.py",
  "45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"
 ],
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "540": [
  "cl131_post_seed2_tools\\REPORT_CL131_A.md",
  "5b368db303f6a3fc924ad686d847139c6dad8c2a6bfe45aba3db78cf2704d8e8"
 ],
 "818": [
  "cl100_f3_scorer\\ego_scorer.py",
  "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5"
 ],
 "827": [
  "cl100_f3_scorer\\REPORT_CL_v1_01.md",
  "b2660d17b8c787970cfd0022ac81c29048f74eb72b26e48a69cc649b08f77e3e"
 ],
 "831": [
  "plan_2026-10-31_first_training\\f1_facts\\f1_city_facts.py",
  "f2b1dd20a1d8eb43c5d42335f0f83e30618557b7dd793dc4d277478042e4ee29"
 ],
 "832": [
  "cl63_serial_driver\\dev_inputs\\build_dev_inputs.py",
  "d83e48e240d251a7bf3cc587eb4205fea0fdb02540308f48955318df99b5c442"
 ],
 "870": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\route_7.py",
  "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
 ],
 "884": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\runtime_706.py",
  "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
 ],
 "885": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\link06_q7.py",
  "11f896add4c5b45ff22c954da7213008bd8c661dd745197d1856f294ac91f6c6"
 ],
 "886": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\WORKER_706.in.json",
  "66141db8fe9752786b7d4faf91ecd6c53552cf39959d5df6d6ab0081537db7a4"
 ],
 "891": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\entry_707.py",
  "dd3db7681bfcb619a5fbdc51166e41f36b5d90c5b4cbd7f12d144dbdd6bea49a"
 ],
 "894": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\runtime_707.py",
  "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
 ],
 "895": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\link07_q7.py",
  "6ae64d0d06aefcf7a9ed6741443c5ed58df233bd80af9652d410bd9767a61fec"
 ],
 "896": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\WORKER_707.in.json",
  "ff1e1cc50b7d072b6fb314d76993c1f69b40a5760185463fa348b9cbfc81cddf"
 ],
 "897": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\CONTACT_7.json",
  "0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44"
 ],
 "913": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\extract_schema.py",
  "02a8df1fd9bb14122d7f955892de1ceca578d9500cfa6325a517147b562cad75"
 ],
 "5822": [
  "cl131_post_seed2_tools\\tools\\cl131\\common.py",
  "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"
 ],
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7936": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\cl149_gate.py",
  "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
 ],
 "8517": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ]
}
import ast, json
self_pin()
pattern={
540:r'production_entry|anchor_81_adapter|anchor_backward_velocity_adapter|convert_nuplan_scenario|适配器|实际时间戳',
827:r'canonical_day|enumerate_dev_anchors|vehicle_day',
832:r'^TARGET|^def |sampled_81|timestamps|actual_anchor|vehicle_day|recording_id|anchor|scenes|gzip',
831:r'def |vehicle_day|matched',
235:r'S03_INPUTS.json',281:r'S03_INPUTS|matched|f3_inputs',913:r'S03_INPUTS|pin=|matched',
22:r'.',24:r'^def |gate|assemble|inputs|a1|main|open_access|mkdir|req|ledger|unlock|args|mode|primary|logger|header',
23:r'^def |h5py|yield',411:r'^def |scene_bytes|pickle',7165:r'^def |scenes',
7936:r'^def |timestamps|vehicle_day|matched|identity|authority|reader|digest|csv|gzip',
5822:r'^def canonical_json|^def window_id|^ +return.*json|return .*track',818:r'^def identity|def authority|timestamps|^ *return .*anchor',
8517:r'^def |trace|finish|argv|^ +g |=.*argv|__main__|sys|frame|run\(',
891:r'^def |trace|finish|argv|^ +g |=.*argv|__main__|sys|frame|run\(',
885:r'LOCKS|entry_current|entry_7|adapter|runtime_|link0|worker|__file__',
895:r'LOCKS|entry_current|entry_7|adapter|runtime_|link0|worker|__file__',
884:r'entry_current|entry_7|adapter|release|arm\(',894:r'entry_current|entry_7|adapter|release|arm\(',
870:r'^def |STATIC|approved|authorization|proof'}
raw={i:pin(i) for i in map(int,P)}
for i,j in [(22,172),(24,171),(23,170)]:print('same raw?',i,j,raw[i]==raw[j])
for i,q in pattern.items():
    for n,line in enumerate(raw[i].decode('utf-8-sig').splitlines(),1):
        if re.search(q,line) and len(line)<1200:print(str(i)+'.'+str(n),line)
for i in (886,896,897):
    obj=json.loads(raw[i])
    print('structure',i,sorted(obj))
    if i==897:
        print('slots',str(obj.get('slots',''))[:1100])
for i in (22,24,7936,818,832):
    tree=ast.parse(raw[i])
    print('def-range',i,[(x.name,x.lineno,x.end_lineno) for x in tree.body if isinstance(x,ast.FunctionDef)])
self_pin()
