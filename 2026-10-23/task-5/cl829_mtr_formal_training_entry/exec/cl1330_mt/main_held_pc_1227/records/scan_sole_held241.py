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
    marker='现交原241保管岗独占短槽，按本单唯一实取，完成后归还。'.encode()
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
            if b[:43]<b'{"timestamp":"2026-12-26T17:56:00':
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
    return rows



helpers=json.loads("{\"ahl\":\"async (name,body)=>{const fn=load('ghld')+'/'+name;text(await tools.apply_patch('*** Begin Patch\\\\n*** Add File: '+fn+'\\\\n'+body.trimEnd().split('\\\\n').map(x=>'+'+x).join('\\\\n')+'\\\\n*** End Patch'));let h=(await tools.exec_command({cmd:\\\"(Get-FileHash -LiteralPath '\\\"+fn+\\\"').Hash\\\"})).output.trim().toLowerCase();store('hashhl'+name,h);text([name,h])}\",\"rhl\":\"async (name,cmd,n=2400)=>text(await tools.exec_command({cmd:\\\"Set-Location -LiteralPath '\\\"+load('ghld')+\\\"'\\\\npython -IB \\\"+name+\\\".py \\\"+load(\\\"hashhl\\\"+name+\\\".py\\\")+\\\"\\\\n$rc=$LASTEXITCODE\\\\n\\\"+(cmd||\\\"Get-Content -LiteralPath records/\\\"+name+\\\".txt -Encoding UTF8\\\")+\\\"\\\\nexit $rc\\\",yield_time_ms:25000,max_output_tokens:n}))\",\"readhl\":\"async(lines,n=3800)=>{const cmd=lines.map(([id,a=1,z=10000,re=''])=>{const f=load(\\\"heldref\\\")[id][0];return \\\"Write-Output '\\\"+id+\\\"'; $ln=0; Get-Content -LiteralPath '\\\"+f+\\\"' -Encoding UTF8 | ForEach-Object { $ln++; if ($ln -ge \\\"+a+\\\" -and $ln -le \\\"+z+\\\" -and $_ -match '\\\"+re+\\\"'){\\\\\\\"$ln $_\\\\\\\"}}\\\" }).join('\\\\n'); text(await tools.exec_command({cmd:\\\"$ErrorActionPreference='Stop'\\\\n\\\"+cmd,max_output_tokens:n}))}\"}")
pattern=re.compile(r"""(?i)(?:\b(?:remove-item|move-item|rm|rmdir|del|erase|mv|ssh|scp|sftp|rsync|kill|killall|stop-process|start-process|curl|invoke-webrequest|unlink|rmtree|sudo|robocopy|clear-content|set-content|truncate|remove-itemproperty|format-volume|shred)\b|git\s+(?:push|reset|clean|checkout|restore)|\bos\.(?:remove|replace|rename|system)\b|\.open\(['"](?:w|a)|\bwrite_(?:bytes|text)\b|\*\*\* (?:Delete|Update) File|(?:^|[;\s])(?:python|cmd|powershell)?\S*\s+(?:>|>>)\s*[A-Za-z0-9_.$'"/\\]+)""")
def emit(k,s):
    matches=list(pattern.finditer(s))
    for v in matches:say('MATCH',k,'offset',v.start(),repr(s[max(0,v.start()-50):v.end()+60]))
    return len(matches)
hits=0
rows=[x for x in interval() if x[0]>30524]
say("scope: current dispatch through last complete input at snapshot. Only command event inputs and stored local wrappers. Count",len(rows))
with (rec/"calls_sole_held241.tsv").open("x",encoding="utf8") as t:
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
say("Bound document tool dependencies and imports are not expanded. After cutoff: review local status and provide stop report only.")




admin=rec/'sole_held241_admin.txt'
ck('stopped evidence',sha(admin.read_bytes()),'3da47c9cb164966851798243a5f3b52c69c5ceaa32bbe5b3c77ce1cac0a09816')
step=rec/'step0_held241.txt'
ck('dispatch record',sha(step.read_bytes()),'93842a8565163ddbcb9d4d977bf11483e79fc40ad1243fca4392e7d6ef32b12e')
original=admin.read_text(encoding='utf8').splitlines()
body=step.read_text(encoding='utf8').splitlines()
with (rec/'premises_sole_held241.tsv').open('x',encoding='utf8') as t:
    def row(*x):print(*x,sep='\t',file=t)
    row('role','supports','file or command','basis')
    row('前提','0','cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_MAIN_HELD_241_20261227_r4.md','207a6bf70fabe15d4d3fe39292e9ab27f6eaa55433156a2191c81fa2001fc6a0')
    row('前提','0','cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_MAIN_HELD_241_20261227_r4.txt','97b96c47f3c124b648f96bf46ee58c6b128ff781bc0586944c7fe64a7c0168d0')
    for line in body:
        if re.match(r'^\d+ C\d+ \|',line):
            k,kind,name,pin=line.split(' | ')
            row('前提','0/1 '+k,name,'sha-only unless role exec, '+pin)
        if line.startswith('25 python '):row('前提','1',line,'原单第25行，本次外层实际命令')
    for name in ['step0_held241','before_held241','sole_held241_admin']:
        row('工具','0/1/2',rec/(name+'.py'),'current local source')
        row('前提','0/1/2',rec/(name+'.txt'),'raw local output')
    row('前提','1',rec/'sole_held241_outer.json','first output, rc=1')
    for path in ['request.txt','meta.json']:
        row('前提','1',root/'cl131_post_seed2_tools/phase_b/ssh_log/12742_10.4.42.241'/path,'local #12742 only; request lines 1-193, whole meta. port 22 timeout. No server observation.')
    row('工具','1',root/'cl131_post_seed2_tools/phase_b/ssh_log','name count, wrapper appends index.jsonl; no index read')
    private=root/'cl_mainline_private_20261226'
    target=private/'mtr_womd_main_held_1227'
    for path in [private,target,target/'once']:row('前提','2',path,'named ACL and path checks only, no listing')
    for path in ['stdout.txt','stderr.txt']:row('前提','2',target/'once'/path,'whole stream hash. stdout empty, stderr only fixed timeout match. No plaintext returned.')
    for path in ['MTR_F_MAIN_PRIVATE.tsv','HELD.tsv','proof.json']:row('前提','2',target/'once'/path,'missing per os.path.lexists on exact name, no directory list')
    row('工具','3',session,'sole Codex thread as above')
    for name in ['scan_sole_held241.py','scan_sole_held241.txt','premises_sole_held241.tsv','calls_sole_held241.tsv']:
        row('工具','3',rec/name,'present scan')
    row('工具','3','Python, native PowerShell, V8','bound receiver and wrapper followed by local stop report; no other station actions')
say('STOP only, no real data or server output in scan.')
ck('after',sha(src.read_bytes()),sys.argv[1])
