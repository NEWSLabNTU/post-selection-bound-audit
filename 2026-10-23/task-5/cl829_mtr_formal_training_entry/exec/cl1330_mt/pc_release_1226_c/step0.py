from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
D=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_PC_RELEASE_20261226_r3.md'
A=root/'cl_mainline_owner_mtr_womd_20261226/OWNER_RULING_MTR_WOMD_20261226_1421.md'
T=mt/'first_read_two_kept'
R=mt/'first_read_pre06/RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json'
Dpin='95a05fb3fdc1a9cf1107b779fafd94042b7f598f9387923d1e334609da1bb8c3'
Apin='c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3'
Rpin='73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9'
for f,p,q in [(D,Dpin,'460a250c0f94bddc3c4943bc214963bdf2d39b2a6c415207e15febc21892112b'),(A,Apin,'c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a')]:
 c=f.with_name('CLAIMS_'+f.stem+'.txt')
 ck(c,c.is_file(),True)
 raw=c.read_bytes()
 ck('claims',sha(raw),q)
 l=raw.decode('utf-8-sig').splitlines()
 ck('end',l[-1],'RESULT: PASS')
 ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+p])
 b=f.read_bytes()
 ck(f,sha(b),p)
 for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
