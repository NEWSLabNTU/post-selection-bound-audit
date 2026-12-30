"""30J / 2, PC-only validation of the dispatch and the named software handover."""
from pathlib import Path
from hashlib import sha256
import sys
PINS = {
  "1330": [
    "cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md",
    "8ca2fd08a3466cd1346d7939754836e6d4f93ab0b8572b4205167e2c62fda3c5"
  ],
  "1331": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt",
    "3ca9ecdf04313c5d1b8e01d4521c10fd53ae6b88f9715fff0f445a39bad51bec"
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

if __name__=='__main__':
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
    doc(1330,1331)
    ck('script',h(Path(__file__).read_bytes()),sys.argv[1])
