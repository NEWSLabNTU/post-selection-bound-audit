from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='Full prior certificate review'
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
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and '既然加入完整的 p_S 后矩阵可能奇异' in str(p):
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










for n in ["cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\premise.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\premise.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\witness.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\exact_cases.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\exact_cases.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\bench.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\bench_a.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\bench_b.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\raw_proposal.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\raw_proposal.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\raw_proposal_a.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\raw_proposal_a.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\bench_change.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\bench_change_a.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\bench_fix.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\bench_a_fix.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\bench_b_fix.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\replay_same.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\replay_same.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\corners.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\corners.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\hubertail.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\hubertail.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\direction25.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\direction25.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\all_tail.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\all_tail.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\scope.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\huber_large.py","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\records\\huber_large.txt","cl_mainline_private_20261226\\full_prior_r15_audit_1228_01\\scope_final.py"]:
    print('bind',n,sha256(Path(n).read_bytes()).hexdigest())
for label in ['research-core','research-analysis']:
    skill=Path(r'C:\Users\12254\.codex\skills')/label/'SKILL.md'
    print('skill',label,sha256(skill.read_bytes()).hexdigest())
print('RESULT: PASS')