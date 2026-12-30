"""Codex session scan for the PC orders through the Windows boundary decision, plus explicit closure of dynamic tool paths."""
import json,hashlib,re,contextlib
from pathlib import Path
W=Path(__file__).resolve().parent
S=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
marker=b'PREP_J01_118_OWNER_CONDITION_AM28'
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (W/'records/scan_posix.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f):
    print('Codex PC session',S,'only, marker',marker.decode())
    print('scope complete function/custom calls after first marker through scan invocation as persisted. Signature is SHA256 of recorded call input. Match is lexical, not execution.')
    start=0;total=0;hit=0;last=0
    with S.open('rb') as stream:
        for i,raw in enumerate(stream,1):
            if not raw.endswith(b'\n'):continue
            if not start and marker in raw:start=i
            if not start or b'"response_item"' not in raw[:200]:continue
            item=json.loads(raw);a=item.get('payload',{})
            if a.get('type') not in ('function_call','custom_tool_call'):continue
            s=str(a.get('input',a.get('arguments','')))
            found=re.findall(rx,s)
            hit+=bool(found);total+=1;last=i
            print(i,item.get('timestamp'),a.get('name'),hashlib.sha256(s.encode()).hexdigest(),repr(s[:92]),'matched',found)
    print('first marker',start,'last complete call',last,'calls',total,'lexical hits',hit)
    print("""Manual supplement. Paths relative to T5. Includes dynamic bindings, reads by the named scripts and outputs. No server command or new SSH event.
前提 §0 cl_mainline_coord_resume_20261226/takeover/PREP_J01_118_OWNER_CONDITION_AM28.md
前提 §0 cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_J01_118_OWNER_CONDITION_AM28.txt
C1 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/HANDOFF_CAUSE_118_28.md 前提 §0
C9 cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md 前提 §0
C11 cl_mainline_coord_resume_20261226/takeover/records/owner_28am_mtr.json 前提 §0
C27 cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv 前提 §0
C2462 cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_NEIGHBOURS.md 前提 §1–2
C3166 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/PLAN_CHECK28.txt 前提 §1–2
C3308 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01_reconcile01.txt 前提 §1–2
C3516 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/LINKED_J01.sh.in 前提 §1–2
C3529 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01.txt 前提 §1–2
C3580 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01_flags01.txt 前提 §1–2
C3587 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_F01.txt 前提 §1–2
C3588 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/receive_F01.txt 前提 §1–2
C2042 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py 前提 §3
C2043 cl820_labdrive_loader/exec/transport.py 前提 §3
C3408 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_D01.sh 前提 §1–2
C3251 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01.txt 前提 §1–2
C3293 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/READ_EXISTING_G01.sh 前提 §1–2
C3519 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/test_parents.txt 前提 §1–2
C3521 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/PENDING_F01.sh 前提 §1–2
C3524 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/bind_pending_J01.py 前提 §3
C3530 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/receive_D01_r2.txt 前提 §1–2
C3541 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/READ_D01_FLAGS.sh 前提 §1–2
C3545 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/receive_flags.txt 前提 §1–2
C3542 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/test_flags.txt 前提 §1–2
C2457 cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py 前提 §1–2
C2922 cl1332_mtr_nuplan_118/exec/score_gates/neighbours.py 前提 §1–2
C3312 cl_mainline_coord_resume_20261226/takeover/ACCEPT_G01_RECOVERED_EVIDENCE_20261228_r2.md 前提 §1–2
C3522 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/receive_FJ.py 前提 §3
C2 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/CLAIMS_HANDOFF_CAUSE_118_28.txt 前提 §0
C8 cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt 前提 §0
C3538 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/build_flags.py 背景 前次工作范围与程序界面
C3513 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/test_parents.py 背景 前次工作范围与程序界面
C3076 cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/REPORT_B01_SCOPE_02.md 背景 前次工作范围与程序界面
C3167 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/check28.py 背景 前次工作范围与程序界面
C3086 cl_mainline_coord_resume_20261226/takeover/PREP_APPROVED_08_DIAGNOSTIC_20261228.md 背景 前次工作范围与程序界面
C3435 cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/make28.py 背景 前次工作范围与程序界面
工具 C:/Users/12254/.codex/skills/research-core/SKILL.md
工具 C:/Users/12254/.codex/skills/research-analysis/SKILL.md
工具 cl635_skills_release_active/ENVIRONMENT.md
工具 Test-Path delivery-gate-procedure/SKILL.md only (not opened). Local Python command lookup, NumPy module availability and own rollout metadata.
工具 Get-Content, Test-Path, Get-FileHash, Get-Item, New-Item (new PC records only), Get-Command, Select-Object, functions.exec/apply_patch and Python -IB -X utf8. No original edited.
背景 Past references only in existing documents remain unopened except as itemized. Prior logs C3251, C3308, C3529, C3580, C3587 used as PC receipts only. No listing of protected locations.
Local paths below relative to cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_j01_owner_pc28.
工具 step0.py, records/step0.txt 前提 §0
前提 §1 PLAN_J01_PC28.txt, build28.py, records/build28.txt, join28.py, bridge28.py, PENDING_J01.sh, join28.diff
前提 §1–2 test28.py, records/test28.txt, receive28.py (imported for synthetic config)
前提 §2 records/synthetic_clean/judgment.json, stdout.txt and stderr.txt in that same directory. Only this synthetic PC child. No real input.
工具 raw_stop28.py, records/raw_stop28.txt 前提 §2
工具 scan_stop28.py and records/scan_stop28.txt. Original evidence also applies to the first stage of this handoff.
前提 §0 first STOP_J01_PC28.md and CLAIMS_STOP_J01_PC28.txt (documentary refusal preserved).
工具 cl958_reviewer_tools_v6/r3/gate_all.py and bound subtools (own report and receipt only).
前提 §0 cl_mainline_coord_resume_20261226/takeover/J01_PC_WINDOWS_TO_POSIX_AM28.md
前提 §0 cl_mainline_coord_resume_20261226/takeover/CLAIMS_J01_PC_WINDOWS_TO_POSIX_AM28.txt
前提 §0 cl_mainline_coord_resume_20261226/takeover/records/ENGINEERING_DELEGATION_AM28.json
工具 §0 step0_posix.py. 前提 §0 records/step0_posix.txt (correction order C8/9/11/20/21/27/61-73/80/2457/3516 plus both skills).
前提 §1 CAUSE_PC_POSIX28.txt, PLAN_POSIX28.txt, test28_posix.py, boundary_posix.py, test28_posix.diff, records/boundary_before.txt.
前提 §2 records/test28_posix.txt, records/boundary_after.txt, records/synthetic_posix_{clean,N1,N2,N3,N4}/{stdout.txt,stderr.txt,judgment.json}. PC synthetic only.
前提 §3 COMMANDS_POSIX28.txt. The last two shell command forms in it are proposed ONLY. J01 not sent and PC real receipt not invoked.
工具 scan_posix.py, records/scan_posix.txt. Session log used only for this local scan. After snapshot only handoff writing, hashes, local documentary gate and receipt readback. No new external access.""")
    print('self',hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
