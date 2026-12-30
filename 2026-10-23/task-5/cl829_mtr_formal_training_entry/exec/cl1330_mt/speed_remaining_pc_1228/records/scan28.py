from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)
def refs(k):
    v=(tc/(k+'.md')).read_text(encoding='utf-8-sig').splitlines()
    return {x.split(' | ')[0]:(root/x.split(' | ')[2][3:],x.split(' | ')[3]) for x in v if x.startswith('C') and ' | sha | T5' in x}
def admin(r,k):
    f,h=r[k];b=f.read_bytes();ck(k+' '+f.name,sha(b),h)
    return b.decode('utf-8-sig').splitlines()
def excerpts(tag,v,rx):
    say('ADMIN',tag)
    for i,l in enumerate(v,1):
        if l.startswith(chr(96)*3+'claims') or l.startswith(chr(96)*3+'access'):break
        if l and re.search(rx,l) and not re.search('private|sealed|^python |受限目录|^SUPERSEDED',l,re.I):say(tag,i,clean(l)[:670])
def clean(s):
    s=re.sub(r'(?i)[a-z0-9]{30,}', '[pin]',s)
    s=re.sub(r'(?i)(?:[a-z]:|T5)?[/\\][^ ，。；\]\)）\n]*?(?:private|restricted|sealed|custody_27|handoff02)[^ ，。；\]\)）\n]*','[protected]',s)
    s=re.sub(r'(?<!\w)[+-]?\d+\.\d+(?:[eE][-+]?\d+)?','[fraction]',s)
    return s
r=refs('DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228')
old=mt/'speed_custody_pc_1227'
p=refs('DISPATCH_MTR_SPEED_CUSTODIAN_20261227')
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

events=[];last=0;hits=[]
rx=r'(?i)(?<![\w-])(?:remove-item|move-item|clear-content|set-content|out-file|rmdir|del|rm|unlink|rmtree|mv|rd|kill|stop-process|start-process|ssh|scp|rsync|sudo|send_message_to_thread|git\s+(?:clean|reset|push)|write_text|write_bytes)(?![\w-])|(?<![=<>])>{1,2}\s*(?:[A-Za-z]:|[./]|["\x27$])'
with (rec/'calls28.jsonl').open('x',encoding='utf8') as log:
    for i,b in snapshot():
        if i<34344:continue
        last=i
        if b'"response_item"' not in b[:132]:continue
        p=json.loads(b)['payload']
        if p.get('type') not in ('custom_tool_call','function_call'):continue
        name=p.get('name','')
        s=p.get('input',p.get('arguments',''))
        if type(s)!=str:s=json.dumps(s,ensure_ascii=False)
        log.write(json.dumps([i,name,s],ensure_ascii=False)+'\n')
        events.append(i)
        matched=sorted(set(re.findall(rx,s)))
        if matched:hits.append((i,matched))
        say('COMMAND',i,name,'lexical',matched)
say('COVER own Codex response_item tool inputs from L34344 to',last,'calls',len(events),'hits',hits)
say('UNCOVERED: text match only, no expansion of shell variables, V8 stored helpers, gate internals, program I/O or operations after snapshot. Calls retained verbatim locally; supplement via premises.')
def role(n,f):print(n,str(f),sep='\t',file=ts)

with (rec/'premises28.tsv').open('x',encoding='utf8') as ts:
    role('前提1,2,3,4',str(session)+' L34344-'+str(last)+' local calls and incoming instructions')
    n='DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228'
    for name in (n+'.md','CLAIMS_'+n+'.txt'):role('前提1-4',tc/name)
    for k,(f,h) in r.items():
        item=int(k[1:])
        use='前提1,4' if item==2701 or item in (2703,2707,2709,2723,2724) else '前提1,2' if item>=2722 else '背景'
        role(use+' '+k,f)
    for k in 'C560 C332 C331 C350 C28 C337 C630 C640 C505 C706 C808 C820 C721 C617 C680 C690 C691'.split():
        if k in p:role('前提2,4 '+k,p[k][0])
    role('前提2,4 C216',root/'cl1329_keyan11/b2_1226/pc_fallback_folds_1226/fallback.py')
    for name in ['paper.py','contract_fields.py','source0.py','step0_custody.py']:role('背景',old/'records'/name)
    for name in ['research-core','research-analysis']:role('工具',Path.home()/'.codex/skills'/name/'SKILL.md')
    for name in ['cl958_reviewer_tools_v6/r3/gate_all.py','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/README_v6.md','cl836_reviewer_superseded_check/superseded_check.py']:role('工具',root/name)
    for name in ['receive_add28.py','receive_add28.txt','scan_status28.txt','premises28.tsv','calls28.jsonl']:role('前提1' if name=='receive_add28.txt' else '工具',mt/'pc_status_1228/records'/name)
    role('背景','PC administrative inventory shares initial interval: pc_status_1228/records/premises28.tsv')
    props={'initial28.txt':'前提1','coverage28.txt':'前提1,4','editor_raw28.txt':'前提3','raw_chunks28.txt':'前提3','diag_editor28.txt':'前提3','first_editor_output28.json':'前提3','editor_evidence28.txt':'前提3','plan28.py':'前提3','editor_evidence28.py':'前提3','EDITOR_REASON_28.txt':'前提3','compose28.txt':'前提2','WHY_REMAINING_28.txt':'前提2','changes28.diff':'前提2','build28.json':'前提2','verify_remaining28.py':'前提2,3','worker28.py':'前提2','lab28.py':'前提2','exit27.py':'前提2'}
    for where in (rec,home):
        for f in sorted(where.iterdir()):
            if f.is_file():role(props.get(f.name,'工具' if where==rec else '前提2'),f)
    role('背景','No station calls, SSH records or live observation this round. In-editor absent files listed by editor_raw28.txt, two single-level directory listings.')
    role('背景','The stored V8 helpers create fresh files, obtain script SHA and run in the records directory context via T5. V8 text and executed shell fragments retained in calls28.jsonl. Later paper and its receipt supplement this cutoff.')
say('premises',sha((rec/'premises28.tsv').read_bytes()))
say('calls',sha((rec/'calls28.jsonl').read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
