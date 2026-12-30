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
ck('own thread',os.environ.get('CODEX_THREAD_ID'),sid)
c=root/'cl1311_keyan10'
for name,h in [('CLAIMS_REQUEST_139_CL1311.txt','56196e83b018293be4a9e4fe8db412ed36bd4e577de4642bfaabeedb9d6cd580'),('REQUEST_139_CL1311.md','31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994'),('OWNER_139_CL1311.txt','102b2e2d7b88b521983c347d86fdc05e9ffbadfca384f126f1b8b23b7448acae')]:
    f=c/name
    if not f.is_file():
        say('historical admin reference observed unavailable expected if relied upon',f)
        break
    b=f.read_bytes()
    ck(str(f),sha(b),h)
    v=b.decode('utf-8-sig').splitlines()
    if name.startswith('CLAIMS_'):
        ck('historical last',v[-1],'RESULT: PASS')
        ck('binding',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],['31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994'])
    else:
        for n,l in enumerate(v,1):
            if l.startswith(chr(96)*3+'claims'):break
            if re.search(r'139|授权|同意|时段|权限|批准|结束|回收|撤回|服务器|ssh|nvidia|原岗|原口|GPU|磁盘|only|scope|host|grant',l,re.I):
                say(name,n,l[:520])
say('historical administrative calls lookup, expected original transport, no new execution or server output')
for i,b in snapshot():
    if i>25770:break
    if not (21084<i<21198 or 25575<i<25770):continue
    if b'"response_item"' not in b[:140]:continue
    p=json.loads(b)['payload']
    if p.get('type') in ('custom_tool_call','function_call'):
        v=p.get('input',p.get('arguments',''))
        if not isinstance(v,str):continue
        say('PC tool',i,v.split('\n')[0][:240])
    elif p.get('role')=='assistant':
        for a in p.get('content',[]):
            v=a.get('text','')
            if '139' in v or '原口' in v or '交还' in v or '归还' in v or '短槽' in v:
                say('admin statement',i,v[:220])
ck('script after',sha(src.read_bytes()),sys.argv[1])
