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
items=["DISPATCH_MTR_SAME_SCOPE_R2_20261227","DISPATCH_SC_GIVEWAY_241_PC_20261227_r3","DISPATCH_MTR_SCG_RESUME_ONCE_20261227","DISPATCH_MTR_SPEED_CUSTODIAN_20261227","PREP_SPEED_SOURCE_PC_20261227_r2","SUPP_SPEED_SEGMENTS_PC_20261227","RECEIPT_JOINT_AND_POSTJOINT_PC_20261227","RECEIPT_MTR_WOMD_DONOR_SUPP02_20261226","MTR_SPEED_ROUTE_PC_20261227"]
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
    role('前提1-3',str(session)+' L28619/30948/31472/32046/32740/33837, L34344-'+str(last))
    for i,name in enumerate([*items,d,'DISPATCH_SPEED_REMAINING_CUSTODY_PC_20261228']):
        who='前提1' if i in (0,1,2,6,7) else '前提2-3'
        for p in (tc/(name+'.md'),tc/('CLAIMS_'+name+'.txt')):role(who,p)
    for f,h in refs(d).values():role('背景',f)
    for o,codes in [(refs(items[0]),'C1226 C1228'),(refs(items[1]),'C1500 C1516'),(refs(items[3]),'C560 C28 C337 C617 C680 C1200 C721 C820')]:
        for k in codes.split():role('前提1' if k in ('C1226','C1228','C1500','C1516') else '前提2-3',o[k][0])
    for k in ['C1502','C1503']:
        source=refs(items[1])
        role('前提1',source[k][0]);excerpts(k,admin(source,k),'校准菜单|原生菜单|上界|十修正')
    for k in r:
        role('前提1' if k in ('C2703','C2704') else '前提2-3' if k in ['C2701','C2707','C2709','C2723'] else '背景',r[k][0])
    for p in ['sc_one_visit_pc_1227/records/HANDOFF_241_RESUME_12749.md','sc_one_visit_pc_1227/HANDOFF_VISIT_27.md']:role('前提1',mt/p)
    for p in ['speed_custody_pc_1227','sc_one_visit_pc_1227','same_scope_r2_pc_1227','speed_pc_1227','speed_join_pc_1227','speed_route_pc_1227']:role('背景，仅单层行政件名',mt/p)
    for name in ['authority28','receive28','handoff_refs28','orders28','desks28','receive_add28','scan_status28']:
        for ext in ['py','txt']:role('工具',rec/(name+'.'+ext))
    for p in ['calls28.jsonl','premises28.tsv']:role('工具',rec/p)
    role('前提2-3',mt/'speed_remaining_pc_1228/records/initial28.txt')
    role('背景', '重叠时段的工程命令、软件、技能文件与合成材料另见独立工程单底单')
    role('背景','服务器命令、观察与 SSH 记录本轮均无。没有据本次范围主张本机应有却缺失的文件。')
ck('after',sha(src.read_bytes()),sys.argv[1])
