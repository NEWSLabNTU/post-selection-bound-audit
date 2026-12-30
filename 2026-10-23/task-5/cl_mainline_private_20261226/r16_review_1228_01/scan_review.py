from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='R16 independent read-only analysis and authorised administrative relay'
active=False
pattern=re.compile(r'\b(?:Directory\]::Delete|requests|claude_128_once|winreg|Remove-Item|send_message_to_thread|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
calls=[]
bad=[]
line_i=0
start=0
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if line_i<=26723 or (not active and b'user' not in raw):continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and '第十五版不该签' in str(p):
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










for n in ["cl_mainline_private_20261226\\r16_review_1228_01\\step0.py","cl_mainline_private_20261226\\r16_review_1228_01\\records\\step0.txt","cl_mainline_private_20261226\\r16_review_1228_01\\extra.py","cl_mainline_private_20261226\\r16_review_1228_01\\records\\extra.txt","cl_mainline_private_20261226\\r16_review_1228_01\\admin_cues.py","cl_mainline_private_20261226\\r16_review_1228_01\\records\\admin_cues.txt","cl_mainline_private_20261226\\r16_review_1228_01\\review_axis.py","cl_mainline_private_20261226\\r16_review_1228_01\\review_axis_r2.py","cl_mainline_private_20261226\\r16_review_1228_01\\records\\review_axis_r2.txt","cl_mainline_private_20261226\\r16_review_1228_01\\records\\feas.txt","cl_mainline_private_20261226\\r16_review_1228_01\\records\\twins.txt","cl_mainline_private_20261226\\r16_review_1228_01\\mc_direction.py","cl_mainline_private_20261226\\r16_review_1228_01\\records\\mc_direction.txt","cl_mainline_private_20261226\\r16_review_1228_01\\scan_review.py"]:
    print('bind',n,sha256(Path(n).read_bytes()).hexdigest())
for label in ['research-core','research-analysis']:
    skill=Path(r'C:\Users\12254\.codex\skills')/label/'SKILL.md'
    print('skill',label,sha256(skill.read_bytes()).hexdigest())
print('RESULT: PASS')
