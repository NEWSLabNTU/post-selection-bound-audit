from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='PREP_CARDS_AND_NONLABEL_ID_20261227'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
c=tc/('CLAIMS_'+d+'.txt')
expected='7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2'
ck(str(c),c.is_file(),True)
b=c.read_bytes()
ck('receipt sha',sha(b),'c89042ac9512b7c9407f5df5a87dfe757e8ae288805c039f14f0f69a96810e22')
v=b.decode('utf-8-sig').splitlines()
ck('last',v[-1],'RESULT: PASS')
ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[expected])
f=tc/(d+'.md')
ck(str(f),f.is_file(),True)
a=f.read_bytes()
ck('dispatch sha',sha(a),expected)
for n,line in enumerate(a.decode('utf-8-sig').splitlines(),1):say(n,line)
say('own session',os.environ.get('CODEX_THREAD_ID'))
ck('script after',sha(src.read_bytes()),sys.argv[1])
