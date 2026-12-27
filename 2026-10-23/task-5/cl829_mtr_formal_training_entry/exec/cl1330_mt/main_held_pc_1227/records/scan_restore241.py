from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
base=root/'cl_mainline_coord_resume_20261226/takeover'
name='DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227'
doc=base/(name+'.md')
claims=base/('CLAIMS_'+name+'.txt')
dp='05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a'
cp='bc2800cf6e430f069de3a15c92a31457be244bfeec94a7c0a7b3c3534c68baab'

sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('session',os.environ.get('CODEX_THREAD_ID'),sid)
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
say('Source',session)
marker='负责人本人刚明确“SSH恢复了，先把 MTR WOMD 主表和保留项名单交出来，速度接口另单办理。”新单'.encode()
rows=[]
begin=None
first_call=None
last=0
with session.open('rb') as h:
    end=h.seek(0,2)
    h.seek(0)
    for i,b in enumerate(h,1):
        if h.tell()>end or not b.endswith(b'\n'):break
        last=i
        if i<=30777:continue
        if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180] and begin is None:begin=i
        if b'"type":"response_item"' not in b[:110]:continue
        if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
        e=json.loads(b)
        p=e['payload']
        if p.get('type') not in ('custom_tool_call','function_call'):continue
        cmd=p.get('input',p.get('arguments',''))
        if 'load(\'hashhlrecords/step0_link241.py\')' in cmd and first_call is None:first_call=i
        rows.append((i,e['timestamp'],p['name'],cmd))
say('dispatch marker',begin,'first current call',first_call,'previous cutoff 30777','through',last,'snapshot bytes',end)
cut=begin or first_call or 30778
rows=[row for row in rows if row[0]>=cut]
say('command inputs in scope',len(rows))
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
with (rec/'calls_restore241.tsv').open('x',encoding='utf8') as t:
    print('line','UTC','name','input_sha256','input_unmodified_JSON_string',sep='\t',file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep='\t',file=t)
        say('CALL',i,tm,n,sha(c.encode()),repr(c[:125]))
        hits+=emit(i,c)
