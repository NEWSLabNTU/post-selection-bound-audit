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
    first=38266
    manual={
  "T5/cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_30L.md": "前提 P12 第0节 正式令、前提审查和既有范围 C9400",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_30L.txt": "前提 P12 第0节 正式令、前提审查和既有范围 C9401",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/zero_30l.py": "前提 P12 第0节 正式令、前提审查和既有范围 C9402",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/zero_30l.txt": "前提 P12 第0节 正式令、前提审查和既有范围 C9403",
  "T5/cl_mainline_coord_resume_20261226/takeover/ND_AUTHORITY_30L.md": "前提 P12 第0节 正式令、前提审查和既有范围 C9404",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_AUTHORITY_30L.txt": "前提 P12 第0节 正式令、前提审查和既有范围 C9405",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12896_10.4.42.241/meta.json": "前提 P12 第0节 正式令、前提审查和既有范围 C9406",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/before_30l.py": "前提 P12 第0节 正式令、前提审查和既有范围 C9407",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/before_30l.txt": "前提 P12 第0节 正式令、前提审查和既有范围 C9408",
  "T5/cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md": "前提 P12 第0节 正式令、前提审查和既有范围 C7012",
  "T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv": "前提 P12 第0节 正式令、前提审查和既有范围 C7013",
  "T5/cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt": "前提 P12 第0节 正式令、前提审查和既有范围 C7014",
  "T5/cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json": "前提 P12 第0节 正式令、前提审查和既有范围 C7015",
  "T5/cl_mainline_coord_resume_20261226/takeover/P12_HOME_OBSERVE_29O_r2.md": "前提 P12 第0节 正式令、前提审查和既有范围 C7190",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_HOME_OBSERVE_29O_r2.txt": "前提 P12 第0节 正式令、前提审查和既有范围 C7191",
  "T5/cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md": "前提 P12 第0节 正式令、前提审查和既有范围 C7193",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt": "前提 P12 第0节 正式令、前提审查和既有范围 C7194",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/HANDOFF_PORT_118.md": "前提 P12 第0节 正式令、前提审查和既有范围 C7179",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/CLAIMS_HANDOFF_PORT_118.txt": "前提 P12 第0节 正式令、前提审查和既有范围 C7180",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/issued_30l.json": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C9413",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_30l.py": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C9414",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/receive_30l.txt": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C9415",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12900_10.4.42.241/meta.json": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C9416",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12900_10.4.42.241/request.txt": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C9417",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12900_10.4.42.241/stdout.txt": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C9418",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/12900_10.4.42.241/stderr.txt": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C9419",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C7106",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C7107",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log.py": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C7189",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/resource_o.py": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C6443",
  "T5/cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C7096",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt": "前提 P12 第1节 授权口、接收器、命令、双流、原件及预算 C7097",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/PLAN.txt": "前提 P12 第2节 既定演练及本机显示错误诊断差异 C7105",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/records/first.txt": "前提 P12 第2节 既定演练及本机显示错误诊断差异 C7108",
  "T5/cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/test.py": "前提 P12 第2节 既定演练及本机显示错误诊断差异 C7111",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_display_30l.py": "前提 P12 第2节 既定演练及本机显示错误诊断差异 C9409",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_display_30l.txt": "前提 P12 第2节 既定演练及本机显示错误诊断差异 C9410",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/display_30l_delta.txt": "前提 P12 第2节 既定演练及本机显示错误诊断差异 C9411",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/display_30l_v2.js": "前提 P12 第2节 既定演练及本机显示错误诊断差异 C9412",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/bind_30l.py": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C9420",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/bind_30l.txt": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C9421",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C9422",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/window_30l.py": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C9431",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/window_30l.txt": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C9432",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/probe_join_j.py": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C6730",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/pack_join_j.py": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C6731",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_join_j.py": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C6732",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/P06_JOIN_30J.sh.in": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C6882",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_JOIN_30J.md": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C8903",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_JOIN_30J.txt": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C8904",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_JOIN_30J.md": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C9043",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_JOIN_30J.txt": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C9044",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_JOIN_30J.md": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C6734",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_JOIN_30J.txt": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C6735",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/resume_e1_j.txt": "前提 P06 第1节 原令、模板、保管指令、静态绑定及版本 C6881",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md": "前提 P06 第2节 双卷窗口、原受理及计费来源 C6100",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_VOLUME_ORDER_29J.txt": "前提 P06 第2节 双卷窗口、原受理及计费来源 C6101",
  "T5/cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py": "前提 P06 第2节 双卷窗口、原受理及计费来源 C6110",
  "T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py": "前提 P06 第2节 双卷窗口、原受理及计费来源 C6111",
  "T5/cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py": "前提 P06 第2节 双卷窗口、原受理及计费来源 C6113",
  "T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py": "前提 P06 第2节 双卷窗口、原受理及计费来源 C6123",
  "T5/cl1332_mtr_nuplan_118/primary_29a/entry29.py": "前提 P06 第2节 双卷窗口、原受理及计费来源 C6129",
  "T5/cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py": "前提 P06 第2节 双卷窗口、原受理及计费来源 C5046",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py": "前提 P06 第2节 双卷窗口、原受理及计费来源 C9068",
  "T5/cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md": "前提 P06 第3节 交班首拒、原值和文证订正 C9100",
  "T5/cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9101",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ISSUE_30K.md": "前提 P06 第3节 交班首拒、原值和文证订正 C9130",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ISSUE_30K.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9131",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ISSUE_30K.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9132",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_c9343_k.py": "前提 P06 第3节 交班首拒、原值和文证订正 C9133",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_c9343_k.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9134",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/fix_c9343_l.py": "前提 P06 第3节 交班首拒、原值和文证订正 C9423",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/fix_c9343_l.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9424",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/c9343_l.diff": "前提 P06 第3节 交班首拒、原值和文证订正 C9425",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ISSUE_30K_r2.md": "前提 P06 第3节 交班首拒、原值和文证订正 C9426",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ISSUE_30K_r2.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9427",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ISSUE_30K_r2.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9428",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/purpose06_k.py": "前提 P06 第3节 交班首拒、原值和文证订正 C9117",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/review06_k.py": "前提 P06 第3节 交班首拒、原值和文证订正 C9118",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CALL_ISSUE_30K.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9119",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_issue_k.py": "前提 P06 第3节 交班首拒、原值和文证订正 C9120",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_ISSUE_30K.md": "前提 P06 第3节 交班首拒、原值和文证订正 C9121",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_ISSUE_30K.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9122",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_issue_k.txt": "前提 P06 第3节 交班首拒、原值和文证订正 C9127",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_issue_k.py": "背景 上轮扫描和前次授权示例，不取旧额度及权限 C9128",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_issue_k.txt": "背景 上轮扫描和前次授权示例，不取旧额度及权限 C9129",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/before_30j.py": "背景 上轮扫描和前次授权示例，不取旧额度及权限 C6805",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/issued_30j.json": "背景 上轮扫描和前次授权示例，不取旧额度及权限 C6807",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/receive_30j.py": "背景 上轮扫描和前次授权示例，不取旧额度及权限 C6808",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_30j.py": "背景 上轮扫描和前次授权示例，不取旧额度及权限 C6814",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30J.md": "背景 上轮扫描和前次授权示例，不取旧额度及权限 C6860",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30J.txt": "背景 上轮扫描和前次授权示例，不取旧额度及权限 C6861",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/scan_30l.py": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/scan_30l.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P12_30L.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P12_30L.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P12_30L.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_P06_BIND_30L.md": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_P06_BIND_30L.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_P06_BIND_30L.txt": "工具 扫描自身及交接、文证门、回执，列名不表示已通过",
  "T5/cl958_reviewer_tools_v6/r3/gate_all.py": "工具 原文证程序按既有设计读取引用和自有依赖",
  "C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl": "工具 本会话原记录",
  "T5/cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl": "工具 既有包装器按原设计追加本次元记录，未打开索引核行号"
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
    log('SSH #12900 2026-12-30 14:22:11 to 14:22:13 +08. meta 1-10, request 1-252, stdout 1, stderr empty. Wrapper appends own index without inspection here. P06 local only.')
    for n,line in enumerate(src.open('rb'),1):
        if n<first or n>end or n in ignores:continue
        obj=json.loads(line)
        event=obj.get('payload',{})
        if not isinstance(event,dict):continue
        if event.get('type') in ('message','agent_message') and '#12900 已实退，SSH 和本机包装器均退 0' in str(event):
            log('RELEASE 12900',n,obj.get('timestamp'),event.get('type'))
        if event.get('call_id')=='call_88ac2e0706364330a08e2ce375200eaa' and 'output' in event:
            log('DISPLAY FIRST',n,str(event['output'])[:380])
    log('SCOPE delegated station reader as designed. P06 path was a string argument only, no log opened. No real approval file or data read.')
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
