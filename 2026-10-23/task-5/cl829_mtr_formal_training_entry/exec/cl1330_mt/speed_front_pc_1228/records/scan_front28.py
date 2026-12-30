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
r=refs('DISPATCH_MTR_SPEED_FRONT_PC_20261228')
p=refs('DISPATCH_MTR_SPEED_CUSTODIAN_20261227')
prev=mt/'speed_remaining_pc_1228'
rport={'C1013':(mt/'main_held_pc_1227/receive_after_timeout.py','e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89'),'C920':(root/'cl131_post_seed2_tools/phase_b/ssh_log.py','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')}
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
        if i<35080:continue
        last=i
        if b'"response_item"' not in b[:132]:continue
        payload=json.loads(b)['payload']
        if payload.get('type') not in ('custom_tool_call','function_call'):continue
        name=payload.get('name','')
        s=payload.get('input',payload.get('arguments',''))
        if type(s)!=str:s=json.dumps(s,ensure_ascii=False)
        log.write(json.dumps([i,name,s],ensure_ascii=False)+'\n')
        events.append(i)
        matched=sorted(set(re.findall(rx,s)))
        if matched:hits.append((i,matched))
        say('COMMAND',i,name,'lexical',matched)
say('COVER own Codex response_item tool inputs from L35080 to',last,'calls',len(events),'hits',hits)
say('UNCOVERED: text match only, no expansion of shell variables, V8 stored helpers, gate internals, program I/O or operations after snapshot. Calls retained verbatim locally; supplement via premises.')
def role(n,f):print(n,str(f),sep='\t',file=ts)

say('Gate dependency lookup belongs to the attested gate, not a sibling read by this assignment.')
say('No SSH record or remote state is an input of this status. No protected file used.')
with (rec/'premises28.tsv').open('x',encoding='utf8') as ts:
    role('分类与陈述编号','路径')
    role('工具　Codex 会话',session)
    role('前提1',tc/'DISPATCH_MTR_SPEED_FRONT_PC_20261228.md')
    role('前提1',tc/'CLAIMS_DISPATCH_MTR_SPEED_FRONT_PC_20261228.txt')
    for k,(f,h) in r.items():
        role({'C2890':'前提2','C2891':'前提2','C2892':'前提2','C2893':'前提2','C2895':'前提1、2',
              'C2896':'前提2','C2884':'前提1、2、4','C2703':'前提1、4','C2868':'前提4',
              'C2701':'前提1、2、4','C2750':'前提1、4','C1800':'前提1、3'}.get(k,'前提1　原单绑定')+' '+k,f)
    for k in ['C332','C1211','C331','C401','C690','C691','C630','C640','C505']:
        role(('前提1、2、3 ' if k in ('C332','C1211') else '背景　已核软件 ')+k,p[k][0])
    for k,(f,h) in rport.items():role('前提2、3　原口仅静读 '+k,f)
    for ext in ['.py','.txt']:
        role('工具' if ext=='.py' else '前提1',mt/'pc_status_1228/records'/('receive_front28'+ext))
    role('工具',root/'cl958_reviewer_tools_v6/r3/gate_all.py')
    for f in [home/'front28.py',home/'PLAN_FRONT_28.md',*sorted(rec.iterdir())]:
        tag='工具'
        if f.name in ('front28.py','fixture28.py','check_front28.py','emitter28.py'):tag='前提2、3　未执行'
        if f.name in ('front0.txt','scope_front28.txt'):tag='前提1、2'
        if f.name in ('PLAN_FRONT_28.md','document28_PLAN_FRONT_28.txt','refusal_front28.txt'):tag='前提3　拒件'
        if f.name in ('premises28.tsv','calls28.jsonl','scan_front28.txt'):tag='前提4　扫描'
        role(tag,f)
    role('背景　此前计划格式',prev/'PLAN_REMAINING_28.md')
    role('工具　Python',sys.executable)
    role('背景　预期未产出见首拒目录记录',home/'CLAIMS_PLAN_FRONT_28.txt')
    role('背景　未开跑',rec/'check_front28.txt')
    role('背景　未开跑',rec/'isolated28')
    role('工具　截点后制作本次停报',home/'STOP_FRONT_DOC_28.md')
    role('工具　截点后停报文证日志',rec/'document28_STOP_FRONT_DOC_28.txt')
    role('工具　截点后停报凭据',home/'CLAIMS_STOP_FRONT_DOC_28.txt')
for f in [rec/'calls28.jsonl',rec/'premises28.tsv',rec/'document28_PLAN_FRONT_28.txt']:
    say('raw',f.name,sha(f.read_bytes()))
ck('after',sha(src.read_bytes()),sys.argv[1])