helpers=json.loads("{\"ghld\":\"cl829_mtr_formal_training_entry/exec/cl1330_mt/main_held_pc_1227\",\"ahl\":\"async (name,body)=>{const fn=load('ghld')+'/'+name;const w=await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch');text(w);let r=await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"});if(r.exit_code!==0){text(r);return}let h=r.output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}\",\"rhl\":\"async (name,args='',n=4000,tail='')=>{let fn='records/'+name;let r=await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB -X utf8 \\\"+fn+\\\".py \\\"+load(\\\"hashhl\\\"+fn+\\\".py\\\")+\\\" \\\"+args+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath \\\"+fn+\\\".txt -Encoding UTF8 \\\"+tail+\\\"\\\\n(Get-FileHash -LiteralPath \\\"+fn+\\\".txt).Hash\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n});text(r);if(r.exit_code===0)store(\\\"hashhl\\\"+fn+\\\".txt\\\",r.output.trim().split(/\\\\r?\\\\n/).pop().toLowerCase())}\",\"pc\":\"async(cmd,n=4000)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load(\\\"ghld\\\")+\\\"'\\\\n\\\"+cmd,max_output_tokens:n}))\",\"restore1\":\"python -IB -X utf8 cl131_post_seed2_tools\\\\phase_b\\\\ssh_log.py 10.4.42.241 --cmd \\\"nvidia-smi --help >/dev/null 2>&1\\\" --timeout 60\",\"restore2\":\"python -IB -X utf8 cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\main_held_pc_1227\\\\receive_after_timeout.py --approved-once e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89 72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3\",\"s3pre\":\"from pathlib import Path\\nimport sys,hashlib,json,re,os\\nsrc=Path(__file__).resolve()\\nhome=src.parent.parent\\nroot=home.parents[3]\\nrec=home/'records'\\nout=(rec/(src.stem+'.txt')).open('x',encoding='utf8')\\ndef say(*x):print(*x,file=out,flush=True)\\ndef sha(x):return hashlib.sha256(x).hexdigest()\\ndef ck(name,a,b):\\n    say(name,'observed',a,'expected',b)\\n    if a!=b:raise SystemExit(2)\\nck('script',sha(src.read_bytes()),sys.argv[1])\\n\",\"disp\":\"base=root/'cl_mainline_coord_resume_20261226/takeover'\\nname='DISPATCH_MTR_MAIN_AFTER_RESTORE_20261227'\\ndoc=base/(name+'.md')\\nclaims=base/('CLAIMS_'+name+'.txt')\\ndp='05d3dbb169471eb3abbff85e245c2414996c687bf017aafd8eed63d5ec70f35a'\\ncp='bc2800cf6e430f069de3a15c92a31457be244bfeec94a7c0a7b3c3534c68baab'\\n\",\"idrestore\":\"import types,datetime\\nsid='01a2747b-2e5c-7e52-aacc-9b289c34a491'\\nck('original session',os.environ.get('CODEX_THREAD_ID'),sid)\\nck('claims',sha(claims.read_bytes()),cp)\\nd=doc.read_bytes()\\nck('dispatch',sha(d),dp)\\nlines=d.decode('utf-8-sig').splitlines()\\ndef stamp():return datetime.datetime.now().astimezone().isoformat()\\nrefs={}\\nfor v in lines[67:123]:\\n    k,role,path,h=v.split(' | ')\\n    if role not in ('sha','exec') or not path.startswith('T5\\\\\\\\') or '..' in Path(path).parts or Path(path[3:]).is_absolute():raise SystemExit('unknown path')\\n    refs[k]=(role,root/path[3:],h)\\ndef known(k):\\n    role,f,h=refs[k]\\n    x=f.read_bytes()\\n    ck(k+' '+str(f),sha(x),h)\\n    return x\\ndef rxmod(raw):\\n    rx=types.ModuleType('custody_read_only')\\n    rx.__file__=str(refs['C1013'][1])\\n    exec(compile(raw,rx.__file__,'exec'),rx.__dict__)\\n    return rx\\ndef status(rx):\\n    ck('exact host',rx.HOST,'10.4.42.241')\\n    ck('owner root',rx.ROOT,root)\\n    ck('paths',(rx.WRAPPER,rx.SCRIPT,rx.REF),tuple(refs[x][1] for x in ('C920','C952','C301')))\\n    ck('pins',(rx.WP,rx.SP,rx.RP),tuple(refs[x][2] for x in ('C920','C952','C301')))\\n    ck('private location',rx.TARGET,root/'cl_mainline_private_20261226/mtr_womd_main_held_1227')\\n    ck('current owner and protected ACLs',rx.inspect(rx.PRIVATE,rx.TARGET),2)\\n    ck('unused including dangling link handoff02',os.path.lexists(rx.TARGET/'handoff02'),False)\\n    ck('wrapper registry',rx.PUBLIC.is_dir(),True)\\n    count=sum(p.is_dir() for p in rx.PUBLIC.iterdir())\\n    say('numbering only, not reserved',count)\\n    ck('next ordinal unoccupied on this host',os.path.lexists(rx.PUBLIC/('%04d_%s'%(count+1,rx.HOST))),False)\\n    say('local observation',stamp())\\n\"}")
for k,v in helpers.items():
    say('WRAPPER / literal',k,v)
    hits+=emit(k,v)
say('lexical hits including literals',hits)
say('Lexical only. No event outputs, external tasks, SSH or data were consulted by this scan. Bound programs not expanded. Post-cutoff only read this saved audit and report.')
pins=json.loads("{\"step0_restore241.py\":\"7d975793fc4c96baaaf34842065b0f78741a71961fba21f107e4803ce98675d6\",\"step0_restore241.txt\":\"53405090d76d77b8a449b8b8ffa2b306af6ebf6fdc50b6f09ab023e237ffeb6e\",\"before_restore241.py\":\"fdb172666ed1a85c779ca6a044ee2f5e66891a245ae4e270d7e1dc240ba74e27\",\"before_restore241.txt\":\"4592ee6d6dff70cdc307e63210cb89e9565d7e7fde678ff4cf058f785f32b0c6\",\"link_restore241.py\":\"a57d9642cce287698bc23759d953c0aaef5dae303e3f1d64410691cf939631ba\",\"link_restore241.txt\":\"f7ddb65965d71944219405426d2936a76b79e8d06c18eda9c5234049796288ba\",\"receipt_restore241.py\":\"d4feb43bf6a7b3b47759ed67c84b1d9b574a48653c9e96c3eb897a2d97663112\",\"receipt_restore241.txt\":\"0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe\",\"link_restore241_outer.json\":\"af582628f0a34287e4e52ec1f51a143dd097778001382c3102dc55f0b4f3e835\",\"receipt_restore241_outer.json\":\"7bf52e593aec6d9eed58752821a2c5ecf8b4b2ead550a33b4bc5e694706377a0\"}")
data={}
for f,h in pins.items():
    x=(rec/f).read_bytes()
    ck('saved '+f,sha(x),h)
    if f.endswith('.txt'):data[f]=x.decode('utf-8-sig').splitlines()
