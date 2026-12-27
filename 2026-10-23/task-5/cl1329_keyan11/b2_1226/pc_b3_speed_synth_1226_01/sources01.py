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
pins={}
for line in doc:
    a=line.split(' | ')
    if len(a)==4 and a[1]=='sha':
        pins[a[0]]=(T/a[2][3:],a[3])
def verify(k): return read(*pins[k])
for key,rc in [('C01','C21'),('C02','C22'),('C09','C10'),('C11','C12')]:
    p,h=pins[key]
    check(key+' name',pins[rc][0].name,'CLAIMS_'+p.stem+('_2' if rc=='C22' else '')+'.txt')
    r=verify(rc)
    check(rc+' last',r[-1],'RESULT: PASS')
    check(rc+' body',r[1],'draft sha256 after fill: '+h)
    a=verify(key)
    if key in ('C01','C02','C11'):
        for i,l in enumerate(a,1):
            if l.startswith(chr(96)*3+'claims'): break
            if l: print(key,i,l)
for k in ('C03','C07','C08','C13','C19','C20','C41'):verify(k)
for p,h in [["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"]]:read(T/p,h)
print("Scope: dispatch pair, 15 selected original paper/admin/source bindings, 2 text tools. No C27; no data, no old job execution.")
