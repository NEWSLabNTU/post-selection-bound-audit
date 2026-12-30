"""30J / citation, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "5": [
    "cl958_reviewer_tools_v6/r3/gate_all.py",
    "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
  ],
  "1117": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ticket_f.py",
    "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
  ],
  "1350": [
    "cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md",
    "f97d2c1c18461a7c672fbc786bad1cecd1ee7a14a048a2928ff9adf40d090672"
  ],
  "1351": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt",
    "2360c4e548130b2f3ee8922665f98eeb8981f4543449dc2b53f9dba0509fa41a"
  ],
  "1397": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/enter_request06_j.py",
    "c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2"
  ],
  "1398": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/check_entry06_j.py",
    "6a43c9438e9780428c4a2ce7ba2331099ca053bf42515c957e3aad16c3282397"
  ],
  "1399": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PLAN_GATE_ENTRY_J.md",
    "dc0e46f9c3779f63193ab726954fefed23063f806c472ad0c79917052f64077c"
  ],
  "1400": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_PLAN_GATE_ENTRY_J.txt",
    "eaf254c11a39b0ad13ce976b26f6333425388f0ac378368daef380e669f3680b"
  ],
  "1401": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/records/gate_plan_entry_j.txt",
    "8db567c46a230e3f45a7a6b161492033b009b589d71b43b0a87d5606883016ad"
  ],
  "7012": [
    "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
    "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
  ],
  "7013": [
    "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
    "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
  ]
}
def ck(what,got,want):
    print(what,'observed=',got,'expected=',want,flush=True)
    if got!=want:
        raise SystemExit(1)
def h(b):return sha256(b).hexdigest()
def read(i):
    name,pin=PINS[str(i)]
    p=Path(name)
    ck(str(i)+' '+name,p.is_file(),True)
    b=p.read_bytes()
    ck(str(i)+' sha256',h(b),pin)
    return b
def doc(i,j):
    b=read(j).decode('utf-8-sig').splitlines()
    ck(str(j)+' last',b[-1],'RESULT: PASS')
    line='draft sha256 after fill: '
    ck(str(j)+' binding',[x for x in b if x.startswith(line)],[line+PINS[str(i)][1]])
    read(i)

import difflib
D=Path(__file__).resolve().parent
ck('self',h(Path(__file__).read_bytes()),sys.argv[1])
doc(1350,1351)
for i in (7012,7013,5):read(i)
old=read(1399)
first=read(1400)
log=read(1401)
out=log.decode('utf-16' if log.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
header='|性质与预期来源|应通过|单改必须拒绝|'
ck('prior gate reason',[l for l in out if l.startswith('line 11:')],['line 11: expectation without claim tag: '+header])
ck('prior gate retained',first.decode('utf-8-sig').splitlines()[-1],'RESULT: REFUSE')
ck('original header',old.splitlines()[10],header.encode())
ck('one original header',old.count(header.encode()),1)
cited=header.replace('来源|','来源 [C7012][C1350][C1398]|')
new=old.replace(header.encode(),cited.encode(),1)
ck('changed rows',[n+1 for n,(a,b) in enumerate(zip(old.splitlines(True),new.splitlines(True))) if a!=b],[11])
ck('inverse byte difference',new.replace(cited.encode(),header.encode(),1)==old,True)
delta=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),
                 fromfile='PLAN_GATE_ENTRY_J.md',tofile='cj/PLAN_GATE_ENTRY_J.md'))
programs={i:read(i) for i in (1117,1397,1398)}
folder=D/'cj'
ck('new separate folder',folder.exists(),False)
folder.mkdir()
(folder/'records').mkdir()
for i,b in programs.items():
    p=folder/Path(PINS[str(i)][0]).name
    with p.open('xb') as f:f.write(b)
    ck('unchanged '+p.name,h(p.read_bytes()),PINS[str(i)][1])
for p,b in ((folder/'PLAN_GATE_ENTRY_J.md',new),(D/'records/header_entry_j.diff',delta.encode())):
    with p.open('xb') as f:f.write(b)
    ck('saved '+p.name,h(p.read_bytes()),h(b))
print(delta)
ck('self after',h(Path(__file__).read_bytes()),sys.argv[1])
