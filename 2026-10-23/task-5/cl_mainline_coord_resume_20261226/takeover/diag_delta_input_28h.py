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
  "3010": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/coord_28h_ops.jsonl",
    "7eddbf5b07cce50e60d63b0d870f88e00238d3948c33819923e40d2b295ff4ce"
  ],
  "3050": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/coord_b3_delta28h.jsonl",
    "9967451575a096d203e263751c4badeb9f460750f9e807967611d8fc7505fbcd"
  ],
  "3051": [
    "cl_mainline_coord_resume_20261226\\takeover\\scan_coord_b3_delta28h.py",
    "e51c1b3a5736323a5923e134e0181278b64d76b9708c6cb5c6754e31268dafc0"
  ],
  "3052": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\scan_coord_b3_delta28h.txt",
    "77da42a378f7f0b62cb39c6794763f76a0377ad54e03314ca4d927e0fe0d9579"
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


print('scanner source')
for line in v[3051].splitlines():
    if line.startswith(('  "30','ops=','old=','check("source records')): print(line)
for i in [3010,3050]:
    lines=v[i].splitlines()
    print('transcript',i,'length',len(lines),'first',json.loads(lines[0])[0],'last',json.loads(lines[-1])[0])
lines=v[3052].splitlines()
print('first output last lines',lines[-7:])
print('scanner SHA after first run',sha(Path(pins['3051'][0]).read_bytes()))
check('post',sha(script.read_bytes()),sys.argv[1])
