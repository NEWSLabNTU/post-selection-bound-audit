"""30J / 2. Prior producer references only. Never follow a path from the inventory."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "1336": [
    "cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md",
    "048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"
  ],
  "1337": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt",
    "3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad"
  ],
  "1338": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/candidate_manifest.json",
    "06ba8b10a989ac8b6b627cfbfb9c5b4058e3d365dce281c426b276caac3596cc"
  ],
  "1339": [
    "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s07/candidate_01/candidate_manifest.json",
    "f18456724ebc63acce030785282a577a134416d0d43a15081afb0ca16c83956a"
  ],
  "1340": [
    "cl_mainline_coord_resume_20261226/takeover/link_dev0607_receipt26_r2.py",
    "77d87ce0b8a0a0fef5970c49e34afb124d7a30d05f668c142d0e24aeeddfb617"
  ],
  "1341": [
    "cl_mainline_coord_resume_20261226/takeover/records/link_dev0607_receipt26_r2_01.txt",
    "1e7e2bbad33828bd825afebf98b8f4e8209a7f208a576421a9397c63e12bc09b"
  ],
  "1342": [
    "cl_mainline_coord_resume_20261226/takeover/map_host_evidence26.py",
    "6fb1185b614c31b9a39425d589bdf1ea59c2de60ce2f8e9b9c2e5a7ec21a07c8"
  ],
  "1343": [
    "cl_mainline_coord_resume_20261226/takeover/records/map_host_evidence26_01.txt",
    "9eec5dc3d2c53f81e2526675e6f82ef4b1772b68d290fa23608d32d0653d9abe"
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

import re,json
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
doc(1336,1337)
def manifest(t,x,p=''):
    if type(x)==list:
        for i,v in enumerate(x): manifest(t,v,p+'/'+str(i))
    if type(x)==dict:
        for k,v in x.items():manifest(t,v,p+'/'+k)
    if type(x)==str:
        keys=['rehearse_mtr.py','scoring_entries.py','A1.json','groups.json','F3.request.json','F3.launch.json','S03_INPUTS.json','dev_bindings.json','wfledger/storage.py']
        for k in keys:
            if k in p or k in x:print('MAN',t,k,p[-75:],x if re.fullmatch('[a-f0-9]{64}',x) else 'name')
for t in [1336,1338,1339,1340,1341,1342,1343]:
    b=Path(PINS[str(t)][0]).read_bytes() if t==1336 else read(t)
    if t in [1338,1339]:
        y=json.loads(b)
        print('KEYS',t,sorted(y.keys())[:18] if type(y)==dict else type(y))
        manifest(t,y)
        continue
    lines=b.decode('utf-8-sig').splitlines()
    print('RANGE',t,len(lines))
    for n,l in enumerate(lines,1):
        if re.search(r'(?i)(?<![a-z0-9])a1(?![a-z0-9])|groups|f3\.(?:request|launch)|identities_sha256|原件摘要|文件摘要|逐键|整件|分组|名单',l):
            print('CITE',t,n,re.sub('[a-f0-9]{64}','<sha>',l.strip()[:340]))
ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
