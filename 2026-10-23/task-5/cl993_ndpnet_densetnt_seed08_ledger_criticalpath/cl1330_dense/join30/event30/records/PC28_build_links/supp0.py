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
name='OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228'
expected='31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd'
r=src(t/('CLAIMS_'+name+'.txt'),'1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4')
ck('terminal',r.strip().splitlines()[-1],'RESULT: PASS')
ck('original digest in receipt',expected in r.lower(),True)
paper=src(t/(name+'.md'),expected)
print("paired")