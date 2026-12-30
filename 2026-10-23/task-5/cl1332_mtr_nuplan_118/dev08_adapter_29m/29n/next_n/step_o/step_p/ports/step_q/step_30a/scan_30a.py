from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[8]
O=W.parents[3]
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
    first=32954
    manual={
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 30A和29Q7 第0节 原委派及第七版 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 30A和29Q7 第0节 原委派及第七版 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 30A和29Q7 第0节 原委派及第七版 C7014",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 30A和29Q7 第0节 原委派及第七版 C7015",
     "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_DT_30A.md": "前提 30A 第0节 复核和独占 C3000",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_DT_30A.txt": "前提 30A 第0节 复核和独占 C3001",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/zero_30a.txt": "前提 30A 第0节 复核和独占 C3003",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/before_30a.txt": "前提 30A 第0节 复核和独占 C3005",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "前提 30A 第0节 复核和独占 C7190",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "前提 30A 第0节 复核和独占 C7191",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "前提 30A 第0节 复核和独占 C7179",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "前提 30A 第0节 复核和独占 C7180",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "前提 30A 第0节 复核和独占 C7193",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "前提 30A 第0节 复核和独占 C7194",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md": "前提 30A 第0节 复核和独占 C9963",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5_r2.txt": "前提 30A 第0节 复核和独占 C9964",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/ready_p12.txt": "前提 30A 第0节 复核和独占 C4813",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/issued_30a.json": "前提 30A 第1节 当次原证 C3006",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/receive_30a.txt": "前提 30A 第1节 当次原证 C3008",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/meta.json": "前提 30A 第1节 当次原证 C3009",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/request.txt": "前提 30A 第1节 当次原证 C3010",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stdout.txt": "前提 30A 第1节 当次原证 C3011",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stderr.txt": "前提 30A 第1节 当次原证 C3012",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "前提 30A 第1节 当次原证 C7106",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "前提 30A 第1节 当次原证 C7107",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "前提 30A 第1节 当次原证 C6443",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 30A 第1节 当次原证 C7189",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "前提 30A 第1节 当次原证 C7096",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "前提 30A 第1节 当次原证 C7097",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "前提 30A 第2节 既有方案及合成 C7105",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "前提 30A 第2节 既有方案及合成 C7108",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py": "前提 30A 第2节 既有方案及合成 C7111",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/ready_p12.py": "工具 30A 采集准备、当次核对和脚本来源 C4812",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/zero_30a.py": "工具 30A 采集准备、当次核对和脚本来源 C3002",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/before_30a.py": "工具 30A 采集准备、当次核对和脚本来源 C3004",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/receive_30a.py": "工具 30A 采集准备、当次核对和脚本来源 C3007",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/before_q5.py": "工具 30A 采集准备、当次核对和脚本来源 C9904",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/receive_q5.py": "工具 30A 采集准备、当次核对和脚本来源 C9907",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md": "前提 29Q7 第0节 管辖及第零步 C4800",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt": "前提 29Q7 第0节 管辖及第零步 C4801",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/zero_close7.txt": "前提 29Q7 第0节 管辖及第零步 C4803",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/basis_close7.txt": "前提 29Q7 第0节 管辖及第零步 C4805",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/sources_close7.txt": "前提 29Q7 第0节 管辖及第零步 C4808",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md": "前提 29Q7 第0节 管辖及第零步 C7020",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt": "前提 29Q7 第0节 管辖及第零步 C7038",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md": "前提 29Q7 第0节 管辖及第零步 C7930",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_HANDOFF_P06_LINK_29Q6.txt": "前提 29Q7 第0节 管辖及第零步 C7931",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md": "前提 29Q7 第0节 管辖及第零步 C7814",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt": "前提 29Q7 第0节 管辖及第零步 C7815",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/check_29l.txt": "前提 29Q7 第1节 原证及接点 C4806",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh": "前提 29Q7 第1节 原证及接点 C4809",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py": "前提 29Q7 第1节 原证及接点 C4810",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py": "前提 29Q7 第1节 原证及接点 C4811",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py": "前提 29Q7 第1节 原证及接点 C610",
     "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 29Q7 第1节 原证及接点 C4416",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh": "前提 29Q7 第1节 原证及接点 C6409",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md": "前提 29Q7 第1节 原证及接点 C6804",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json": "前提 29Q7 第1节 原证及接点 C6324",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md": "前提 29Q7 第1节 原证及接点 C6328",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_P06_SOFT_N.txt": "前提 29Q7 第1节 原证及接点 C6329",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/HANDOFF_Q3.md": "前提 29Q7 第1节 原证及接点 C7607",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/runtime_q6.py": "前提 29Q7 第1节 原证及接点 C6618",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/link06_q6.py": "前提 29Q7 第1节 原证及接点 C6619",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py": "前提 29Q7 第1节 原证及接点 C8517",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py": "前提 29Q7 第1节 原证及接点 C9813",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json": "前提 29Q7 第1节 原证及接点 C8928",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/accept_id7.py": "前提 29Q7 第2节 计划、首证及原值 C4814",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/PLAN_ID7.md": "前提 29Q7 第2节 计划、首证及原值 C4815",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_PLAN_ID7.txt": "前提 29Q7 第2节 计划、首证及原值 C4816",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/gate_PLAN_ID7.txt": "前提 29Q7 第2节 计划、首证及原值 C4817",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/accept_id7.txt": "前提 29Q7 第2节 计划、首证及原值 C4818",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/terminal_accept_id7.txt": "前提 29Q7 第2节 计划、首证及原值 C4819",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/raw_crlf7.txt": "前提 29Q7 第2节 计划、首证及原值 C4836",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q5.tsv": "前提 29Q7 第3节 旧定位 C7813",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md": "前提 29Q7 第3节 旧定位 C9660",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/CLAIMS_HANDOFF_N10_LINKS_29Q.txt": "前提 29Q7 第3节 旧定位 C9661",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/zero_close7.py": "工具 29Q7 原证和编辑器 C4802",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/basis_close7.py": "工具 29Q7 原证和编辑器 C4804",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/sources_close7.py": "工具 29Q7 原证和编辑器 C4807",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/raw_crlf7.py": "工具 29Q7 原证和编辑器 C4835",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/volatile_raw7.py": "工具 29Q7 原证和编辑器 C4820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile_raw7.txt": "工具 29Q7 原证和编辑器 C4821",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/restore_edit7.py": "工具 29Q7 原证和编辑器 C4822",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/restore_edit7.txt": "工具 29Q7 原证和编辑器 C4823",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/first_lookup.txt": "工具 29Q7 原证和编辑器 C4824",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/reason.txt": "工具 29Q7 原证和编辑器 C4825",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/lookup_old.js": "工具 29Q7 原证和编辑器 C4826",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/lookup_r2.js": "工具 29Q7 原证和编辑器 C4827",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/lookup.diff": "工具 29Q7 原证和编辑器 C4828",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/lookup_r2.txt": "工具 29Q7 原证和编辑器 C4829",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/original_33197.json": "工具 29Q7 原证和编辑器 C4830",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/original_33215.json": "工具 29Q7 原证和编辑器 C4831",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/original_33217.json": "工具 29Q7 原证和编辑器 C4832",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/edit_a.txt": "工具 29Q7 原证和编辑器 C4833",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/restore.json": "工具 29Q7 原证和编辑器 C4834",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/scan_link6.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/lex_link6.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/HANDOFF_P12_30A.md": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/CLAIMS_HANDOFF_P12_30A.txt": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/HANDOFF_P12_30A.md.nowfill": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/gate_HANDOFF_P12_30A.txt": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/lex_30a.py": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/lex_30a.txt": "工具 交接及截点后手补",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "背景 原包装器仅由其自身按设计追加，不读",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/PLAN_ID7.md.nowfill": "工具 计划填时副本"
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
    log("SSH MANUAL 1 only under 30A. Host 10.4.42.241 #12873 on 2026-12-30 +08 10:29:45 to 10:29:47. One absolute script, shell command in scan. meta.json 1-10; request.txt 1-252; stdout.txt 1; stderr.txt empty. No P06 site action.")
    for sub in [W,T/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7']:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. Sole site action as listed above. Prior local handoff gate checks its own citations. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
