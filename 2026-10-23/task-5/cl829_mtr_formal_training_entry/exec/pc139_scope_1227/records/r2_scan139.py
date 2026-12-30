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
helpers={"tc":"cl_mainline_coord_resume_20261226\\takeover\\","via":"async(cmd,limit=2500)=>{const r=await tools.exec_command({cmd,max_output_tokens:limit});text(r.output);if(r.exit_code!==0){text(r.exit_code);exit()}}","add139":"async (name,body)=>{const fn=load(\"home139\")+\"/\"+name;let r=await tools.apply_patch(\"*** Begin Patch\\n*** Add File: \"+fn+\"\\n\"+body.trimEnd().split(\"\\n\").map(x=>\"+\"+x).join(\"\\n\")+\"\\n*** End Patch\");text(r);let a=await tools.exec_command({cmd:\"(Get-FileHash -LiteralPath '\"+fn+\"').Hash\"});if(a.exit_code!==0){text(a);exit()}let v=a.output.trim().toLowerCase();store(\"sha139\"+name,v);text([name,v])}","run139":"async(name,args=\"\",tail=\"\",n=2600)=>{let base=load('home139')+\"/records/\"+name;let r=await tools.exec_command({cmd:\"python -IB -X utf8 \"+base+\".py \"+load(\"sha139records/\"+name+\".py\")+\" \"+args+\"\\n$rc=$LASTEXITCODE\\nGet-Content -LiteralPath \"+base+\".txt -Encoding UTF8 \"+tail+\"\\n(Get-FileHash -LiteralPath \"+base+\".txt).Hash\\nexit $rc\",max_output_tokens:n,yield_time_ms:25000});text(r);if(r.exit_code===0)store(\"sha139records/\"+name+\".txt\",r.output.trim().split(/\\r?\\n/).pop().toLowerCase())}","home139":"cl829_mtr_formal_training_entry/exec/pc139_scope_1227","link139":"cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod","base139":"from pathlib import Path\nimport sys,hashlib,json,re,os,traceback\nsrc=Path(__file__).resolve()\nhome=src.parent.parent\nroot=Path(r'D:\\Codex\\2026-10-23\\task-5')\nrec=home/'records'\ntc=root/'cl_mainline_coord_resume_20261226/takeover'\nd='PREP_CARDS_AND_NONLABEL_ID_20261227'\nout=(rec/(src.stem+'.txt')).open('x',encoding='utf8')\nsys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)\ndef say(*x):print(*x,file=out,flush=True)\ndef sha(x):return hashlib.sha256(x).hexdigest()\ndef ck(name,a,b):\n    say(name,'observed',a,'expected',b)\n    if a!=b:raise SystemExit(2)\nck('script',sha(src.read_bytes()),sys.argv[1])\n","r2139":"from pathlib import Path\nimport sys,hashlib,json,re,os,traceback\nsrc=Path(__file__).resolve()\nhome=src.parent.parent\nroot=Path(r'D:\\Codex\\2026-10-23\\task-5')\nrec=home/'records'\ntc=root/'cl_mainline_coord_resume_20261226/takeover'\nd='ORDER_CARD27_139_20261227_r2'\nout=(rec/(src.stem+'.txt')).open('x',encoding='utf8')\nsys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)\ndef say(*x):print(*x,file=out,flush=True)\ndef sha(x):return hashlib.sha256(x).hexdigest()\ndef ck(name,a,b):\n    say(name,'observed',a,'expected',b)\n    if a!=b:raise SystemExit(2)\nck('script',sha(src.read_bytes()),sys.argv[1])\nfrom datetime import datetime,timezone,timedelta\ndef now():return datetime.now(timezone(timedelta(hours=8))).isoformat()\nsay('PC',now())\ndc=tc/(d+'.md')\ncc=tc/('CLAIMS_'+d+'.txt')\npin='169523fdc0c6dd7839ee4a8abf1f161b92838ae15a509f028c945e61e759a155'\nck(str(cc),cc.is_file(),True)\ncb=cc.read_bytes()\nck('receipt SHA256',sha(cb),'43129dc092aaed2ff2236bacb426212b6908d0ea0e20c357786895898a985a0d')\ncv=cb.decode('utf-8-sig').splitlines()\nck('last',cv[-1],'RESULT: PASS')\nck('draft bound',[x.split()[-1] for x in cv if x.lower().startswith('draft sha256 after fill:')],[pin])\nck(str(dc),dc.is_file(),True)\ndb=dc.read_bytes()\nck('dispatch SHA256',sha(db),pin)\ndv=db.decode('utf-8-sig').splitlines()\n","self139":"sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'\nsession=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')\ndef snapshot():\n    if not session.is_file():\n        say('session source observed unavailable expected own record for evidence',session)\n        return\n    with session.open('rb') as h:\n        lim=h.seek(0,2);h.seek(0)\n        say('own record',session, 'snapshot bytes',lim)\n        for i,b in enumerate(h,1):\n            if h.tell()>lim or not b.endswith(b'\\n'):break\n            yield i,b\n"}
ck('operator',os.environ.get('CODEX_THREAD_ID'),sid)
calls=[];messages=[];last=0
tool_result=None
for i,b in snapshot():
    if i<34176:continue
    last=i
    if b'"response_item"' not in b[:140]:continue
    e=json.loads(b);p=e.get('payload',{});t=p.get('type')
    if p.get('name')=='send_message_to_thread' and t=='function_call_output':messages.append(i)
    if t in ('custom_tool_call','function_call'):
        calls.append([i,e.get('timestamp'),p.get('name'),p.get('input',p.get('arguments',''))])
    if i==34240:
        tool_result=json.loads(p['output'][1]['text'])
        (rec/'r2_outer139.json').open('x',encoding='utf8').write(p['output'][1]['text'])
