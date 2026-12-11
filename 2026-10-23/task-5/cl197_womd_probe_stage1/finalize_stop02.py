"""Validate stop artifacts and publish a current SHA manifest; no SSH or data access."""
import hashlib,json
from pathlib import Path
from verify_preflight import BINDINGS
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
bindings=dict(BINDINGS)
bindings['cl197_womd_probe_stage1/PROMPT_CL197_SUPPLEMENT_02.md']='b2e699708952f8a3f935922589876229a2e0e26d09934dac22d4e5b1e723fa4b'
checks=[]
for name,want in bindings.items():
    got=sha(ROOT/name);assert got==want,name
    checks.append(dict(path=name,sha256=got,match=True))
assert sha(HERE/'REPORT_CL197_STOP_01.md')=='3e69fc611dc0deafc5c66a693300785d2f4c3caa83bdadca25df9f0521764dba'
assert sha(HERE/'prepare_inputs.py')=='13982b80ef8bab1bc2379facf269523962401c271446a0ab0332e722bea390e5'
e=json.loads((HERE/'stop02_evidence/INPUT_STOP_SUMMARY.json').read_text())
assert e['complete_cache_windows']==484 and e['native_bitwise_windows']==484 and e['writebacks_checked']==6408
assert e['complete_meta_hash_mismatches']==0 and e['complete_npz_hash_mismatches']==0
assert not e['input_process_alive'] and e['model_launch_files']==0 and e['future_access_log_files']==0
record=dict(status='STOP_NATIVE_INPUT_MAP_EMPTY_MASK',local_bindings=checks,complete_cache_windows=484,
    remote_input_process_exited=True,model_forward_count=0,scoring_count=0,
    input_full_pickle_deserializations=485,input_deserialization_access_log_complete=False,
    report='REPORT_CL197_STOP_02.md')
record_path=HERE/'PREFLIGHT_BINDINGS_SUPP02.json'
if record_path.exists():assert json.loads(record_path.read_text(encoding='utf-8'))==record
else:
    with record_path.open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2)
manifest=HERE/'SHA256SUMS_CL197.txt'
paths=sorted(p for p in HERE.rglob('*') if p.is_file() and p!=manifest)
text=''.join('%s  %s\n'%(sha(p),p.relative_to(HERE).as_posix()) for p in paths)
with manifest.open('w',encoding='utf-8',newline='\n') as f:f.write(text)
for line in text.splitlines():
    want,name=line.split('  ',1);assert sha(HERE/name)==want
print(json.dumps(dict(local_bindings_passed=len(checks),manifest_files=len(paths),
    report_sha256=sha(HERE/'REPORT_CL197_STOP_02.md'),manifest_sha256=sha(manifest))))
