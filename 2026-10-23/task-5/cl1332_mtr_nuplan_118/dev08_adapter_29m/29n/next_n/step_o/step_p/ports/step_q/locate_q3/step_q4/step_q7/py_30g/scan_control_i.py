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
    first=36410
    manual={
  "T5/cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md": "前提 第0节 受理和引据 C5800",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_WF_ENGINEERING_30H.txt": "前提 第0节 受理和引据 C5801",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_mtrh.txt": "前提 第0节 受理和引据 C5803",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ENV_30H.md": "背景 此前双岗与本次控制出处，未作当前现场结论 C5820",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ENV_30H.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5821",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md": "前提 第2节 位置、收件和初核 C6100",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt": "前提 第2节 位置、收件和初核 C6101",
  "T5/cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md": "前提 第2节 位置、收件和初核 C6102",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_P06_APPOINTMENTS_29H.txt": "前提 第2节 位置、收件和初核 C6103",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/HANDOFF_P06_29J.md": "前提 第2节 位置、收件和初核 C6104",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/CLAIMS_HANDOFF_P06_29J.txt": "前提 第2节 位置、收件和初核 C6105",
  "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/HANDOFF_P06_29D.md": "前提 第2节 位置、收件和初核 C6106",
  "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/CLAIMS_HANDOFF_P06_29D.txt": "前提 第2节 位置、收件和初核 C6107",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/HANDOFF_P06_29H.md": "前提 第2节 位置、收件和初核 C6108",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/CLAIMS_HANDOFF_P06_29H.txt": "前提 第2节 位置、收件和初核 C6109",
  "T5/cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py": "前提 第3至4节 受托入口、核销与后序 C6110",
  "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py": "前提 第2节 位置、收件和初核 C6111",
  "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/ADMIN06_29D.in.json": "前提 第0节 受理和引据 C6112",
  "T5/cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py": "前提 第2节 位置、收件和初核 C6113",
  "T5/cl_mainline_coord_resume_20261226/takeover/REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md": "前提 第0节 受理和引据 C6114",
  "T5/cl_mainline_coord_resume_20261226/takeover/PREP_DEV0607_LAST_MILE_PC_20261228.md": "前提 第0节 受理和引据 C6115",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt": "前提 第0节 受理和引据 C6116",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json": "前提 第2节 位置、收件和初核 C6117",
  "T5/cl1332_mtr_nuplan_118/primary_29a/HANDOFF_P06_29A_r2.md": "前提 第3至4节 受托入口、核销与后序 C6118",
  "T5/cl1332_mtr_nuplan_118/primary_29a/CLAIMS_HANDOFF_P06_29A_r2.txt": "前提 第2节 位置、收件和初核 C6119",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第2节 位置、收件和初核 C7015",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py": "前提 第0节 受理和引据 C916",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py": "前提 第3节 控制目标与首笔入口 C5013",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "前提 第3节 控制目标与首笔入口 C5046",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 受理和引据 C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 受理和引据 C7013",
  "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 受理和引据 C7014",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/mandate_g.txt": "前提 第0节 受理和引据 C5028",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_mtrh.py": "前提 第0节 受理和引据 C5802",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/prep_control_h.py": "前提 第0节 受理和引据 C6120",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/prep_control_h.txt": "前提 第0节 受理和引据 C6121",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/control_parts_h.py": "前提 第0节 受理和引据 C6130",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/control_parts_h.txt": "前提 第0节 受理和引据 C6131",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_DEPLOYMENT_30I.md": "前提 第1节 原审批与分颗引用 C6200",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOYMENT_30I.txt": "前提 第1节 原审批与分颗引用 C6201",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_IMPORTS_30I.md": "前提 第1节 原审批与分颗引用 C6202",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_IMPORTS_30I.txt": "前提 第1节 原审批与分颗引用 C6203",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_30i.py": "前提 第0节 受理和引据 C6204",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_30i.txt": "前提 第0节 受理和引据 C6205",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06G.in.json": "前提 第1节 原审批与分颗引用 C5035",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_06G.in.json": "前提 第1节 原审批与分颗引用 C5036",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_07G.in.json": "前提 第1节 原审批与分颗引用 C5038",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_07G.in.json": "前提 第1节 原审批与分颗引用 C5039",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json": "前提 第3节 控制目标与首笔入口 C5811",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_07H.json": "前提 第1节 原审批与分颗引用 C5814",
  "T5/cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py": "前提 第3节 控制目标与首笔入口 C8476",
  "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 第3节 控制目标与首笔入口 C4416",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl": "前提 第3节 控制目标与首笔入口 C1024",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py": "前提 第3节 控制目标与首笔入口 C7936",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/attach30i.py": "前提 第1节 原审批与分颗引用 C6210",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_BIND_30I.md": "前提 第1节 原审批与分颗引用 C6207",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_BIND_30I.txt": "前提 第1节 原审批与分颗引用 C6208",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_PLAN_BIND_30I.txt": "前提 第1节 原审批与分颗引用 C6209",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/attach30i.txt": "前提 第1节 原审批与分颗引用 C6211",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/approved_i/deployment.doc": "前提 第3节 控制目标与首笔入口 C6212",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/approved_i/imports.doc": "前提 第3节 控制目标与首笔入口 C6213",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I.in.json": "前提 第3节 控制目标与首笔入口 C6214",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_07I.in.json": "前提 第1节 原审批与分颗引用 C6215",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_07G.in.json": "前提 第1节 原审批与分颗引用 C5037",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py": "前提 第1节 原审批与分颗引用 C5017",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/ENV_FIELDS_06H.tsv": "前提 第1节 原审批与分颗引用 C5812",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_07H.in.json": "前提 第1节 原审批与分颗引用 C5813",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/ENV_FIELDS_07H.tsv": "前提 第1节 原审批与分颗引用 C5815",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py": "前提 第1节 原审批与分颗引用 C890",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py": "前提 第1节 原审批与分颗引用 C893",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_KEEP_G.md": "前提 第1节 原审批与分颗引用 C5047",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_KEEP_G.txt": "前提 第1节 原审批与分颗引用 C5048",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/sources29j.py": "前提 第2节 位置、收件和初核 C6122",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py": "前提 第2节 位置、收件和初核 C6123",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json": "前提 第3节 控制目标与首笔入口 C6127",
  "T5/cl1332_mtr_nuplan_118/primary_29a/entry29.py": "前提 第2节 位置、收件和初核 C6129",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md": "前提 第2节 位置、收件和初核 C6220",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt": "前提 第2节 位置、收件和初核 C6221",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh": "前提 第2节 位置、收件和初核 C6222",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DISKS_29I.sh": "前提 第2节 位置、收件和初核 C6223",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/parents_i.py": "前提 第2节 位置、收件和初核 C6224",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/parents_i.txt": "前提 第2节 位置、收件和初核 C6225",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30H.md": "前提 第2节 位置、收件和初核 C5715",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30H.txt": "前提 第2节 位置、收件和初核 C5716",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SOURCE_06_G.json": "前提 第3节 控制目标与首笔入口 C8605",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json": "前提 第3节 控制目标与首笔入口 C879",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json": "前提 第3节 控制目标与首笔入口 C7696",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py": "前提 第3节 控制目标与首笔入口 C992",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py": "前提 第3节 控制目标与首笔入口 C881",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py": "前提 第3至4节 受托入口、核销与后序 C994",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py": "前提 第3节 控制目标与首笔入口 C882",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py": "前提 第3至4节 受托入口、核销与后序 C870",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py": "前提 第3至4节 受托入口、核销与后序 C884",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py": "前提 第3节 控制目标与首笔入口 C883",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py": "前提 第3节 控制目标与首笔入口 C5010",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py": "前提 第3至4节 受托入口、核销与后序 C5016",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in": "前提 第3节 控制目标与首笔入口 C6125",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in": "前提 第3节 控制目标与首笔入口 C6126",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json": "前提 第3节 控制目标与首笔入口 C996",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json": "前提 第3节 控制目标与首笔入口 C5024",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt": "前提 第3节 控制目标与首笔入口 C7697",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json": "前提 第3节 控制目标与首笔入口 C4422",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json": "前提 第3节 控制目标与首笔入口 C1122",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json": "前提 第3节 控制目标与首笔入口 C7937",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_06H.in.json": "前提 第3节 控制目标与首笔入口 C5810",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json": "前提 第3节 控制目标与首笔入口 C8627",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py": "前提 第3节 控制目标与首笔入口 C8631",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/compose.py": "前提 第3节 控制目标与首笔入口 C6124",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_F3_30G.md": "前提 第3节 控制目标与首笔入口 C8632",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_F3_30G.txt": "前提 第3节 控制目标与首笔入口 C8633",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/index06_i.py": "前提 第3节 控制目标与首笔入口 C6216",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/index06_i.txt": "前提 第3节 控制目标与首笔入口 C6217",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTROL_06I.tsv": "前提 第3节 控制目标与首笔入口 C6218",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/single_admin.py": "背景 此前双岗与本次控制出处，未作当前现场结论 C6128",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_env_nm_h.py": "背景 此前双岗与本次控制出处，未作当前现场结论 C5818",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_env_nm_h.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5819",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ENV_30H.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5822",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_A04_NM_G.md": "背景 此前双岗与本次控制出处，未作当前现场结论 C5550",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_A04_NM_G.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5551",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_A04_NM_G.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5552",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/source_30h.py": "背景 此前双岗与本次控制出处，未作当前现场结论 C5804",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/source_30h.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5805",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/field_basis_30h.py": "背景 此前双岗与本次控制出处，未作当前现场结论 C5806",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/field_basis_30h.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5807",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/review_tables_h.py": "背景 此前双岗与本次控制出处，未作当前现场结论 C5808",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/review_tables_h.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5809",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diff_runtime_h.py": "背景 此前双岗与本次控制出处，未作当前现场结论 C5816",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diff_runtime_h.txt": "背景 此前双岗与本次控制出处，未作当前现场结论 C5817",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_control_i.py": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_control_i.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_CONTROL_I.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_CONTROL_I.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P06_CONTROL_I.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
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
    log('SSH no calls for this delta. Earlier evidence through line 36409 covered by records/scan_env_nm_h.txt. Prior time references are administrative only.')
    log('Folder filter: previously assigned local 29i, nonrecursive *HANDOFF* names only, selecting the old creation and measurement handoff. No log or data folder search.')
    # Only record the relevant incoming text or our two posts correcting one display typo.
    keys=('先核双卷与原日志依据','peer 只认已有 Wayformer 参照原证','脚本 SHA-256 为 '+chr(96)+'6af2d244','上条手抄脚本摘要')
    with src.open('rb') as f:
        for i,b in enumerate(f,1):
            if i<first or i>end or i in ignores: continue
            if not any(w.encode() in b for w in keys):continue
            obj=json.loads(b)
            e=obj.get('payload',{})
            if not isinstance(e,dict):continue
            if e.get('type') in ('custom_tool_call','function_call'): continue
            body=str(e.get('content') or e.get('message') or e.get('output') or '')
            for key in keys:
                j=body.find(key)
                if j>=0:
                    log('NOTES',i,obj.get('timestamp'),e.get('type'),e.get('role'),body[max(0,j-54):j+120])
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
