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
helpers={"tc":"cl_mainline_coord_resume_20261226\\takeover\\","dd":"PREP_CARDS_AND_NONLABEL_ID_20261227","via":"async(cmd,limit=2500)=>{const r=await tools.exec_command({cmd,max_output_tokens:limit});text(r.output);if(r.exit_code!==0){text(r.exit_code);exit()}}","add139":"async (name,body)=>{const fn=load(\"home139\")+\"/\"+name;let r=await tools.apply_patch(\"*** Begin Patch\\n*** Add File: \"+fn+\"\\n\"+body.trimEnd().split(\"\\n\").map(x=>\"+\"+x).join(\"\\n\")+\"\\n*** End Patch\");text(r);let a=await tools.exec_command({cmd:\"(Get-FileHash -LiteralPath '\"+fn+\"').Hash\"});if(a.exit_code!==0){text(a);exit()}let v=a.output.trim().toLowerCase();store(\"sha139\"+name,v);text([name,v])}","run139":"async(name,args=\"\",tail=\"\",n=2600)=>{let base=load('home139')+\"/records/\"+name;let r=await tools.exec_command({cmd:\"python -IB -X utf8 \"+base+\".py \"+load(\"sha139records/\"+name+\".py\")+\" \"+args+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath \"+base+\".txt -Encoding UTF8 \"+tail+\"\\n(Get-FileHash -LiteralPath \"+base+\".txt).Hash\\nexit $rc\",max_output_tokens:n,yield_time_ms:25000});text(r);if(r.exit_code===0)store(\"sha139records/\"+name+\".txt\",r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}","home139":"cl829_mtr_formal_training_entry/exec/pc139_scope_1227","link139":"cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod","base139":"from pathlib import Path\nimport sys,hashlib,json,re,os,traceback\nsrc=Path(__file__).resolve()\nhome=src.parent.parent\nroot=Path(r'D:\\Codex\\2026-10-23\\task-5')\nrec=home/'records'\ntc=root/'cl_mainline_coord_resume_20261226/takeover'\nd='PREP_CARDS_AND_NONLABEL_ID_20261227'\nout=(rec/(src.stem+'.txt')).open('x',encoding='utf8')\nsys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)\ndef say(*x):print(*x,file=out,flush=True)\ndef sha(x):return hashlib.sha256(x).hexdigest()\ndef ck(name,a,b):\n    say(name,'observed',a,'expected',b)\n    if a!=b:raise SystemExit(2)\nck('script',sha(src.read_bytes()),sys.argv[1])\n","self139":"sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'\nsession=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')\ndef snapshot():\n    if not session.is_file():\n        say('session source observed unavailable expected own record for evidence',session)\n        return\n    with session.open('rb') as h:\n        lim=h.seek(0,2);h.seek(0)\n        say('own record',session, 'snapshot bytes',lim)\n        for i,b in enumerate(h,1):\n            if h.tell()>lim or not b.endswith(b'\\n'):break\n            yield i,b\n","request139":"nvidia-smi -i 0 --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader,nounits || exit 11\ntest \"$(id -un)\" = thsxw && test \"$(hostname)\" = newslab-server139 || exit 12\n/usr/bin/python3 -IBS -c '\nimport os\nfor path in (\"/home/thsxw\",\"/mnt/wd/thsxw\",\"/var/tmp\"):\n    fd = os.open(\"/\",os.O_RDONLY|os.O_DIRECTORY)\n    try:\n        for part in path[1:].split(\"/\"):\n            child = os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd)\n            os.close(fd)\n            fd = child\n        st = os.fstatvfs(fd)\n        if st.f_frsize <= 0 or min(st.f_bavail,st.f_favail) < 0 or st.f_favail == (1 << 64)-1:\n            raise SystemExit(13)\n        print(st.f_bavail * st.f_frsize,st.f_favail)\n    finally:\n        os.close(fd)\n'"}
from datetime import datetime,timezone,timedelta
say('PC time',datetime.now(timezone(timedelta(hours=8))).isoformat())
ck('operator',os.environ.get('CODEX_THREAD_ID'),sid)
start=33848
calls=[];last=0;messages=[];markers=[]
for i,b in snapshot():
    if i<start:continue
    last=i
    if b'"response_item"' not in b[:140]:continue
    e=json.loads(b);p=e.get('payload',{});t=p.get('type')
    if p.get('name')=='send_message_to_thread' and t=='function_call_output':
        messages.append(i)
        if d.encode() in b:markers.append(i)
    if t not in ('custom_tool_call','function_call'):continue
    a=p.get('input',p.get('arguments',''))
    calls.append([i,e.get('timestamp'),p.get('name'),a])
