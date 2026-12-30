"""30M / 2, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "1474": [
    "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ASSEMBLE_30M.md",
    "6927b6c341bed873e34e52dab6e9479bc780ace175ef947629897526e5aa7334"
  ],
  "1475": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ASSEMBLE_30M.txt",
    "4391a5e5c511c384e4c028df63625ff53d5c957a2337db03be7da4ac427bc965"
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

ck('before',h(Path(__file__).read_bytes()),sys.argv[1])
doc(1474,1475)
ck('after',h(Path(__file__).read_bytes()),sys.argv[1])
