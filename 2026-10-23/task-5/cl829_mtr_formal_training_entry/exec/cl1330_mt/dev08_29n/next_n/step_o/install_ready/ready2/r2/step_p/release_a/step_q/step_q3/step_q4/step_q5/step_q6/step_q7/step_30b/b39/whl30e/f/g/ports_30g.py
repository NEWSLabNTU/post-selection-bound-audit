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
 "1131": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\HANDOFF_P06_LOAD_30F.md",
  "ff286ff87018df6005e4b1da6bab40e7151bd555533aefb75a296f78f85f7080"
 ],
 "1134": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_LOAD_30G.md",
  "21f52463aa31090648cdbca35117aef094c2037437c631aa9472d7d623c85126"
 ],
 "8391": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\h5py_release_adoption30e.txt",
  "e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6"
 ],
 "8480": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_P09_SOFTWARE_30G.md",
  "d6cd1cd4cd10039b32c92e86746c0728280ef9183c5a45af555eb582f398ca16"
 ],
 "8493": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\g\\CONTACT_F.json",
  "f06c912901859799eb5e051b5db0dd93e1d3ca8ab4bdac5b4605d06d65ab0b74"
 ]
}
import json
self_pin()
for i in (1134,8480):
    src=pin(i).decode('utf-8-sig')
    print('A04 cited keys present in',i,sorted(set(re.findall(r'(?m)^C(?:844[6789]|827[78]|8438|828[35]|8381)\b',src))))
for i in (884,894,882,892):
    raw=pin(i).decode('utf8').splitlines()
    for n,line in enumerate(raw,1):
        if i in (884,894) and (15<=n<=25 or 45<=n<=66) or i in (882,892) and ('PRIOR ' in line or 'HOST ' in line or 'STEP' in line):
            print(i,n,line)
for i in (998,8493):
    c=json.loads(pin(i))
    print(i,list(c),sorted(c['slots']))
    for step,s in c['slots'].items():print(step,list(s))
print(pin(8391).decode('utf-8-sig'))
print('own session output limited to 29L A04 local program and handoff identifiers')
session=Path(r"C:\Users\12254\.codex\sessions\2026\12\14\rollout-2026-12-14T20-15-59-01a2747b-2e5c-7e52-aacc-9b289c34a491.jsonl")
print('session',session,session.exists())
if session.is_file():
    with session.open('rb') as f:
        for n,x in enumerate(f,1):
            if not b'response_item' in x or b'29l' not in x.lower() or b'a04' not in x.lower():continue
            try:p=json.loads(x)['payload']
            except (ValueError,KeyError,TypeError):continue
            if not isinstance(p,dict) or p.get('role')!='assistant' or p.get('type')!='message' or p.get('phase')!='final_answer':continue
            for block in p.get('content',[]):
                if not isinstance(block,dict):continue
                for line in block.get('text','').splitlines():
                    for m in re.finditer(r'(?i)(?:\bcl829_mtr_formal_training_entry[\\/][A-Za-z0-9_./\\-]+|[A-Za-z0-9_]*(?:A04|29L)[A-Za-z0-9_]*\.(?:py|md|txt)|[a-f0-9]{64})',line):
                        print(n,m.group(0))
self_pin()
