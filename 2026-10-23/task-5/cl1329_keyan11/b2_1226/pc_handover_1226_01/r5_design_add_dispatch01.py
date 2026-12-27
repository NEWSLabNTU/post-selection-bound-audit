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
doc=pair(*["cl_mainline_coord_resume_20261226/takeover/DISPATCH_PREP_AND_GATE_20261226.md","c59594390dea5f1ad469189b7c208c3962187fcf9f6963acf5376fe68a45939f","bf53ddc34c5ecf4242adc157b5cad26ccfd36e47606e04957397586f795da6d5"])
own=False
for i,line in enumerate(doc,1):
    if line.startswith("## "): own='科研（11）' in line
    if line.startswith(chr(96)*3):own=False
    if i<10 or line.startswith("## ") or own or '科研（11）' in line or line.startswith(('C04 ','C05 ')):
        print(i,line)
