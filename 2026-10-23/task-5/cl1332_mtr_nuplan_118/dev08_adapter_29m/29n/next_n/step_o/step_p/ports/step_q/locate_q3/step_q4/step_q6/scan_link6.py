from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    from collections import Counter
    src=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    first=32572
    manual={
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/runtime_q6.py": "前提 第1节 接入与边界 C6618",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/link06_q6.py": "前提 第1节 接入与边界 C6619",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/WORKER_LINK_Q6.in.json": "前提 第1节 接入与边界 C6622",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/current_q4.py": "前提 第1节 接入与边界 C9812",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py": "前提 第1节 接入与边界 C9813",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/runtime_q4.py": "前提 第1节 接入与边界 C9814",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/link06_q4.py": "前提 第1节 接入与边界 C9815",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/WORKER_LINK_Q4.in.json": "前提 第1节 接入与边界 C9819",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py": "前提 第1节 接入与边界 C8517",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py": "前提 第1节 接入与边界 C3201",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json": "前提 第1节 接入与边界 C4063",
     "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 第1节 接入与边界 C4416",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "前提 第1节 接入与边界 C5046",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json": "前提 第1节 接入与边界 C7696",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt": "前提 第1节 接入与边界 C7697",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/INSTALL_CL131_29Q4.sh": "前提 第1节 接入与边界 C7695",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CL131_A_8.zip": "前提 第1节 接入与边界 C7720",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json": "前提 第1节 接入与边界 C8928",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/software_5.py": "前提 第1节 接入与边界 C7818",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/ENTRY_CONTACT_5.json": "前提 第1节 接入与边界 C6604",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md": "前提 第3节 静态回执与文证状态 C7814",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt": "前提 第3节 静态回执与文证状态 C7815",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/stdout.txt": "前提 第3节 静态回执与文证状态 C8117",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/receive_install.txt": "前提 第3节 静态回执与文证状态 C8114",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/accept_posix6.py": "前提 第2节 原计划修复与增量验收 C6611",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/accept_posix6.txt": "前提 第2节 原计划修复与增量验收 C6615",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_LINK_29Q6.md": "前提 第0节 原令与处置 C6600",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LINK_29Q6.txt": "前提 第0节 原令与处置 C6601",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/accept_paths_iso.py": "前提 第2节 原计划修复与增量验收 C9826",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/PLAN_POSIX_29Q6.md": "前提 第2节 原计划修复与增量验收 C6612",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_PLAN_POSIX_29Q6.txt": "前提 第2节 原计划修复与增量验收 C6613",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C8514",
     "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py": "前提 第1节 接入与边界 C8462",
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 原令与处置 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 原令与处置 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 原令与处置 C7014",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/raw_native.txt": "前提 第2节 原计划修复与增量验收 C9833",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/accept_paths_iso.txt": "前提 第2节 原计划修复与增量验收 C9830",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/PLAN_ENV_29Q4.md": "前提 第2节 原计划修复与增量验收 C9827",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/CLAIMS_PLAN_ENV_29Q4.txt": "前提 第2节 原计划修复与增量验收 C9828",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/HANDOFF_FIX_5.md": "前提 第0节 原令与处置 C7816",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/CLAIMS_HANDOFF_FIX_5.txt": "前提 第0节 原令与处置 C7817",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_RELEASE_ISOLATED_29Q4.md": "前提 第0节 原令与处置 C9800",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt": "前提 第0节 原令与处置 C9801",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0节 原令与处置 C7015",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/basis_current_o.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C8513",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/accept_current_o.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C8518",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C8820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json": "前提 第1节 接入与边界 C8821",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_HANDOFF_118_LINK_29OP.txt": "前提 第0节 原令与处置 C9051",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/shapes_iso.py": "工具 绑定校验及扫描生成 C9810",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/shapes_iso.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C9811",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/make_iso.py": "工具 绑定校验及扫描生成 C9816",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/make_iso.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C9817",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/CURRENT_Q4.in.json": "前提 第1节 接入与边界 C9818",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/worker.diff": "背景 沿用原上下文 已存静态证及同会话交叉单 C9820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/current.diff": "背景 沿用原上下文 已存静态证及同会话交叉单 C9821",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/link.diff": "背景 沿用原上下文 已存静态证及同会话交叉单 C9822",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/accept_iso.py": "前提 第2节 原计划修复与增量验收 C9823",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/fixture_origin.txt": "前提 第2节 原计划修复与增量验收 C9824",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/paths_iso.diff": "前提 第2节 原计划修复与增量验收 C9825",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/gate_PLAN_ENV_29Q4.txt": "前提 第2节 原计划修复与增量验收 C9829",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/basis_iso.py": "工具 绑定校验及扫描生成 C9804",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/basis_iso.txt": "前提 第0节 原令与处置 C9805",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/sources_iso.py": "工具 绑定校验及扫描生成 C9806",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/sources_iso.txt": "前提 第1节 接入与边界 C9807",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_sources.py": "工具 绑定校验及扫描生成 C9808",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/release_sources.txt": "前提 第1节 接入与边界 C9809",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/scan_q5.py": "工具 绑定校验及扫描生成 C9913",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/scan_q5.txt": "前提 第4节 历史扫描与补充 C9914",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/lex_q5.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C9915",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/lex_q5.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C9916",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5.md": "前提 第3节 静态回执与文证状态 C9960",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5.txt": "前提 第3节 静态回执与文证状态 C9961",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/gate_HANDOFF_P12_29Q5.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C9962",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md": "前提 第3节 静态回执与文证状态 C9963",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt": "前提 第3节 静态回执与文证状态 C9964",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/gate_HANDOFF_P12_29Q5_r2.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C9965",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/reason_p12_r2.diff": "前提 第3节 静态回执与文证状态 C9966",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/receive_q5.txt": "前提 第3节 静态回执与文证状态 C9908",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/zero_install.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C8102",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/zero_install.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C8103",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/before_install.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C8104",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/before_install.txt": "前提 第3节 静态回执与文证状态 C8105",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/PLAN_PACK4.md": "背景 沿用原上下文 已存静态证及同会话交叉单 C8106",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CLAIMS_PLAN_PACK4.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C8107",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/verify_4.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C8108",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/records/verify4.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C8109",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/final_install.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C8110",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/final_install.txt": "前提 第3节 静态回执与文证状态 C8111",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/issued_install.json": "前提 第3节 静态回执与文证状态 C8112",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/receive_install.py": "工具 绑定校验及扫描生成 C8113",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/meta.json": "前提 第3节 静态回执与文证状态 C8115",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/request.txt": "前提 第3节 静态回执与文证状态 C8116",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12867_10.4.42.241/stderr.txt": "前提 第3节 静态回执与文证状态 C8118",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/scan_install.py": "工具 绑定校验及扫描生成 C8119",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/scan_install.txt": "前提 第3节 静态回执与文证状态 C8120",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/lex_install.txt": "前提 第3节 静态回执与文证状态 C8122",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/HANDOFF_INSTALL_118_29Q5.md": "前提 第3节 静态回执与文证状态 C8171",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/CLAIMS_HANDOFF_INSTALL_118_29Q5.txt": "前提 第3节 静态回执与文证状态 C8172",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/gate_HANDOFF_INSTALL_118_29Q5.txt": "前提 第3节 静态回执与文证状态 C8173",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/raw_c8129.py": "工具 绑定校验及扫描生成 C8174",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/install_q5/records/raw_c8129.txt": "前提 第3节 静态回执与文证状态 C8175",
     "T5/cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md": "前提 第1节 接入与边界 C5934",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md": "前提 第1节 接入与边界 C6328",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md": "前提 第1节 接入与边界 C6513",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md": "前提 第1节 接入与边界 C9050",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/HANDOFF_Q3.md": "前提 第1节 接入与边界 C7607",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/CLAIMS_HANDOFF_Q3.txt": "前提 第1节 接入与边界 C7608",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C610",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/origins_q.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C621",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md": "前提 第1节 接入与边界 C7020",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt": "前提 第1节 接入与边界 C7038",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/STOP_LOCATE_29Q3.md": "前提 第0节 原令与处置 C9780",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/CLAIMS_STOP_LOCATE_29Q3.txt": "前提 第0节 原令与处置 C9781",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/PACK_READY_4.md": "背景 沿用原上下文 已存静态证及同会话交叉单 C7708",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/CLAIMS_PACK_READY_4.txt": "背景 沿用原上下文 已存静态证及同会话交叉单 C7709",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/release131_29p_source/cache_build.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C7165",
     "T5/cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt": "前提 第1节 接入与边界 C5820",
     "T5/cl131_post_seed2_tools/tools/cl131/__init__.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C5821",
     "T5/cl131_post_seed2_tools/tools/cl131/common.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C5822",
     "T5/cl131_post_seed2_tools/tools/cl131/scoring.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C5823",
     "T5/cl131_post_seed2_tools/tools/cl131/native_rows.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C411",
     "T5/cl131_post_seed2_tools/tools/cl131/ledger.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C412",
     "T5/cl131_post_seed2_tools/tools/cl131/semantics.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C413",
     "T5/cl131_post_seed2_tools/tools/cl131/model_adapter.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C414",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/software_p.py": "背景 沿用原上下文 已存静态证及同会话交叉单 C570",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/zero_link6.txt": "前提 第0节 原令与处置 C6603",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/basis_link6.txt": "前提 第0节 原令与处置 C6606",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/isolated_q4/records/zero_iso.txt": "前提 第0节 原令与处置 C9803",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/seam6.txt": "前提 第1节 接入与边界 C6617",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/worker6.txt": "前提 第1节 接入与边界 C6621",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/worker.diff": "前提 第1节 接入与边界 C6623",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/runtime.diff": "前提 第1节 接入与边界 C6624",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/link06.diff": "前提 第1节 接入与边界 C6625",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/HANDOFF_29P.md": "前提 第1节 接入与边界 C7175",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/terminal_accept_paths_iso.txt": "前提 第2节 原计划修复与增量验收 C9831",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/reason_loader.txt": "前提 第2节 原计划修复与增量验收 C6607",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/write_loader6.txt": "前提 第2节 原计划修复与增量验收 C6609",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/loader6.diff": "前提 第2节 原计划修复与增量验收 C6610",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/gate_PLAN_POSIX_29Q6.txt": "前提 第2节 原计划修复与增量验收 C6614",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/accept_join6.py": "前提 第2节 原计划修复与增量验收 C6626",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/PLAN_JOIN6.md": "前提 第2节 原计划修复与增量验收 C6627",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_PLAN_JOIN6.txt": "前提 第2节 原计划修复与增量验收 C6628",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/gate_PLAN_JOIN6.txt": "前提 第2节 原计划修复与增量验收 C6629",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/accept_join6.txt": "前提 第2节 原计划修复与增量验收 C6630",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_8_INSTALL_29Q5_r3.md": "前提 第3节 静态回执与文证状态 C8100",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_8_INSTALL_29Q5_r3.txt": "前提 第3节 静态回执与文证状态 C8101",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/scan_iso.txt": "前提 第4节 历史扫描与补充 C9835",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/lex_iso.txt": "前提 第4节 历史扫描与补充 C9837",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/zero_link6.py": "工具 绑定校验及扫描生成 C6602",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/basis_link6.py": "工具 绑定校验及扫描生成 C6605",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/write_loader6.py": "工具 绑定校验及扫描生成 C6608",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/seam6.py": "工具 绑定校验及扫描生成 C6616",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/worker6.py": "工具 绑定校验及扫描生成 C6620",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/isolated_q4/zero_iso.py": "工具 绑定校验及扫描生成 C9802",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/raw_native.py": "工具 绑定校验及扫描生成 C9832",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/scan_iso.py": "工具 绑定校验及扫描生成 C9834",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/lex_iso.py": "工具 绑定校验及扫描生成 C9836",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证自动核查",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 文证自动核查",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 文证自动核查",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 文证自动核查",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_HANDOFF_P06_LINK_29Q6.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md.nowfill": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/gate_HANDOFF_P06_LINK_29Q6.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/lex_link6.py": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/lex_link6.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/PLAN_POSIX_29Q6.md.nowfill": "工具 核证扫描或文证中间稿",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/PLAN_JOIN6.md.nowfill": "工具 核证扫描或文证中间稿",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/scan_link6.py": "工具 核证扫描或文证中间稿",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/records/scan_link6.txt": "工具 核证扫描或文证中间稿"
    }
    log('SCOPE own Codex JSONL only',src,'first line',first)
    log('Calls only, no tool outputs. SHA256 input and line, available command/file events. Pattern hits can be code literals. No inference of OS-wide activity.')
    risk=re.compile(r'(?i)(?<![\w.])(?:rm|rmdir|del|erase|move|mv|unlink|shutil\.rmtree|os\.remove|os\.unlink|remove-item|move-item|clear-content|set-content|kill|stop-process|ssh|ssh_log\.py|scp|curl|wget|sudo|git\s+(?:reset|push|clean|restore)|start-process|invoke-webrequest)(?![\w.])|\.(?:unlink|rmdir|rename|replace_file)\s*\(')
    known={}; counts=Counter(); flags=[]; offsets=[]; ignores=[]
    end=0
    with src.open('rb') as f:
        for i,b in enumerate(f,1):
            if i<first or not b.endswith(b'\n'): continue
            end=i
            try: o=json.loads(b)
            except ValueError:
                ignores.append(i)
                continue
            e=o.get('payload',{})
            if not isinstance(e,dict):continue
            k=e.get('type',''); typ=o.get('type','')
            if typ=='response_item' and k in ('custom_tool_call','function_call'):
                body=str(e.get('input',e.get('arguments',''))); mode='call'
                ops=re.findall(r"""(?:eval\(load\(['"]([a-z0-9_]+)['"]\)\)|tools\.([a-z_]+))""",body)
                note=(e.get('name'),e.get('call_id'),sha(body.encode()),[x or y for x,y in ops][:18])
            elif k in ('exec_command_end','apply_patch_end','item_completed'):
                item=e.get('item',{}) if k=='item_completed' else e
                if not isinstance(item,dict):continue
                what=item.get('type','')
                if what in ('command_execution','CommandExecution','exec_command_end'):
                    c=item.get('command','')
                    body=str(c[-1]) if isinstance(c,list) and c else str(c)
                    mode='shell';note=(body,item.get('exit_code',item.get('exitCode')))
                elif what in ('FileChange','file_change','apply_patch_end'):
                    files=item.get('changes',{})
                    body=' '.join(str(x if isinstance(x,str) else x.get('path','')) for x in files if isinstance(x,(str,dict)))
                    mode='edit';note=body
                else:continue
            else:continue
            counts[mode]+=1
            offsets.append(i)
            hits=[(m.start(),m.group()) for m in risk.finditer(body)]
            if hits: flags.append((mode,i,hits))
            log(mode,i,o.get('timestamp'),note,'lex',hits)
            s=body.lower().replace(chr(92),'/')
            for p in manual:
                if p not in known and p.rsplit('/',1)[-1].lower() in s:known[p]=i
    log('SUMMARY',first,end,dict(counts),'unparsed',ignores)
    log('FLAG lexical occurrences only',flags)
    log('HEADER manual supplements by-design files, text references and dynamic filenames. First mention not proof of opening. Background references can be earlier files. No inspection of target paths by this scan.')
    log("SSH MANUAL 0 after L32571. Prior P12 and P06 administrative receipts are referenced only. No station call in this local order.")
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. No new commands to a station. Prior local handoff gate checks its own citations. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
