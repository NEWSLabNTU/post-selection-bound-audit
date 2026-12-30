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
  "816": [
    "cl_mainline_coord_resume_20261226\\takeover\\scan_coord28f.py",
    "b80674fc46981dc0ed357c90a0bdc6c998fd734a97a9f0433568fe61cdd903be"
  ],
  "817": [
    "cl_mainline_coord_resume_20261226\\takeover\\records\\scan_coord28f.txt",
    "b0d3093fbc510375cdd5fa16366905a4a9d1b77f02eb76de85acdad234c826ec"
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


print('python',sys.version)
print('first output',v[817])
raw=Path(pins['816'][0]).read_bytes().splitlines()[35]
print('line 36',len(raw),repr(raw),raw.decode('utf-8'))
print('bytes near boundary',raw[496:525],raw[1000:1040])
check('post',sha(script.read_bytes()),sys.argv[1])
