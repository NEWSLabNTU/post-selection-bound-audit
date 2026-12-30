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
    first=31731
    manual={
     "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0节 授权与原判 C7012",
     "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0节 授权与原判 C7013",
     "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0节 授权与原判 C7014",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/stdout.txt": "背景 29Q3交接和29Q4普通本机接续 C7654",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/meta.json": "背景 29Q3交接和29Q4普通本机接续 C7656",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241/stderr.txt": "背景 29Q3交接和29Q4普通本机接续 C7655",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/LOCATE_CL131_29Q3.sh": "背景 29Q3交接和29Q4普通本机接续 C7598",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/HANDOFF_Q3.md": "背景 29Q3交接和29Q4普通本机接续 C7607",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/CLAIMS_HANDOFF_Q3.txt": "背景 29Q3交接和29Q4普通本机接续 C7608",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/STOP_CL131_FIVE_29Q.md": "背景 29Q3交接和29Q4普通本机接续 C7574",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/five06/CLAIMS_STOP_CL131_FIVE_29Q.txt": "背景 29Q3交接和29Q4普通本机接续 C7575",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CL131_LOCATE_29Q3.md": "背景 29Q3交接和29Q4普通本机接续 C7635",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CL131_LOCATE_29Q3.txt": "背景 29Q3交接和29Q4普通本机接续 C7636",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/HANDOFF_29P.md": "背景 29Q3交接和29Q4普通本机接续 C7175",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/CLAIMS_HANDOFF_29P.txt": "背景 29Q3交接和29Q4普通本机接续 C7176",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md": "背景 29Q3交接和29Q4普通本机接续 C7020",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt": "背景 29Q3交接和29Q4普通本机接续 C7038",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json": "背景 29Q3交接和29Q4普通本机接续 C7300",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/STOP_LOCATE_29Q3.md": "背景 29Q3交接和29Q4普通本机接续 C9780",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/CLAIMS_STOP_LOCATE_29Q3.txt": "背景 29Q3交接和29Q4普通本机接续 C9781",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/HANDOFF_118_ASSEMBLY5_29Q.md": "背景 29Q3交接和29Q4普通本机接续 C9560",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q3/CLAIMS_HANDOFF_118_ASSEMBLY5_29Q.txt": "背景 29Q3交接和29Q4普通本机接续 C9561",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/HANDOFF_118_LINK_29OP.md": "背景 29Q3交接和29Q4普通本机接续 C9050",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/CLAIMS_HANDOFF_118_LINK_29OP.txt": "背景 29Q3交接和29Q4普通本机接续 C9051",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md": "背景 29Q3交接和29Q4普通本机接续 C6513",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/CLAIMS_HANDOFF_P06_CURRENT_O.txt": "背景 29Q3交接和29Q4普通本机接续 C6514",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py": "背景 29Q3交接和29Q4普通本机接续 C8514",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py": "背景 29Q3交接和29Q4普通本机接续 C8517",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py": "背景 29Q3交接和29Q4普通本机接续 C8820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json": "背景 29Q3交接和29Q4普通本机接续 C8928",
     "T5/cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py": "背景 29Q3交接和29Q4普通本机接续 C4607",
     "T5/cl1332_mtr_nuplan_118/exec/site241/remote/r03_full.sh": "背景 29Q3交接和29Q4普通本机接续 C279",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/software_p.py": "背景 29Q3交接和29Q4普通本机接续 C570",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/review5/code/deps241.py": "背景 29Q3交接和29Q4普通本机接续 C610",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/libs241.sh": "背景 29Q3交接和29Q4普通本机接续 C614",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/buildlibs.py": "背景 29Q3交接和29Q4普通本机接续 C615",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/origins_q.py": "背景 29Q3交接和29Q4普通本机接续 C621",
     "T5/cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh": "背景 29Q3交接和29Q4普通本机接续 C4416",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt": "背景 29Q3交接和29Q4普通本机接续 C5832",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json": "背景 29Q3交接和29Q4普通本机接续 C4063",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "背景 29Q3交接和29Q4普通本机接续 C5046",
     "T5/cl_mainline_coord_resume_20261226/takeover/p06_later_29n/envpath/HANDOFF_P06_ENVPATH_29N.md": "背景 29Q3交接和29Q4普通本机接续 C5934",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_P06_SOFT_N.md": "背景 29Q3交接和29Q4普通本机接续 C6328",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/ORIGIN_REQUEST_N.json": "背景 29Q3交接和29Q4普通本机接续 C6324",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/project_current.txt": "背景 29Q3交接和29Q4普通本机接续 C8927",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in": "背景 29Q3交接和29Q4普通本机接续 C3206",
     "T5/cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt": "背景 29Q3交接和29Q4普通本机接续 C5820",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/records/basis_current_o.txt": "背景 29Q3交接和29Q4普通本机接续 C8513",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/release131_29p_source/cache_build.py": "背景 29Q3交接和29Q4普通本机接续 C7165",
     "T5/cl131_post_seed2_tools/tools/cl131/native_rows.py": "背景 29Q3交接和29Q4普通本机接续 C411",
     "T5/cl131_post_seed2_tools/tools/cl131/ledger.py": "背景 29Q3交接和29Q4普通本机接续 C412",
     "T5/cl131_post_seed2_tools/tools/cl131/semantics.py": "背景 29Q3交接和29Q4普通本机接续 C413",
     "T5/cl131_post_seed2_tools/tools/cl131/model_adapter.py": "背景 29Q3交接和29Q4普通本机接续 C414",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json": "背景 29Q3交接和29Q4普通本机接续 C8821",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/accept_current_o.py": "背景 29Q3交接和29Q4普通本机接续 C8518",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/accept_link06.py": "背景 29Q3交接和29Q4普通本机接续 C8916",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.worker.in": "背景 29Q3交接和29Q4普通本机接续 C7686",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.worker.in": "背景 29Q3交接和29Q4普通本机接续 C7687",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.worker.in": "背景 29Q3交接和29Q4普通本机接续 C7688",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.worker.in": "背景 29Q3交接和29Q4普通本机接续 C7689",
     "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py": "背景 29Q3交接和29Q4普通本机接续 C3201",
     "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/MODULES_29P.json": "背景 29Q3交接和29Q4普通本机接续 C579",
     "T5/cl131_post_seed2_tools/tools/cl131/__init__.py": "背景 29Q3交接和29Q4普通本机接续 C5821",
     "T5/cl131_post_seed2_tools/tools/cl131/common.py": "背景 29Q3交接和29Q4普通本机接续 C5822",
     "T5/cl131_post_seed2_tools/tools/cl131/scoring.py": "背景 29Q3交接和29Q4普通本机接续 C5823",
     "T5/cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py": "背景 29Q3交接和29Q4普通本机接续 C8462",
     "T5/cl1332_mtr_nuplan_118/exec/EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md": "背景 29Q3交接和29Q4普通本机接续 C5827",
     "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py": "背景 29Q3交接和29Q4普通本机接续 C4231",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/records/gate_STOP_LOCATE_29Q3.txt": "背景 29Q3交接和29Q4普通本机接续 C9782",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/scan_locate.py": "背景 29Q3交接和29Q4普通本机接续 C9720",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/records/scan_locate.txt": "背景 29Q3交接和29Q4普通本机接续 C9721",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/lex_locate.py": "背景 29Q3交接和29Q4普通本机接续 C9722",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/records/lex_locate.txt": "背景 29Q3交接和29Q4普通本机接续 C9723",
     "T5/cl_mainline_coord_resume_20261226/takeover/P06_RELEASE_ISOLATED_29Q4.md": "背景 29Q3交接和29Q4普通本机接续 C9800",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_RELEASE_ISOLATED_29Q4.txt": "背景 29Q3交接和29Q4普通本机接续 C9801",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/isolated_q4/zero_iso.py": "背景 29Q3交接和29Q4普通本机接续 C9802",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/isolated_q4/records/zero_iso.txt": "背景 29Q3交接和29Q4普通本机接续 C9803",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/basis_iso.py": "背景 29Q3交接和29Q4普通本机接续 C9804",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/basis_iso.txt": "背景 29Q3交接和29Q4普通本机接续 C9805",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/sources_iso.py": "背景 29Q3交接和29Q4普通本机接续 C9806",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/sources_iso.txt": "背景 29Q3交接和29Q4普通本机接续 C9807",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_sources.py": "背景 29Q3交接和29Q4普通本机接续 C9808",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/records/release_sources.txt": "背景 29Q3交接和29Q4普通本机接续 C9809",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "前提 第0节 授权与原判 C7106",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 第0节 授权与原判 C7189",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "前提 第0节 授权与原判 C7107",
     "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "前提 第0节 授权与原判 C7108",
     "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0节 授权与原判 C7015",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "前提 第0节 授权与原判 C7190",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "前提 第0节 授权与原判 C7191",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "前提 第0节 授权与原判 C7179",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "前提 第0节 授权与原判 C7180",
     "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "前提 第0节 授权与原判 C7193",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "前提 第0节 授权与原判 C7194",
     "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "前提 第0节 授权与原判 C7096",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "前提 第0节 授权与原判 C7097",
     "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_DT_29Q5.md": "前提 第0节 授权与原判 C9900",
     "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_DT_29Q5.txt": "前提 第0节 授权与原判 C9901",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/zero_q5.txt": "前提 第0节 授权与原判 C9903",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/before_q5.txt": "前提 第0节 授权与原判 C9905",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/issued_q5.json": "前提 第1节 回传与预算 C9906",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/receive_q5.txt": "前提 第1节 回传与预算 C9908",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/meta.json": "前提 第1节 回传与预算 C9909",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/request.txt": "前提 第1节 回传与预算 C9910",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stdout.txt": "前提 第1节 回传与预算 C9911",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/12866_10.4.42.241/stderr.txt": "前提 第1节 回传与预算 C9912",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "前提 第1节 回传与预算 C6443",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/zero_q5.py": "工具 本地核对 C9902",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/before_q5.py": "工具 本地核对 C9904",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/receive_q5.py": "工具 本地核对 C9907",
     "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话",
     "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 文证自动核查",
     "T5/cl958_reviewer_tools_v6/r3/commit_gate.py": "工具 文证自动核查",
     "T5/cl836_reviewer_superseded_check/superseded_check.py": "工具 文证自动核查",
     "T5/cl834_reviewer_dispatch_conflict_check/handover_digest.py": "工具 文证自动核查",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5.md": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/CLAIMS_HANDOFF_P12_29Q5.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5.md.nowfill": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/gate_HANDOFF_P12_29Q5.txt": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/lex_q5.py": "工具 本机交接及截止后手补",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/records/lex_q5.txt": "工具 本机交接及截止后手补",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "工具 包装器只追加不读",
     "T5/cl131_post_seed2_tools/phase_b/ssh_log": "工具 发前只核编号",
     "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/STOP_LOCATE_29Q3.md.nowfill": "背景 上轮交接副本"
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
    log("SSH MANUAL 1 in-scope P12 command issued_q5.json. Submitted LF combined_29p.sh L1-252, local request.txt CRLF L1-252, meta.json L1-10, stdout.txt L1, stderr.txt 0 bytes. Wrapper #12866 2026-12-29T23:07:39 to 23:07:41 +08:00. Index append by wrapper only. No index read. Interleaved 29Q4 is PC only.")
    for sub in [W]:
        for g in [sub,sub/'records']:
            for name in sorted(g.iterdir()):
                if name.is_file():
                    k='T5/'+name.relative_to(T).as_posix()
                    if k not in manual:manual[k]='工具 自用脚本或交接记录'
    for p,v in sorted(manual.items()): log(v,p,'mention',known.get(p,'manual'))
    log('SCOPE end',end,'session only. One authorized wrapper call. Prior local handoff gate checks its own citations. Reviewer gate engine follows its declared bindings. Post-snapshot final gate, report, adjacent receipt and SHA readback are manual additions.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