with (rec/'premises_restore241.tsv').open('x',encoding='utf8') as t:
    def row(*vals):print(*vals,sep='\t',file=t)
    row('角色','支撑项','路径或命令','范围及依据')
    row('前提','0',claims,cp)
    row('前提','0',doc,dp)
    for line in data['step0_restore241.txt']:
        if re.match(r'^\d+ C\d+ \|',line):
            k,role,name,h=line.split(' | ')
            row('前提','0'+(' / 1 / 2' if 'C920' in k else ' / 2' if role=='exec' or 'C301' in k else ''),root/name[3:],k+' '+role+' '+h)
        if line.startswith(('12 python ','18 python ')):row('前提','1' if line.startswith('12 ') else '2',line.split('#')[0].strip(),'dispatch exact command from T5')
        if re.match(r'^(4[789]|5[0-8]) (READ|NOWRITE|CHECK) \| 241 \|',line):
            row('工具' if line.startswith('47 ') else '前提','2',line,'C952 bound execution only, 09:10:30 +08')
    for fn,h in pins.items():
        number='0' if fn.startswith(('step0','before')) else ('1' if fn.startswith('link') else '2')
        row('工具' if fn.endswith('.py') else '前提',number,rec/fn,h)
    for p in ['before_held241.py','sole_held241_admin.py']:row('背景','0 / 2',rec/p,'prior source read only, not run')
    row('工具','0 / 1 / 2','T5, Python -IB -X utf8, PowerShell, V8, apply_patch, bound receiver ACL helper','original checks and administrative evidence only')
    public=root/'cl131_post_seed2_tools/phase_b/ssh_log'
    row('工具','1 / 2',public,'ordinal only; wrapper appends index.jsonl internally')
    private=root/'cl_mainline_private_20261226'
    dst=private/'mtr_womd_main_held_1227'
    for p in [private,dst,dst/'handoff02']:row('前提','0 / 1 / 2',p,'named object / ACL; handoff02 absent before, created once by receiver')
    for part,fn in [('1','link_restore241.txt'),('2','receipt_restore241.txt')]:
        z=data[fn]
        def line(p):return next(a for a in z if a.startswith(p))
        ticket=Path(line('ticket ')[7:])
        time=line('observed time ')
        for p in ('request.txt','meta.json'):
            q=line(p+' ')
            row('前提',part,ticket/p,'L1-'+q.split()[-1]+' '+q+' '+time)
        if part=='1':
            for p in ['stdout','stderr']:row('前提',part,ticket/(p+'.txt'),'empty, L0 '+line(p+' SHA256 ')+' '+time)
        else:
            for a in z:
                if not a.startswith('file '):continue
                _,f,h=a.split()
                row('前提',part,dst/'handoff02'/f,'entire object digest '+h+' '+time+'; restricted, raw stdout single JSON, stderr empty, no body in audit')
            row('前提',part,ticket,'stdout.txt, stderr.txt excluded by design; presence checked without listing')
    row('工具','3',session,'L'+str(cut)+'–'+str(last)+' only own tool command payloads')
    for f in ('scan_restore241.py','scan_restore241.txt','premises_restore241.tsv','calls_restore241.tsv'):row('工具','3',rec/f,'this scan / readback')
    row('背景','3','coverage','No known missing required file. No extra listings. No independent recomputation or inspection of research contents.')
say('coverage start/end',cut,last)
ck('after',sha(src.read_bytes()),sys.argv[1])
