from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import os
sid='01a2747b-2e5c-7e52-aacc-9b289c34a491'
ck('session',os.environ.get('CODEX_THREAD_ID'),sid)
session=Path.home()/'.codex/sessions/2026/12/14'/('rollout-2026-12-14T20-15-59-'+sid+'.jsonl')
say('Codex single current source',session)
def interval():
    # No other directories or sessions. Seek tail, never decode past turns or tool output.
    marker='收到并核对你的交班 r2。现以统筹权限仅派一次独立的目录接入工程修正。'.encode()
    rows=[]
    with session.open('rb') as h:
        end=h.seek(0,2)
        offset=max(0,end-16*1024*1024)
        h.seek(0)
        skipped=0
        while h.tell()<offset:
            skipped+=h.read(min(offset-h.tell(),1024*1024)).count(b'\n')
        if offset:
            skipped+=h.readline().count(b'\n')
        first=None
        for i,b in enumerate(h,skipped+1):
            if h.tell()>end or not b.endswith(b'\n'):
                break
            if b[:43]<b'{"timestamp":"2026-12-26T17:38:00':
                continue
            if marker in b and b'function_call' not in b[:180] and b'custom_tool_call' not in b[:180]:
                if first is None: first=i
            if b'"type":"response_item"' not in b[:110]:continue
            if b'"type":"custom_tool_call"' not in b[:220] and b'"type":"function_call"' not in b[:220]:continue
            e=json.loads(b)
            p=e['payload']
            if p.get('type') not in ('custom_tool_call','function_call'):continue
            cmd=p.get('input',p.get('arguments',''))
            rows.append((i,e['timestamp'],p['name'],cmd))
    say('dispatch marker line',first,'end byte',end,'scanned through line',i)
    return [x for x in rows if first is not None and x[0]>=first]