say('current order inbound',messages,'expected original active order received L34176')
say('Codex local source L34176 through',last,'response_item function_call / custom_tool_call',len(calls),'no older turn executed within this scope')
ck('original outer tool',tool_result['chunk_id'],'41f37f')
ck('actual external process exit',tool_result['exit_code'],0)
ck('outer observed original end',tool_result['output'].splitlines()[-1].lower(),sha((rec/'r2_one139.txt').read_bytes()))
ck('outer captured PC trace exact lines',tool_result['output'].splitlines()[:-1],(rec/'r2_one139.txt').read_text(encoding='utf8').splitlines())
w=root/'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod'
tag='card27_139_ro_1227'
def file(ext):return w/(tag+'.'+ext)
start,end,rc=json.loads(file('status').read_bytes())
say('remote read UTC+08 per PC transport',start,end,'SSH',rc,'cmd lines 1-18, input.sha256 L1, out L1-4, err empty, status L1')
raw=rec/'r2_commands139.jsonl'
hits=rec/'r2_destructive139.tsv'
prem=rec/'r2_premises139.tsv'
danger=re.compile(r'(?i)(?<![\w-])(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|out-file|truncate|remove-itemproperty|format-volume|shred|send_message_to_thread)(?![\w-])|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\*\*\* (?:Delete|Update) File|\.deliver\(|subprocess\.run\(|>{1,2}\s*[a-z0-9._-]+\.(?:txt|md|py)')
extras=[('launcher',(rec/'r2_one139.py').read_text(encoding='utf-8')),('original deliver L16-26','\n'.join((w/'contact08.py').read_text(encoding='utf-8').splitlines()[15:26])),('original remote request',file('cmd').read_bytes().decode('utf-8'))]
with raw.open('x',encoding='utf-8') as f, hits.open('x',encoding='utf-8') as g:
    print('source_line\tname\tmatches\tcontext (lexical only, see raw inputs)',file=g)
    for i,stamp,name,a in calls+[[0,None,'helper:'+k,v] for k,v in helpers.items()]+[[0,None,k,v] for k,v in extras]:
        print(json.dumps([i,stamp,name,a],ensure_ascii=False),file=f)
        found=list(danger.finditer(str(a)))
        if found:
            clips=[str(a)[max(0,m.start()-23):m.end()+25] for m in found]
            print(i,name,len(found),json.dumps(clips,ensure_ascii=False),sep='\t',file=g)
        say('input',i,stamp,name,len(a),sorted(set(x.group() for x in found)))