ck('order arrival line',start in markers,True)
say('inbound delegations observed',messages,'this order',markers,'expected for same scope: original alone')
say('scope Codex response_item custom_tool_call / function_call',start,last,'calls',len(calls),'no older commands treated as executions, no output or private reasoning scanned for command tokens')
raw=rec/'commands139.jsonl'
hits=rec/'destructive139.tsv'
prem=rec/'premises139.tsv'
danger=re.compile(r'(?i)(?<![\w-])(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|out-file|truncate|remove-itemproperty|format-volume|shred|send_message_to_thread)(?![\w-])|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\*\*\* (?:Delete|Update) File|>{1,2}\s*[a-z0-9._-]+\.(?:txt|md|py)')
with raw.open('x',encoding='utf-8') as f, hits.open('x',encoding='utf-8') as g:
    print('source_line\tname\tmatches\tcontext (lexical only, see raw inputs)',file=g)
    for i,stamp,name,a in calls+[[0,None,'helper:'+k,v] for k,v in helpers.items()]:
        print(json.dumps([i,stamp,name,a],ensure_ascii=False),file=f)
        found=list(danger.finditer(str(a)))
        if found:
            clips=[str(a)[max(0,m.start()-23):m.end()+25] for m in found]
            print(i,name,len(found),json.dumps(clips,ensure_ascii=False),sep='\t',file=g)
        if i:say('input',i,stamp,name,len(a),sorted(set(x.group() for x in found)))
say('Limit: lexical tokens flag strings too. Saved helper expansions retained. No OS process introspection or nested activity claims. Post-snapshot doc, proof and checks accounted in handover.')
with prem.open('x',encoding='utf-8') as f:
    print('分类\t陈述\t文件或来源\t范围与用途',file=f)
    def row(kind,no,path,why):print(kind,no,str(path),why,sep='\t',file=f)
    row('前提','1/2/3',session,f'本岗原讯 L321,3977,4438,7633,11024,11112,21084,25575,本单 L33848。历史本机原口及归还 L21106,21124,25598,25603。来信与原口名检索见记录。当前审计 L{start}-{last}。')
    row('前提','1/2',tc/(d+'.md'),'第4项与共通边界')
    row('前提','1',tc/('CLAIMS_'+d+'.txt'),'19 条绑定逐行对照正本')
    for line in (tc/(d+'.md')).read_text(encoding='utf-8-sig').splitlines():
        if not line.startswith('C') or ' | sha | ' not in line:continue
        k,_,p,_=line.split(' | ')
        if k in ['C13','C1800','C1925','C2002','C2003','C2004','C2008','C2009','C2010','C27']:
            row('前提','1/2',root/p[3:],k+' 本岗或共通本地字节，原口仅静核')
        else:row('背景','-',p,k+' 仅对派发与回执字段。未开跨岗原文')
    for base,names in [('cl1254_139_mainline_candidates',['DISPATCH_CL1254A_MTR139_r2.md','CLAIMS_DISPATCH_CL1254A_MTR139_r2.txt','OWNER_CL1254.txt']),('cl1311_keyan10',['CLAIMS_REQUEST_139_CL1311.txt','REQUEST_139_CL1311.md','OWNER_139_CL1311.txt']),('cl1324_keyan10',['PC_OFF_139.txt']),('cl1330_keyan10/mt',['EXCEPTION_139.txt','OWNER_139.txt'])]:
        for name in names:row('前提','1',root/base/name,'本会话具名的历史行政授权或退役边界，不沿用现场次数')
    w=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod'
    row('前提','1/2',w/'contact08.py','原传输源码，只读，未导入')
    for ext in ['cmd','input.sha256','out','err','status']:
        row('前提','2',w/('card27_139_ro_1227.'+ext),'只核拟名 os.path.lexists，不开、不占。预期无，不是缺交件')
    for skill,h in [('research-core','2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2'),('research-analysis','c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f')]:
        s=Path.home()/'.codex/skills'/skill/'SKILL.md'
        ck('release07 '+skill,sha(s.read_bytes()),h)
        row('工具','-',s,'本机规范')
    for s in ['cl635_skills_release_active/ENVIRONMENT.md','cl958_reviewer_tools_v6/r3/gate_all.py','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','cl836_reviewer_superseded_check/superseded_check.py','cl834_reviewer_dispatch_conflict_check/handover_digest.py']:
        row('工具','-',root/s,'环境说明或文证工具。下游只列预定，自身依设计读，见后续门输出')
    for name in ['zero139','role139','permit139','transport139','inbox139','origin139','lane139','route139','channel139','standing139','fixed139','scan139','doc139']:
        row('工具','-',rec/(name+'.py'),'核对、行政摘录或文证生成。doc 在快照后')
        row('前提','3' if name in ['scan139','doc139'] else ('2' if name=='fixed139' else '1'),rec/(name+'.txt'),'原始输出。doc 在快照后')
    row('前提','2',home/'CARD27_139_RO.txt','本机写入并静核，未运行')
    for path in (raw,hits,prem):row('前提','3',path,'扫描附件')
    for s in ['CARD27_MT139_DESK_1227.md','CLAIMS_CARD27_MT139_DESK_1227.txt']:row('前提','3',home/s,'快照后说明与相邻凭据，是否生成见门输出')
    row('工具','-',sys.executable,'PC Python -IB -X utf8，文证子程序 -B')
    row('工具','-','PowerShell, functions.exec, apply_patch, Get-Content, Get-Location, Get-FileHash, Select-Object','工具调用原样附底。仅本机会话窗口，无站端命令或 SSH 记录段')
for path in (raw,hits,prem):say('attachment',path,sha(path.read_bytes()),'lines',len(path.read_text(encoding='utf-8').splitlines()))
ck('script after',sha(src.read_bytes()),sys.argv[1])
