from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='weights and directions, approved Claude retry'
active=False
pattern=re.compile(r'\b(?:Directory\]::Delete|requests|claude_128_once|winreg|Remove-Item|send_message_to_thread|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
calls=[]
bad=[]
line_i=0
start=0
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if not active and b'user' not in raw:continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and '折间缩放会造成假归因' in str(p):
            active=True
            start=line_i
        if not active:continue

        if p.get('type') in ('custom_tool_call','function_call'):
            arg=p.get('input') or p.get('arguments') or ''
            calls.append((line_i,p.get('name'),len(arg),sha256(arg.encode()).hexdigest(),pattern.findall(arg)))
print('start end',start,line_i,'malformed observed',bad,'expected []')
print('matched turn observed',active,'expected True')
if not active or bad:raise SystemExit(2)
for row in calls:print('tool line name chars sha256 pattern_hits',*row)
print('Nested helpers and calls after cutoff require manual accounting. Calls count',len(calls))
print('No other session, registration, data, product, or output examined by this scan.')





folder=Path(__file__).resolve().parent
for n in ["binding.py","records\\binding.txt","fixed_recipe.py","records\\fixed_recipe.txt","pairing.py","records\\pairing.txt","mirror.py","records\\mirror.txt","fable52_max_body.py","records\\fable52_max_body.txt","claude_128_once.py","claude_binding.json","records\\prepare128.txt","claude_sent.json","claude_http.json","claude_started.json","records\\retry128.txt","claude_usage.json","CLAUDE_ANSWER.md","trace14.py"]:
    print('bind',n,sha256((folder/n).read_bytes()).hexdigest())
for label in ['research-core','research-analysis']:
    skill=Path(r'C:\Users\12254\.codex\skills')/label/'SKILL.md'
    print('skill',label,sha256(skill.read_bytes()).hexdigest())
req=json.loads((folder/'claude_sent.json').read_bytes())
done=json.loads((folder/'claude_usage.json').read_bytes())
ans=(folder/'CLAUDE_ANSWER.md').read_bytes()
print('model, max_tokens, effort, packet digest observed',req['model'],req['max_tokens'],req['output_config']['effort'],req['source_sha'],'expected claude-fable-5-2 128000 max f00cad6d7cf96de9b6d2b4d9f593a5b64fc163eecee6fe0feff4669950d756a3')
assert (req['model'],req['max_tokens'],req['output_config']['effort'],req['source_sha'])==('claude-fable-5-2',128000,'max','f00cad6d7cf96de9b6d2b4d9f593a5b64fc163eecee6fe0feff4669950d756a3')
print('finish per API',done['stop_reason'],'saved answer SHA and bytes',sha256(ans).hexdigest(),len(ans),'expected',done['answer_sha'],done['bytes'])
assert sha256(ans).hexdigest()==done['answer_sha'] and len(ans)==done['bytes']
print('RESULT: PASS')