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
    first=35444
    manual={
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_P09_SOFTWARE_30G.md": "前提 第0至3节 原单、工作入口与角色绑定 C4400",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_SOFTWARE_30G.txt": "前提 第0至3节 原单、工作入口与角色绑定 C4401",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_LOAD_30G.md": "前提 第0至3节 原单、工作入口与角色绑定 C4600",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOAD_30G.txt": "前提 第0至3节 原单、工作入口与角色绑定 C4601",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_PYTHON_30G.md": "前提 第0至3节 原单、工作入口与角色绑定 C4424",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_PYTHON_30G.txt": "前提 第0至3节 原单、工作入口与角色绑定 C4425",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_LOAD_12887.md": "背景 上单交接或尾段 C4622",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_LOAD_12887.txt": "背景 上单交接或尾段 C4623",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/live_30g.txt": "前提 第0至3节 原单、工作入口与角色绑定 C5000",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/live_30g.py": "前提 第0至3节 原单、工作入口与角色绑定 C5001",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json": "前提 第0至3节 原单、工作入口与角色绑定 C4422",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTACT_30G.json": "前提 第0至3节 原单、工作入口与角色绑定 C4423",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RECEIVED_12887.json": "背景 上单交接或尾段 C4613",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_LOAD_30F.md": "前提 第0至3节 原单、工作入口与角色绑定 C8497",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_LOAD_30F.txt": "前提 第0至3节 原单、工作入口与角色绑定 C8498",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py": "前提 第0至3节 原单、工作入口与角色绑定 C8492",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json": "前提 第0至3节 原单、工作入口与角色绑定 C8493",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md": "前提 第0至3节 原单、工作入口与角色绑定 C7930",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_HANDOFF_P06_LINK_29Q6.txt": "前提 第0至3节 原单、工作入口与角色绑定 C7931",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md": "前提 第0至3节 原单、工作入口与角色绑定 C8300",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt": "前提 第0至3节 原单、工作入口与角色绑定 C8301",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/HANDOFF_H5PY_30E.md": "前提 第0至3节 原单、工作入口与角色绑定 C8383",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/CLAIMS_HANDOFF_H5PY_30E.txt": "前提 第0至3节 原单、工作入口与角色绑定 C8384",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7013",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/HANDOFF_STATIC1_12874.md": "前提 第0至3节 原单、工作入口与角色绑定 C8306",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/CLAIMS_HANDOFF_STATIC1_12874.txt": "前提 第0至3节 原单、工作入口与角色绑定 C8307",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/HANDOFF_PREOPEN_30B.md": "前提 第0至3节 原单、工作入口与角色绑定 C8308",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CLAIMS_HANDOFF_PREOPEN_30B.txt": "前提 第0至3节 原单、工作入口与角色绑定 C8309",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py": "前提 第0至3节 原单、工作入口与角色绑定 C884",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py": "前提 第0至3节 原单、工作入口与角色绑定 C894",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CONTACT_B.json": "前提 第0至3节 原单、工作入口与角色绑定 C998",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/HANDOFF_ENV149_r2.md": "前提 第0至3节 原单、工作入口与角色绑定 C3804",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/CLAIMS_HANDOFF_ENV149_r2.txt": "前提 第0至3节 原单、工作入口与角色绑定 C3805",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md": "前提 第0至3节 原单、工作入口与角色绑定 C7814",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt": "前提 第0至3节 原单、工作入口与角色绑定 C7815",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/HANDOFF_CL149_6.md": "前提 第0至3节 原单、工作入口与角色绑定 C7934",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/CLAIMS_HANDOFF_CL149_6.txt": "前提 第0至3节 原单、工作入口与角色绑定 C7935",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py": "前提 第0至3节 原单、工作入口与角色绑定 C7936",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json": "前提 第0至3节 原单、工作入口与角色绑定 C7937",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_CL149_7.md": "前提 第0至3节 原单、工作入口与角色绑定 C8150",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_CL149_7.txt": "前提 第0至3节 原单、工作入口与角色绑定 C8151",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py": "前提 第0至3节 原单、工作入口与角色绑定 C870",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CONTACT_7.json": "前提 第0至3节 原单、工作入口与角色绑定 C897",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py": "前提 第0至3节 原单、工作入口与角色绑定 C9813",
  "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md": "前提 第0至3节 原单、工作入口与角色绑定 C9660",
  "T5/cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/CLAIMS_HANDOFF_N10_LINKS_29Q.txt": "前提 第0至3节 原单、工作入口与角色绑定 C9661",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py": "前提 第0至3节 原单、工作入口与角色绑定 C994",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py": "前提 第0至3节 原单、工作入口与角色绑定 C995",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json": "前提 第0至3节 原单、工作入口与角色绑定 C996",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json": "前提 第0至3节 原单、工作入口与角色绑定 C997",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py": "前提 第0至3节 原单、工作入口与角色绑定 C882",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_707.py": "前提 第0至3节 原单、工作入口与角色绑定 C892",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py": "前提 第0至3节 原单、工作入口与角色绑定 C883",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py": "前提 第0至3节 原单、工作入口与角色绑定 C893",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json": "前提 第0至3节 原单、工作入口与角色绑定 C879",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json": "前提 第0至3节 原单、工作入口与角色绑定 C888",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/IMPORT_706.in.json": "前提 第0至3节 原单、工作入口与角色绑定 C880",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/IMPORT_707.in.json": "前提 第0至3节 原单、工作入口与角色绑定 C889",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py": "前提 第0至3节 原单、工作入口与角色绑定 C8517",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/entry_707.py": "前提 第0至3节 原单、工作入口与角色绑定 C891",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py": "前提 第0至3节 原单、工作入口与角色绑定 C881",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py": "前提 第0至3节 原单、工作入口与角色绑定 C890",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json": "前提 第0至3节 原单、工作入口与角色绑定 C952",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json": "前提 第0至3节 原单、工作入口与角色绑定 C7696",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt": "前提 第0至3节 原单、工作入口与角色绑定 C7697",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json": "前提 第0至3节 原单、工作入口与角色绑定 C1122",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "前提 第0至3节 原单、工作入口与角色绑定 C5046",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/desk.py": "前提 第0至3节 原单、工作入口与角色绑定 C916",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py": "前提 第0至3节 原单、工作入口与角色绑定 C4811",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py": "前提 第0至3节 原单、工作入口与角色绑定 C992",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_07_b.py": "前提 第0至3节 原单、工作入口与角色绑定 C993",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py": "前提 第0和2节 范围、原入口及正式接法 C5010",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py": "前提 第0和2节 范围、原入口及正式接法 C5013",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/make_7.py": "前提 第1和2节 程序、软件投影和原件路径 C5018",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/verify_7.py": "前提 第1和2节 程序、软件投影和原件路径 C5019",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py": "前提 第1和2节 程序、软件投影和原件路径 C5016",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py": "前提 第1和2节 程序、软件投影和原件路径 C5017",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json": "前提 第1和2节 程序、软件投影和原件路径 C5024",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INNER_707.json": "前提 第0至3节 原单、工作入口与角色绑定 C887",
  "T5/cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py": "前提 第0至3节 原单、工作入口与角色绑定 C8476",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl": "前提 第0至3节 原单、工作入口与角色绑定 C1024",
  "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 第0至3节 原单、工作入口与角色绑定 C4416",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json": "前提 第0至3节 原单、工作入口与角色绑定 C8928",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_joint_g.py": "前提 第0和2节 范围、原入口及正式接法 C5002",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_joint_g.txt": "前提 第0和2节 范围、原入口及正式接法 C5003",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/entry_basis_g.py": "前提 第0和2节 范围、原入口及正式接法 C5004",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/entry_basis_g.txt": "前提 第0和2节 范围、原入口及正式接法 C5005",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/routes_g.py": "前提 第0和2节 范围、原入口及正式接法 C5006",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/routes_g.txt": "前提 第0和2节 范围、原入口及正式接法 C5007",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/fields_g.py": "前提 第0和2节 范围、原入口及正式接法 C5008",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fields_g.txt": "前提 第0和2节 范围、原入口及正式接法 C5009",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper_basis_g.py": "前提 第0和2节 范围、原入口及正式接法 C5011",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/keeper_basis_g.txt": "前提 第0和2节 范围、原入口及正式接法 C5012",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper_scope_g.py": "前提 第0和2节 范围、原入口及正式接法 C5014",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/keeper_scope_g.txt": "前提 第0和2节 范围、原入口及正式接法 C5015",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/local_join_fields_g.py": "前提 第1和2节 程序、软件投影和原件路径 C5020",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/local_join_fields_g.txt": "前提 第1和2节 程序、软件投影和原件路径 C5021",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/source_inner_g.py": "前提 第1和2节 程序、软件投影和原件路径 C5022",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/source_inner_g.txt": "前提 第1和2节 程序、软件投影和原件路径 C5023",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/join_g.py": "前提 第1和2节 程序、软件投影和原件路径 C5025",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_keeper_g.py": "前提 第0和3节 任命、计划、验收和首次输出 C5032",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/mandate_g.py": "前提 第0和3节 任命、计划、验收和首次输出 C5027",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/mandate_g.txt": "前提 第0和3节 任命、计划、验收和首次输出 C5028",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_KEEP_G.md": "前提 第0和3节 任命、计划、验收和首次输出 C5029",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_KEEP_G.txt": "前提 第0和3节 任命、计划、验收和首次输出 C5030",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_PLAN_KEEP_G.txt": "前提 第0和3节 任命、计划、验收和首次输出 C5031",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_keeper_g.txt": "前提 第0和3节 任命、计划、验收和首次输出 C5033",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json": "前提 第1节 未签发的正式接点 C5034",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06G.in.json": "前提 第1节 未签发的正式接点 C5035",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_06G.in.json": "前提 第1节 未签发的正式接点 C5036",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_07G.in.json": "前提 第1节 未签发的正式接点 C5037",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_07G.in.json": "前提 第1节 未签发的正式接点 C5038",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_07G.in.json": "前提 第1节 未签发的正式接点 C5039",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/accept_link06.py": "背景 旧手例及原来源，仅定位 C5040",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py": "背景 旧手例及原来源，仅定位 C5041",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/basis_current_o.txt": "背景 旧手例及原来源，仅定位 C5042",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/scan_current_o.txt": "背景 旧手例及原来源，仅定位 C5043",
  "T5/cl_mainline_coord_resume_20261226/takeover/AUX_PRODUCE_30G.md": "背景 A04 同期独立派单，另交 C5500",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PRODUCE_30G.txt": "背景 A04 同期独立派单，另交 C5501",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_a04_g.py": "背景 A04 同期独立派单，另交 C5502",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_a04_g.txt": "背景 A04 同期独立派单，另交 C5503",
  "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_30H_r2.md": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5700",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_30H_r2.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5701",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_30h.py": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5702",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_30h.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5703",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/before_30h.py": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5704",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/before_30h.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5705",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/issued_30h.json": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5706",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_30h.py": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5707",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/receive_30h.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5708",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/meta.json": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5709",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/request.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5710",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stdout.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5711",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12890_10.4.42.241/stderr.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5712",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_30h.py": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5713",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_30h.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5714",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30H.md": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5715",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30H.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5716",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P12_30H.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C5717",
  "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7014",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7106",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7189",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7107",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7108",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7015",
  "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7190",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7191",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7179",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7180",
  "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7193",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7194",
  "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7096",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7097",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C6443",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7105",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py": "背景 独立资源单，详见 scan_30h 和 HANDOFF_P12_30H C7111",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/project_g.py": "背景 上单交接或尾段 C4410",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/iface_g.py": "背景 上单交接或尾段 C4411",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_LOAD_12887.txt": "背景 上单交接或尾段 C4624",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_kg.py": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_kg.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_KEEP_G.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_KEEP_G.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_KEEP_G.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fixture_06/attempt/toy.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fixture_07/attempt/toy.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证程序按既有设计读取引用和自有依赖",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话原记录",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/before_30f_r2.py": "背景 独立资源单，详见原扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/receive_30f.py": "背景 独立资源单，详见原扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/HANDOFF_P12_30F.md": "背景 独立资源单，详见原扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/scan_30f.py": "背景 独立资源单，详见原扫描",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/records/scan_30f.txt": "背景 独立资源单，详见原扫描",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "背景 独立资源单，详见原扫描",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log": "背景 独立资源单，详见原扫描"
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
    log('SSH 30H #12890 only 2026-12-30 12:16:16 - 12:16:18 +08 meta 1-10 request 1-252 stdout 1 stderr empty. Separate C5714 scan. No connection under the P06 or auxiliary order.')
    log('Former controls listed only by selected names in records/keeper_basis_g.txt and records/local_join_fields_g.txt. No business files. Previous C4622 and current C5715 handoff include their own original times.')
    log('Prior gate tails, gate implementation by design, calendar receipt filling and self-check supplement. Sources keyed by absolute local user root T5.')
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
