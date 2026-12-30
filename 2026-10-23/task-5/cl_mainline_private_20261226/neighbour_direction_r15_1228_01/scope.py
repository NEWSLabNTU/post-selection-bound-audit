from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='R15 local scientific discussion'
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
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') and '既然完整先验几乎不重复，能否利用预测器和学生本身的结构' in str(p):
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








for n in ["cl_mainline_private_20261226\\cl_mtr_womd_1227\\READING_MTR_S_CG_20261227.md","cl_mainline_private_20261226\\cl_dg_1227\\fit_bound.py","cl_mainline_private_20261226\\cl_dg_1227\\fit_bound.txt","cl_mainline_private_20261226\\cl_dg_1227\\prior_share.py","cl_mainline_private_20261226\\cl_dg_1227\\prior_share.txt","cl_mainline_private_20261226\\cl_dg_1227\\prior_share_exact.py","cl_mainline_private_20261226\\cl_dg_1227\\prior_share_exact.txt","cl_mainline_private_20261226\\cl_dg_1227\\menu_worlds.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl298_core.py","cl1329_keyan11\\da29\\r2\\collect_01\\fit29\\cl259_core.py","cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r15_THREE_TABLES_2.txt","cl_mainline_private_20261226\\cl_dg_1227\\CLAIMS_JUDGEMENT_CODEX_PRIOR_AND_MENU_20261228.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\basis.py","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\basis.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\raw_headers.py","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\raw_headers.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\receipt_family.py","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\receipt_family.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\basis_diff.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\basis_02.py","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\basis_02.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\refs.py","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\refs.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\replay.py","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\replay.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\directions.py","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\directions.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\toy_policy.py","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\records\\toy_policy.txt","cl_mainline_private_20261226\\neighbour_direction_r15_1228_01\\scope.py"]:
    print('bind',n,sha256(Path(n).read_bytes()).hexdigest())
for label in ['research-core','research-analysis']:
    skill=Path(r'C:\Users\12254\.codex\skills')/label/'SKILL.md'
    print('skill',label,sha256(skill.read_bytes()).hexdigest())
print('RESULT: PASS')