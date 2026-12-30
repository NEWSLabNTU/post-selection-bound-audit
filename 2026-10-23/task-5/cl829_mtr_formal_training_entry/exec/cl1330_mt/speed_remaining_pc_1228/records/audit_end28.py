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
rr=refs('RESOLVE_PLAN_TEXT_MTR_CUSTODY_PC_20261228')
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
with (rec/'session_end28.jsonl').open('x',encoding='utf8') as log:
    for i,b in snapshot():
        if i<34344:continue
        last=i
        if b'"response_item"' not in b[:132]:continue
        p=json.loads(b)['payload']
        if p.get('type') in ('function_call_output','custom_tool_call_output'):
            s=p.get('output','')
            if type(s)==str and ('2a6e54' in s[:220] or '320888' in s[:220] or '8ea437' in s[:220]):
                say('CALL RESULT ID',i,s[:95])
                with (rec/('session_return_'+str(i)+'.txt')).open('x',encoding='utf8') as h:h.write(s)
            continue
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

with (rec/'premises_end28.tsv').open('x',encoding='utf8') as ts:
    role('前提1-5',str(session)+' L34344-'+str(last))
    for order_name in ['RESOLVE_PLAN_TEXT_MTR_CUSTODY_PC_20261228','DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228']:
        for f in [tc/(order_name+'.md'),tc/('CLAIMS_'+order_name+'.txt')]:role('前提1,2,3,4',f)
    for k,(f,_) in rr.items():role('前提1 '+k,f)
    for k,(f,_) in r.items():role('前提1,2,4 '+k if k not in ('C2705','C2706','C2711','C2712') else '背景 '+k,f)
    for k in 'C560 C332 C331 C350 C28 C337 C630 C640 C505 C706 C808 C820 C721 C617 C680 C690 C691'.split():
        if k in p:role('前提2,4 '+k,p[k][0])
    role('前提2,4 C216',root/'cl1329_keyan11/b2_1226/pc_fallback_folds_1226/fallback.py')
    role('工具',mt/'pc_status_1228/records/premises28.tsv')
    for name in ['CLAIMS_PLAN_REMAINING_28.txt','PLAN_REMAINING_28.md']:
        for l in (home/name).read_text(encoding='utf-8-sig').splitlines():
            if re.fullmatch(r'C\d+ \| sha \| T5\\.* \| [0-9a-f]{64}',l):
                k,o,f,h=l.split(' | ')
                role('前提1,2,3 '+k,root/f[3:])
    for f in sorted(home.rglob('*')):
        if not f.is_file():continue
        name=f.name
        item='工具'
        if name.endswith(('.diff','.md')) or name.startswith('CLAIMS_'):item='前提1,2'
        if name in ['verify_remaining28.py','verify_remaining28.txt','package28.txt','evidence28.tsv','build28.json','changes28.diff']:item='前提2,3,4'
        if name.startswith(('first_editor','confirm_','editor_','receive_text','initial28','WHY_','diag_editor','raw_chunks','write_exact','plan28','assemble_text','EDITOR_REASON')):item='前提1'
        if name.startswith(('calls28','scan28','session_end','session_return','premises','audit_end')):item='前提5'
        if name.endswith(('_worker.json','_rpc.bin')) or any(z in f.parts for z in ('lab_files','lab_custody','counterexample')) or name=='issuer.json':item='前提3 合成'
        if f.parent==home and (name.endswith('.py') or name.endswith('.request')):item='前提2,4'
        role(item,f)
    for name in ['paper.py','contract_fields.py','source0.py','step0_custody.py']:role('背景',old/'records'/name)
    for name in ['research-core','research-analysis']:role('工具',Path.home()/'.codex/skills'/name/'SKILL.md')
    for name in ['cl958_reviewer_tools_v6/r3/gate_all.py','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/README_v6.md','cl836_reviewer_superseded_check/superseded_check.py']:role('工具',root/name)
    role('背景','No remote command/SSH observation. PC mock workers consumed synthetic files only. The initial missing plan28.txt and editor outputs have directory evidence in editor_raw28.txt. No assertion on unavailable real objects.')
    role('工具','This supplements premises28.tsv. V8 stores command helpers in the current session. Python tools run from T5 with -IB -X utf8 SCRIPT SCRIPT_SHA, document28.py additionally takes the new document stem and draft SHA. For nested process argv see verify_remaining28.py and document28.py. Gate internal dependencies not recursively scanned.')
say('premises',sha((rec/'premises_end28.tsv').read_bytes()))
say('calls',sha((rec/'session_end28.jsonl').read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