say('Lexical only. Actual SSH trace from C2121, original status and outer return. Script and its invocation are not multiple sends. No OS-wide inspection. Post snapshot manual supplement in report.')
with prem.open('x',encoding='utf-8') as f:
    print('分类\t陈述\t文件或来源\t范围与用途',file=f)
    def row(kind,no,path,why):print(kind,no,str(path),why,sep='\t',file=f)
    row('前提','1/2/3',session,f'发前 L34119 至 L34223，来件 L34176，外层 L34240，审计 L34176 至 L{last}')
    row('前提','1',dc,'本单原文 L1-58')
    row('前提','1',cc,'相邻回执全部行')
    for line in dv:
        if not line.startswith('C') or ' | ' not in line:continue
        k,op,p,h=line.split(' | ')
        row('前提','1/2' if k in ('C2120','C2121') else '1',root/p[3:],k+' '+op+' 仅原绑定，首稿和拒件作版次依据' if k not in ('C2120','C2121') else k+' 原字节，命令 L1–18 与传输 L16–26')
    for skill in ('research-core','research-analysis'):row('工具','-',Path.home()/'.codex/skills'/skill/'SKILL.md','本轮核第 07 版摘要，沿准备单使用')
    for ext,what in [('cmd','L1–18 服务器唯一命令'),('input.sha256','L1 空输入的摘要记录'),('out','L1 设备及 L2–4 原工作卷'),('err','0 字节，无行'),('status','L1 传输始末和真实退出')]:
        row('前提','2',file(ext),what+' '+start+' — '+end)
    for s in ['cl958_reviewer_tools_v6/r3/gate_all.py','cl958_reviewer_tools_v6/r3/commit_gate.py','cl958_reviewer_tools_v6/r3/review_rules.py','cl836_reviewer_superseded_check/superseded_check.py','cl834_reviewer_dispatch_conflict_check/handover_digest.py']:
        row('工具','-',root/s,'快照后绑定文证工具按设计读，用途见实际门输出')
    for name,no in [('r2_zero139','1'),('r2_pre139','1'),('r2_one139','2'),('r2_exit139','2'),('r2_scan139','3'),('r2_close139','3')]:
        row('工具','-',rec/(name+'.py'),'本机存稿后执行。close 在快照后')
        row('前提',no,rec/(name+'.txt'),'原始输出。close 在快照后')
    for path in (raw,hits,prem,rec/'r2_outer139.json'):row('前提','2/3',path,'原始输入、词表、前提与本次外层出口')
    for s in ['RESULT_CARD27_MT139_1227.md','CLAIMS_RESULT_CARD27_MT139_1227.txt']:row('前提','3',home/s,'快照后本稿与相邻凭据。按实际核收')
    row('工具','-',sys.executable,'PC python -IB -X utf8，文证 -B')
    row('工具','-','PowerShell, functions.exec, apply_patch, Get-Content, Get-FileHash, Select-Object','原样命令底单和助手展开')
    row('工具','-','原口 SSH、nvidia-smi、id、hostname、/usr/bin/python3 -IBS','仅原命令。现场环境的其他依赖未扩查')
for p in (raw,hits,prem,rec/'r2_outer139.json'):
    say('attachment',p,sha(p.read_bytes()),len(p.read_text(encoding='utf-8').splitlines()),'lines')
ck('after',sha(src.read_bytes()),sys.argv[1])
