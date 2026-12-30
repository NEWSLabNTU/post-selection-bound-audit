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
    first=35035
    manual={
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/scan_30f.py": "背景 早一单收尾，沿用扫描模板，不作为本次判断 C4223",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/records/scan_30f.txt": "背景 早一单收尾，沿用扫描模板，不作为本次判断 C4224",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/HANDOFF_P12_30F.md": "背景 早一单收尾，沿用扫描模板，不作为本次判断 C4225",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/CLAIMS_HANDOFF_P12_30F.txt": "背景 早一单收尾，沿用扫描模板，不作为本次判断 C4226",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30f_r2/records/gate_HANDOFF_P12_30F.txt": "背景 早一单收尾，沿用扫描模板，不作为本次判断 C4227",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_P09_SOFTWARE_30G.md": "前提 各自交接第0节 管辖文本、原权或第零步 C4400",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_SOFTWARE_30G.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C4401",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 各自交接第0节 管辖文本、原权或第零步 C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 各自交接第0节 管辖文本、原权或第零步 C7013",
  "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C7014",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 各自交接第0节 管辖文本、原权或第零步 C7015",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_CLOSURE_29Q7.md": "前提 各自交接第0节 管辖文本、原权或第零步 C8310",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CLOSURE_29Q7.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C8311",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_py30g.py": "前提 各自交接第0节 管辖文本、原权或第零步 C4402",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_py30g.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C4403",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/basis_py30g.py": "前提 各自交接第0节 管辖文本、原权或第零步 C4404",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/basis_py30g.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C4405",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_LOAD_30G.md": "前提 各自交接第0节 管辖文本、原权或第零步 C4600",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOAD_30G.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C4601",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_load_g.py": "前提 各自交接第0节 管辖文本、原权或第零步 C4602",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_load_g.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C4603",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/prep_load_g.py": "前提 各自交接第0节 管辖文本、原权或第零步 C4604",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/prep_load_g.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C4605",
  "T5/cl_mainline_coord_resume_20261226/takeover/ASK_P09_CG_DEV_ONLY_29O_r3.md": "前提 各自交接第0节 管辖文本、原权或第零步 C7234",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_ASK_P09_CG_DEV_ONLY_29O_r3.txt": "前提 各自交接第0节 管辖文本、原权或第零步 C7235",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json": "前提 各自交接第0节 管辖文本、原权或第零步 C7300",
  "T5/cl_mainline_coord_resume_20261226/takeover/PRODUCTION_HANDOVER_30F.md": "背景 既有工程及普通说明 C8411",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRODUCTION_HANDOVER_30F.txt": "背景 既有工程及普通说明 C8412",
  "T5/cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/ACCESS_A.txt": "背景 既有工程及普通说明 C7646",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json": "背景 既有工程及普通说明 C6324",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/STOP_PYTHON_30E.md": "前提 解释器第1节 来源、绑定或原证及可用字段 C8474",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30e/CLAIMS_STOP_PYTHON_30E.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8475",
  "T5/cl_mainline_coord_resume_20261226/takeover/P09_CG_HOST_INSTALL_29Q_r3.md": "前提 解释器第1节 来源、绑定或原证及可用字段 C8477",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_CG_HOST_INSTALL_29Q_r3.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8478",
  "T5/cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py": "前提 解释器第1节 来源、绑定或原证及可用字段 C8476",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stdout.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8450",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/meta.json": "前提 解释器第1节 来源、绑定或原证及可用字段 C8451",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12863_10.4.42.241/stderr.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8452",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/stdout.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8223",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12875_10.4.42.241/meta.json": "前提 解释器第1节 来源、绑定或原证及可用字段 C8224",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/stdout.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8470",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/meta.json": "前提 解释器第1节 来源、绑定或原证及可用字段 C8471",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12885_10.4.42.241/stderr.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8472",
  "T5/cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/host06.sh": "前提 解释器第1节 来源、绑定或原证及可用字段 C8442",
  "T5/cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/REQUEST_30F.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8443",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/HANDOFF_ID7.md": "前提 解释器第1节 来源、绑定或原证及可用字段 C8300",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/CLAIMS_HANDOFF_ID7.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C8301",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/receive_id7.py": "前提 解释器第1节 来源、绑定或原证及可用字段 C4810",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py": "前提 解释器第1节 来源、绑定或原证及可用字段 C4811",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py": "前提 解释器第1节 来源、绑定或原证及可用字段 C9813",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json": "前提 解释器第1节 来源、绑定或原证及可用字段 C8928",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py": "前提 解释器第1节 来源、绑定或原证及可用字段 C610",
  "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 解释器第1节 来源、绑定或原证及可用字段 C4416",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md": "前提 解释器第1节 来源、绑定或原证及可用字段 C7930",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_HANDOFF_P06_LINK_29Q6.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C7931",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md": "前提 解释器第1节 来源、绑定或原证及可用字段 C6328",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_P06_SOFT_N.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C6329",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/P06_ID_29Q7.sh": "前提 解释器第1节 来源、绑定或原证及可用字段 C4809",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/raw_30g.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C4407",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/history_g.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C4409",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/iface_g.txt": "前提 解释器第1节 来源、绑定或原证及可用字段 C4412",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json": "前提 解释器第1节 来源、绑定或原证及可用字段 C4422",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTACT_30G.json": "前提 解释器第1节 来源、绑定或原证及可用字段 C4423",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_LOCK_G.md": "前提 解释器第2节 计划、核验与输出 C4413",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_LOCK_G.txt": "前提 解释器第2节 计划、核验与输出 C4414",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_PLAN_LOCK_G.txt": "前提 解释器第2节 计划、核验与输出 C4415",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/project_g.txt": "前提 解释器第2节 计划、核验与输出 C4421",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 装载第1、2节 授权命令、验收依据或真实回执 C7189",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/P06_LOAD_F.sh": "前提 装载第1、2节 授权命令、验收依据或真实回执 C8491",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py": "前提 装载第1、2节 授权命令、验收依据或真实回执 C8492",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CONTACT_F.json": "前提 装载第1、2节 授权命令、验收依据或真实回执 C8493",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_P06_LOAD_30F.md": "前提 装载第1、2节 授权命令、验收依据或真实回执 C8497",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_P06_LOAD_30F.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C8498",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/HANDOFF_H5PY_30E.md": "前提 装载第1、2节 授权命令、验收依据或真实回执 C8383",
  "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/CLAIMS_HANDOFF_H5PY_30E.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C8384",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/h5py_release_adoption30e.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C8391",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/preflight_load_g.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4607",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/slot_g.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4609",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/terminal_load_g.json": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4610",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/receive_load_g.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4612",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RECEIVED_12887.json": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4613",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241/meta.json": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4614",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241/request.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4615",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241/stdout.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4616",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12887_10.4.42.241/stderr.txt": "前提 装载第1、2节 授权命令、验收依据或真实回执 C4617",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/raw_30g.py": "工具 本岗本机离线代码，无第二次执行 C4406",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/history_g.py": "工具 本岗本机离线代码，无第二次执行 C4408",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/project_g.py": "工具 本岗本机离线代码，无第二次执行 C4410",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/iface_g.py": "工具 本岗本机离线代码，无第二次执行 C4411",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/preflight_load_g.py": "工具 本岗本机离线代码，无第二次执行 C4606",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/slot_g.py": "工具 本岗本机离线代码，无第二次执行 C4608",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_load_g.py": "工具 本岗本机离线代码，无第二次执行 C4611",
  "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 绑定文证程序按其自身设计读取所列文件和依赖",
  "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 绑定文证程序按其自身设计读取所列文件和依赖",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话原事件源",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_g.py": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_g.txt": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_PYTHON_30G.md": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_PYTHON_30G.md.nowfill": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_PYTHON_30G.txt": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_PYTHON_30G.txt": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_LOAD_12887.md": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_LOAD_12887.md.nowfill": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_LOAD_12887.txt": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_LOAD_12887.txt": "工具 扫描自身与截点后应办的两份交接、文证门记录和回执，列名不代表完成",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "工具 共用包装器按自身设计追加当次一行，未打开索引读取"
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
            if e.get('type')=='message' and e.get('role')=='assistant' and '#12887 已实退，241 共用短口现在交还' in str(e.get('content')):log('RETURNED',i,o.get('timestamp'),'12887')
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
    log('SSH order P06_LOAD_30G only: #12887 2026-12-30 12:01:47 - 12:01:48 +08, meta 1-10, request 1-156, stdout 1, stderr empty. Local copy CRLF. Command at shell record and terminal_load_g.json.')
    log('Existing only: #12863 2026-12-29 23:03:48 - 23:03:53 +08, #12875 2026-12-30 10:50:28 - 10:50:30 +08, #12885 2026-12-30 11:47:36 - 11:47:38 +08. Each meta 1-10, stdout 1. Empty stderr for first and last, middle stderr file not opened.')
    log('Numbering under wrapper log by directory name only, except cited files. Preceding handoff tail is background. No account or model sampling.')
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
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
