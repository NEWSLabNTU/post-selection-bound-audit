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
 "1017": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\ticket_e.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "1043": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRODUCTION_HANDOVER_30F.md",
  "6c5587aec71c126747ae70da238b77fd8ba88714fcfb02888d1cbef5d744512d"
 ],
 "1044": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRODUCTION_HANDOVER_30F.txt",
  "3b9e4cef5cd1480a808925b67fc1dead4689946103950dcd498e64025caa6826"
 ],
 "1045": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\intake_30f.py",
  "33e10e8716ff3e6e2fd745c4bfc2edddb5cc5319c8eea87ce8b5c79b138d7935"
 ],
 "1046": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\records\\intake_30f.txt",
  "d7449b4db4e23022a75e02f6853d3a98a729f625d19d09aea201211fc058e0fc"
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
 "8288": [
  "cl_mainline_coord_resume_20261226\\takeover\\PARALLEL_PORTS_30D.md",
  "5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4"
 ],
 "8289": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PARALLEL_PORTS_30D.txt",
  "3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd"
 ],
 "8300": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\HANDOFF_ID7.md",
  "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
 ],
 "8301": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\CLAIMS_HANDOFF_ID7.txt",
  "989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d"
 ],
 "8310": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CLOSURE_29Q7.md",
  "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
 ],
 "8311": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CLOSURE_29Q7.txt",
  "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
 ],
 "8332": [
  "cl_mainline_coord_resume_20261226\\takeover\\DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "8333": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ],
 "8383": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\HANDOFF_H5PY_30E.md",
  "90a413a0fe20690eaec6cd12d5de49a90878f3ed30bf44570a430ff19685f52b"
 ],
 "8384": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\CLAIMS_HANDOFF_H5PY_30E.txt",
  "9fabe0c44b8b5dcffe28d2c48ce1177f3029be209d7675b3006bc027eec3d053"
 ],
 "8390": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\h5py_release_adoption30e.py",
  "259a08bcc530361074bc77ef5ed6d87972aed5201a53eda586cd1f0da913c5e0"
 ],
 "8391": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\h5py_release_adoption30e.txt",
  "e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6"
 ]
}
self_pin()
for i,j in [(1043,1044),(8383,8384),(8300,8301),(8310,8311),(8332,8333),(8288,8289)]:
    lines=ticket(i,j)
    for n,x in enumerate(lines,1):
        if x.startswith('```claims'):break
        if i in (8300,8383,8310,8332,8288) and re.search('h5py|运行时|只读软件|必需扩展|单件软件',x) and not x.startswith('SUPERSEDED'):
            print(i,n,x[:280])
for i in (7012,7013,7014,7015,5,1045,1046,8390,8391):
    x=pin(i)
    if i in (8390,8391):
        if x.startswith(b'\xff\xfe'): text=x.decode('utf-16')
        else:text=x.decode('utf-8-sig')
        for n,line in enumerate(text.splitlines(),1):
            if i==8390 or n>len(text.splitlines())-6:print(i,n,line[:240])
a=pin(1017)
with (D/'ticket_f.py').open('xb') as f:f.write(a)
ck('same gate',sha((D/'ticket_f.py').read_bytes()),sha(a))
self_pin()
print('BASIS COMPLETE')
