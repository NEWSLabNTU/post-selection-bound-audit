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
 "882": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\release_706.py",
  "f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"
 ],
 "884": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\runtime_706.py",
  "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
 ],
 "892": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\release_707.py",
  "9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f"
 ],
 "894": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\runtime_707.py",
  "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
 ],
 "998": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\CONTACT_B.json",
  "4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce"
 ],
 "1117": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\ticket_f.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "1122": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\H5PY_F.in.json",
  "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
 ],
 "1123": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\REQUIRED_F.json",
  "02b1905593b87799581219d664edfe1ec91b5e4c4673636e664fe240040d730a"
 ],
 "1134": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_LOAD_30G.md",
  "21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"
 ],
 "1135": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_LOAD_30G.txt",
  "a7c6bca541e2d315f7a237dc0a3fc675b8d07d2e63dbb8a481b3daac67f085a9"
 ],
 "4811": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\build_contact7.py",
  "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
 ],
 "7012": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "7013": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "8391": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\h5py_release_adoption30e.txt",
  "e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6"
 ],
 "8480": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_P09_SOFTWARE_30G.md",
  "d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16"
 ],
 "8481": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_P09_SOFTWARE_30G.txt",
  "dba921a302bcca24c3f8da2cbb1d982d3ea7f5a3b8e970664085bc59acc5bb5e"
 ],
 "8491": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\P06_LOAD_F.sh",
  "8fdf03e63646fb3463a337341b5b12de4fa88a2a482d19c0493e1f3aa6ebb04c"
 ],
 "8492": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\receive_f.py",
  "be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"
 ],
 "8493": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\CONTACT_F.json",
  "f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"
 ],
 "8497": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\HANDOFF_P06_LOAD_30F.md",
  "ff286ff87018df6005e4b1da6bab40e7151bd555533aefb75a296f78f85f7080"
 ],
 "8498": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\CLAIMS_HANDOFF_P06_LOAD_30F.txt",
  "f0c56e65c69710f0d811607f244406c55b36d64c2b3b6ddd66f7ba2b103de853"
 ],
 "8928": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ],
 "9813": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\release_q4.py",
  "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
 ]
}
self_pin()
for n,line in enumerate(ticket(8480,8481),1):
    if n<=15 or re.match(r'C(?:844[6789]|827[78]|8438|828[35]|8381|849\d)\b',line):print('BOUND',n,line)
ticket(8497,8498)
for i in (8391,8491,8492,8493,1122,1123,998,884,894,882,892,4811,9813,8928,7012,7013,1117,5):
    raw=pin(i)
    if i==8391: print(raw.decode('utf-8-sig'))
    if i in (884,894,882,892,4811,9813,8492):
        for n,line in enumerate(raw.decode('utf-8-sig').splitlines(),1):
            if line.startswith('def ') or len(line)<220 and re.search(r'INDEPENDENT_RELEASE|_pin|review|h5py|^PRIOR|^HOST|^COMMAND',line):
                print('PORT',i,n,line)
self_pin()
