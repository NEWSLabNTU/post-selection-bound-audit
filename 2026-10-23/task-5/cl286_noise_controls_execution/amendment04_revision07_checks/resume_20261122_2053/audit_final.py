from ops import *
stage('stage_audit_source',P/'audit_scan.py')
raw=remote_python('full_syscall_audit','audit_scan.py',timeout=1800)
value=json.loads(raw);save(R/'FULL_SYSCALL_AUDIT.json',value)
summary=dict(trace_files=len(value['trace_files']),trace_bytes=sum(r['bytes'] for r in value['trace_files']),outside_regular_paths=len(value['outside_regular_paths']),unresolved=len(value['unresolved']),development_h5_opens=len(value['development_h5_opens']),external_hdf5_opens=len(value['external_hdf5_opens']),live_trace_files=value['live_trace_files'])
print(json.dumps(summary),flush=True)
for key in ('outside_regular_paths','unresolved','development_h5_opens','external_hdf5_opens','live_trace_files'):
    if summary[key]!=0:raise ValueError('Full syscall audit not clean: '+key)
save(R/'AUDIT_PASSED.json',summary)
