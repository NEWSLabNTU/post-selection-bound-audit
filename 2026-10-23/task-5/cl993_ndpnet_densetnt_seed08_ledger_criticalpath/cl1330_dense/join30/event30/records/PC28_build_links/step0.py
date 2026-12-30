from pathlib import Path
import hashlib,sys
t=Path("cl_mainline_coord_resume_20261226/takeover")
d=Path(__file__).resolve().parent
base=Path(__file__).stem
o=(d/'records'/(base+'.txt')).open('x',encoding='utf8')
def ck(k,a,b):
    print(k,'observed=',a,'expected=',b,file=o,flush=True)
    if a!=b: raise SystemExit(2)
def src(path,h):
    data=path.read_bytes()
    ck(path.name,hashlib.sha256(data).hexdigest(),h)
    return data.decode('utf-8-sig')
name='BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228'
expected='71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4'
r=src(t/('CLAIMS_'+name+'.txt'),'786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032')
ck('terminal',r.strip().splitlines()[-1],'RESULT: PASS')
ck('original digest in receipt',expected in r.lower(),True)
paper=src(t/(name+'.md'),expected)
print('administrative dispatch and receipt paired')