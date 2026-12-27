from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='r11 review; approved administrative relay and empty directory removal only; synthetic science.'
active=False
pattern=re.compile(r'\b(?:Directory\]::Delete|Remove-Item|send_message_to_thread|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
calls=[]
bad=[]
line_i=0
start=0
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if not active and b'ca401504b7d6e5c74956f9f0c6c1560bfc0a0d1e23bcdcc2096b2cde73d2d7bb' not in raw:continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and 'SUPP03_r11_THREE_TABLES.md' in str(p):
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
for n in ["basis.py","records\\basis.txt","remove_empty.ps1","records\\empty_preview.txt","records\\empty_remove.txt","records\\replay.txt","qr_test.py","records\\qr_test.txt","swap_check.py","records\\swap_check.txt","dep.py","records\\dep.txt","joint.py","records\\joint.txt","anchor.py","records\\anchor.txt","moment.py","records\\moment.txt","trace.py"]:
    print('bind',n,sha256((folder/n).read_bytes()).hexdigest())