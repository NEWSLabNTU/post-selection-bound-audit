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
doc='DISPATCH_FOUR_RECEIPT_TRACE_PC_20261228'
expected='5f517bcc6a82ad77e52d6ab9c0d04408f57a99809a9b914b08d306c9bf862dde'
r=src(t/('CLAIMS_'+doc+'.txt'),'14b71ff6034eaa4a335418e352e0c51c7f9e48fa5a177d147f7dd16291beba1f')
ck('terminal',r.strip().splitlines()[-1],'RESULT: PASS')
ck('original digest in receipt',expected in r.lower(),True)
src(t/(doc+'.md'),expected)
print('claims and source matched')
