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
import types,contextlib
ck('preflight',sha((rec/'r2_pre139.txt').read_bytes()),'5536efba04e59dd345f965f9946c0c6313a847d26bd17c1e9245860441502f50')
ck('operator',os.environ.get('CODEX_THREAD_ID'),'01a2747b-2e5c-7e52-aacc-9b289c34a491')
ck('isolated and no cache',[sys.flags.isolated,sys.flags.dont_write_bytecode],[1,1])
f=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/contact08.py'
b=f.read_bytes()
req=(home/'CARD27_139_RO.txt').read_bytes()
ck('C2121',sha(b),'7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33')
ck('C2120',sha(req),'c1fbfbab44bc722f83e1ad925e03d7068ad7311620d6e67f682b7294b3ba22aa')
ck('UTF8 length',len(req.decode('utf-8').encode('utf-8')),757)
m=types.ModuleType('contact08');m.__file__=str(f)
exec(compile(b,m.__file__,'exec'),m.__dict__)
tag='card27_139_ro_1227'
for ext in ('cmd','input.sha256','out','err','status'):
    p=f.parent/(tag+'.'+ext)
    ck(str(p)+' in use',os.path.lexists(p),False)
try:
    with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
        m.deliver(tag,req.decode('utf-8'),b'')
finally:
    out.flush()
    st=f.parent/(tag+'.status')
    if st.is_file():say('original status',st.read_text(encoding='utf-8'))
    ck('script after',sha(src.read_bytes()),sys.argv[1])
