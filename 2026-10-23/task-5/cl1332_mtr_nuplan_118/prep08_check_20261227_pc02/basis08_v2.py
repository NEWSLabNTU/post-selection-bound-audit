"""Codex own call log only. File bindings are explicit, no filesystem search."""
import json,hashlib,re
from pathlib import Path
w=Path(__file__).resolve().parent
log=Path(r'C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
refs={
 "C13": "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
 "C27": "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
 "C1800": "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
 "C2042": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/run118.py",
 "C2192": "cl_mainline_coord_resume_20261226/takeover/RESOURCE_RULE_VRAM_20261227.md",
 "C2193": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOURCE_RULE_VRAM_20261227.txt",
 "C2400": "cl_mainline_second_use_20261226/NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.md",
 "C2401": "cl_mainline_second_use_20261226/CLAIMS_NOTE_TO_COORDINATOR_MTR_NUPLAN_TWO_CHECKS_20261227.txt",
 "C2402": "cl_mainline_coord_resume_20261226/takeover/records/owner_two118_27.json",
 "C2403": "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md",
 "C2408": "cl1332_mtr_nuplan_118/exec/CLAIMS_REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.txt",
 "C2411": "cl_mainline_coord_resume_20261226/takeover/RECEIPT_NUPLAN08_AFTER_EXIT_20261226.md",
 "C2412": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_NUPLAN08_AFTER_EXIT_20261226.txt",
 "C2420": "cl_mainline_coord_resume_20261226/takeover/PREP_NUPLAN_118_K407_CHECK08_20261227.md",
 "C2421": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt",
 "C2429": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_SCORE_GATES.md",
 "C2430": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_T124.md",
 "C2447": "cl1332_mtr_nuplan_118/exec/kit08/full_compare_r2.py",
 "C2448": "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/wfledger/packing.py",
 "C2450": "cl1332_mtr_nuplan_118/exec/score_gates/compare_packing.py",
 "C2453": "cl_mainline_coord_resume_20261226/takeover/RESOLVE_NUPLAN_118_PC_PATH_20261227.md",
 "C2454": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt",
 "C2502": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc01/prep_bound.py",
 "C2503": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc01/records/prep_bound.txt",
 "C2504": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/resolve_pc.py",
 "C2505": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/records/resolve_pc.txt",
 "C2526": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/formal_model_118.py",
 "C2528": "cl958_reviewer_tools_v6/r3/gate_all.py",
 "C2700": "cl1332_mtr_nuplan_118/exec/report_s08/DIGESTS_S08.txt",
 "C2701": "cl1332_mtr_nuplan_118/exec/s08_seed/config_s08.json",
 "C2702": "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_formal_s08.json",
 "C2703": "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/prod_certificate_s08.json",
 "C2704": "cl1332_mtr_nuplan_118/exec/s08_seed/jobs/gpu1_cert_off_s08.json",
 "C2705": "cl1332_mtr_nuplan_118/exec/s08_r1/jobs/checks_gpu1_s08_w2/ORDER.txt",
 "C2706": "cl1332_mtr_nuplan_118/exec/s08_r1/tools/chain_checks_s08.sh",
 "C2707": "cl1332_mtr_nuplan_118/exec/s08_seed/tools/ledger_4090_s08_pc.py",
 "C2708": "cl1332_mtr_nuplan_118/exec/s08_seed/payload/EVAL_08_118_GPU1.json",
 "C2709": "cl1332_mtr_nuplan_118/exec/s08_seed/payload/WEIGHTS_08_E40.json",
 "C2710": "cl1332_mtr_nuplan_118/exec/s08_seed/payload/A1_DERIVED_FROM_06_SEED08.json",
 "C2711": "cl1332_mtr_nuplan_118/exec/score_gates/chain_gates.sh",
 "C2712": "cl1332_mtr_nuplan_118/exec/score_gates/SUMS_r2.txt",
 "C2713": "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
 "C2714": "cl1332_mtr_nuplan_118/exec/score_gates/t124_mtr.py",
 "C2715": "cl1332_mtr_nuplan_118/exec/score_gates/t3_mtr.py",
 "C2716": "cl1332_mtr_nuplan_118/exec/score_gates/ties_mtr.py",
 "C2717": "cl1332_mtr_nuplan_118/exec/score_gates/make_ties_start.py",
 "C2718": "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py",
 "C2719": "cl1332_mtr_nuplan_118/exec/score_gates/ACCEPTANCE_PLAN_T3.md",
 "C2720": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/index_mtr_ledger.py",
 "C2721": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/__init__.py",
 "C2722": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/history.py",
 "C2723": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/ledger.py",
 "C2724": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/packing.py",
 "C2725": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/storage.py",
 "C2726": "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/cl807_forward.py",
 "C2727": "cl1332_mtr_nuplan_118/exec/APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md",
 "C2728": "cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
 "C2729": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_01.txt",
 "C2730": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/score_gates_lookc_readall_02.txt",
 "C2731": "cl1332_mtr_nuplan_118/exec/score_gates/build_start_r2.py",
 "C2732": "cl1332_mtr_nuplan_118/exec/score_gates/packing_parallel.py",
 "C2733": "cl1332_mtr_nuplan_118/exec/score_gates/remote/START_PACKING_r2.sh",
 "C2734": "cl1332_mtr_nuplan_118/exec/score_gates/remote/START_T124_r1.sh",
 "C2740": "cl_mainline_coord_resume_20261226/takeover/RESOLVE_DEV08_PATTERN_20261227.md",
 "C2741": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_DEV08_PATTERN_20261227.txt",
 "C2742": "cl_mainline_coord_resume_20261226/takeover/records/audit_dev08_scope_27.txt",
 "C2743": "cl1332_mtr_nuplan_118/exec/score_gates/remote/START_T3_r1.sh",
 "C2744": "cl_mainline_coord_resume_20261226/takeover/records/local08_pc_search_27.json",
 "C2745": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc01/lookup_record.py",
 "C2746": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc01/records/lookup_first.jsonl",
 "C2747": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc01/records/lookup_diagnostic.txt",
 "C2748": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc01/records/STOP_08.txt",
 "C2749": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/bound08.py",
 "C2750": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/bound08.txt",
 "C2751": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/lookup.diff",
 "C2752": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/lookup_second.ps1",
 "C2753": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/lookup_second.txt",
 "C2754": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/gate08.py",
 "C2755": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/pack08.py",
 "C2756": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/pack08.txt",
 "C2757": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/PLAN_DEV08.txt",
 "C2758": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/tests_posix08.py",
 "C2759": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/test08.txt",
 "C2760": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/PC_PATH_NOTE.txt",
 "C2761": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/test08.py",
 "C2762": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_I01.sh",
 "C2763": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_P01.sh",
 "C2764": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_T01.sh",
 "C2765": "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/requests/DEV08_B01.sh",
 "C2766": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc01/records/source_lookup_first.jsonl",
 "C2767": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc01/records/lookup_diagnostic.txt",
 "C2768": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/records/lookup.diff",
 "C2769": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/records/lookup_corrected.txt"
}
classes={"工具":[2502,2504,2528,2745,2749,2752,2755,2758],"背景":[27,2400,2401,2447,2450,2717,2731,2733,2744,2760,2761,2766,2767,2768,2769],"前提 §1":[2192,2193,2403,2408,2411,2412,2429,2430,2448,2700,2701,2702,2703,2704,2705,2706,2707,2708,2709,2710,2712,2714,2727,2728,2729,2730,2734,2742,2743],"前提 §2":[2042,2192,2193,2429,2453,2526,2711,2712,2713,2715,2716,2717,2718,2719,2720,2721,2722,2723,2724,2725,2726,2732,2733,2743,2754,2762,2763,2764,2765],"前提 §3":[2740,2741,2746,2747,2748,2750,2751,2753,2756,2757,2759]}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (w/'records/basis08_v2.txt').open('x',encoding='utf8') as out:
    def emit(*x):print(*x,file=out)
    emit("Codex",log,"UTC >=",'2026-12-27T15:25:00',"through script preparation; outer JS helper references expanded by the separate binding map. Embedded source/quoted shell proposals are not invocations.")
    n=0
    end=0
    with log.open('rb') as stream:
        for i,line in enumerate(stream,1):
            if b'"response_item"' not in line[:180] or not line.endswith(b'\n'):continue
            msg=json.loads(line)
            if msg.get("timestamp","")<'2026-12-27T15:25:00':continue
            a=msg["payload"]
            if a.get("type") not in ('custom_tool_call','function_call'):continue
            s=str(a.get('input',a.get('arguments','')))
            cmd=s.split("String.raw")[0]
            kind=a.get("name")
            end=i
            n+=1
            emit(i,msg['timestamp'],kind,hashlib.sha256(s.encode()).hexdigest(),cmd[:190].replace('\n',' '),'hits',re.findall(rx,cmd))
    emit("observed call count and last line",n,end)
    emit('人工补注',
        r"""08 准备。原稿路径误用和初次拒绝由 C2766 至 C2769 及 C2453/54 说明。二次检索误用、输出、诊断与补单在 C2740–53。原始脚本中嵌有名单的只核摘要和点名程序行，行政输出只取公开原文或摘要列；未把名单作为本地输入。"""
        r"""原01目录仅作证据。08 本次零现场。独立07正执行的两个原始命令为 python -IB -X utf8 [原口绝对路径] [任务绝对路径] [各自记录名] --timeout 7200，原口 cl829_mtr_formal_train"""
        r"""ing_entry/exec/eval_4090_118_20261212/tools/run118.py，任务 cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/K407_F"""
        r"""01.sh、cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/requests07/K407_C01.sh，对应 cl829_mtr_formal_training_entry/exec/eval_"""
        r"""4090_118_20261212/records/k407_118_F01.txt 第1至14行、cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/k4"""
        r"""07_118_C01.txt 第1行至原调用实退末行。07原口和命令扫描另表，不推定C末态。工作记录还包括 research-core/research-analysis、原核验程序、原07准备记录、tools的JS命令与存储值及本新目录文"""
        r"""证。仅本机检索、编辑、摘要、脚本、gate和原进程收取。外层字符串中的命令名、SSH开关和旧源码不代表执行。""")
    emit('下表依据上述调用中的路径、绑定表和生成件回填。标签对应报告小节。')
    for k,v in refs.items():
        mode=[s for s,ids in classes.items() if int(k[1:]) in ids]
        emit(k,','.join(mode) or '前提 §0',v)
    emit('工具 同一会话的扫描脚本、输出、工作区文件编辑、摘要命令、门禁程序及其固定依赖。后写交付稿和相邻回执由门禁和本机读回补齐。本次08无服务器命令或新SSH记录。07另单实发见所附二笔路径。')
