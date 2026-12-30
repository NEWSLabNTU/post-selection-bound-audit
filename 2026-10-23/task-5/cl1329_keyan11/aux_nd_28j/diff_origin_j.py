from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[1]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
from difflib import unified_diff
a=read(D/'origin_j.py','ba8d7acc00961efe594236550bd59a9571fe42b5f239d86cd6bc5ad6c2a522e1')
b=read(D/'origin_j_e1.py','5080b32be4635c732ee5de74c404ba9aebf0d9434d2b1b415a98d8d811a9881c')
print('\n'.join(unified_diff(a,b,'origin_j.py','origin_j_e1.py',lineterm='')))
ck('compare code unchanged',a[a.index("def doc(i):"):]==b[b.index("def doc(i):"):],True)
print('RESULT: PASS')
