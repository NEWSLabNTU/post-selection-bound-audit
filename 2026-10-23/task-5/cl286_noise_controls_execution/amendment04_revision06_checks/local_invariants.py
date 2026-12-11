from pathlib import Path
import ast,hashlib,json,time
C=Path(__file__).resolve().parent;T=C.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
# Dispatch expressly requests SHA-only formal-log checks; never pass these paths to a controller.
formal=T.parent/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
pending=T/'access_log_pending'
report=dict(at=time.strftime('%Y-%m-%dT%H:%M:%S%z'),formal_log_sha256=sha(formal),
            real_pending_exists=pending.is_dir(),real_pending_names=[p.name for p in pending.iterdir()] if pending.exists() else [],
            runtime_sha256=sha(T/'amendment04/cl286_runtime.py'),production_config_sha256=sha(T/'amendment04/config.json'))
assert report['formal_log_sha256']=='f9d58ca5f0eae82cfa54e1af724bd5f1405a99e9d1f8954c50973dad096cc4c3'
assert report['real_pending_names']==[]
assert report['runtime_sha256']=='d1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f'
assert report['production_config_sha256']=='09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03'
(C/('LOCAL_INVARIANTS_'+time.strftime('%Y%m%dT%H%M%S')+'.json')).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))
