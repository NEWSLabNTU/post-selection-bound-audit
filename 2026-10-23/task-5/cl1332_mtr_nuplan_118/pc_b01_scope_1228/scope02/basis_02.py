"""PC-only appendix for the second 118 scope review. Do not follow evidence paths."""
from pathlib import Path
import json,hashlib,re
W=Path(__file__).resolve().parent
session=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
refs={
 "C13": "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
 "C1800": "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "C2455": "cl1332_mtr_nuplan_118/exec/APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md",
 "C2461": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_B10_CAUSE.md",
 "C2462": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_NEIGHBOURS.md",
 "C2591": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_PARALLEL_20261228.md",
 "C2592": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt",
 "C27": "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
 "C2905": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_T01_P01_B01.md",
 "C2907": "cl_mainline_coord_resume_20261226/takeover/DISPATCH_DEV08_B01_SCOPE_PC_20261228.md",
 "C2908": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_DEV08_B01_SCOPE_PC_20261228.txt",
 "C2910": "cl_mainline_coord_resume_20261226/takeover/PARALLEL_TASKS_AND_RECEIPTS_20261228.md",
 "C2920": "cl1332_mtr_nuplan_118/exec/score_gates/b10_float64.py",
 "C2921": "cl1332_mtr_nuplan_118/exec/score_gates/make_cause_start.py",
 "C2922": "cl1332_mtr_nuplan_118/exec/score_gates/neighbours.py",
 "C2923": "cl1332_mtr_nuplan_118/exec/supp01/tools/diag_full_s06.py",
 "C2924": "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/diag_map_selection_r2.py",
 "C2925": "cl_mainline_coord_resume_20261226/takeover/ADD_DEV08_PC_SOURCE_20261228.md",
 "C2926": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ADD_DEV08_PC_SOURCE_20261228.txt",
 "C3000": "cl_mainline_coord_resume_20261226/takeover/records/authorize_evidence_28.json",
 "C3004": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/REPORT_B01_PC_SCOPE_AND_STOP_01.md",
 "C3005": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/CLAIMS_REPORT_B01_PC_SCOPE_AND_STOP_01.txt",
 "C3013": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/source_display_stop01.json",
 "C3014": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/source_display_diag01.json",
 "C3015": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/source_display_original01.txt",
 "C3016": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/step0_add.txt",
 "C2429": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_SCORE_GATES.md",
 "C2457": "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
 "C2458": "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py",
 "C2620": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
 "C2621": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/COMPUTE_B01.sh",
 "C2801": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt",
 "C2854": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_P01.txt",
 "C2855": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/receive_early_P01.txt",
 "C2903": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md",
 "C2942": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/B01_HANDOFF.in.json",
 "C2943": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/READ_ONLY_PLAN.txt",
 "C2945": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/records/scope_links.txt",
 "C3020": "cl_mainline_coord_resume_20261226/takeover/CONTINUE_MTR_BOTH_LOCAL_20261228.md",
 "C3021": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CONTINUE_MTR_BOTH_LOCAL_20261228.txt",
 "C3022": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/step0_read02.py",
 "C3023": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/records/step0_read02.txt",
 "C3024": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/S08_DIAGNOSTIC_HANDOFF.in.json",
 "C3025": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/REVIEW_02.txt",
 "C3026": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/basis_02.py",
 "C3027": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/records/basis_02.txt"
}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (W/'records/basis_02.txt').open('x',encoding='utf-8') as out:
    def emit(*a):print(*a,file=out)
    emit('Source',session,'this dispatch only. Matched fragments are lexical, including code and quotations. No implied execution.')
    active=False
    n=0
    with session.open('rb') as f:
        for i,raw in enumerate(f,1):
            if b'"response_item"' not in raw[:180] or not raw.endswith(b'\n'):continue
            item=json.loads(raw)
            a=item['payload']
            if a.get('type') not in ('function_call','custom_tool_call'):continue
            s=str(a.get('input',a.get('arguments','')))
            if not active:active='CONTINUE_MTR_BOTH_LOCAL_20261228.md' in s and 'bcf' in s
            if not active:continue
            n+=1
            emit(i,item.get('timestamp'),a.get('name'),hashlib.sha256(s.encode()).hexdigest(),repr(s[:115]),'matched',re.findall(rx,s))
    emit('calls since marker',n,'only complete session lines through this scan. No inspection of other sessions or OS history.')
    emit('下列人工补足存储变量、聚合调用、引用和截点。上轮扫描随 C3004 留存。来源为本轮工具调用与明确使用的原凭据，只列本岗，不推及另一节。')
    emit('工具 本轮 T5 下只用本机，新建本目录和 records，读取点名文件或同会话缓存。PowerShell Get-Content -LiteralPath、Get-FileHash、目录建置及存在性定位、apply_patch 新建，未接站。')
    emit('工具 python -IB -X utf8 '+str(W/'step0_read02.py'))
    emit('工具 python -IB -X utf8 '+str(W/'basis_02.py'))
    emit('工具 C:/Users/12254/.codex/skills/research-core/SKILL.md、C:/Users/12254/.codex/skills/research-analysis/SKILL.md 沿本会话已读。')
    emit('工具 未覆盖后续仅本地成文 REPORT_B01_SCOPE_02.md、cl958_reviewer_tools_v6/r3/gate_all.py 与相邻 CLAIMS_REPORT_B01_SCOPE_02.txt、文件摘要及旁证回读。')
    groups={
        '前提 §0':[13,27,1800,2907,2908,2925,2926,3000,3004,3005,3013,3014,3015,3016,3020,3021,3023,2943],
        '前提 §1':[2429,2457,2458,2620,2621,2801,2854,2855,2903,2905,2942,2945,3024],
        '前提 §2':[2455,2457,2461,2462,2620,2920,2921,2922,2923,2924,3024,3025],
        '前提 §3':[2455,2458,2461,2462,2591,2592,2620,2621,2905,2920,2922,2923,3020,3024,3025],
        '工具':[3022,3026,3027]
    }
    for k,p in refs.items():emit(k,','.join(s for s,ids in groups.items() if int(k[1:]) in ids) or '背景',p)
    emit('缺证仅指未在原批内取得当前资源、版本、正式用途和原域材料实证。不以未读推断文件不存在。站端命令和新增 SSH 记录均无。')
