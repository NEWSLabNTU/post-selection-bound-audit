from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='ORDER_CARD27_139_20261227_r2'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
def now():return datetime.now(timezone(timedelta(hours=8))).isoformat()
say('PC',now())
dc=tc/(d+'.md')
cc=tc/('CLAIMS_'+d+'.txt')
pin='169523fdc0c6dd7839ee4a8abf1f161b92838ae15a509f028c945e61e759a155'
ck(str(cc),cc.is_file(),True)
cb=cc.read_bytes()
ck('receipt SHA256',sha(cb),'43129dc092aaed2ff2236bacb426212b6908d0ea0e20c357786895898a985a0d')
cv=cb.decode('utf-8-sig').splitlines()
ck('last',cv[-1],'RESULT: PASS')
ck('draft bound',[x.split()[-1] for x in cv if x.lower().startswith('draft sha256 after fill:')],[pin])
ck(str(dc),dc.is_file(),True)
db=dc.read_bytes()
ck('dispatch SHA256',sha(db),pin)
dv=db.decode('utf-8-sig').splitlines()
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
ck('current operator',os.environ.get('CODEX_THREAD_ID'),sid)
paths={};blobs={}
for row in dv:
    if not row.startswith('C') or ' | ' not in row:continue
    k,op,p,h=row.split(' | ')
    path=root/p[3:]
    ck('receipt row '+k,[l for l in cv if l.startswith(k+' ')],[f'{k} {op} {path} expected {h} | observed {h} | MATCH'])
    ck('regular named input '+k,path.is_file(),True)
    paths[k]=path
    blobs[k]=path.read_bytes()
    ck('bound '+k,sha(blobs[k]),h)
ck('binding count',len(paths),int(next(x for x in cv if x.startswith('claims: ')).split()[1]))
def lines(k):return blobs[k].decode('utf-8-sig').splitlines()
for doc,proof in [('C2011','C2012'),('C2124','C2125')]:
    ck(proof+' last',lines(proof)[-1],'RESULT: PASS')
    ck(proof+' bound',[x.split()[-1] for x in lines(proof) if x.lower().startswith('draft sha256 after fill:')],[sha(blobs[doc])])
ck('coordinator audit',lines('C2123')[-1],'RESULT: PASS')
who=json.loads(blobs['C2002'])
ck('original userMessage',who['userMessage'],'01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc')
item=json.loads(who['raw'].splitlines()[1])[0]
say('question 1 only',item['question'])
ck('scope','原岗只读核对卡和磁盘余量' in item['question'],True)
ck('consent',item['answer'],'同意，代转这次只读清点')
ck('coordinator','工程、排期、资源和验收你代批' in lines('C13')[3],True)
ck('prior role',[json.loads(o['sent'][0]['text'])['threadId'] for o in json.loads(blobs['C2013']) if o['role']=='mt241'],[sid])
for k,a,b in [('C2011',12,12),('C2124',9,17),('C2129',1,4),('C2121',16,26)]:
    for n,s in enumerate(lines(k)[a-1:b],a):say(k,n,s)
ck('original constant absent in deliver','{base}' not in '\n'.join(lines('C2121')[15:26]),True)
ck('request on original draft',[x for x in lines('C2130') if x.startswith(('C2120 |','C2121 |'))],[x for x in dv if x.startswith(('C2120 |','C2121 |'))])
ck('original transport',paths['C2121'],root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/contact08.py')
ck('request',paths['C2120'],home/'CARD27_139_RO.txt')
ck('request bytes',len(blobs['C2120']),757)
ck('request first command',lines('C2120')[0],'nvidia-smi -i 0 --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader,nounits || exit 11')
for s in lines('C27'):
    name,h=s.split()
    if name in ('research-core','research-analysis'):ck(name,sha((Path.home()/'.codex/skills'/name/'SKILL.md').read_bytes()),h)
slot=[];inbox=[];usernotes=[];counter=0;calls={};done=set()
for i,b in snapshot():
    if i<=34118:continue
    counter=i
    if b'"response_item"' not in b[:135]:continue
    p=json.loads(b)['payload'];kind=p.get('type')
    if kind=='function_call_output' and p.get('name')=='send_message_to_thread':
        text=p.get('output','');inbox.append(i)
        if isinstance(text,str) and d in text and pin in text and '01a278fd-4f4d-72d1-9018-7cd1f5bd5826' in text and '139 原岗本次独立唯一时段' in text:slot.append(i)
    elif kind=='message' and p.get('role')=='user':
        for a in p.get('content',[]):
            if any(z in a.get('text','') for z in ('撤回','139','CARD27','暂停','中止')):usernotes.append(i)
    elif kind in ('custom_tool_call','function_call'):
        calls[p.get('call_id')]=i
    elif kind in ('custom_tool_call_output','function_call_output'):done.add(p.get('call_id'))
say('assignment and withdrawal window after PC snapshot',34119,counter,'own incoming indices',inbox,'matching',slot)
ck('one active new slot',len(slot),1)
ck('no conflicting inbound assignment',inbox,slot)
ck('withdrawal / overlapping direct user notices',usernotes,[])
say('outstanding PC call rows including this verification',[i for k,i in calls.items() if k not in done],'expected current local precheck only')
tag='card27_139_ro_1227'
for ext in ('cmd','input.sha256','out','err','status'):
    target=paths['C2121'].parent/(tag+'.'+ext)
    ck(str(target)+' in use',os.path.lexists(target),False)
say('PC before close',now())
ck('after',sha(src.read_bytes()),sys.argv[1])
