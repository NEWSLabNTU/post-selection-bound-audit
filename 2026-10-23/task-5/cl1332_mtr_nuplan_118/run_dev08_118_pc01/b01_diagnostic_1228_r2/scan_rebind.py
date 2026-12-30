"""Bound to this Codex session only. No references in the session are followed."""
from pathlib import Path
import json,hashlib,re
W=Path(__file__).resolve().parent
session=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
refs={
 "C13": "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
 "C1800": "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "C2461": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_B10_CAUSE.md",
 "C2462": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_NEIGHBOURS.md",
 "C2591": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_PARALLEL_20261228.md",
 "C2592": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt",
 "C2650": "cl_mainline_coord_resume_20261226/takeover/RECEIPT_118_PARALLEL_START_20261228_r2.md",
 "C27": "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
 "C2905": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_T01_P01_B01.md",
 "C2906": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/CLAIMS_REPORT_DEV08_T01_P01_B01.txt",
 "C3000": "cl_mainline_coord_resume_20261226/takeover/records/authorize_evidence_28.json",
 "C3050": "cl_mainline_mtr_nuplan_dev_20261226/GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md",
 "C3066": "cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md",
 "C3067": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt",
 "C3076": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/REPORT_B01_SCOPE_02.md",
 "C3077": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/CLAIMS_REPORT_B01_SCOPE_02.txt",
 "C3083": "cl_mainline_coord_resume_20261226/takeover/records/owner_08_B01_P01_28.json",
 "C3084": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/S08_DIAGNOSTIC_HANDOFF.in.json",
 "C3085": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/REVIEW_02.txt",
 "C2620": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
 "C2457": "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
 "C2920": "cl1332_mtr_nuplan_118/exec/score_gates/b10_float64.py",
 "C2922": "cl1332_mtr_nuplan_118/exec/score_gates/neighbours.py",
 "C2923": "cl1332_mtr_nuplan_118/exec/supp01/tools/diag_full_s06.py",
 "C2924": "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/diag_map_selection_r2.py",
 "C2801": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt",
 "C2042": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py",
 "C2043": "cl820_labdrive_loader/exec/transport.py",
 "C2463": "cl1332_mtr_nuplan_118/exec/s08_seed/tools/ledger_4090_s08_pc.py",
 "C3300": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/checks28.py",
 "C3301": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/resources_08.py",
 "C3302": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/stage28.py",
 "C3303": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/ENV_118_08.sh",
 "C3086": "cl_mainline_coord_resume_20261226/takeover/PREP_APPROVED_08_DIAGNOSTIC_20261228.md",
 "C3164": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/REQ_D01.sh",
 "C3165": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/REQ_G01.sh",
 "C3166": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/PLAN_CHECK28.txt",
 "C3168": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/records/check28.txt",
 "C3180": "cl_mainline_coord_resume_20261226/takeover/ORDER_118_D01_G01_PARALLEL_20261228_r3.md",
 "C3181": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_D01_G01_PARALLEL_20261228_r3.txt",
 "C3196": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_D01.txt",
 "C3197": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_G01.txt",
 "C3198": "cl_mainline_coord_resume_20261226/takeover/NEW_ENV_BINDING_AND_SCAN_28_20261228.md",
 "C3199": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_NEW_ENV_BINDING_AND_SCAN_28_20261228.txt",
 "C2048": "cl776_server118_survey/exec/records/known_hosts_118_ed25519",
 "C3163": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_diag_118_env28.txt",
 "C3167": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/check28.py",
 "C3087": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_APPROVED_08_DIAGNOSTIC_20261228.txt",
 "C3119": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/ENV_118_08.sh",
 "C3136": "cl_mainline_coord_resume_20261226/takeover/ORDER_118_ENV_B01_ONLY_20261228_r4.md",
 "C3137": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_ENV_B01_ONLY_20261228_r4.txt",
 "C3400": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/step0_rebind28.py",
 "C3401": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/step0_rebind28.txt",
 "C3402": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/PLAN_REBIND28.txt",
 "C3403": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/PLAN_REBIND28_v2.txt",
 "C3404": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/make_r2.py",
 "C3405": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/make_r2.txt",
 "C3406": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/full_entry_r2.py",
 "C3407": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/full_entry_r2.txt",
 "C3408": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_D01.sh",
 "C3409": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_G01.sh",
 "C3410": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_F01.sh.in",
 "C3411": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_J01.sh.in",
 "C3412": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/bindings_r2.diff",
 "C3413": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/scan_rebind.py",
 "C3414": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/scan_rebind.txt",
 "C3420": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/REQ_F01.sh.in",
 "C3421": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/REQ_J01.sh.in",
 "C3422": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/step0_env28.py",
 "C3423": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/records/step0_env28.txt",
 "C3424": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/receive_env28.py",
 "C3425": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/records/receive_env28.txt",
 "C3426": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/step0_DG28.py",
 "C3427": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/records/step0_DG28.txt",
 "C3428": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/step0_diagnostic.py",
 "C3429": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/records/step0_diagnostic.txt",
 "C3430": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/record_display.py",
 "C3431": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/records/display_js01.jsonl",
 "C3432": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/DISPLAY_DIFF_02.txt",
 "C3433": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/display_js02.js",
 "C3434": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/records/display_js02.txt",
 "C3435": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/make28.py",
 "C3436": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/included.diff",
 "C3437": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/records/build28.txt",
 "C3438": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/checks28.py",
 "C3439": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/resources_08.py",
 "C3440": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/stage28.py"
}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (W/'records/scan_rebind.txt').open('x',encoding='utf-8') as out:
    def emit(*a):print(*a,file=out)
    emit('Source',session,'complete Codex tool-call records for the original PC prep, administrative query, failed pair and rebind, not whole history. Lexical only. No transitive reads.')
    active=False
    n=0
    with session.open('rb') as f:
        for i,raw in enumerate(f,1):
            if b'"response_item"' not in raw[:180] or not raw.endswith(b'\n'):continue
            item=json.loads(raw)
            a=item['payload']
            if a.get('type') not in ('function_call','custom_tool_call'):continue
            s=str(a.get('input',a.get('arguments','')))
            if not active:active='PREP_APPROVED_08_DIAGNOSTIC_20261228.md' in s and 'efile' in s
            if not active:continue
            n+=1
            emit(i,item.get('timestamp'),a.get('name'),hashlib.sha256(s.encode()).hexdigest(),repr(s[:96]),'matched',re.findall(rx,s))
    emit('Calls',n,'complete lines from PC preparation marker up to this scan. Independent 06/07 report commands interleaved, not an 08 action.')
    emit('人工补足原会话动态函数、前台命令、已知材料和扫描后事项。脚本扫描词只表示命中，不推断曾被执行。')
    emit('工具 本机 Get-Content -LiteralPath、Get-FileHash、Test-Path、Select-String 按名取用，V8 缓存、建新目录、apply_patch 新建纸面和工具。原审批脚本依自身绑定取件。')
    emit('工具 沿用已读 C:/Users/12254/.codex/skills/research-core/SKILL.md 与 C:/Users/12254/.codex/skills/research-analysis/SKILL.md。')
    emit('背景 06、07 同期独立本机文证 HANDOFF_ADMIN28.md 与回执，详见 prestart_admin_1228/records/audit_admin28.txt 及相邻原报告，无 241 行动。')
    for k in ('C3428','C3430','C3435','C3167','C3422','C3424','C3426','C3400','C3404','C3406','C3413'):emit('工具 python -IB -X utf8',refs[k])
    emit('工具 显示缓存故障及补齐记录 C3430 至 C3434 为独立原件，非科研脚本。')
    emit('实际旧令 118 原口独立一次，站端首句见请求首行，保留 SSH 合流和本机的真实退出。新版本未发。')
    emit('前提 §1 台北 2026-12-28 01:36:41–42 局部与原口退出均为 0 合流 1–10 行',refs['C3163'],"python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\ENV_118_08.sh dev08_diag_118_env28.txt --timeout 120")
    emit('前提 §1 台北 2026-12-28 01:40:40–41 局部与原口退出均为 1 合流 1–11 行',refs['C3197'],"python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\REQ_G01.sh dev08_cause28_G01.txt --timeout 28800")
    emit('前提 §1 台北 2026-12-28 01:40:40–41 局部与原口退出均为 1 合流 1–11 行',refs['C3196'],"python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228\\REQ_D01.sh dev08_cause28_D01.txt --timeout 28800")
    emit('工具 截止后仅本稿 HANDOFF_REBIND28.md、cl958_reviewer_tools_v6/r3/gate_all.py 和同目录 CLAIMS_HANDOFF_REBIND28.txt、文件摘要与回读。后续如另派发则另记。')
    groups={'前提 §0':[13,27,1800,2591,3000,3083,3086,3087,3180,3181,3198,3199,3400,3401,3428,3429],
            '前提 §1':[2042,2043,2048,3119,3136,3137,3163,3164,3165,3166,3167,3168,3180,3181,3196,3197,3401,3422,3423,3424,3425,3426,3427,3430,3431,3432,3433,3434,3435,3436,3437,3438,3439,3440],
            '前提 §2':[2461,2462,2591,2905,3076,3086,3164,3165,3166,3168,3198,3402,3403,3404,3405,3406,3407,3408,3409,3410,3411,3412,3420,3421],
            '前提 §3':[1800,3086,3180,3198,3403,3406,3407,3413,3414],
            '工具':[2042,2043,3167,3400,3404,3406,3413,3422,3424,3426,3428,3430,3433,3435]}
    for k,p in refs.items():emit(k,','.join(s for s,ids in groups.items() if int(k[1:]) in ids) or '背景',p)
    emit('缺项为新任务实发权和对应实退等当时未获得证据，不据此断言任何站点原件不存在。不列站点或任务根目录。')
