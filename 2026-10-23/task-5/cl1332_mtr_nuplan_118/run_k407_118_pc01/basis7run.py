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
 "C2413": "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md",
 "C2420": "cl_mainline_coord_resume_20261226/takeover/PREP_NUPLAN_118_K407_CHECK08_20261227.md",
 "C2421": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt",
 "C2422": "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/resource07/ledger_4090_s07_pc.py",
 "C2423": "cl1332_mtr_nuplan_118/jobs_w2/gpu1_formal_off_s07.json",
 "C2424": "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/s07/prod_r1/jobs/checks_gpu1_s07/gpu1_cert_off_s07.json",
 "C2425": "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/s07/prod_r1/payload/EVAL_07_118_GPU1.json",
 "C2426": "cl1332_mtr_nuplan_118/exec/s08_seed/tools/judge_k4.py",
 "C2427": "cl1332_mtr_nuplan_118/exec/kit08/check_gpu0_jobs.py",
 "C2428": "cl1332_mtr_nuplan_118/exec/kit08/make_seed_r5.py",
 "C2434": "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/compare_ledgers.py",
 "C2435": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/s07_checks_wait_02.txt",
 "C2436": "cl1332_mtr_nuplan_118/DISPATCH_MTR_NUPLAN_118_20261222.md",
 "C2437": "cl1332_mtr_nuplan_118/CLAIMS_DISPATCH_MTR_NUPLAN_118_20261222.txt",
 "C2444": "cl_mainline_coord_resume_20261226/takeover/records/audit_k407_history_27.py",
 "C2445": "cl_mainline_coord_resume_20261226/takeover/records/audit_k407_history_27.txt",
 "C2451": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc01/records/source_lookup_first.jsonl",
 "C2452": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc01/records/lookup_diagnostic.txt",
 "C2453": "cl_mainline_coord_resume_20261226/takeover/RESOLVE_NUPLAN_118_PC_PATH_20261227.md",
 "C2454": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_NUPLAN_118_PC_PATH_20261227.txt",
 "C2471": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/pack07.py",
 "C2472": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/records/pack07.txt",
 "C2473": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/diagnose07.py",
 "C2474": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/records/diagnose07.txt",
 "C2475": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/k407.py",
 "C2476": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/K407_C01.pins.json",
 "C2477": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/K407_C01.json",
 "C2478": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/ledger_4090_s07_g0.py",
 "C2479": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/EVAL_07_118_GPU0.json",
 "C2480": "cl_mainline_coord_resume_20261226/takeover/records/audit_k407_text_27.py",
 "C2481": "cl_mainline_coord_resume_20261226/takeover/records/audit_k407_text_27.txt",
 "C2500": "cl_mainline_coord_resume_20261226/takeover/RESOLVE_K407_PACKAGE_TEXT_20261227_r2.md",
 "C2501": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RESOLVE_K407_PACKAGE_TEXT_20261227_r2.txt",
 "C2502": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc01/prep_bound.py",
 "C2503": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc01/records/prep_bound.txt",
 "C2504": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/resolve_pc.py",
 "C2505": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/records/resolve_pc.txt",
 "C2506": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/records/lookup.diff",
 "C2507": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/records/lookup_corrected.txt",
 "C2508": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/resolve_text.py",
 "C2509": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/records/resolve_text.txt",
 "C2510": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/records/CHANGE07.txt",
 "C2511": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/pack07_text.py",
 "C2512": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/records/pack07_text.txt",
 "C2513": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/requests07/PACK_CHANGE.diff",
 "C2514": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/requests07/DIFF07.txt",
 "C2515": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc02/requests07/K407_F01.sh",
 "C2516": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/requests07/K407_C01.sh",
 "C2517": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/requests07/K407_F01.json",
 "C2518": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/requests07/K407_F01.pins.json",
 "C2519": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/test07.py",
 "C2520": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/PLAN_K407.txt",
 "C2521": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/records/test07.txt",
 "C2522": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/PLAN_TRANSPORT07.txt",
 "C2523": "cl1332_mtr_nuplan_118/exec/s07_r1/tools/chain_checks_s07.sh",
 "C2524": "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/a1_rebind_01/replacement/payload/WEIGHTS_07_E40.json",
 "C2525": "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/a1_rebind_01/replacement/payload/A1_DERIVED_FROM_06_SEED07.json",
 "C2526": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/formal_model_118.py",
 "C2527": "cl829_mtr_formal_training_entry/exec/cl1330_nuplan_pc_20261222/k7_s004_reader_pc01/audit.py",
 "C2528": "cl958_reviewer_tools_v6/r3/gate_all.py",
 "C2529": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/basis07_v2.py",
 "C2530": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/records/basis07.txt",
 "C2600": "cl_mainline_coord_resume_20261226/takeover/ORDER_K407_118_TWO_PACKINGS_20261227_r2.md",
 "C2601": "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_K407_118_TWO_PACKINGS_20261227_r2.txt",
 "C2602": "cl1332_mtr_nuplan_118/run_k407_118_pc01/entry07.py",
 "C2603": "cl1332_mtr_nuplan_118/run_k407_118_pc01/records/entry07.txt",
 "C2604": "cl1332_mtr_nuplan_118/run_k407_118_pc01/receive07.py",
 "C2605": "cl1332_mtr_nuplan_118/run_k407_118_pc01/records/receive_F.txt",
 "C2606": "cl1332_mtr_nuplan_118/run_k407_118_pc01/records/receive_C.txt",
 "C2607": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/k407_118_F01.txt",
 "C2608": "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/k407_118_C01.txt",
 "C2609": "cl1332_mtr_nuplan_118/run_k407_118_pc01/records/ORDER_NOTE.txt",
 "C2610": "cl1332_mtr_nuplan_118/prep07_08_20261227_pc03/REPORT_K407_PC.md",
 "C2611": "cl_mainline_coord_resume_20261226/takeover/records/k407_slot_27.json",
 "C2043": "cl820_labdrive_loader/exec/transport.py",
 "C2048": "cl776_server118_survey/exec/records/known_hosts_118_ed25519"
}
classes={"工具":[2042,2043,2048,2502,2504,2508,2528,2529,2602,2604],"前提 §1":[2413,2422,2423,2424,2425,2435,2444,2445,2523,2524,2525,2526,2527,2600,2601,2603,2611],"前提 §2":[2192,2193,2426,2427,2428,2434,2475,2476,2477,2478,2479,2514,2515,2516,2517,2518,2605,2606,2607,2608,2609],"前提 §3":[2451,2452,2453,2454,2471,2472,2473,2474,2480,2481,2500,2501,2503,2505,2506,2507,2509,2510,2511,2512,2513,2519,2520,2521,2522,2530],"背景":[27,2403,2436,2437,2610]}
rx=r'(?i)(?:^|[;&| "\x27])(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|rm|rmdir|mv|del|kill|sudo|wsl(?:\.exe)?|ssh|scp|curl|Invoke-WebRequest|git\s+(?:push|restore|reset|clean))\b'
with (w/'records/basis7run.txt').open('x',encoding='utf8') as out:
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
            emit(i,msg['timestamp'],kind,hashlib.sha256(s.encode()).hexdigest(),cmd[:180].replace('\n',' '),'hits',re.findall(rx,cmd))
    emit("observed call count and last line",n,end)
    emit('人工补注',r"""07 only, 118. Two foreground calls, no third request. PC time UTC+08.
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc02\requests07\K407_F01.sh k407_118_F01.txt --timeout 7200
D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_F01.txt L1-14. PC 12/27 23:43:04 to 23:45:37. RC=0.
python -IB -X utf8 D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\tools\run118.py D:\Codex\2026-10-23\task-5\cl1332_mtr_nuplan_118\prep07_08_20261227_pc03\requests07\K407_C01.sh k407_118_C01.txt --timeout 7200
D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\k407_118_C01.txt L1-14. PC 12/27 23:45:55 to 12/28 00:00:45. RC=0.
The tasks' bound writer uses its own spool/readback. No separate deletion or process actions. Host side invoked by the approved scripts, no shell outside their scope.
Historical administrative reference cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/s07_checks_wait_02.txt L109,112. See C2600 for access, C2603 for all individual pins and C2530 for PC preparation.
Same session also did 08 office work, whose material list and self-tool correction are independent under cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/records/basis08_v2.txt. No 08 site request.
Tools include research skills, PowerShell reads and digests, prepared PC scripts, 07 receiver, this scanner and gate_all with its own dependencies. The remaining tool actions after this scan are local gate/receipt/document handling.""")
    emit('下表依据上述调用中的路径、绑定表和生成件回填。标签对应报告小节。')
    for k,v in refs.items():
        mode=[s for s,ids in classes.items() if int(k[1:]) in ids]
        emit(k,','.join(mode) or '前提 §0',v)
    emit('工具 同一会话的扫描脚本、输出、工作区文件编辑、摘要命令、门禁程序及其固定依赖。后写交付稿和相邻回执由门禁和本机读回补齐。服务器调用为前述两次，原包装器执行 SSH。')