helpers=json.loads("{\"art\":\"async (name,body)=>{const fn=load('grt')+'/'+name;text(await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch'));let h=(await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"})).output.trim().toLowerCase();store('hashrt'+name,h);text([name,h])}\",\"rrt\":\"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('grt')+\\\"'\\\\npython -IB \\\"+name+\\\".py \\\"+load(\\\"hashrt\\\"+name+\\\".py\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\n\\\"+(cmd||\\\"Get-Content -LiteralPath records/\\\"+name+\\\".txt -Encoding UTF8\\\")+\\\"\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n}))\",\"grat\":\"async name=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('grt')+\\\"'\\\\npython -IB records/doc_route.py \\\"+load(\\\"hashrtrecords/doc_route.py\\\")+\\\" \\\"+name+\\\" \\\"+load(\\\"hashrt\\\"+name+\\\".md\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\nGet-Content -LiteralPath records/doc_route_\\\"+name+\\\".txt -Encoding UTF8 -Tail 16\\\\nexit $rc\\\",max_output_tokens:840}))\",\"readrt\":\"async(lines,n=3800)=>{const cmd=lines.map(([id,a=1,z=10000,re=''])=>{const f=load(\\\"refroute\\\")[id][0];return \\\"Write-Output '\\\"+id+\\\"'; $ln=0; Get-Content -LiteralPath '\\\"+f+\\\"' -Encoding UTF8 | ForEach-Object { $ln++; if ($ln -ge \\\"+a+\\\" -and $ln -le \\\"+z+\\\" -and $_ -match '\\\"+re+\\\"'){\\\\\\\"$ln $_\\\\\\\"}}\\\" }).join('\\\\n'); text(await tools.exec_command({cmd:\\\"$ErrorActionPreference='Stop'\\\\n\\\"+cmd,max_output_tokens:n}))}\",\"ccrt\":\"(body,extras='')=>{const r=load('refroute');let keys=[...new Set([...body.matchAll(/\\\\[(C\\\\d+)\\\\]/g)].map(x=>x[1]))];let rows=keys.map(k=>k+' | sha | T5\\\\\\\\'+r[k][0]+' | '+r[k][1]);return body.trimEnd()+'\\\\n\\\\n```claims\\\\n'+rows.join('\\\\n')+'\\\\n'+extras+'```\\\\n'}\",\"curt\":\"rows=>{const R=load(\\\"refroute\\\");for (const [n,p,s] of rows)R['C'+n]=[(load(\\\"grt\\\")+'/'+p).replaceAll('/','\\\\\\\\'),s?s.toLowerCase():load(\\\"hashrt\\\"+p)];store('refroute',R)}\"}")
items=json.loads("{\"C800\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\MTR_SPEED_ROUTE_PC_20261227.md\",\"07fca56d25913d954a31f72edbfb1513e02b191711ed16be2d71229e27f30c14\"],\"C801\":[\"cl_mainline_coord_resume_20261226\\\\takeover\\\\CLAIMS_MTR_SPEED_ROUTE_PC_20261227.txt\",\"38c19e833ee509feb8870bc026d28f53ebf35f8eeec85b736665b04393d97f3a\"],\"C17\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\check_records42.py\",\"8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510\"],\"C18\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\staged_r11.py\",\"8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4\"],\"C19\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\common41.py\",\"afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38\"],\"C331\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_pre06\\\\rehearsal\\\\read54.py\",\"7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb\"],\"C505\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\postjoint_pc_1227\\\\post27.py\",\"527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af\"],\"C690\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\seed41.py\",\"19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76\"],\"C691\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\first_read_two_kept\\\\code\\\\store41.py\",\"a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669\"],\"C708\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\join27.py\",\"ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13\"],\"C709\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\check_join.py\",\"51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97\"],\"C720\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\records\\\\layout_note.txt\",\"50ddd3f390e9d6dfcf8e54068e1ddce1a8465fd8d250c170aa525030a08a4f32\"],\"C721\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\HANDOFF_JOIN_PC_r2.md\",\"22b9f4aea3336636b06d6799b047cf332537a9caec97080522cfab1701fd47d4\"],\"C722\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_join_pc_1227\\\\CLAIMS_HANDOFF_JOIN_PC_r2.txt\",\"f8450bfb875bc4c18c09b1db73ad55c0cfec350fd4e648917d27d4312aed8d69\"],\"C802\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\step0_route.py\",\"013c961649de702e8c32fdedd62cdb78ff8147be72a70021ad6f5bbb2b02a34a\"],\"C803\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\step0_route.txt\",\"0424326f3ea7502d7d2faa577c77f10ebdfca121dd3c7097321d821f480962c6\"],\"C804\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\source_route.py\",\"dd5ec64c1a67c084c32660cd4addc5e76a6be358ee331ca9f405d3d724b45bbd\"],\"C805\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\source_route.txt\",\"50ab4f650ab5a507c899b10cf053619acb0f6546140359a18b70138d8768afc6\"],\"C806\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\build_route.py\",\"5c7f2bbfd603efd66168b5731c4c0f54cf4503512b8f486efa4ee4fbd8400076\"],\"C807\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\build_route.txt\",\"5e95991882bfa45ed79aa493c637c6f30f6bd618b4d7ba42ab28deba39b6d4f7\"],\"C808\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\join_route27.py\",\"530648fe458c794d691cef6cb0e0bcb5f40fb20bf21abfe22b9337e785fb2841\"],\"C809\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\route.diff\",\"22d175ea6130a1e26971f61d7917f16cb3435516b5540e0443b02b02fb16c199\"],\"C810\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\check_route.py\",\"54a040f812a0a9255ac51eb4d7d3f8665a9d5394d5d0e29a96e6e965724ffde0\"],\"C811\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\doc_route.py\",\"47da9d9a30a19679395318cd636ca4eb900db9e787664ce94542b84c6fe19d9c\"],\"C812\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\PLAN_ROUTE_PC.md\",\"9dec879b078807517aca1a4f6285500f3d39a45a24bbc3d5861493ad2e1f60e0\"],\"C813\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\CLAIMS_PLAN_ROUTE_PC.txt\",\"869ce1774125d6f9b2a398924e45d6986da19351401b05efe3157c481d059a7a\"],\"C814\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\check_route.txt\",\"2743ad25438a6ca0e0783d1750346f34c9927ccbf1367ac02ae87fb782498b75\"],\"C815\":[\"cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt\\\\speed_route_pc_1227\\\\records\\\\doc_route_PLAN_ROUTE_PC.txt\",\"0128eca07ab59d2b1c48a3090cf068ca06b720364ecf9c1d3157ae339f195f1c\"]}")
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
rows=interval()
say("scope: current dispatch through last complete input at snapshot. Only command event inputs and stored local wrappers. Count",len(rows))
with (rec/"calls_route.tsv").open("x",encoding="utf8") as t:
    print("line","UTC","name","input_sha256","input_unmodified_JSON_string",sep="\t",file=t)
    for i,tm,n,c in rows:
        print(i,tm,n,sha(c.encode()),json.dumps(c,ensure_ascii=False),sep="\t",file=t)
        say("CALL",i,tm,n,sha(c.encode()),repr(c[:172]))
        hits+=emit(i,c)
