from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[5]
O=W.parent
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
    first=29800
    manual={
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/HANDOFF_P12Q_29O01.md": "背景 旧观察另交 C8785",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/ready2/CLAIMS_HANDOFF_P12Q_29O01.txt": "背景 旧观察另交 C8786",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/HANDOFF_QUOTA_O.md": "背景 旧观察另交 C6576",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/quota_o/CLAIMS_HANDOFF_QUOTA_O.txt": "背景 旧观察另交 C6577",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/HANDOFF_INSTALL_CONTACT_08.md": "背景 旧观察另交 C6533",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt": "背景 旧观察另交 C6534",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "背景 旧观察另交 C4038",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json": "背景 旧观察另交 C5800",
     "T5/cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md": "背景 旧观察另交 C7600",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md": "背景 旧观察另交 C6328",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_P06_SOFT_N.txt": "背景 旧观察另交 C6329",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/HANDOFF_P06_DEPLOY_29L.md": "背景 旧观察另交 C5597",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md": "背景 旧观察另交 C5180",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md": "背景 旧观察另交 C6804",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md": "背景 旧观察另交 C5878",
     "T5/cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md": "背景 旧观察另交 C5934",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 0 授权与范围 C13",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/contact_p01.txt": "背景 旧观察另交 C7088",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 0 授权与范围 C27",
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 0 授权与范围 C1800",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md": "前提 0 授权与范围 C8400",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt": "前提 0 授权与范围 C8401",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md": "前提 0 授权与范围 C8700",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt": "前提 0 授权与范围 C8701",
     "T5/cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md": "前提 0 授权与范围 C9000",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt": "前提 0 授权与范围 C9001",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/zero_link_r3.txt": "前提 0 授权与范围 C8910",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/zero_a29p.txt": "前提 0 授权与范围 C9003",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_CONTACT_29P.md": "前提 0 授权与范围 C7057",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_CONTACT_29P.txt": "前提 0 授权与范围 C7058",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py": "前提 1 启动与顺序 C8820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json": "前提 1 启动与顺序 C8821",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/basis_live.txt": "前提 1 启动与顺序 C8804",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in": "前提 1 启动与顺序 C3206",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py": "前提 1 启动与顺序 C3201",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md": "前提 1 启动与顺序 C6513",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/CLAIMS_HANDOFF_P06_CURRENT_O.txt": "前提 1 启动与顺序 C6514",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py": "前提 1 启动与顺序 C6515",
     "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py": "前提 1 启动与顺序 C8462",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py": "前提 1 启动与顺序 C8514",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "前提 1 启动与顺序 C5046",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json": "前提 1 启动与顺序 C4063",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt": "前提 1 启动与顺序 C5832",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/worker_link.diff": "前提 1 启动与顺序 C8923",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/accept_current_o.txt": "前提 1 启动与顺序 C6516",
     "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "前提 2 软件 C4416",
     "T5/cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt": "前提 2 软件 C5820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/CURRENT_O.in.json": "前提 2 软件 C8523",
     "T5/cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md": "前提 2 软件 C5827",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh": "前提 2 软件 C6409",
     "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/bind29k.py": "前提 2 软件 C6411",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/project_current.py": "前提 2 软件 C8926",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/project_current.txt": "前提 2 软件 C8927",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json": "前提 2 软件 C8928",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/HANDOFF_DEV08_LINKS_R2.md": "前提 3 角色与映射 C7005",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/CLAIMS_HANDOFF_DEV08_LINKS_R2.txt": "前提 3 角色与映射 C7030",
     "T5/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md": "前提 3 角色与映射 C7061",
     "T5/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/SIGNATURE_A_NUPLAN.md": "前提 3 角色与映射 C7072",
     "T5/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/signatures_v2/CLAIMS_SIGNATURE_A_NUPLAN_2.txt": "前提 3 角色与映射 C7073",
     "T5/cl_mainline_mtr_nuplan_heldout_20261225/SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.md": "前提 3 角色与映射 C7074",
     "T5/cl_mainline_mtr_nuplan_heldout_20261225/CLAIMS_SCOPE_PAGE_MTR_NUPLAN_HELDOUT_20261229_FINAL.txt": "前提 3 角色与映射 C7075",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/MAP_08_ADMIN.json": "前提 3 角色与映射 C8822",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/source_a.txt": "前提 3 角色与映射 C9005",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/identity08.py": "前提 3 角色与映射 C9006",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/IDENTITY_08_LINK.json": "前提 3 角色与映射 C9012",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/accept_link06.py": "前提 4 计划及原始结果 C8916",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/PLAN_LINK06.md": "前提 4 计划及原始结果 C8919",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/CLAIMS_PLAN_LINK06.txt": "前提 4 计划及原始结果 C8920",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/terminal_link.txt": "前提 4 计划及原始结果 C8921",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/accept_link06.txt": "前提 4 计划及原始结果 C8922",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/gate_PLAN_LINK06.txt": "前提 4 计划及原始结果 C8924",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/accept_identity08.py": "前提 4 计划及原始结果 C9007",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/PLAN_INCREMENT_118.md": "前提 4 计划及原始结果 C9008",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_PLAN_INCREMENT_118.txt": "前提 4 计划及原始结果 C9009",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/gate_PLAN_INCREMENT_118.txt": "前提 4 计划及原始结果 C9010",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/accept_identity08.txt": "前提 4 计划及原始结果 C9011",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/terminal_delta.txt": "前提 4 计划及原始结果 C9013",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/diag_builder.py": "前提 5 首错与诊断 C8805",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/diag_builder.txt": "前提 5 首错与诊断 C8806",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/builder_first.js.txt": "前提 5 首错与诊断 C8807",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/builder_first_error.txt": "前提 5 首错与诊断 C8808",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/diag_builder_exit.txt": "前提 5 首错与诊断 C8809",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/REASON.txt": "前提 5 首错与诊断 C8810",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/edits_e.py": "前提 5 首错与诊断 C8811",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/records/edits_e.txt": "前提 5 首错与诊断 C8812",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/diag_builder_e.py": "前提 5 首错与诊断 C8813",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/records/diagnostic.diff": "前提 5 首错与诊断 C8814",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/builder_r2.js.txt": "前提 5 首错与诊断 C8815",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/records/builder.diff": "前提 5 首错与诊断 C8816",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/records/diag_builder_e.txt": "前提 5 首错与诊断 C8817",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/records/builder_first.js.txt": "前提 5 首错与诊断 C8818",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/builder_e/records/builder_first_error.txt": "前提 5 首错与诊断 C8819",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/accept_link06.py": "前提 5 首错与诊断 C8823",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/PLAN_LINK06.md": "前提 5 首错与诊断 C8824",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/CLAIMS_PLAN_LINK06.txt": "前提 5 首错与诊断 C8825",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/accept_link06.txt": "前提 5 首错与诊断 C8826",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/worker_link.diff": "前提 5 首错与诊断 C8827",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/PLAN_LINK06_gate_first.txt": "前提 5 首错与诊断 C8870",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/PLAN_LINK06.md": "前提 5 首错与诊断 C8871",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/zero_link_r2.py": "前提 5 首错与诊断 C8874",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/zero_link_r2.txt": "前提 5 首错与诊断 C8875",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/copy_link_r2.py": "前提 5 首错与诊断 C8876",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/copy_link_r2.txt": "前提 5 首错与诊断 C8877",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/plan_only.diff": "前提 5 首错与诊断 C8878",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/accept_link06.py": "前提 5 首错与诊断 C8879",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/terminal_link.txt": "前提 5 首错与诊断 C8880",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/raw_link_module.py": "前提 5 首错与诊断 C8881",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/raw_link_module.txt": "前提 5 首错与诊断 C8882",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/STOP_LINK06_R2.md": "前提 5 首错与诊断 C8900",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/CLAIMS_STOP_LINK06_R2.txt": "前提 5 首错与诊断 C8901",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/stop_gate_initial.txt": "前提 5 首错与诊断 C8902",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/diag_editor_r3.py": "前提 5 首错与诊断 C8903",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/diag_editor_r3.txt": "前提 5 首错与诊断 C8904",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/raw_editor_r3.py": "前提 5 首错与诊断 C8905",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/raw_editor_r3.txt": "前提 5 首错与诊断 C8906",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/editor_reason.txt": "前提 5 首错与诊断 C8907",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/editor_fixed.js": "前提 5 首错与诊断 C8908",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/REASON_LINK06_R3.txt": "前提 5 首错与诊断 C8911",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/revise_link_r3.txt": "前提 5 首错与诊断 C8913",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/accept_link06.py.diff": "前提 5 首错与诊断 C8914",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/STOP_LINK06_R3.md.diff": "前提 5 首错与诊断 C8915",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/STOP_LINK06_R3.md": "前提 5 首错与诊断 C8917",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/CLAIMS_STOP_LINK06_R3.txt": "前提 5 首错与诊断 C8918",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/gate_STOP_LINK06_R3.txt": "前提 5 首错与诊断 C8925",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/basis_live.py": "工具 脚本 C8803",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/zero_link_r3.py": "工具 脚本 C8909",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/revise_link_r3.py": "工具 脚本 C8912",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/zero_a29p.py": "工具 脚本 C9002",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/source_a.py": "工具 脚本 C9004",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/scan_link_r2.py": "工具 脚本 C8883",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/records/scan_stop_link06.txt": "前提 6 先前扫描范围 C8873",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r2/records/scan_link_r2.txt": "前提 6 先前扫描范围 C8884",
     "C:/Users/12254/.codex/skills/research-core/SKILL.md": "背景 技能",
     "C:/Users/12254/.codex/skills/research-analysis/SKILL.md": "背景 技能",
     "T5/cl635_skills_release_active/ENVIRONMENT.md": "背景 环境",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 当前会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证绑定",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 文证绑定",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md": "工具 截止后交接",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_HANDOFF_118_LINK_29OP.txt": "工具 截止后交接",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/gate_HANDOFF_118_LINK_29OP.txt": "工具 截止后交接"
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
    for sub in [W,O/'ready2_link_r3']:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. No new server command intended. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
