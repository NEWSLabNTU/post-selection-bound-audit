from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local transcript through captured offset, no access to other thread tools by this scanner.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='supp04 crossing and r5 review'
active=False
pattern=re.compile(r'\b(?:Directory\]::Delete|requests|claude_128_once|winreg|Remove-Item|send_message_to_thread|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once|english_only|require_escalated)\b',re.I)
calls=[]
bad=[]
line_i=0
start=0
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if line_i<=37310 or (not active and b'user' not in raw):continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and '既然固定不同的误差分布移动中心' in str(p):
            active=True
            start=line_i
        if not active:continue

        if p.get('type') in ('custom_tool_call','function_call'):
            arg=p.get('input') or p.get('arguments') or ''
            calls.append((line_i,p.get('name'),len(arg),sha256(arg.encode()).hexdigest(),pattern.findall(arg)))
print('start end',start,line_i,'malformed observed',bad,'expected []')
print('coverage from marker in source',active,'if marker absent cover manually')
for row in calls:print('tool line name chars sha256 pattern_hits',*row)
print('hits', [(k,l) for k,n,s,h,l in calls if l])
print('Nested helpers and calls after cutoff require manual accounting. Calls count',len(calls))
print('No other session, registration, data, product, or output examined by this scan.')

for label in ['research-core','research-analysis']:
    skill=Path(r'C:\Users\12254\.codex\skills')/label/'SKILL.md'
    print('skill',label,sha256(skill.read_bytes()).hexdigest())
skill=Path(r'C:\Users\12254\.codex\plugins\cache\openai-curated-remote\openai-developers\1.3.16\skills\openai-platform-api-key\SKILL.md')
print('skill',skill.name,'OpenAI API key',sha256(skill.read_bytes()).hexdigest())
print('END INVENTORY')