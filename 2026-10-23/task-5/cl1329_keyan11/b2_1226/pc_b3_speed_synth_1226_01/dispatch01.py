from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
def check(label,got,want):
    print(label,'observed',got,'expected',want,flush=True)
    if got!=want: raise SystemExit(1)
def read(p,h):
    check('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    check(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(rel,h,hc):
    p=T/rel
    c=read(p.with_name('CLAIMS_'+p.stem+'.txt'),hc)
    check('last line',c[-1],'RESULT: PASS')
    check('signed body',c[1],'draft sha256 after fill: '+h)
    return read(p,h)

doc=pair(*["cl_mainline_coord_resume_20261226/takeover/DISPATCH_B3_SPEED_SYNTH_20261226.md","2b5d1babe4d54ac4a6f8eee20c8a644863b4e84062f37c6dbd5bd29ac9ac98b3","3cef781b71e04c55f3750313ee4dc0657935be4089ef34e04a3c09017995935e"])
for n,line in enumerate(doc,1): print(n,line)
