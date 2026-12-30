"""Bound to this Codex session only. No references in the session are followed."""
from pathlib import Path
import json,hashlib,re
W=Path(__file__).resolve().parent
session=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
refs={
 "C13": "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
 "C1800": "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "C2591": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_PARALLEL_20261228.md",
 "C27": "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
 "C3000": "cl_mainline_coord_resume_20261226/takeover/records/authorize_evidence_28.json",
 "C3083": "cl_mainline_coord_resume_20261226/takeover/records/owner_08_B01_P01_28.json",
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
 "C2042": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py",
 "C2043": "cl820_labdrive_loader/exec/transport.py",
 "C2048": "cl776_server118_survey/exec/records/known_hosts_118_ed25519",
 "C2461": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_B10_CAUSE.md",
 "C2462": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_NEIGHBOURS.md",
 "C2905": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_T01_P01_B01.md",
 "C3076": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/REPORT_B01_SCOPE_02.md",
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
 "C3440": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228/stage28.py",
 "C2592": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt",
 "C3229": "cl_mainline_coord_resume_20261226/takeover/ORDER_118_CAUSE28_NEW_ROOT_20261228.md",
 "C3251": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01.txt",
 "C3257": "cl_mainline_coord_resume_20261226/takeover/PREP_RECONCILE_G01_PARENTS_20261228.md",
 "C3278": "cl_mainline_coord_resume_20261226/takeover/records/audit_starts28_27.txt",
 "C3293": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/READ_EXISTING_G01.sh",
 "C3294": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/PLAN_EXISTING_G01.txt",
 "C3295": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/test_existing.txt",
 "C3300": "cl_mainline_coord_resume_20261226/takeover/READ_118_G01_EXISTING_ONLY_20261228.md",
 "C3301": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_READ_118_G01_EXISTING_ONLY_20261228.txt",
 "C3308": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01_reconcile01.txt",
 "C3309": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/step0_existing_order.txt",
 "C3310": "cl_mainline_coord_resume_20261226/takeover/records/audit_geometry_received28_27.py",
 "C3311": "cl_mainline_coord_resume_20261226/takeover/records/audit_geometry_received28_27.txt",
 "C3230": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_CAUSE28_NEW_ROOT_20261228.txt",
 "C3258": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_RECONCILE_G01_PARENTS_20261228.txt",
 "C3312": "cl_mainline_coord_resume_20261226/takeover/ACCEPT_G01_RECOVERED_EVIDENCE_20261228_r2.md",
 "C3313": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ACCEPT_G01_RECOVERED_EVIDENCE_20261228_r2.txt",
 "C3500": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/step0_new28.py",
 "C3501": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/step0_new28.txt",
 "C3502": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/RECEIVE_R2.txt",
 "C3503": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/receive_DG_r2.py",
 "C3504": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/step0_reconcile.py",
 "C3505": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/step0_reconcile.txt",
 "C3506": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/step0_existing_order.py",
 "C3507": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/build_existing.txt",
 "C3508": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/step0_l.py",
 "C3509": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/step0_l.txt",
 "C3510": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/PLAN_PARENTS.txt",
 "C3511": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/build_parents.py",
 "C3512": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/later_links.py",
 "C3513": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/test_parents.py",
 "C3514": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/receipt_bind_F01.py",
 "C3515": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/LINKED_F01.sh.in",
 "C3516": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/LINKED_J01.sh.in",
 "C3517": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/outer_parents.diff",
 "C3518": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/build_parents.txt",
 "C3519": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/test_parents.txt",
 "C3520": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/receipt_bind_F01.txt",
 "C3521": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/PENDING_F01.sh",
 "C3522": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/receive_FJ.py",
 "C3523": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/PLAN_RECEIVE_FJ.txt",
 "C3297": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/build_existing.py",
 "C3298": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/existing_g01.py",
 "C3299": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/test_existing.py",
 "C3524": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/bind_pending_J01.py",
 "C3525": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/step0_m.py",
 "C3526": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/step0_m.txt",
 "C3527": "cl_mainline_coord_resume_20261226/takeover/ORDER_118_FORWARD08_20261228_r3.md",
 "C3528": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_FORWARD08_20261228_r3.txt",
 "C3330": "cl_mainline_coord_resume_20261226/takeover/records/audit_f01_28_27.py",
 "C3331": "cl_mainline_coord_resume_20261226/takeover/records/audit_f01_28_27.txt",
 "C3529": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01.txt",
 "C3530": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/receive_D01_r2.txt",
 "C3531": "cl_mainline_coord_resume_20261226/takeover/PREP_D01_VERDICT_ONLY_PC_20261228.md",
 "C3532": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_D01_VERDICT_ONLY_PC_20261228.txt",
 "C3533": "cl_mainline_coord_resume_20261226/takeover/records/audit_f_begin28_27.txt",
 "C3534": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/step0_n.py",
 "C3535": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/step0_n.txt",
 "C3536": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/PLAN_FLAGS.txt",
 "C3537": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/PLAN_FLAGS_PINS.txt",
 "C3538": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/build_flags.py",
 "C3539": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/test_flags.py",
 "C3540": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/build_flags.txt",
 "C3541": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/READ_D01_FLAGS.sh",
 "C3542": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/test_flags.txt",
 "C3543": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/RECEIVE_FLAGS.txt",
 "C3544": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/receive_flags.py",
 "C3545": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/receive_flags.txt",
 "C3546": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/step0_o.py",
 "C3547": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_verdict01/records/step0_o.txt",
 "C3548": "cl_mainline_coord_resume_20261226/takeover/READ_118_D01_RULES_20261228_r2.md",
 "C3549": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_READ_118_D01_RULES_20261228_r2.txt",
 "C3580": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01_flags01.txt",
 "C3360": "cl_mainline_coord_resume_20261226/takeover/records/audit_precision_stop28_27.py",
 "C3361": "cl_mainline_coord_resume_20261226/takeover/records/audit_precision_stop28_27.txt",
 "C3373": "cl_mainline_coord_resume_20261226/takeover/records/audit_d_flags28_27.py",
 "C3374": "cl_mainline_coord_resume_20261226/takeover/records/audit_d_flags28_27.txt",
 "C3587": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_F01.txt",
 "C3588": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/receive_F01.txt",
 "C3598": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/scan_close28.py",
 "C3599": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_reconcile01/records/scan_close28.txt",
 "i-C2191": "cl_mainline_coord_resume_20261226/takeover/records/owner_vram27.json",
 "i-C2192": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_VRAM_20261227.md",
 "i-C2457": "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
 "i-C2463": "cl1332_mtr_nuplan_118/exec/s08_seed/tools/ledger_4090_s08_pc.py",
 "i-C2489": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/formal_model_118.py",
 "i-C2590": "cl_mainline_coord_resume_20261226/takeover/records/owner_parallel_28.json",
 "i-C2620": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
 "i-C2906": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/CLAIMS_REPORT_DEV08_T01_P01_B01.txt",
 "i-C2920": "cl1332_mtr_nuplan_118/exec/score_gates/b10_float64.py",
 "i-C2922": "cl1332_mtr_nuplan_118/exec/score_gates/neighbours.py",
 "i-C3077": "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/CLAIMS_REPORT_B01_SCOPE_02.txt",
 "i-C3227": "cl_mainline_coord_resume_20261226/takeover/records/audit_proc08_r2_launch28_27.py",
 "i-C3228": "cl_mainline_coord_resume_20261226/takeover/records/audit_proc08_r2_launch28_27.txt",
 "k-C3277": "cl_mainline_coord_resume_20261226/takeover/records/audit_starts28_27.py"
}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (W/'records/scan_close28.txt').open('x',encoding='utf-8') as out:
    def emit(*a):print(*a,file=out)
    emit('Source',session,'complete Codex tool-call records for the original PC prep, administrative query, previous attempts, new-root, independent checks and actual exits, not whole history. Lexical only. No transitive reads.')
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
    emit('逐项人工补记。上述为本会话工具调用检索，各行含会话行号和摘要。未读取其他会话，不跟随材料中的其它来源。命中只说明字符串出现，不等于执行。')
    emit('先前扫描的工具、打开的文件、动态函数和原环境及旧两笔的确切命令与原合流范围，逐行见 C3414，属于本次底单的一部分。')
    emit('背景：原始 06/07 本机准备另件交付，既有原件不变。本段无新增 06/07 操作。')
    emit('工具：原两项技能 C:/Users/12254/.codex/skills/research-core/SKILL.md 和 C:/Users/12254/.codex/skills/research-analysis/SKILL.md。')
    emit('工具：PowerShell 点名文件读取、摘要、建立新目录，V8 本会话缓存操作，apply_patch 新增，Python -IB -X utf8，前台空输入回收。')
    emit('工具：原门禁 cl958_reviewer_tools_v6/r3/gate_all.py 与已绑定校验器，以及本机留用文证规则。门禁按自身逻辑核引文。')
    emit('背景：原草稿 b01_diagnostic_1228_r2/HANDOFF_REBIND28.md 保留，未当正式收件。正文与实际合流分别交接。')
    for c in ('C3500','C3503','C3504','C3297','C3299','C3506','C3508','C3511','C3513','C3514','C3525','C3522','C3534','C3538','C3539','C3546','C3544','C3598'):
        emit('工具 python -IB -X utf8',refs[c])
    emit('工具：C3503 只收 D01，C3522 只收 F01，C3524 未运行。原 SSH 包装器只按下列实发项调用，记录行段均含本机首尾。')
    emit('前提 §4 G01 台北 2026-12-28 01:47:12–01:49:04 记录 1–16 行',refs['C3251'],"python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_G01.sh dev08_cause28_r2_G01.txt --timeout 28800")
    emit('前提 §7 D01 台北 2026-12-28 01:47:12–02:07:06 记录 1–16 行',refs['C3529'],"python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_r2\\REQ_D01.sh dev08_cause28_r2_D01.txt --timeout 28800")
    emit('前提 §5 G01 独立既有物核对 台北 2026-12-28 01:59:32–01:59:33 记录 1–10 行',refs['C3308'],"python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\READ_EXISTING_G01.sh dev08_cause28_r2_G01_reconcile01.txt --timeout 600")
    emit('前提 §7 F01 台北 2026-12-28 02:06:24–02:21:58 记录 1–16 行',refs['C3587'],"python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_reconcile01\\PENDING_F01.sh dev08_cause28_r2_F01.txt --timeout 28800")
    emit('前提 §8 D01 独立原规则核对 台北 2026-12-28 02:12:49–02:12:50 记录 1–10 行',refs['C3580'],"python -IB -X utf8 D:\\Codex\\2026-10-23\\task-5\\cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py D:\\Codex\\2026-10-23\\task-5\\cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\b01_diagnostic_1228_verdict01\\READ_D01_FLAGS.sh dev08_cause28_r2_D01_flags01.txt --timeout 600")
    emit('未产生的审结和既往独立摘要仅为原故障与后续采认的证据边界。未凭缺件推断文件系统现状，不列实际服务器目录。')
    emit('工具：扫描以后仅收本扫描、成文 HANDOFF_CAUSE_118_28.md、原门禁、同目录 CLAIMS_HANDOFF_CAUSE_118_28.txt 和摘要核回。')
    sections={"C3198":["0","2"],"C3199":["0"],"C3196":["0","1"],"C3197":["0","1"],"C3407":["0","2","4"],"C3229":["0","4","7"],"C3300":["0","5"],"C3312":["0","5","9"],"C3527":["0","6","7","9"],"C2905":["0"],"C3076":["0","2"],"C3083":["0","9"],"C13":["0"],"C27":["0"],"C1800":["0","3"],"C2591":["0"],"C3000":["0"],"C3086":["0","2","9"],"C3087":["0"],"C3180":["0","1","2","3"],"C3181":["0","1"],"C3400":["0"],"C3401":["0","1"],"C3428":["0"],"C3429":["0"],"C3441":["0"],"C3430":["0"],"C3431":["0"],"C3432":["0"],"C3433":["0"],"C3434":["0"],"C2042":["1","3"],"C2043":["1","3"],"C2048":["1"],"C3119":["1"],"C3136":["1"],"C3137":["1"],"C3163":["1"],"C3422":["1"],"C3423":["1"],"C3424":["1"],"C3425":["1","2"],"C3446":["1"],"C3164":["1","2"],"C3165":["1","2"],"C3426":["1"],"C3427":["1"],"C3442":["1"],"C3443":["1"],"C3444":["1"],"C3445":["1"],"C3166":["1","2"],"C3167":["1"],"C3168":["1"],"C3435":["1"],"C3436":["1"],"C3437":["1"],"C3438":["1"],"C3439":["1"],"C3440":["1"],"C3447":["1"],"C3404":["2"],"C3405":["2"],"C3408":["2","4","7"],"C3409":["2","4"],"C3410":["2","6"],"C3411":["2","6"],"C3412":["2"],"C3420":["2"],"C3421":["2"],"C3448":["2"],"C3449":["2"],"C3450":["2"],"C3458":["2"],"C3402":["2","3"],"C3403":["2","3"],"C3406":["2","4"],"C3451":["2"],"C3452":["2"],"C3453":["2"],"C3454":["2"],"C3455":["2"],"C3457":["2"],"C2461":["2"],"C2462":["2"],"C3413":["3"],"C3414":["3"],"C3456":["3"],"C2592":["4"],"C3230":["4"],"C3500":["4"],"C3501":["4"],"C3502":["4","7"],"C3503":["4","7"],"C3550":["4"],"C3251":["4","5"],"C3278":["4"],"C3553":["4"],"C3554":["4"],"C3555":["4"],"C3257":["4"],"C3258":["4"],"C3504":["4"],"C3505":["4"],"C3551":["4"],"C3552":["4"],"C3556":["4"],"C3557":["4"],"C3293":["5"],"C3294":["5"],"C3295":["5"],"C3297":["5"],"C3298":["5"],"C3299":["5"],"C3507":["5"],"C3558":["5"],"C3559":["5"],"C3301":["5"],"C3308":["5"],"C3309":["5"],"C3310":["5"],"C3311":["5"],"C3313":["5"],"C3506":["5"],"C3508":["5"],"C3509":["5"],"C3560":["5"],"C3561":["5"],"C3562":["5"],"C3563":["5"],"C3569":["5"],"C3570":["5"],"C3511":["6"],"C3512":["6"],"C3515":["6"],"C3516":["6","9"],"C3517":["6"],"C3518":["6"],"C3510":["6"],"C3513":["6"],"C3514":["6"],"C3519":["6"],"C3520":["6"],"C3521":["6","7"],"C3522":["6","7"],"C3523":["6","7"],"C3524":["6","9"],"C3564":["6"],"C3565":["6"],"C3566":["6"],"C3567":["6"],"C3568":["6"],"C3330":["6"],"C3331":["6"],"C3525":["6"],"C3526":["6"],"C3528":["6"],"C3529":["7","8"],"C3530":["7","8","9"],"C3571":["7"],"C3572":["7"],"C3573":["7"],"C3574":["7"],"C3575":["7"],"C3576":["7"],"C3533":["7","8"],"C3587":["7"],"C3588":["7","9"],"C3589":["7"],"C3590":["7"],"C3591":["7"],"C3592":["7"],"C3593":["7"],"C3594":["7"],"C3531":["8"],"C3532":["8"],"C3534":["8"],"C3535":["8"],"C3536":["8"],"C3537":["8"],"C3538":["8"],"C3539":["8"],"C3540":["8"],"C3541":["8"],"C3542":["8"],"C3360":["8"],"C3361":["8"],"C3581":["8"],"C3582":["8"],"C3373":["8"],"C3374":["8"],"C3543":["8"],"C3544":["8"],"C3545":["8"],"C3546":["8"],"C3547":["8"],"C3548":["8","9"],"C3549":["8"],"C3580":["8","9"],"C3583":["8"],"C3584":["8"],"C3585":["8"],"C3586":["8"],"C3598":["9"],"C3599":["9"]}
    tools=set('C2042 C2043 C3167 C3400 C3404 C3406 C3413 C3422 C3424 C3426 C3428 C3430 C3433 C3435 C3500 C3503 C3504 C3297 C3299 C3506 C3508 C3511 C3513 C3514 C3525 C3522 C3534 C3538 C3539 C3546 C3544 C3598'.split())
    for role,path in refs.items():
        kind=('前提 §'+','.join(sections[role])) if role in sections else '背景（已批步骤的文件摘要核对）'
        emit(kind+(' 兼工具' if role in tools else ''),role,path)
    emit('新增交接只涉及本线直接受理，脚本的会话命中不包括搜索结果内容。前次扫描逐次范围另见 C3414。')
