from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='r6 give-way review. Synthetic and administrative only.'
active=False
pattern=re.compile(r'\b(?:Remove-Item|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
calls=[]
bad=[]
line_i=0
start=0
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if not active and b'3432be24b105a5978a1fee8a650a88ae20d61d1fd2c8fbcb063a882f78af276f' not in raw:continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and 'SUPP03_r6_THREE_TABLES.md' in str(p):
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
for n in ["intake.py","records\\intake.txt","records\\replay.txt","verify_r2.py","records\\verify_r2.txt","nested.py","records\\nested.txt","stable.py","records\\stable.txt","profile.py","records\\profile.txt","controls.py","records\\controls.txt","figure.py","records\\figure.txt","two_slopes.png","source.py","records\\source.txt","mtr_desk.py","records\\mtr_desk.txt","verify.py","records\\verify.txt","precision.py","records\\precision.txt","numerical_note.txt","difference.py","records\\difference.txt","trace.py"]:
    print('bind',n,sha256((folder/n).read_bytes()).hexdigest())