"""Codex own call log only. File bindings are explicit, no filesystem search."""
import json,hashlib,re
from pathlib import Path
w=Path(__file__).resolve().parent
log=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
refs={
 "C13": "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
 "C1800": "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "C2042": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py",
 "C2043": "cl820_labdrive_loader/exec/transport.py",
 "C2048": "cl776_server118_survey/exec/records/known_hosts_118_ed25519",
 "C2400": "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md",
 "C2401": "cl_mainline_second_use_20261226/CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt",
 "C2402": "cl_mainline_coord_resume_20261226/takeover/records/owner_two118_27.json",
 "C2403": "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md",
 "C2408": "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt",
 "C2420": "cl_mainline_coord_resume_20261226/takeover/PREP_NUPLAN_118_K407_CHECK08_20261227.md",
 "C2421": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt",
 "C2429": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_SCORE_GATES.md",
 "C2430": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_T124.md",
 "C2433": "cl1332_mtr_nuplan_118/exec/score_gates/t124_mtr.py",
 "C2439": "cl1332_mtr_nuplan_118/exec/report_s08/DIGESTS_S08.txt",
 "C2457": "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
 "C2460": "cl1332_mtr_nuplan_118/exec/score_gates/ties_mtr.py",
 "C2463": "cl1332_mtr_nuplan_118/exec/s08_seed/tools/ledger_4090_s08_pc.py",
 "C2464": "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_certificate_s08.json",
 "C2465": "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_formal_s08.json",
 "C2467": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_01.txt",
 "C2468": "cl1332_mtr_nuplan_118/exec/score_gates/remote/START_T124_r1.sh",
 "C2469": "cl_mainline_coord_resume_20261226/takeover/records/audit_dev08_scope_27.py",
 "C2470": "cl_mainline_coord_resume_20261226/takeover/records/audit_dev08_scope_27.txt",
 "C2507": "cl_mainline_coord_resume_20261226/takeover/ORDER_K407_118_TWO_PACKINGS_20261227_r2.md",
 "C2508": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_K407_118_TWO_PACKINGS_20261227_r2.txt",
 "C2533": "cl1332_mtr_nuplan_118/exec/score_gates/SUMS_r2.txt",
 "C2536": "cl_mainline_coord_resume_20261226/takeover/RESOLVE_DEV08_PATTERN_20261227.md",
 "C2537": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_DEV08_PATTERN_20261227.txt",
 "C2538": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/gate08.py",
 "C2539": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/PLAN_DEV08.txt",
 "C2541": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/tests_posix08.py",
 "C2542": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/test08.txt",
 "C2543": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/pack08.py",
 "C2544": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/pack08.txt",
 "C2545": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_I01.sh",
 "C2551": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/index_mtr_ledger.py",
 "C2552": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/history.py",
 "C2553": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/ledger.py",
 "C2554": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/storage.py",
 "C2555": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/__init__.py",
 "C2558": "cl_mainline_coord_resume_20261226/takeover/records/dev08_request_pc_27.json",
 "C2559": "cl_mainline_coord_resume_20261226/takeover/records/audit_dev08_desk_27.py",
 "C2560": "cl_mainline_coord_resume_20261226/takeover/records/audit_dev08_desk_27.txt",
 "C2561": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/basis08_first.txt",
 "C2562": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/basis08_change.diff",
 "C2563": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/basis08_v2.txt",
 "C2564": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/inspect_line08.txt",
 "C2565": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/lookup_second.txt",
 "C27": "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
 "C2191": "cl_mainline_coord_resume_20261226/takeover/records/owner_vram27.json",
 "C2192": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_VRAM_20261227.md",
 "C2193": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOURCE_RULE_VRAM_20261227.txt",
 "C2431": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_T3.md",
 "C2432": "cl1332_mtr_nuplan_118/exec/score_gates/chain_gates.sh",
 "C2447": "cl1332_mtr_nuplan_118/exec/kit08/full_compare_r2.py",
 "C2449": "cl1332_mtr_nuplan_118/exec/score_gates/packing_parallel.py",
 "C2453": "cl_mainline_coord_resume_20261226/takeover/RESOLVE_NUPLAN_118_PC_PATH_20261227.md",
 "C2454": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt",
 "C2458": "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py",
 "C2459": "cl1332_mtr_nuplan_118/exec/score_gates/t3_mtr.py",
 "C2489": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/formal_model_118.py",
 "C2530": "cl1332_mtr_nuplan_118/exec/score_gates/remote/START_T3_r1.sh",
 "C2531": "cl1332_mtr_nuplan_118/exec/score_gates/remote/START_PACKING_r2.sh",
 "C2532": "cl1332_mtr_nuplan_118/exec/s08_seed/config_s08.json",
 "C2546": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_T01.sh",
 "C2547": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_B01.sh",
 "C2548": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_P01.sh",
 "C2550": "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/gpu1_cert_off_s08.json",
 "C2556": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/packing.py",
 "C2557": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/cl807_forward.py",
 "C2566": "cl_mainline_coord_resume_20261226/takeover/ORDER_118_DEV08_I01_20261228.md",
 "C2567": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_I01_20261228.txt",
 "C2569": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_FOLLOW_20261228.txt",
 "C2572": "cl_mainline_coord_resume_20261226/takeover/records/follow08_r2_gate_28.txt",
 "C2570": "cl_mainline_coord_resume_20261226/takeover/ORDER_118_DEV08_FOLLOW_20261228_r3.md",
 "C2571": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt",
 "C2574": "cl_mainline_coord_resume_20261226/takeover/records/follow08_ack_28.json",
 "C2584": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/REPORT_DEV08_PREP.md",
 "C2585": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/CLAIMS_REPORT_DEV08_PREP.txt",
 "C2586": "cl_mainline_coord_resume_20261226/takeover/records/audit_dev08_prep_receipt_27.py",
 "C2587": "cl_mainline_coord_resume_20261226/takeover/records/audit_dev08_prep_receipt_27.txt",
 "C2590": "cl_mainline_coord_resume_20261226/takeover/records/owner_parallel_28.json",
 "C2591": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_PARALLEL_20261228.md",
 "C2592": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt",
 "C2593": "cl_mainline_coord_resume_20261226/takeover/records/audit_parallel08_schedule_27.py",
 "C2594": "cl_mainline_coord_resume_20261226/takeover/records/audit_parallel08_schedule_27.txt",
 "C2597": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_PARALLEL_20261228.txt",
 "C2598": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r2.txt",
 "C2573": "cl_mainline_coord_resume_20261226/takeover/records/i01_start_28.json",
 "C2579": "cl_mainline_coord_resume_20261226/takeover/records/audit_dev08_start_ticks_27.txt",
 "C2595": "cl_mainline_coord_resume_20261226/takeover/ORDER_118_DEV08_PARALLEL_20261228_r3.md",
 "C2596": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt",
 "C2600": "cl_mainline_coord_resume_20261226/takeover/records/i01_index_formal_prefix_28.json",
 "C2601": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/parallel_entry.py",
 "C2602": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/EARLY_T01.sh",
 "C2603": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/EARLY_P01.sh",
 "C2604": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/EARLY_B01.sh",
 "C2605": "cl_mainline_coord_resume_20261226/takeover/records/audit_parallel08_partial_27.py",
 "C2606": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/PLAN_28.txt",
 "C2607": "cl_mainline_coord_resume_20261226/takeover/records/audit_parallel08_partial_27.txt",
 "C2608": "cl_mainline_coord_resume_20261226/takeover/ORDER_DEV08_EARLY_COMPUTE_20261228.md",
 "C2609": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt",
 "C2610": "cl_mainline_coord_resume_20261226/takeover/records/parallel_aux_ack_28.json",
 "C2611": "cl_mainline_coord_resume_20261226/takeover/records/dev08_parallel_start_28.txt",
 "C2612": "cl_mainline_coord_resume_20261226/takeover/records/audit_parallel_start_27.py",
 "C2613": "cl_mainline_coord_resume_20261226/takeover/records/audit_parallel_start_27.txt",
 "C2620": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
 "C2621": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/COMPUTE_B01.sh",
 "C2622": "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/PLAN_B01_28.txt",
 "C2623": "cl_mainline_coord_resume_20261226/takeover/records/audit_b01_defer_27.py",
 "C2624": "cl_mainline_coord_resume_20261226/takeover/records/audit_b01_defer_27.txt",
 "C2650": "cl_mainline_coord_resume_20261226/takeover/ORDER_118_B01_COMPUTE_20261228_r5.md",
 "C2651": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_118_B01_COMPUTE_20261228_r5.txt",
 "C2652": "cl1332_mtr_nuplan_118/run_k407_118_pc01/REPORT_K407_118.md",
 "C2653": "cl1332_mtr_nuplan_118/run_k407_118_pc01/CLAIMS_REPORT_K407_118.txt",
 "C2654": "cl958_reviewer_tools_v6/r3/gate_all.py",
 "C2655": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/step0_i01.py",
 "C2656": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/step0_i01.txt",
 "C2657": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/step0_follow.py",
 "C2658": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/step0_follow.txt",
 "C2659": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/step0_parallel.py",
 "C2660": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/step0_parallel.txt",
 "C2661": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/step0_early.py",
 "C2662": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/step0_early.txt",
 "C2663": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/step0_b01_r5.py",
 "C2664": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/step0_b01_r5.txt",
 "C2665": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/receive08.py",
 "C2666": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/receive_early.py",
 "C2667": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/receive_r5.py",
 "C2668": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/display_note01.txt",
 "C2669": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/EARLY_NOTE.txt",
 "C2670": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/B01_R5_NOTE.txt",
 "C2671": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/PARALLEL_NOTE.txt",
 "C2672": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/ENTRY_I01.txt",
 "C2673": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/PC_NAME_NOTE.txt",
 "C2674": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/entry_i01.py",
 "C2675": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/entry_follow.py",
 "C2676": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/entry_parallel.py",
 "C2677": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/card_pair08.py",
 "C2678": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/early_before_B01.py",
 "C2680": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_I01.txt",
 "C2681": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/receive_I01.txt",
 "C2682": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/basisI01run.py",
 "C2683": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/basisI01run.txt",
 "C2684": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_T01.txt",
 "C2685": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_P01.txt",
 "C2686": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt",
 "C2687": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/receive_early_T01.txt",
 "C2688": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/receive_early_P01.txt",
 "C2689": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/receive_r5_B01.txt",
 "C2690": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01.md",
 "C2691": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/CLAIMS_REPORT_DEV08_I01.txt"
}
classes={"前提 §1":[2403,2408,2429,2431,2447,2449,2459,2553,2554,2556,2601,2602,2603,2666,2680,2681,2684,2685,2687,2688],"前提 §2":[2429,2432,2457,2458,2463,2489,2590,2620,2621,2622,2623,2624,2650,2651,2667,2686,2689],"背景":[2430,2433,2460,2467,2468,2469,2470,2507,2508,2536,2537,2546,2547,2548,2551,2561,2562,2563,2564,2565,2569,2572,2574,2586,2587,2597,2598,2604,2652,2653,2674,2675,2676,2677,2678,2690,2691],"工具":[2654,2655,2657,2659,2661,2663,2665,2666,2667,2668,2669,2670,2671,2672,2673,2682,2683]}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (w/'records/basisfollow08run.txt').open('x',encoding='utf8') as out:
    def emit(*x):print(*x,file=out)
    emit("Codex",log,"UTC >=",'2026-12-27T16:00:45',"through script preparation; outer JS helper references expanded by the separate binding map. Embedded source/quoted shell proposals are not invocations.")
    n=0
    end=0
    with log.open('rb') as stream:
        for i,line in enumerate(stream,1):
            if b'"response_item"' not in line[:180] or not line.endswith(b'\n'):continue
            msg=json.loads(line)
            if msg.get("timestamp","")<'2026-12-27T16:00:45':continue
            a=msg["payload"]
            if a.get("type") not in ('custom_tool_call','function_call'):continue
            s=str(a.get('input',a.get('arguments','')))
            cmd=s.split("String.raw")[0]
            kind=a.get("name")
            end=i
            n+=1
            emit(i,msg['timestamp'],kind,hashlib.sha256(s.encode()).hexdigest(),cmd[:98].replace('\n',' '),'hits',re.findall(rx,cmd))
    emit("observed call count and last line",n,end)
    emit('人工补注',r"""本会话 07 实退之后的 08 时段。下列为本岗经绑定 run118.py 实际发出的命令（JS 原柄参数手工展开），一次一笔，没有原版和更正入口双发。
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_I01.sh dev08_118_I01.txt --timeout 14400
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_T01.sh dev08_118_T01.txt --timeout 28800
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_P01.sh dev08_118_P01.txt --timeout 43200
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\COMPUTE_B01.sh dev08_118_B01.txt --timeout 43200
台北 2026-12-28，原程序和依赖按各令。合流由 PC 原口落件，不另行探测 118。
I01 00:03:11–00:39:03 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_I01.txt 第1–26行，四步和包装均退0，实收 C2681。C2690/C2691 是留存的拒件历史，不是有效交付或启动依据。
T01 00:21:02–00:49:56 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_T01.txt 第1–19行，包装退0，C2687。
P01 00:21:20–00:57:21 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_P01.txt 第1–18行，包装退0，原 hold 保留，C2688。
B01 00:27:59–00:42:16 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt 第1–17行，原步骤与 SSH 退3，包装退1。先停报后原 PC 记录 C2689 只存 STOP，未发其他任务。
前提分类按 §0 原件、权限、现场版与范围，§1 两笔原口正常退出，§2 B01 停报。另列工具、背景。实际服务器程序所用原依赖、实物和路径见五份已核单据与绑定脚本，未当作本机逐个打开的文件。
本次无本机到 241 的调用。用过的研究核心和分析技能、PowerShell 读和计算本机文件摘要及文本编辑属工具。前置的准备、独立 07 及 I01 底单分列。后续只有本机撰交付件、原门禁和读回。""")
    emit('下表依据上述调用中的路径、绑定表和生成件回填。标签对应报告小节。')
    for k,v in refs.items():
        mode=[s for s,ids in classes.items() if int(k[1:]) in ids]
        emit(k,','.join(mode) or '前提 §0',v)
    emit('工具 同一会话的扫描脚本、输出、工作区文件编辑、摘要命令、门禁程序及其固定依赖。后写交付稿和相邻回执由门禁和本机读回补齐。本时段现场命令及合流另列于补注。')
