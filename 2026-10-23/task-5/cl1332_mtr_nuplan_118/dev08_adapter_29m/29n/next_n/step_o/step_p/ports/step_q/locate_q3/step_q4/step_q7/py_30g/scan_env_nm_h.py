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
    first=36085
    manual={
  "T5/cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md": "前提 第0节 派单、原任命与边界 C5800",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_WF_ENGINEERING_30H.txt": "前提 第0节 派单、原任命与边界 C5801",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_mtrh.txt": "前提 第0节 派单、原任命与边界 C5803",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 派单、原任命与边界 C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 派单、原任命与边界 C7013",
  "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 派单、原任命与边界 C7014",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0节 派单、原任命与边界 C7015",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/mandate_g.txt": "前提 第0节 派单、原任命与边界 C5028",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_KEEP_G.md": "前提 第1节 受托与版本交接及两颗审核材料 C5047",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_KEEP_G.txt": "前提 第1节 受托与版本交接及两颗审核材料 C5048",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_F3_30G.md": "前提 第1节 受托与版本交接及两颗审核材料 C8632",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_F3_30G.txt": "前提 第1节 受托与版本交接及两颗审核材料 C8633",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py": "前提 第1节 受托与版本交接及两颗审核材料 C8631",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SOURCE_06_G.json": "前提 第1节 受托与版本交接及两颗审核材料 C8605",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py": "前提 第1节 受托与版本交接及两颗审核材料 C5016",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py": "前提 第1节 受托与版本交接及两颗审核材料 C5017",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json": "前提 第1节 受托与版本交接及两颗审核材料 C8627",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06G.in.json": "前提 第1节 受托与版本交接及两颗审核材料 C5035",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_06G.in.json": "前提 第1节 受托与版本交接及两颗审核材料 C5036",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_07G.in.json": "前提 第1节 受托与版本交接及两颗审核材料 C5037",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_07G.in.json": "前提 第1节 受托与版本交接及两颗审核材料 C5038",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_07G.in.json": "前提 第1节 受托与版本交接及两颗审核材料 C5039",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/source_30h.txt": "前提 第1节 受托与版本交接及两颗审核材料 C5805",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/field_basis_30h.txt": "前提 第1节 受托与版本交接及两颗审核材料 C5807",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/review_tables_h.txt": "前提 第1节 受托与版本交接及两颗审核材料 C5809",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_06H.in.json": "前提 第1节 受托与版本交接及两颗审核材料 C5810",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json": "前提 第1节 受托与版本交接及两颗审核材料 C5811",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/ENV_FIELDS_06H.tsv": "前提 第1节 受托与版本交接及两颗审核材料 C5812",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_07H.in.json": "前提 第1节 受托与版本交接及两颗审核材料 C5813",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_07H.json": "前提 第1节 受托与版本交接及两颗审核材料 C5814",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/ENV_FIELDS_07H.tsv": "前提 第1节 受托与版本交接及两颗审核材料 C5815",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diff_runtime_h.txt": "前提 第1节 受托与版本交接及两颗审核材料 C5817",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C870",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C883",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C893",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C881",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C890",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C7696",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C7697",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C7937",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C952",
  "T5/cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C8476",
  "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C4416",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C7814",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C7815",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C7936",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C1024",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C4422",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C1122",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C5024",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INNER_707.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C887",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C5046",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C996",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C997",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C879",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C888",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C994",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C995",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/live_30g.txt": "前提 第2节 原软件、安装证、投影和入口，只按既有证据和来源指针 C8546",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_kg.py": "背景 先前审计、一次验收与独立资源单 C5044",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_kg.txt": "背景 先前审计、一次验收与独立资源单 C5045",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_KEEP_G.txt": "背景 先前审计、一次验收与独立资源单 C5049",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_30h.txt": "背景 先前审计、一次验收与独立资源单 C5714",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30H.md": "背景 先前审计、一次验收与独立资源单 C5715",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30H.txt": "背景 先前审计、一次验收与独立资源单 C5716",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_KEEP_G.md": "背景 先前审计、一次验收与独立资源单 C5029",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_KEEP_G.txt": "背景 先前审计、一次验收与独立资源单 C5030",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_keeper_g.txt": "背景 先前审计、一次验收与独立资源单 C5033",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_mtrh.py": "工具 本机摘取、编表与差异 C5802",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/source_30h.py": "工具 本机摘取、编表与差异 C5804",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/field_basis_30h.py": "工具 本机摘取、编表与差异 C5806",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/review_tables_h.py": "工具 本机摘取、编表与差异 C5808",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diff_runtime_h.py": "工具 本机摘取、编表与差异 C5816",
  "T5/cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5500",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5501",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_a04_g.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5502",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_a04_g.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5503",
  "T5/cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C8446",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C8447",
  "T5/cl_mainline_coord_resume_20261226/takeover/DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C8448",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C8449",
  "T5/cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/HANDOFF_A04_29Q7.md": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C8277",
  "T5/cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_A04_29Q7.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C8278",
  "T5/cl1329_keyan11/direct_30e/records/a04_held_e.tsv": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C8438",
  "T5/cl1332_mtr_nuplan_118/range_a04_28d/HANDOFF_NM_A04_28D.md": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5512",
  "T5/cl1332_mtr_nuplan_118/range_a04_28d/CLAIMS_HANDOFF_NM_A04_28D.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5513",
  "T5/cl1332_mtr_nuplan_118/aux_28i/HANDOFF_NM_28I.md": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5514",
  "T5/cl1332_mtr_nuplan_118/aux_28i/CLAIMS_HANDOFF_NM_28I.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5515",
  "T5/cl1332_mtr_nuplan_118/aux_nm_28j/HANDOFF_NM_28J.md": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5516",
  "T5/cl1332_mtr_nuplan_118/aux_nm_28j/CLAIMS_HANDOFF_NM_28J.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5517",
  "T5/cl1332_mtr_nuplan_118/range_a04_28h/HANDOFF_NM_A04_28H.md": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5518",
  "T5/cl1332_mtr_nuplan_118/range_a04_28h/CLAIMS_HANDOFF_NM_A04_28H.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5519",
  "T5/cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/bind_q7.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5520",
  "T5/cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/step_q7/calls_q7.tsv": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5521",
  "T5/cl1329_keyan11/range_a04_28h/route_h.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5522",
  "T5/cl1329_keyan11/range_a04_28d_distance/history_d1.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5523",
  "T5/cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/step_q4/step_q5/bridge_q5.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5524",
  "T5/cl_supp04_paired_futures_20261229/next_n/step_p/step_q/repair_1/check_cell_q.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5525",
  "T5/cl1329_keyan11/range_a04_28e/counts_e.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5526",
  "T5/cl1329_keyan11/range_a04_28d_distance/summary_d1.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5527",
  "T5/cl1332_mtr_nuplan_118/range_a04_28h/nm28h.py": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5530",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/source_nm_g.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5511",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/routes_nm_g.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5529",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/nm_input_g.txt": "前提 A04 第0至2节 同期单派发与原接法，未调用业务或读实物 C5532",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/source_nm_g.py": "工具 A04 第3节 原值、显示与首错存证 C5510",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/routes_nm_g.py": "工具 A04 第3节 原值、显示与首错存证 C5528",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/nm_input_g.py": "工具 A04 第3节 原值、显示与首错存证 C5531",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/display_nm_original.js": "工具 A04 第3节 原值、显示与首错存证 C5533",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/display_nm_first.txt": "工具 A04 第3节 原值、显示与首错存证 C5534",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_display_nm.py": "工具 A04 第3节 原值、显示与首错存证 C5535",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_display_nm.txt": "工具 A04 第3节 原值、显示与首错存证 C5536",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/display_nm_reason.txt": "工具 A04 第3节 原值、显示与首错存证 C5537",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/display_nm_r2.js": "工具 A04 第3节 原值、显示与首错存证 C5538",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/display_nm.diff": "工具 A04 第3节 原值、显示与首错存证 C5539",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/display_nm_r2.txt": "工具 A04 第3节 原值、显示与首错存证 C5540",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_env_nm_h.py": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_env_nm_h.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ENV_30H.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ENV_30H.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ENV_30H.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_A04_NM_G.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_A04_NM_G.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_A04_NM_G.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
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
    log('SSH scope no new site call. Earlier cutoff and P12 independent resource request covered by records/scan_kg.txt and original #12890 handoff.')
    log('Own transcript supplement: identify first display-only syntax error and recover original text if available.')
    with src.open('rb') as f:
        for i,b in enumerate(f,1):
            if not first<=i<=end:continue
            if b'Invalid regular expression' in b and b'Unmatched' in b and b'5524' in b:
                obj=json.loads(b)
                e=obj.get('payload',{})
                if e.get('type','') in ('custom_tool_call_output','function_call_output'):
                    log('DISPLAY_FIRST',i,str(e.get('output',''))[:430])
            if b'MTR_WF_ENGINEERING_30H.md' in b:
                obj=json.loads(b)
                e=obj.get('payload',{})
                if e.get('type','') in ('message','user_message','developer_message') and e.get('role','')!='assistant':
                    log('NEW_ASSIGNMENT',i,obj.get('timestamp'),'local only')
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
