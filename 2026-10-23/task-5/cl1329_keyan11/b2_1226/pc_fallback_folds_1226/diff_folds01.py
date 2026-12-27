from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.relative_to(T)),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c,suffix=''):
    r=read(p.with_name('CLAIMS_'+p.stem+suffix+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
doc=pair(A/'CORRECTION_AND_PREP_FALLBACK_SUPP02_20261226.md','ab006ab2d41b2d41e5c3b29b81d3b09c419dd610d3c138484dece24dd44f7901','179f3ddfa779b68413f72c5a8b96b0b5dfa1bdd3026b288a0f74ddfd5fbebf75')
pins={k:(T/p[3:],h) for k,_,p,h in (s.split(' | ') for s in doc if ' | sha | ' in s)}
import difflib
old,h0=pins['C151']
new,h1=D/'fallback.py','409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046'
def raw(p,h):
    b=p.read_bytes()
    ck(str(p.relative_to(T)),hashlib.sha256(b).hexdigest(),h)
    return b
for k in ('C44','C152'):raw(*pins[k])
x=raw(old,h0)
y=raw(new,h1)
lines=difflib.diff_bytes(difflib.unified_diff,x.splitlines(keepends=True),y.splitlines(keepends=True),
                          b'a/fallback.py',b'b/fallback.py')
diff=b''.join(lines)
p=D/'records'/'fallback_folds01.diff'
with p.open('xb') as of:
    of.write(diff)
ck('diff readback',hashlib.sha256(p.read_bytes()).hexdigest(),hashlib.sha256(diff).hexdigest())
print(diff.decode('utf8'))
for k in ('C44','C152'):raw(*pins[k])
raw(old,h0)
raw(new,h1)
print('Source diff only. No import or execution of the candidate.')
