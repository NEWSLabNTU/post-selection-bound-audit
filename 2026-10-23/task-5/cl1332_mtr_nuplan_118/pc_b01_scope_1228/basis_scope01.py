"""Self-session only. Limit to current dispatch; references supplied by call site."""
from pathlib import Path
import json,hashlib,re
W=Path(__file__).resolve().parent
session=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
refs={
 "C13": "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
 "C1800": "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "C2400": "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md",
 "C2401": "cl_mainline_second_use_20261226/CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt",
 "C2429": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_SCORE_GATES.md",
 "C2457": "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
 "C2458": "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py",
 "C2461": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_B10_CAUSE.md",
 "C2591": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_PARALLEL_20261228.md",
 "C2592": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt",
 "C2620": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
 "C2621": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/COMPUTE_B01.sh",
 "C2622": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/PLAN_B01_28.txt",
 "C2650": "cl_mainline_coord_resume_20261226/takeover/RECEIPT_118_PARALLEL_START_20261228_r2.md",
 "C2651": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_118_PARALLEL_START_20261228_r2.txt",
 "C27": "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
 "C2700": "cl_mainline_coord_resume_20261226/takeover/records/owner_queue_28.json",
 "C2801": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt",
 "C2854": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_P01.txt",
 "C2855": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/receive_early_P01.txt",
 "C2903": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md",
 "C2904": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/CLAIMS_REPORT_DEV08_I01_r2.txt",
 "C2905": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_T01_P01_B01.md",
 "C2906": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/CLAIMS_REPORT_DEV08_T01_P01_B01.txt",
 "C2455": "cl1332_mtr_nuplan_118/exec/APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md",
 "C2462": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_NEIGHBOURS.md",
 "C2907": "cl_mainline_coord_resume_20261226/takeover/DISPATCH_DEV08_B01_SCOPE_PC_20261228.md",
 "C2908": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_DEV08_B01_SCOPE_PC_20261228.txt",
 "C2920": "cl1332_mtr_nuplan_118/exec/score_gates/b10_float64.py",
 "C2921": "cl1332_mtr_nuplan_118/exec/score_gates/make_cause_start.py",
 "C2922": "cl1332_mtr_nuplan_118/exec/score_gates/neighbours.py",
 "C2923": "cl1332_mtr_nuplan_118/exec/supp01/tools/diag_full_s06.py",
 "C2924": "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/diag_map_selection_r2.py",
 "C2930": "cl_mainline_coord_resume_20261226/takeover/ADD_DEV08_PC_SOURCE_20261228.md",
 "C2931": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ADD_DEV08_PC_SOURCE_20261228.txt",
 "C2940": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/step0_scope.py",
 "C2941": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/step0_scope.txt",
 "C2942": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/B01_HANDOFF.in.json",
 "C2943": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/READ_ONLY_PLAN.txt",
 "C2944": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope_links.py",
 "C2945": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/scope_links.txt",
 "C2946": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/step0_add.py",
 "C2947": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/step0_add.txt",
 "C2948": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/source_display_stop01.json",
 "C2949": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/source_display_diag01.json",
 "C2950": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/source_display_original01.txt"
}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (W/'records/basis_scope01.txt').open('x',encoding='utf-8') as out:
    def emit(*args):print(*args,file=out)
    emit('Source:',session,'current PC-only dispatch sequence. Calls only. Do not infer shell actions from quoted fragments.')
    active=False
    n=0
    with session.open('rb') as f:
        for i,raw in enumerate(f,1):
            if b'"response_item"' not in raw[:180] or not raw.endswith(b'\n'):continue
            item=json.loads(raw)
            a=item['payload']
            if a.get('type') not in ('function_call','custom_tool_call'):continue
            s=str(a.get('input',a.get('arguments','')))
            if not active:
                active=('load(' + "'tk28'" + '),load(' + "'w'" + '),load(' + "'p'") in s or ('store('+"'b0f'") in s
            if not active: continue
            n+=1
            emit(i,item.get('timestamp'),a.get('name'),hashlib.sha256(s.encode()).hexdigest(),repr(s[:108]),'matched',re.findall(rx,s))
    emit('calls seen since marker',n,'; no complete-host visibility inferred. A call may wrap multiple commands.')
    emit('Manual expansion for stored JS references and suppressed source literals. Scope is restricted to this dispatch.')
    emit('工具 Get-Content -LiteralPath, Test-Path, Get-FileHash, Get-Date, New-Item on new directory and records, apply_patch. No remote commands. Original field receipts are PC references only.')
    emit('工具 C:/Users/12254/.codex/skills/research-core/SKILL.md and research-analysis/SKILL.md. Old helper source templates in cl1332_mtr_nuplan_118/run_dev08_118_pc01: step0_docs.py, basisfollow08run.py.')
    emit('工具 Commands from T5: python -IB -X utf8 '+str(W/'step0_scope.py')+' ; python -IB -X utf8 '+str(W/'scope_links.py')+' ; python -IB -X utf8 '+str(W/'step0_add.py'))
    emit('停报证据 same call attempted Get-Content -LiteralPath undefined -Raw -Encoding utf8 twice from T5 (intended C2921, C2920); both rc=1, no contents. Full output and cause in C2948-50. No remedial read in this segment.')
    groups={
        '前提 §0':[13,1800,2591,2592,27,2700,2907,2908,2930,2931,2941,2947],
        '前提 §1':[2457,2458,2620,2621,2650,2801,2903,2904,2905,2906,2942,2943,2945],
        '前提 §2':[2429,2457,2458,2461,2620,2622,2801,2854,2855,2903,2905,2942,2943,2945],
        '前提 §3 停报':[2947,2948,2949,2950],
        '工具':[2940,2944,2946],
        '背景 只核摘要，源码或报告尚未审':[2455,2462,2920,2921,2922,2923,2924]
    }
    for k,p in refs.items():emit(k,','.join(s for s,ids in groups.items() if int(k[1:]) in ids) or '背景',p)
    emit('工具 自身、底单和文证工具 cl958_reviewer_tools_v6/r3/gate_all.py。后接本机成文、既有门禁及本机回读。应有缺项为未核定的适用性和许可，不作任何该单未点名的文件存否判断。')
