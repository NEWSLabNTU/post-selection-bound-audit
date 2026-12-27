from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='r7 split-slope investigation. Local design and simulations only.'
active=False
pattern=re.compile(r'\b(?:Remove-Item|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
calls=[]
bad=[]
line_i=0
start=0
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if not active and b'97e2e39c26b6b80ad715c6141da6d88428b7831f2b3c529a5eb7096270a7cc16' not in raw:continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and 'SUPP03_r7_THREE_TABLES.md' in str(p):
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
for n in ["basis.py","records\\basis.txt","premises.py","records\\premises.txt","records\\replay.txt","cycles.py","records\\cycles.txt","identical.py","records\\identical.txt","plateau.py","records\\plateau.txt","vectors.py","records\\vectors.txt","figure.py","records\\figure.txt","raw_figure.py","records\\raw_figure.txt","figure_note.txt","recover_plot_reference.py","records\\recover_plot_reference.txt","figure_r2.py","records\\figure_r2.txt","slope_limits.png","mixtures.py","records\\mixtures.txt","trace.py"]:
    print('bind',n,sha256((folder/n).read_bytes()).hexdigest())