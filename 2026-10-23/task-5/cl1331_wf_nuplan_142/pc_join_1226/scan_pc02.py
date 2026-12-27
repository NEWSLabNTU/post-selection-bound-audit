"""This Codex task only, tool inputs, no transcript content or tool payload export."""
from pathlib import Path
import ast, hashlib, json, re
HERE=Path(__file__).resolve().parent
ROLL=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl'
START=16832
digest=lambda b:hashlib.sha256(b).hexdigest()
actions=re.compile(r'(?im)(?:^|[;|&\x60\n])\s*((?:Get|Test|Select|ConvertFrom|Split|Join|Measure|Format|ForEach|New|Remove|Set|Move|Start|Stop|Clear|Copy|Out)-[a-z]+|python3?|ssh|sudo|chmod|rm|mv|del|rmdir|kill|git|scp|sh|bash|wsl|exit)\b')
bad=re.compile(r'(?i)^(?:Remove-|Move-|Clear-|Stop-|Set-|Start-|ssh|sudo|chmod|rm|mv|del|rmdir|kill|git|scp|sh$|bash|wsl)')
with (HERE/'records/scan02.txt').open('x',encoding='utf8') as f:
    def p(*x):print(*x,file=f)
    p('Codex source',ROLL,'first line',START,'response_item tool inputs only. No other session or transcript export.')
    n=hits=literal=0
    with ROLL.open('rb') as trace:
        for line,raw in enumerate(trace,1):
            if line>17216:break
            if line<START or not raw.endswith(b'\n'):continue
            if b'custom_tool_call' not in raw and b'function_call' not in raw:continue
            item=json.loads(raw)
            if item['type']!='response_item':continue
            x=item['payload']
            if x['type'] not in ('custom_tool_call','function_call'):continue
            code=x.get('input',x.get('arguments',''))
            heads=actions.findall(code)
            patch=re.findall(r'\*\*\* (?:Update|Add) File: ([^\\\n\x60]+)|[\'"]addJ[\'"]\)\)\([\'"]([a-zA-Z0-9_.]+)',code)
            writes=[a or b for a,b in patch if a or b]
            literal+=sum(1 for q in heads if bad.search(q))
            # Distinguish text passed to addJ from a shell call on the same line/block.
            shell=code
            if writes and "addJ" in code and "String.raw\x60" in code:
                left,body=code.split("String.raw\x60",1)
                shell=left+body.split("\x60)",1)[-1]
            suspect=[q for q in actions.findall(shell) if bad.search(q)]
            if re.search(r'(?m)^\*\*\* (Delete File|Move to):',code):suspect.append('patch removal')
            hits+=len(suspect)
            n+=1
            p(line,x['name'],digest(code.encode()),'heads',heads,'drafts',writes,
              'coordinator_send',bool(re.search(r'eval\(load\([\'"]main26',code)),'flag',suspect)
    p('all literal matches',literal,'original observation',27)
    p('End line',17216,'tool calls',n,'destructive/remote head matches observed',hits,'expected 0')
    p('Manual: runJ=PowerShell exec_command; addJ=Add File under HERE. Tool messages to coordinator, not delegation.')
    p('Source reference by role. Numbers refer to report sections; all named reads also in source.txt.')
    for l in (HERE/'records/source.txt').read_text('utf8').splitlines():
        if ' T5\\' not in l:continue
        tag,path=l.split(' observed ')[0].split(' ',1)
        role=('background' if tag in ('C27','C41','C49','C62','C72','C74','all_pc','fixture','joint_fixture','flow_fixture')
              else 'premise 0,1,2,3' if tag in ('C04','C05','C16','C17','C18','C35','C71','C73','flow','post','link','joint')
              else 'premise 1,3' if tag in ('C36','three','daily3','cal2','core','six','sections')
              else 'premise 3' if tag in ('after','choice') else 'premise 1,2,3')
        p(role,tag,path,l.split(' observed ')[1].split()[0])
    p('premise 0 cl_mainline_coord_resume_20261226/takeover/DISPATCH_WF_NUPLAN_JOIN_PC_20261226.md + CLAIMS (source.txt L1-5)')
    p('tools: research-core and research-analysis SKILL.md, cl635_skills_release_active/ENVIRONMENT.md, cl958_reviewer_tools_v6/r3/{README_v6.md,commit_gate.py,gate_all.py,review_rules.py}, cl836_reviewer_superseded_check/superseded_check.py, cl834_reviewer_dispatch_conflict_check/handover_digest.py; background wf_final_synth26/pc01/scan26.py')
    p('Current folder. Python AST coverage for own scripts, generated variants included.')
    for k in ('prepare_sources.py','three_join.py','transfer_join.py','cosine_join.py','final_join.py',
              'join_pc.py','synthetic_join.py','scan_pc.py','scan_values.py','scan_pc02.py','ACCEPTANCE.md','changes.diff','pins.tsv',
              'records/source.txt','records/synthetic.txt'):
        b=(HERE/k).read_bytes()
        p('tool' if k in ('prepare_sources.py','scan_pc.py') else 'premise 0-3',k,digest(b),len(b.splitlines()))
        if k.endswith('.py'):
            z=[(a.lineno,ast.unparse(a.func)) for a in ast.walk(ast.parse(b)) if isinstance(a,ast.Call)]
            p('danger observed',[(n,q) for n,q in z if q.split('.')[-1] in
                {'unlink','remove','move','rmdir','rmtree','rename','system','kill','Popen','execve','chmod','truncate','chown'}],'expected []')
            p('review',[(n,q) for n,q in z if q in ('exec','compile','open') or q.endswith(('.open','.mkdir','.read_bytes','.write_bytes','.write_text'))])
    p('Manual limits: interpreter, dynamic tool/alias expansion and imported packages not recursively scanned. Only pinned pure modules execute.')
    p('Manual execution: python -IB -X utf8 prepare_sources.py, synthetic_join.py, scan_pc.py, scan_values.py, scan_pc02.py. New dirs/files only. Original POSIX commands and SSH logs: none.')
    p('Out of scan: report assembly, gate_all.py for the report, adjacent receipt and records/gate.txt, local readback and final coordinator message.')
