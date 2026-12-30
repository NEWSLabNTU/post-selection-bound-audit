from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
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
    first=37010
    manual={
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md": "前提 第0节 正式派发、授权、原岗交接、底单 C6700",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6701",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_join_j.py": "前提 第0节 正式派发、授权、原岗交接、底单 C6702",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_join_j.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6703",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/sources_join_j.py": "前提 第0节 正式派发、授权、原岗交接、底单 C6715",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/sources_join_j.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6716",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/interface_join_j.py": "前提 第0节 正式派发、授权、原岗交接、底单 C6718",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/interface_join_j.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6719",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md": "前提 第0节 正式派发、授权、原岗交接、底单 C6720",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6721",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/OWNER_06_F3_30J.json": "前提 第0节 正式派发、授权、原岗交接、底单 C6722",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json": "前提 第0节 正式派发、授权、原岗交接、底单 C6723",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_FIRST_06H_r2.md": "前提 第0节 正式派发、授权、原岗交接、底单 C6724",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_FIRST_06H_r2.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6725",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_30I.md": "前提 第0节 正式派发、授权、原岗交接、底单 C6726",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_30I.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6727",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/owner_offline_j.py": "前提 第0节 正式派发、授权、原岗交接、底单 C6728",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/owner_offline_j.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6729",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 正式派发、授权、原岗交接、底单 C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 正式派发、授权、原岗交接、底单 C7013",
  "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C7014",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0节 正式派发、授权、原岗交接、底单 C7015",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_slots_j.py": "前提 第0节 正式派发、授权、原岗交接、底单 C6802",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_slots_j.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6803",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.py": "前提 第0节 正式派发、授权、原岗交接、底单 C6704",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/P06_pair_30i.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6705",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md": "前提 第0节 正式派发、授权、原岗交接、底单 C6430",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_CONTROL_I.txt": "前提 第0节 正式派发、授权、原岗交接、底单 C6431",
  "T5/cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md": "前提 第1节 锁内取号、初始对账与扣费 C6102",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt": "前提 第1节 锁内取号、初始对账与扣费 C6103",
  "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py": "前提 第1节 锁内取号、初始对账与扣费 C6111",
  "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json": "前提 第1节 锁内取号、初始对账与扣费 C6112",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json": "前提 第1节 锁内取号、初始对账与扣费 C6117",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "前提 第1节 锁内取号、初始对账与扣费 C5046",
  "T5/cl1332_mtr_nuplan_118/primary_29a/entry29.py": "前提 第1节 锁内取号、初始对账与扣费 C6129",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py": "前提 第1节 锁内取号、初始对账与扣费 C6123",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py": "前提 第1节 锁内取号、初始对账与扣费 C6122",
  "T5/cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py": "前提 第1节 锁内取号、初始对账与扣费 C6110",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py": "前提 第1节 锁内取号、初始对账与扣费 C5016",
  "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/access_io.py": "前提 第1节 锁内取号、初始对账与扣费 C6304",
  "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py": "前提 第1节 锁内取号、初始对账与扣费 C6305",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/sources_lock_i.txt": "前提 第1节 锁内取号、初始对账与扣费 C6307",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md": "前提 第1节 锁内取号、初始对账与扣费 C6100",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt": "前提 第1节 锁内取号、初始对账与扣费 C6101",
  "T5/cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md": "前提 第1节 锁内取号、初始对账与扣费 C6114",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py": "前提 第1节 锁内取号、初始对账与扣费 C5013",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in": "前提 第1节 锁内取号、初始对账与扣费 C6717",
  "T5/cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md": "前提 第1节 锁内取号、初始对账与扣费 C6118",
  "T5/cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A_r2.txt": "前提 第1节 锁内取号、初始对账与扣费 C6119",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt": "前提 第1节 锁内取号、初始对账与扣费 C6116",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_DISKS_ORDER_29I_r6.md": "前提 第2节 候选及原入口、来源 C6712",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DISKS_ORDER_29I_r6.txt": "前提 第2节 候选及原入口、来源 C6713",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py": "前提 第2节 候选及原入口、来源 C6730",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py": "前提 第2节 候选及原入口、来源 C6731",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py": "前提 第2节 候选及原入口、来源 C6732",
  "T5/cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py": "前提 第2节 候选及原入口、来源 C6113",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py": "前提 第2节 候选及原入口、来源 C5010",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json": "前提 第2节 候选及原入口、来源 C5811",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I2.json": "前提 第2节 候选及原入口、来源 C6315",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in": "前提 第2节 候选及原入口、来源 C6126",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json": "前提 第2节 候选及原入口、来源 C6127",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTROL_06I2.tsv": "前提 第2节 候选及原入口、来源 C6319",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json": "前提 第2节 候选及原入口、来源 C8627",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 第2节 候选及原入口、来源 C3895",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py": "前提 第2节 候选及原入口、来源 C8492",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh": "前提 第2节 候选及原入口、来源 C6223",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md": "前提 第2节 候选及原入口、来源 C6220",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt": "前提 第2节 候选及原入口、来源 C6221",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py": "前提 第2节 候选及原入口、来源 C884",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py": "前提 第2节 候选及原入口、来源 C870",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_08_N.md": "前提 第3节 08 和留出原行政证据 C6706",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_08_N.txt": "前提 第3节 08 和留出原行政证据 C6707",
  "T5/cl_mainline_coord_resume_20261226/takeover/DISPATCH_MTR_08_HELDOUT_29M.md": "前提 第3节 08 和留出原行政证据 C6710",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_MTR_08_HELDOUT_29M.txt": "前提 第3节 08 和留出原行政证据 C6711",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_join_j.py": "前提 第4节 首验和诊断 C6733",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_JOIN_30J.md": "前提 第4节 首验和诊断 C6734",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_JOIN_30J.txt": "前提 第4节 首验和诊断 C6735",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_PLAN_JOIN_30J.txt": "前提 第4节 首验和诊断 C6736",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_join_j.txt": "前提 第4节 首验和诊断 C6737",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_accept_join_j.txt": "前提 第4节 首验和诊断 C6738",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_join_j.py": "前提 第4节 首验和诊断 C6739",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_join_j.txt": "前提 第4节 首验和诊断 C6740",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_FIELD_29N_r2.md": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6708",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_FIELD_29N_r2.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6709",
  "T5/cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6714",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_peer_i.py": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6320",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_peer_i.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6321",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_control_i.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6227",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_30j.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6815",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30J.md": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6860",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30J.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6861",
  "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_30J.md": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6800",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_30J.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6801",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/before_30j.py": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6805",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/before_30j.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6806",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/issued_30j.json": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6807",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_30j.py": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6808",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/receive_30j.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6809",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/meta.json": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6810",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/request.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6811",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/stdout.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6812",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/stderr.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6813",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_30j.py": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6814",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P12_30J.txt": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C6862",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/before_30h.py": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C5704",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_30h.py": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C5707",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_30h.py": "背景 旧项与并行资源单的用途，完整独立底单 scan_30j.txt C5713",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_join_j.py": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_join_j.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/FIRST_JOIN_30J.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_FIRST_JOIN_30J.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_FIRST_JOIN_30J.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证程序按既有设计读取引用和自有依赖",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话原记录"
}
    log('SCOPE own Codex JSONL only',src,'first line',first)
    log('Calls only, no tool outputs. SHA256 input and line, available command/file events. Pattern hits can be code literals. No inference of OS-wide activity.')
    risk=re.compile(r'(?i)(?<![\w.])(?:rm|rmdir|del|erase|move|mv|unlink|shutil\.rmtree|os\.remove|os\.unlink|remove-item|move-item|clear-content|set-content|kill|stop-process|ssh|ssh_log\.py|scp|curl|wget|sudo|urllib|web__run|subprocess\.run|git\s+(?:reset|push|clean|restore)|start-process|invoke-webrequest)(?![\w.])|\.(?:unlink|rmdir|rename|replace_file)\s*\(')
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
            if e.get('type')=='message' and e.get('role')=='assistant' and '#12890 已实退，241 共用短口已交还' in str(e.get('content')):log('RETURNED',i,o.get('timestamp'),'12890')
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
            if hits:
                flags.append((mode,i,hits))
                for st,word in hits:log('CONTEXT',i,word,repr(body[max(0,st-54):st+86]))
            log(mode,i,o.get('timestamp'),note,'lex',hits)
            s=body.lower().replace(chr(92),'/')
            for p in manual:
                if p not in known and p.rsplit('/',1)[-1].lower() in s:known[p]=i
    log('SUMMARY',first,end,dict(counts),'unparsed',ignores)
    log('FLAG lexical occurrences only',flags)
    log('HEADER manual supplements by-design files, text references and dynamic filenames. First mention not proof of opening. Background references can be earlier files. No inspection of target paths by this scan.')
    log('SSH other assignment only: 30J #12896 13:28:14 to 13:28:16 Taipei, exact command, original log lines and separate manifest in records/scan_30j.txt and HANDOFF_P12_30J.md. No P06 call.')
    log('NO MISSING REQUEST FILE inferred. UNISSUED template field, diagnostic only. Expected output P06_JOIN_30J.sh.in comes after E6. Handwritten supplements for administrative handoff names: limited to the following local directories.')
    for p in ['dev08_adapter_29m','dev08_adapter_29m/29n','dev08_adapter_29m/29n/next_n','dev08_adapter_29m/29n/next_n/step_o','dev08_29m']:
        log('工具 nonrecursive name listing only, Get-ChildItem -LiteralPath cl1332_mtr_nuplan_118/'+p,'-File -Filter *HANDOFF* or HANDOFF*.md')
    log('Previous control packet and its gate after 37009 belong to the 30I handoff.')
    for n,line in enumerate(src.open('rb'),1):
        if n<first or n>end or n in ignores:continue
        obj=json.loads(line)
        event=obj.get('payload',{})
        if isinstance(event,dict) and event.get('type') in ('function_call_output','custom_tool_call_output'):
            body=str(event.get('output',''))
            if '原 118 岗即接第一项，我管原共用日志' in body or '不是发站令。立即按上一分工继续' in body:
                log('DISPATCH', n,obj.get('timestamp'),event.get('type'))
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. No other session opened. Reviewer gate reads citations and its own dependencies. Report and final gate after cutoff covered by hand.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
