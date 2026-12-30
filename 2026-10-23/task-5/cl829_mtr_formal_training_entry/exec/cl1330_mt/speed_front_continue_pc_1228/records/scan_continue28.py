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
orig=mt/'speed_front_pc_1228'
cont='CONTINUE_MTR_BOTH_LOCAL_20261228'
c=refs(cont)

def links(doc):
    lines=doc.read_text(encoding='utf-8-sig').splitlines()
    return {l.split(' | ')[0]:(root/l.split(' | ')[2][3:],l.split(' | ')[3])
            for l in lines if re.match(r'^C\d+ \| (?:sha|exec) \| T5',l)}
q=links(p['C350'][0]);z=links(r['C2703'][0])

w=links(q['C11'][0])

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
        if i<35415:continue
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
say('COVER own Codex response_item tool inputs from L35415 to',last,'calls',len(events),'hits',hits)
say('UNCOVERED: text match only, no expansion of shell variables, V8 stored helpers, gate internals, program I/O or operations after snapshot. Calls retained verbatim locally; supplement via premises.')
def role(n,f):print(n,str(f),sep='\t',file=ts)

with (rec/'premises28.tsv').open('x',encoding='utf8') as ts:
    role('分类与陈述编号','本机文件')
    role('工具 Codex 自有会话',session)
    role('前提1',tc/(cont+'.md'))
    role('前提1',tc/('CLAIMS_'+cont+'.txt'))
    for k in ('C13','C27','C1800','C2591','C2592','C2701','C2703','C2884','C2895','C2898',
              'C2899','C2910','C3000','C3001','C3002','C3003','C3008','C3009','C3010','C3011','C3012','C3017'):
        role('前提1 续单 '+k,c[k][0])
    role('工具',orig/'records/receive_continue28.py')
    role('前提1',orig/'records/receive_continue28.txt')
    for f in ('records/document28.py','records/emitter28.py','records/fixture28.py'):
        role('前提2 原程序',orig/f)
    role('背景',prev/'STOP_REMAINING_EDITOR_28.md')
    role('工具',root/'cl958_reviewer_tools_v6/r3/gate_all.py')
    role('工具',sys.executable)
    for k in ('C2890','C2891','C2892','C2893','C2894','C2895','C2896'):role('前提2 原绑定 '+k,r[k][0])
    for k in ('C505','C630','C640','C17','C18','C19','C350','C1200','C1211','C331','C332','C401','C690','C691'):
        role('前提2、3 原件 '+k,p[k][0])
    for k in ('C304','C31','C327','C116','C11','C74','C63','C313','C314'):role('前提3 行政 '+k,q[k][0])
    for k in ('C123','C76','C114','C115','C29','C101','C103'):role('前提3 行政 '+k,w[k][0])
    for k in ('C1732','C1728','C1541'):role('背景 既有受理源码 '+k,z[k][0])
    for f,h in rport.values():role('前提2 静核',f)
    for group,names in [('first_read_pre06/rehearsal','issue41 pre06_54 gate54 run41'),
                       ('first_read_pre06/records','held59 unpack56 show_review show_review2 show_review3 extract57 said62'),
                       ('first_read_two_kept/code','prelabel41 release41'),
                       ('run1_1226_pc/records','s06log_fields s06log_plan s06log_readback a06end07 a06end08 s06end_readback s06close s06_provenance a06end07_readback a06end08_readback'),
                       ('sc_one_visit_pc_1227','visit_admin accepted_admin')]:
        for stem in names.split():role('背景 管理凭证来源或格式',mt/group/(stem+'.py'))
    role('前提3 原岗行政字段',mt/'run1_1226_pc/records/s06end_fields.json')
    role('前提3 已读一次 交接行政副本',mt/'first_read_pre06/records/site/final/planted__root__admin__HANDED_20261006.json')
    for f in [home/'front28.py',home/'PLAN_FRONT_28.md',home/'CLAIMS_PLAN_FRONT_28.txt']+sorted(rec.iterdir()):
        if f.is_dir():continue
        if f.name in ('sources28.py','issuer28.py'):tag='工具 未执行草稿'
        elif f.name in ('lineage28.py','show_lineage28.py','show_lineage28.txt','original_event_35485.jsonl',
                        'helper_diff28.py','helper_diff28.txt','helper_cause28.txt','lineage_fixed28.py','lineage_fixed28.txt'):
            tag='前提4 辅助脚本'
        elif f.name.startswith(('version28','plan_delta','check_front','document28_PLAN','emitter','fixture','front28','PLAN_','CLAIMS_PLAN_')):tag='前提2'
        elif f.name.startswith('initial'):tag='前提1'
        elif f.name.startswith(('calls28','scan_continue','premises28')):tag='前提4'
        elif f.suffix=='.py':tag='工具'
        else:tag='前提3'
        role(tag,f)
    for f in sorted((rec/'isolated28').rglob('*')):
        if f.is_file():role('前提2 本机模拟',f)
    for f in ['planted_links28.json','blank_links28.json','lineage28.txt']:
        role('背景 首错前未形成',rec/f)
    role('工具 截点后停报文证',home/'STOP_FRONT_ORIGIN_28.md')
    role('工具 截点后回执',home/'CLAIMS_STOP_FRONT_ORIGIN_28.txt')
    role('工具 截点后文证日志',rec/'document28_STOP_FRONT_ORIGIN_28.txt')
for f in [rec/'calls28.jsonl',rec/'premises28.tsv']:
    say('raw',f.name,sha(f.read_bytes()))
say('No live station, SSH command, new SSH log, or research record. Only the isolated PC test tree was traversed.')
ck('after',sha(src.read_bytes()),sys.argv[1])
