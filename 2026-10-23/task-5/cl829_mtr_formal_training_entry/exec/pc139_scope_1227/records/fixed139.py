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
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
def snapshot():
    if not session.is_file():
        say('session source observed unavailable expected own record for evidence',session)
        return
    with session.open('rb') as h:
        lim=h.seek(0,2);h.seek(0)
        say('own record',session, 'snapshot bytes',lim)
        for i,b in enumerate(h,1):
            if h.tell()>lim or not b.endswith(b'\n'):break
            yield i,b
from datetime import datetime,timezone,timedelta
import ast
say('PC time',datetime.now(timezone(timedelta(hours=8))).isoformat())
ck('operator',os.environ.get('CODEX_THREAD_ID'),sid)
ck('source order',sha((tc/(d+'.md')).read_bytes()),'7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2')
w=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod'
code=(w/'contact08.py').read_bytes()
ck('unchanged original administrative transport',sha(code),'7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33')
p=home/'CARD27_139_RO.txt';b=p.read_bytes()
ck('sealed PC draft bytes only',sha(b),'c1fbfbab44bc722f83e1ad925e03d7068ad7311620d6e67f682b7294b3ba22aa')
s=b.decode('ascii')
ck('exact UTF8 transfer',s.encode('utf-8')==b,True)
ck('no CR or NUL',any(c in b for c in (b'\r',b'\0')),False)
lines=s.splitlines()
ck('GPU0, name, memory use MiB and GPU activity only',lines[0],'nvidia-smi -i 0 --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader,nounits || exit 11')
ck('original route checks',lines[1],'''test "$(id -un)" = thsxw && test "$(hostname)" = newslab-server139 || exit 12''')
ck('isolated inline read-only body delimiters',[lines[2],lines[-1]],["/usr/bin/python3 -IBS -c '","'"])
tree=ast.parse('\n'.join(lines[3:-1]))
ck('only imports os',[n.names[0].name for n in ast.walk(tree) if isinstance(n,ast.Import)],['os'])
ck('query sites',list(ast.literal_eval(tree.body[1].iter)),['/home/thsxw','/mnt/wd/thsxw','/var/tmp'])
ck('local syntax tree call names',sorted(ast.unparse(n.func) for n in ast.walk(tree) if isinstance(n,ast.Call)),sorted(['os.open','os.open','os.close','os.close','os.fstatvfs','print','min','SystemExit','path[1:].split']))
ck('only space counters printed',[ast.unparse(n) for n in ast.walk(tree) if isinstance(n,ast.Call) and ast.unparse(n.func)=='print'],['print(st.f_bavail * st.f_frsize, st.f_favail)'])
ck('component walk','os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd' in s,True)
say('PC non-reserving name lookup exact paths only, no directory or remote listing. Proposed, no allocation.')
for ext in ['cmd','input.sha256','out','err','status']:
    dest=w/('card27_139_ro_1227.'+ext)
    say('path query os.path.lexists',dest,'observed',os.path.lexists(dest),'required before eventual slot',False)
say('initial readback only, remote semantics and account availability unobserved. bytes',len(b))
ck('script after',sha(src.read_bytes()),sys.argv[1])