for k,v in helpers.items():
    say("WRAPPER",k,v)
    hits+=emit(k,v)
say("lexical hits including literals",hits)
say("Static scan only, not a shell interpreter. Does not open any cited target. Prior scope already inventoried separately.")
say("Bound document tool dependencies and imports are not expanded. After cutoff: inspect own receipts, add handoff, run document gate, read receipts.")


def section(k):
    n=int(k[1:])
    if n in [800,801,802,803,709,720,721,722]:return ("前提","0")
    if n in [804,805,17,18,19,690,691,505,708]:return ("前提","0/1/3")
    if n in [806,807,808,809]:return ("前提","1/2/3")
    if n in [810,812,813,814,815]:return ("前提","2")
    if n==811:return ("工具","2/4")
    return ("背景","0/3")
with (rec/'premises_route.tsv').open('x',encoding='utf8') as t:
    def row(*x):print(*x,sep='\t',file=t)
    row('分类','支持章节','编号','具名来源','先前固定的摘要','用途')
    for k,(name,h) in items.items():
        n=int(k[1:])
        why='只核具名本机出处和字段，未执行旧件'
        if 800<=n<=801:why='新派发、旁证。准备脚本前只定位本机获准目录，正式核验见第零步'
        if n>=802:why='本次新增，见逐条调用'
        if n==808:why='本次只执行候选的路径函数'
        if n==810:why='本次计划后仅运行一次专项'
        row(*section(k),k,'T5\\'+name,h,why)
    row('工具','4','session',session,'-','本会话本批命令，见行区间')
    for f in ['scan_route.py','scan_route.txt','premises_route.tsv','calls_route.tsv']:
        row('工具','4','scan',rec/f,'-','扫描原件，摘要随文')
    for f in ['gate_all.py','review_rules.py','commit_gate.py']:
        row('工具','0/4','v6',root/'cl958_reviewer_tools_v6/r3'/f,'-','原文证入口和绑定工具按设计读取，未展开内部依赖')
    for k in ['research-core','research-analysis']:
        row('工具','0/4','scope',Path.home()/'.codex/skills'/k/'SKILL.md','-','本会话承接的原规范')
    row('工具','4','runtime','Python / PowerShell / V8 / built-in modules','-','宿主环境及已有工具模板，未运行旧验收')
    for f in ['HANDOFF_ROUTE_PC.md','CLAIMS_HANDOFF_ROUTE_PC.txt','records/doc_route_HANDOFF_ROUTE_PC.txt']:
        row('工具','4','after',home/f,'-','快照后拟交文证，沿原程序，以实出为准')
say('references',len(items),'plus tool and snapshot notes. No station activity in this dispatch.')
say('coverage observed',bool(rows),'expected',True)
ck('after',sha(src.read_bytes()),sys.argv[1])
