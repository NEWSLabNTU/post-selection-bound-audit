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
 "C2681": "cl1332_mtr_nuplan_118/run_dev08_118_pc01/records/receive_I01.txt"
}
classes={"前提 §1":[2042,2043,2048,2429,2430,2433,2439,2457,2460,2463,2464,2465,2467,2468,2469,2470,2533,2538,2539,2541,2542,2543,2544,2545,2551,2552,2553,2554,2555,2558,2559,2560,2566,2567,2655,2656,2665,2680,2681],"背景":[2191,2192,2193,2403,2408,2431,2432,2447,2449,2453,2454,2458,2459,2489,2507,2508,2530,2531,2532,2536,2537,2546,2547,2548,2550,2556,2557,2561,2562,2563,2564,2565,2569,2572,2574,2586,2587,2597,2598,2652,2653,2674,2675,2676,2677,2678],"工具":[2654,2657,2659,2661,2663,2666,2667,2668,2669,2670,2671,2672,2673]}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (w/'records/basisI01run.txt').open('x',encoding='utf8') as out:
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
    emit('人工补注',r"""时段起于 07 收尾后。I01 时段至原证第 26 行止。下列为本会话实际发送的原口命令，调用内由原请求拼入，不将本机原文中的命令当作执行。四笔各送一次。
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep08_check_20261227_pc02\requests\DEV08_I01.sh dev08_118_I01.txt --timeout 14400
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_T01.sh dev08_118_T01.txt --timeout 28800
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\EARLY_P01.sh dev08_118_P01.txt --timeout 43200
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl_mainline_coord_resume_20261226\takeover\parallel08_pc01\COMPUTE_B01.sh dev08_118_B01.txt --timeout 43200
I01 见 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_I01.txt 第1至26行。00:03:11 至 00:39:03 +08，前台真退0，本机原合流复核另见 C2681。
T01 见 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_T01.txt 前10行，00:21:02 开始。
P01 见 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_P01.txt 前9行，00:21:20 开始。
B01 见 cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_B01.txt 前10行，00:27:59 开始。
后三笔依各自交班核收，命令与验收范围独立，当前扫描不预断结果。07 与 08 PC 准备有各自底单。这一份不重开历史任务。前提分类指本件，§0 为原授权、独核、交接及状态，§1 为 I01 实收。
仅核指定程序和本机行政证据，通过原包装合流收件。未启额外现场观察。PC 草稿与技术订正见 C2668 至 C2678。绑定表中的外部路径取自派发与行政合流。用过的两份本地技能和终端工作区机制归工具。
会话压缩后由本线程原柄接续，旧日志及四份 PC_START 按其各自合流实证，JS 的 store/load 字符串非 shell 运行。""")
    emit('下表依据上述调用中的路径、绑定表和生成件回填。标签对应报告小节。')
    for k,v in refs.items():
        mode=[s for s,ids in classes.items() if int(k[1:]) in ids]
        emit(k,','.join(mode) or '前提 §0',v)
    emit('工具 同一会话的扫描脚本、输出、工作区文件编辑、摘要命令、门禁程序及其固定依赖。后写交付稿和相邻回执由门禁和本机读回补齐。本时段现场命令及合流另列于补注。')
