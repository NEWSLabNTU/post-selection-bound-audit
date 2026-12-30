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
    first=33523
    manual={
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 两单第0节 通用纪律、当班角色 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 两单第0节 通用纪律、当班角色 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 两单第0节 通用纪律、当班角色 C7014",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 两单第0节 通用纪律、当班角色 C7015",
     "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_DT_30A.md": "背景 P12 独立交付和早期扫描 C3000",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_DT_30A.txt": "背景 P12 独立交付和早期扫描 C3001",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/zero_30a.py": "背景 P12 独立交付和早期扫描 C3002",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/zero_30a.txt": "背景 P12 独立交付和早期扫描 C3003",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/before_30a.py": "背景 P12 独立交付和早期扫描 C3004",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/before_30a.txt": "背景 P12 独立交付和早期扫描 C3005",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/issued_30a.json": "背景 P12 独立交付和早期扫描 C3006",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/receive_30a.py": "背景 P12 独立交付和早期扫描 C3007",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/receive_30a.txt": "背景 P12 独立交付和早期扫描 C3008",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/meta.json": "前提 CL149 第0节 管辖、时窗和已核原证 C8121",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/request.txt": "背景 P12 独立交付和早期扫描 C3010",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stdout.txt": "前提 CL149 第0节 管辖、时窗和已核原证 C8122",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12873_10.4.42.241/stderr.txt": "背景 P12 独立交付和早期扫描 C3012",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/scan_30a.py": "前提 两单第4节 前段审计原件 C3013",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/scan_30a.txt": "前提 两单第4节 前段审计原件 C3014",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/lex_30a.py": "前提 两单第4节 前段审计原件 C3015",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/lex_30a.txt": "前提 两单第4节 前段审计原件 C3016",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/HANDOFF_P12_30A.md": "背景 P12 独立交付和早期扫描 C3017",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/CLAIMS_HANDOFF_P12_30A.txt": "背景 P12 独立交付和早期扫描 C3018",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/gate_HANDOFF_P12_30A.txt": "背景 P12 独立交付和早期扫描 C3019",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/ready_p12.py": "背景 P12 独立交付和早期扫描 C4812",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/ready_p12.txt": "背景 P12 独立交付和早期扫描 C4813",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "背景 P12 独立交付和早期扫描 C7096",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "背景 P12 独立交付和早期扫描 C7097",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "背景 P12 独立交付和早期扫描 C7105",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "背景 P12 独立交付和早期扫描 C7106",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "背景 P12 独立交付和早期扫描 C7107",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "背景 P12 独立交付和早期扫描 C7108",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py": "背景 P12 独立交付和早期扫描 C7111",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "背景 P12 独立交付和早期扫描 C6443",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/finite_29q.py": "背景 P12 独立交付和早期扫描 C9207",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "背景 P12 独立交付和早期扫描 C7179",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "背景 P12 独立交付和早期扫描 C7180",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "背景 P12 独立交付和早期扫描 C7190",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "背景 P12 独立交付和早期扫描 C7191",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "背景 P12 独立交付和早期扫描 C7193",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "背景 P12 独立交付和早期扫描 C7194",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CL149_INSTALL_30A.md": "前提 CL149 第0节 管辖、时窗和已核原证 C3200",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CL149_INSTALL_30A.txt": "前提 CL149 第0节 管辖、时窗和已核原证 C3201",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/zero_149a.txt": "前提 CL149 第0节 管辖、时窗和已核原证 C3203",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/review_149a.txt": "前提 CL149 第0节 管辖、时窗和已核原证 C3205",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md": "前提 CL149 第0节 管辖、时窗和已核原证 C7814",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt": "前提 CL149 第0节 管辖、时窗和已核原证 C7815",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/HANDOFF_CL149_6.md": "前提 CL149 第0节 管辖、时窗和已核原证 C7934",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/CLAIMS_HANDOFF_CL149_6.txt": "前提 CL149 第0节 管辖、时窗和已核原证 C7935",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_CL149_7.md": "前提 CL149 第0节 管辖、时窗和已核原证 C8150",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_CL149_7.txt": "前提 CL149 第0节 管辖、时窗和已核原证 C8151",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INSTALL_CL149_7.sh": "前提 CL149 第1节 单件安装及原口 C877",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/EXPECTED_7.txt": "前提 CL149 第1节 单件安装及原口 C878",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py": "前提 CL149 第1节 单件安装及原口 C7936",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json": "前提 CL149 第1节 单件安装及原口 C7937",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CONTACT_7.json": "前提 CL149 第1节 单件安装及原口 C897",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py": "前提 CL149 第1节 单件安装及原口 C870",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/before_149a.txt": "前提 CL149 第1节 单件安装及原口 C3223",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/issued_149a.json": "前提 CL149 第1节 单件安装及原口 C3224",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/receive_149a.txt": "前提 CL149 第1节 单件安装及原口 C3226",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12874_10.4.42.241/meta.json": "前提 CL149 第1节 单件安装及原口 C3227",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12874_10.4.42.241/request.txt": "前提 CL149 第1节 单件安装及原口 C3228",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12874_10.4.42.241/stdout.txt": "前提 CL149 第1节 单件安装及原口 C3229",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12874_10.4.42.241/stderr.txt": "前提 CL149 第1节 单件安装及原口 C3230",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/PLAN_LINK7.md": "前提 CL149 第2节 计划、静态和写回增量 C873",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/records/verify_7.txt": "前提 CL149 第2节 计划、静态和写回增量 C876",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/rehearse_149a.py": "前提 CL149 第2节 计划、静态和写回增量 C3206",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/receive_149a.py": "前提 CL149 第2节 计划、静态和写回增量 C3207",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/PLAN_ENV149.md": "前提 CL149 第2节 计划、静态和写回增量 C3208",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/CLAIMS_PLAN_ENV149.txt": "前提 CL149 第2节 计划、静态和写回增量 C3209",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/records/gate_PLAN_ENV149.txt": "前提 CL149 第2节 计划、静态和写回增量 C3210",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/reason.txt": "前提 CL149 第2节 计划、静态和写回增量 C3211",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/PLAN_ENV149.md": "前提 CL149 第2节 计划、静态和写回增量 C3212",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/CLAIMS_PLAN_ENV149.txt": "前提 CL149 第2节 计划、静态和写回增量 C3213",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/gate_PLAN_ENV149.txt": "前提 CL149 第2节 计划、静态和写回增量 C3214",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/prep_r2149.py": "前提 CL149 第2节 计划、静态和写回增量 C3215",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/prep_r2149.txt": "前提 CL149 第2节 计划、静态和写回增量 C3216",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/plan.diff": "前提 CL149 第2节 计划、静态和写回增量 C3217",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/rehearse_149a.py": "前提 CL149 第2节 计划、静态和写回增量 C3218",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/receive_149a.py": "前提 CL149 第2节 计划、静态和写回增量 C3219",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/rehearse_149a.txt": "前提 CL149 第2节 计划、静态和写回增量 C3221",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/zero_149a.py": "工具 CL149 第0-2节 本机核对程序 C3202",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a/review_149a.py": "工具 CL149 第0-2节 本机核对程序 C3204",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/before_149a.py": "工具 CL149 第0-2节 本机核对程序 C3222",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md": "前提 身份 第0节 派发和现场更正依据 C4800",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt": "前提 身份 第0节 派发和现场更正依据 C4801",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/zero_close7.txt": "前提 身份 第0节 派发和现场更正依据 C4803",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/basis_close7.txt": "前提 身份 第0节 派发和现场更正依据 C4805",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/sources_close7.txt": "前提 身份 第0节 派发和现场更正依据 C4808",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md": "前提 身份 第0节 派发和现场更正依据 C7930",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_HANDOFF_P06_LINK_29Q6.txt": "前提 身份 第0节 派发和现场更正依据 C7931",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md": "前提 身份 第0节 派发和现场更正依据 C7020",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt": "前提 身份 第0节 派发和现场更正依据 C7038",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_ID_30A.md": "前提 身份 第0节 派发和现场更正依据 C3400",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ID_30A.txt": "前提 身份 第0节 派发和现场更正依据 C3401",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/zero_id30.txt": "前提 身份 第0节 派发和现场更正依据 C3403",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_ID_30A_r2.md": "前提 身份 第0节 派发和现场更正依据 C3420",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ID_30A_r2.txt": "前提 身份 第0节 派发和现场更正依据 C3421",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/zero_id30r2.txt": "前提 身份 第0节 派发和现场更正依据 C3423",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/before_id30.txt": "前提 身份 第0节 派发和现场更正依据 C3425",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py": "前提 身份 第1节 原依据、实测和独立发行接点 C610",
     "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 身份 第1节 原依据、实测和独立发行接点 C4416",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json": "前提 身份 第1节 原依据、实测和独立发行接点 C6324",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md": "前提 身份 第1节 原依据、实测和独立发行接点 C6804",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh": "前提 身份 第1节 原依据、实测和独立发行接点 C6409",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py": "前提 身份 第1节 原依据、实测和独立发行接点 C9813",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/runtime_q6.py": "前提 身份 第1节 原依据、实测和独立发行接点 C6618",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/link06_q6.py": "前提 身份 第1节 原依据、实测和独立发行接点 C6619",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json": "前提 身份 第1节 原依据、实测和独立发行接点 C8928",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/check_29l.txt": "前提 身份 第1节 原依据、实测和独立发行接点 C4806",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh": "前提 身份 第1节 原依据、实测和独立发行接点 C4809",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py": "前提 身份 第1节 原依据、实测和独立发行接点 C4810",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py": "前提 身份 第1节 原依据、实测和独立发行接点 C4811",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/issued_id30.json": "前提 身份 第1节 原依据、实测和独立发行接点 C3426",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/rc_id30.txt": "前提 身份 第1节 原依据、实测和独立发行接点 C3428",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json": "前提 身份 第1节 原依据、实测和独立发行接点 C3429",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/request.txt": "前提 身份 第1节 原依据、实测和独立发行接点 C3430",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt": "前提 身份 第1节 原依据、实测和独立发行接点 C3431",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stderr.txt": "前提 身份 第1节 原依据、实测和独立发行接点 C3432",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/accept_id7.py": "前提 身份 第2节 原计划、回显和修正 C4814",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/PLAN_ID7.md": "前提 身份 第2节 原计划、回显和修正 C4815",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_PLAN_ID7.txt": "前提 身份 第2节 原计划、回显和修正 C4816",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/gate_PLAN_ID7.txt": "前提 身份 第2节 原计划、回显和修正 C4817",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/accept_id7.txt": "前提 身份 第2节 原计划、回显和修正 C4818",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/terminal_accept_id7.txt": "前提 身份 第2节 原计划、回显和修正 C4819",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/raw_crlf7.py": "前提 身份 第2节 原计划、回显和修正 C4835",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/raw_crlf7.txt": "前提 身份 第2节 原计划、回显和修正 C4836",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/echo7.py": "前提 身份 第2节 原计划、回显和修正 C4837",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo7_raw.txt": "前提 身份 第2节 原计划、回显和修正 C4838",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo7_terminal.json": "前提 身份 第2节 原计划、回显和修正 C4839",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo_r2/reason.txt": "前提 身份 第2节 原计划、回显和修正 C4840",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo_r2/fixture.diff": "前提 身份 第2节 原计划、回显和修正 C4841",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/accept_id7_r2.py": "前提 身份 第2节 原计划、回显和修正 C4848",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/PLAN_ID7_r2.md": "前提 身份 第2节 原计划、回显和修正 C4843",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_PLAN_ID7_r2.txt": "前提 身份 第2节 原计划、回显和修正 C4844",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/gate_PLAN_ID7_r2.txt": "前提 身份 第2节 原计划、回显和修正 C4845",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/stage7.py": "前提 身份 第2节 原计划、回显和修正 C4846",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/stage7.txt": "前提 身份 第2节 原计划、回显和修正 C4847",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/accept_id7_r2.txt": "前提 身份 第2节 原计划、回显和修正 C4849",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/echo_r2/accept_id7_r2.txt": "前提 身份 第2节 原计划、回显和修正 C3435",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q5.tsv": "前提 身份 第3节 既核 N10 普通定位 C7813",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md": "前提 身份 第3节 既核 N10 普通定位 C9660",
     "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/CLAIMS_HANDOFF_N10_LINKS_29Q.txt": "前提 身份 第3节 既核 N10 普通定位 C9661",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/volatile_raw7.py": "前提 身份 第4节 编辑工具原错留证 C4820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile_raw7.txt": "前提 身份 第4节 编辑工具原错留证 C4821",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/restore_edit7.py": "前提 身份 第4节 编辑工具原错留证 C4822",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/restore_edit7.txt": "前提 身份 第4节 编辑工具原错留证 C4823",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/first_lookup.txt": "前提 身份 第4节 编辑工具原错留证 C4824",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/reason.txt": "前提 身份 第4节 编辑工具原错留证 C4825",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/lookup_old.js": "前提 身份 第4节 编辑工具原错留证 C4826",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/lookup_r2.js": "前提 身份 第4节 编辑工具原错留证 C4827",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/lookup.diff": "前提 身份 第4节 编辑工具原错留证 C4828",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/lookup_r2.txt": "前提 身份 第4节 编辑工具原错留证 C4829",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/original_33197.json": "前提 身份 第4节 编辑工具原错留证 C4830",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/original_33215.json": "前提 身份 第4节 编辑工具原错留证 C4831",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/original_33217.json": "前提 身份 第4节 编辑工具原错留证 C4832",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/edit_a.txt": "前提 身份 第4节 编辑工具原错留证 C4833",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/volatile7/restore.json": "前提 身份 第4节 编辑工具原错留证 C4834",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/record_edit30.py": "前提 身份 第4节 编辑工具原错留证 C3404",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/record_edit30.txt": "前提 身份 第4节 编辑工具原错留证 C3405",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/lookup.js": "前提 身份 第4节 编辑工具原错留证 C3406",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/first.json": "前提 身份 第4节 编辑工具原错留证 C3407",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/diag_key.js": "前提 身份 第4节 编辑工具原错留证 C3408",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/diag_key.txt": "前提 身份 第4节 编辑工具原错留证 C3409",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/reason.txt": "前提 身份 第4节 编辑工具原错留证 C3410",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/lookup.diff": "前提 身份 第4节 编辑工具原错留证 C3411",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/lookup_r2.js": "前提 身份 第4节 编辑工具原错留证 C3412",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/editor_id30/lookup_r2.txt": "前提 身份 第4节 编辑工具原错留证 C3413",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/zero_close7.py": "工具 身份 本机核对与实收 C4802",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/basis_close7.py": "工具 身份 本机核对与实收 C4804",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/sources_close7.py": "工具 身份 本机核对与实收 C4807",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/zero_id30.py": "工具 身份 本机核对与实收 C3402",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/zero_id30r2.py": "工具 身份 本机核对与实收 C3422",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/before_id30.py": "工具 身份 本机核对与实收 C3424",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/rc_id30.py": "工具 身份 本机核对与实收 C3427",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 两单第1节 原口、交口和时段 C7189",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/index_id30.py": "前提 两单第1节 原口、交口和时段 C3433",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/index_id30.txt": "前提 两单第1节 原口、交口和时段 C3434",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/scan_link6.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/lex_link6.py": "工具 原文证程序和本会话扫描源码",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md.nowfill": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/gate_HANDOFF_ID7.txt": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/lex_id7.py": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/records/lex_id7.txt": "工具 交接及截点后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/HANDOFF_ENV149.md": "工具 CL149 交接手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/CLAIMS_HANDOFF_ENV149.txt": "工具 CL149 交接手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/HANDOFF_ENV149.md.nowfill": "工具 CL149 交接手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/records/gate_HANDOFF_ENV149.txt": "工具 CL149 交接手补",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "背景 仅由原包装器自动追加，未读"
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
    log('SSH MANUAL 2 #12874 CL149 2026-12-30 +08 10:48:22 to 10:48:24 absolute script request.txt 1-241, meta.json 1-10, stdout.txt 1-4, stderr.txt empty. #12875 ID 10:50:28 to 10:50:30 relative script request.txt 1-125, meta.json 1-10, stdout.txt 1, stderr.txt empty. Original commands above. Prior #12873 covered by scan_30a.')
    for sub in [W,T/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a',T/'cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2']:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. Site actions as listed above. Prior local handoff gate checks its own citations. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
