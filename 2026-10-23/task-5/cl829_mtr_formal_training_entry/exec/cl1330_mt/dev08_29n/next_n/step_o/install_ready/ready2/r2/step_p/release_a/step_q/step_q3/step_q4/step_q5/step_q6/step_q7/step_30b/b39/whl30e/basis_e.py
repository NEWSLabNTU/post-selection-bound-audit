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
 "987": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\ticket39.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "1010": [
  "cl_mainline_coord_resume_20261226\\takeover\\DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "1011": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ],
 "1012": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\intake_30e.py",
  "4eca8f7d315335b497b4d26751ada581c88b3fe532aa305da92ae81edd883257"
 ],
 "1013": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\records\\intake_30e.txt",
  "9c3148d10c084da81af8935798c586ea74aa12acfbf6850de64bd6ff443e6996"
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
 "8300": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\HANDOFF_ID7.md",
  "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
 ],
 "8301": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\CLAIMS_HANDOFF_ID7.txt",
  "989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d"
 ],
 "8308": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\HANDOFF_PREOPEN_30B.md",
  "feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f"
 ],
 "8309": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\CLAIMS_HANDOFF_PREOPEN_30B.txt",
  "3fb918ac6e22153d6cc63110f5ffc9836256e6c1d8fb3a7c4a82e1a80161e092"
 ],
 "8310": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CLOSURE_29Q7.md",
  "889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf"
 ],
 "8311": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CLOSURE_29Q7.txt",
  "3051fcae3fe53e1f4c8bb995310487a88debe97505f87c093aef0f2be7b3df9d"
 ]
}
self_pin()
for i,j in [(1010,1011),(8310,8311),(8308,8309),(8300,8301)]:
    lines=ticket(i,j)
    for n,x in enumerate(lines,1):
        if x.startswith('```claims'):break
        if (i==8300 and re.search('h5py|N10|轮包|扩展|声明|入口',x) and not x.startswith('SUPERSEDED')) or (i==8310 and x.startswith('二')) or (i==8308 and x.startswith('**接收点')):
            print('SOURCE',i,n,re.sub('[0-9a-f]{16,}', '<omitted>', x))
for i in (7012,7013,7014,7015,5,1012,1013):pin(i)
gate=pin(987)
with (D/'ticket_e.py').open('xb') as f:f.write(gate)
ck('same gate',sha((D/'ticket_e.py').read_bytes()),sha(gate))
self_pin()
print('BASIS COMPLETE')
