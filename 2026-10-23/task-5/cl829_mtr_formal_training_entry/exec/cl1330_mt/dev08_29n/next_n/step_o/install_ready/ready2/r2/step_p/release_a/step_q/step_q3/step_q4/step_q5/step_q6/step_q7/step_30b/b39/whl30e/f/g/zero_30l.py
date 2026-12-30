"""30L / 1, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "1452": [
    "cl_mainline_coord_resume_20261226/takeover/FLOW_30L.md",
    "4f68d808712822068083207e943212fd908748fa18666577cc453619020dac99"
  ],
  "1453": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_FLOW_30L.txt",
    "551033bbd03dc977788f211898d04825860edbea4e8346c5f9c07fd00dd2ad47"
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
doc(1452,1453)
ck('after',h(Path(__file__).read_bytes()),sys.argv[1])
