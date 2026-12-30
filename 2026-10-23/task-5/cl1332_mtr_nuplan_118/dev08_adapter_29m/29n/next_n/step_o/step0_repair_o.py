"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C8470": [
  "cl_mainline_coord_resume_20261226/takeover/P12_PREP_ENGINEERING_REPAIR_29O.md",
  "59cbb7ea4c65c32dbeb72277a67927c1eab0f8d1196f8322c00c008ff3438665"
 ],
 "C8471": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_PREP_ENGINEERING_REPAIR_29O.txt",
  "35985075954287258c30e75e9d3aafb0d2feb3d8dd510ab2ec0f79d59130a6e0"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/step0_repair_o.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    me()
    for i,t in enumerate(pair('C8470','C8471'),1):log(i,t)
    me()
    log('RESULT: PASS')
