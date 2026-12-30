from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "772": [
    "cl1329_keyan11\\four_tables_28f\\HANDOFF_T2_28F.md",
    "e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1"
  ],
  "773": [
    "cl1329_keyan11\\four_tables_28f\\CLAIMS_HANDOFF_T2_28F.txt",
    "d05c6e7f80fdf99183d72a702a50dafaaa3102ede16c2937caf80ef161577f0c"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


def sourcecheck(i,total):
    pair(i)
    rows=[s.split(" | ") for s in v[i].splitlines() if re.match(r"^C[0-9]+ \| ",s)]
    check("binding total "+str(i),len(rows),total)
    for row in rows:
        code,kind,file,dig=row
        if not file.startswith("T5\\") or ".." in file or not re.fullmatch("[0-9a-f]{64}",dig) or kind!="sha":raise SystemExit("unknown source")
        check(str(i)+' '+code,sha(Path(file[3:]).read_bytes()),dig)
sourcecheck(772,35)
check("post",sha(script.read_bytes()),sys.argv[1])
