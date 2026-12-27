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
f=root/'cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_WOMD_241_INSTALL_20261226_r2.md'
c=f.with_name('CLAIMS_'+f.stem+'.txt')
ck(c,c.is_file(),True)
raw=c.read_bytes()
ck('claims',sha(raw),'88dff62479257c19042ceff547ec745d4ecf4185db36a1627f6688c4986f4c1e')
l=raw.decode('utf-8-sig').splitlines()
ck('last',l[-1],'RESULT: PASS')
ck('filled',[s for s in l if s.startswith('draft sha256 after fill: ')],['draft sha256 after fill: 0461f6c74a61c4f907029eec39bf87d0ce6024c5254d50ac8e48d744ed845b55'])
b=f.read_bytes()
ck(f,sha(b),'0461f6c74a61c4f907029eec39bf87d0ce6024c5254d50ac8e48d744ed845b55')
for n,line in enumerate(b.decode('utf-8-sig').splitlines(),1):say(n,line)
ck('after',sha(src.read_bytes()),sys.argv[1])
