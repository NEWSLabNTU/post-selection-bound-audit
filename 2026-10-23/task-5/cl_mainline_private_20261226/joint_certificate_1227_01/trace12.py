from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='R12 extension, synthetic only, two authorized outside consultations (one 401 + authorized retry), one owner-directed relay.'
active=False
pattern=re.compile(r'\b(?:Directory\]::Delete|requests|ask_once|claude_once|claude_retry|winreg|Remove-Item|send_message_to_thread|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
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
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and '极大的正负权重' in str(p) and '2000' in str(p):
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
for n in ["preflight.py","records\\preflight.txt","PRIOR.md","QUESTION.md","ask_once.py","prior_binding.json","records\\dry.txt","sent.json","http.json","created.json","ANSWER.md","usage.json","records\\api.txt","pilot.cs","records\\quick.txt","records\\full.txt","records\\full4972.txt","matched_reason.txt","matched.cs","records\\matched3247.txt","records\\matched4972.txt","logic.py","records\\logic.txt","menu_witness.py","records\\menu_witness.txt","stress.cs","records\\stress.txt","stress_diag.py","records\\stress_diag.txt","stress_reason_diff.txt","stress_r2.cs","records\\stress_r2.txt","exact_ref.py","records\\exact_ref.txt","budget.py","records\\budget.txt","RUNS.txt","axes_scope.txt","axes_draft_note.txt","axes_signed.cs","records\\axes3247.txt","claude_once.py","claude_binding.json","records\\claude_prepare.txt","claude_sent.json","claude_http.json","claude_non200.json","records\\claude_once.txt","claude_retry.py","claude_retry_binding.json","records\\claude_retry_prepare.txt","claude_retry_sent.json","claude_retry_http.json","claude_retry_started.json","CLAUDE_RETRY_ANSWER.md","claude_retry_usage.json","records\\claude_retry_once.txt","basis12.py","axesbench.cs","trace12.py","r12check.py","records\\r12check.txt","relay_and_status.txt","probe_new.py","records\\probe_new.txt","records\\own_r12run.txt","time_sources.py","records\\time_sources.txt","r12_paired","r12_paired.py","records\\r12_paired.txt"]:
    print('bind',n,sha256((folder/n).read_bytes()).hexdigest())