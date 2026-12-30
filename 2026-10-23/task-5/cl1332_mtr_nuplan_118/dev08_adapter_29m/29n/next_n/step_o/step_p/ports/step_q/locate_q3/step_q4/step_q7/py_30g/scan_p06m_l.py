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
    first=38603
    manual={
 "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 第0、1节 30L 令所列原件 C7012 形式 sha",
 "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 第0、1节 30L 令所列原件 C7013 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 第0、1节 30L 令所列原件 C7014 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 第0、1节 30L 令所列原件 C7015 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/P06_AUTH_30J.md": "前提 第0、1节 30L 令所列原件 C8928 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_AUTH_30J.txt": "前提 第0、1节 30L 令所列原件 C8929 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/P06_LOG_STAGE_30L_r4.md": "前提 第0、1节 30L 令所列原件 C9130 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_LOG_STAGE_30L_r4.txt": "前提 第0、1节 30L 令所列原件 C9131 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/records/P06_LOG_STAGE_30L_recv.txt": "前提 第0、1节 30L 令所列原件 C9144 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh.in": "前提 第0、1节 30L 令所列原件 C9042 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md": "前提 第0、1节 30L 令所列原件 C9043 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt": "前提 第0、1节 30L 令所列原件 C9044 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh": "前提 第1、4节 原绑定、订正及回执 C9422",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py": "前提 第0、1节 30L 令所列原件 C9208 形式 sha",
 "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/HANDOFF_ISSUE_30K.md": "前提 第0、1节 30L 令所列原件 C9150 形式 sha",
 "T5/cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/CLAIMS_HANDOFF_ISSUE_30K.txt": "前提 第0、1节 30L 令所列原件 C9151 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py": "前提 第0、1节 30L 令所列原件 C9069 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/records/bind_p06_L.py": "前提 第0、1节 30L 令所列原件 C9228 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/records/bind_p06_L.txt": "前提 第0、1节 30L 令所列原件 C9229 形式 sha",
 "T5/cl_mainline_coord_resume_20261226/takeover/P09_P06_APPOINTMENTS_29H.md": "前提 第0、1节 30L 令所列原件 C8867 形式 sha",
 "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 第0、1节 30L 令所列原件 C8715 形式 exec",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py": "前提 第0、1节 30L 令所列原件 C9214 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json": "前提 第0、1节 30L 令所列原件 C9215 形式 sha",
 "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py": "前提 第0、1节 30L 令所列原件 C9216 形式 sha",
 "T5/cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py": "前提 第0、1节 30L 令所列原件 C9217 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json": "前提 第0、1节 30L 令所列原件 C9218 形式 sha",
 "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in": "前提 第0、1节 30L 令所列原件 C9219 形式 sha",
 "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json": "前提 第0、1节 30L 令所列原件 C9220 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I2.json": "前提 第0、1节 30L 令所列原件 C9221 形式 sha",
 "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json": "前提 第0、1节 30L 令所列原件 C9222 形式 sha",
 "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py": "前提 第0、1节 30L 令所列原件 C9223 形式 sha",
 "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "前提 第0、1节 30L 令所列原件 C9224 形式 sha",
 "T5/cl1332_mtr_nuplan_118/primary_29a/entry29.py": "前提 第0、1节 30L 令所列原件 C9225 形式 sha",
 "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in": "前提 第0、1节 30L 令所列原件 C9226 形式 sha",
 "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py": "前提 第0、1节 30L 令所列原件 C9227 形式 sha",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30L_r2.md": "前提 第4节 P12 订正版 C9570",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30L_r2.txt": "前提 第4节 P12 订正版 C9571",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P12_30L_r2.txt": "前提 第4节 P12 订正版 C9572",
 "T5/cl_mainline_coord_resume_20261226/takeover/P06_MEASURE_30L.md": "前提 第0、1节 独立测量令和发前原证 C9578",
 "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_MEASURE_30L.txt": "前提 第0、1节 独立测量令和发前原证 C9579",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/step0_p06m_l.py": "前提 第0、1节 独立测量令和发前原证 C9580",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/step0_p06m_l.txt": "前提 第0、1节 独立测量令和发前原证 C9581",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/before_p06m_l.py": "前提 第0、1节 独立测量令和发前原证 C9582",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/before_p06m_l.txt": "前提 第0、1节 独立测量令和发前原证 C9583",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/issued_p06m_l.json": "前提 第2节 实号测量和核回 C9584",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_p06m_l.py": "前提 第2节 实号测量和核回 C9585",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/receive_p06m_l.txt": "前提 第2节 实号测量和核回 C9586",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/P06_JOIN_12902.json": "前提 第2节 实号测量和核回 C9587",
 "T5/cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241/request.txt": "前提 第2节 实号测量和核回 C9588",
 "T5/cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241/meta.json": "前提 第2节 实号测量和核回 C9589",
 "T5/cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241/stdout.txt": "前提 第2节 实号测量和核回 C9590",
 "T5/cl131_post_seed2_tools/phase_b/ssh_log/12902_10.4.42.241/stderr.txt": "前提 第2节 实号测量和核回 C9591",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/citations_p12_l.py": "前提 第4节 P12 引证差异 C9592",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/citations_p12_l.txt": "前提 第4节 P12 引证差异 C9593",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/citations_p12_l.diff": "前提 第4节 P12 引证差异 C9594",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30L.md": "前提 第4节 原交件和首拒 C9497",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30L.txt": "前提 第4节 原交件和首拒 C9498",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P12_30L.txt": "前提 第4节 原交件和首拒 C9499",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/bind_30l.py": "前提 第1、4节 原绑定、订正及回执 C9420",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/bind_30l.txt": "前提 第1、4节 原绑定、订正及回执 C9421",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/fix_c9343_l.py": "前提 第1、4节 原绑定、订正及回执 C9423",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fix_c9343_l.txt": "前提 第1、4节 原绑定、订正及回执 C9424",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/c9343_l.diff": "前提 第1、4节 原绑定、订正及回执 C9425",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ISSUE_30K_r2.md": "前提 第1、4节 原绑定、订正及回执 C9426",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ISSUE_30K_r2.txt": "前提 第1、4节 原绑定、订正及回执 C9427",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ISSUE_30K_r2.txt": "前提 第1、4节 原绑定、订正及回执 C9428",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/window_30l.py": "前提 第3、5节 既有接口及原扫描 C9431",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/window_30l.txt": "前提 第3、5节 既有接口及原扫描 C9432",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_30l.py": "前提 第3、5节 既有接口及原扫描 C9433",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_30l.txt": "前提 第3、5节 既有接口及原扫描 C9434",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/receive_30l.txt": "前提 第4节 内层字段来源 C9415",
 "T5/cl131_post_seed2_tools/phase_b/ssh_log/12900_10.4.42.241/stdout.txt": "前提 第4节 原外层文件 C9418",
 "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "前提 第4节 内层原式 C7107",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ISSUE_30K.md": "前提 第4节 用途稿首拒及诊断 C9130",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ISSUE_30K.txt": "前提 第4节 用途稿首拒及诊断 C9131",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ISSUE_30K.txt": "前提 第4节 用途稿首拒及诊断 C9132",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_c9343_k.py": "前提 第4节 用途稿首拒及诊断 C9133",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_c9343_k.txt": "前提 第4节 用途稿首拒及诊断 C9134",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_p06m_l.py": "工具 扫描和第5节预列，列名不表明已通过",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_p06m_l.txt": "工具 扫描和第5节预列，列名不表明已通过",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_BIND_30L.md": "工具 扫描和第5节预列，列名不表明已通过",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_BIND_30L.txt": "工具 扫描和第5节预列，列名不表明已通过",
 "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P06_BIND_30L.txt": "工具 扫描和第5节预列，列名不表明已通过",
 "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证门和原绑定引用按其设计读取",
 "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "工具 包装器在新号追加，未开索引",
 "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 仅本会话"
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
    log('SSH #12902 2026-12-30 14:33:19 to 14:33:22 +08. meta 1-10, request 1-107, stdout 1, stderr empty. Wrapper appends own index without inspection here. P12 L citation only.')
    for n,b in enumerate(src.open('rb'),1):
        if n<first or n>end or n in ignores:continue
        obj=json.loads(b)
        e=obj.get('payload',{})
        if not isinstance(e,dict):continue
        if e.get('type') in ('message','agent_message') and 'P06 #12902 已实退' in str(e):
            log('RELEASE 12902',n,obj.get('timestamp'),e.get('type'))
        for w in ('#12900 仅把内层值改为指向','本单正式交出 241 共用短口'):
            if w in str(e.get('output','')):log('HANDOVER',n,obj.get('timestamp'),w)
    log('SCOPE grant limited to one measured administrative frame. No stream content of private log. Software imports and hardware interfaces by reviewed sources.')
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
