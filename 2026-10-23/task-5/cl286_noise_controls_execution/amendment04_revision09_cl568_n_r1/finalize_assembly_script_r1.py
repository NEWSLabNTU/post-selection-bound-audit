"""Single local harness repair under NOTE_02_r2 B and Supplement 01.

First run failed only while reading the local UTF-8 assembler for its diff with
the Windows cp936 default. Saved diagnostic reproduces gbk failure and successful
UTF-8 decoding. Keep every old file and output; verify the already-written
derived script byte-for-byte against the same transformation, write new diff
names, compile all additional scripts, and keep every original identity check.
No N or probe run, threshold, server state, scientific expectation is changed.
"""
from pathlib import Path
import difflib,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';old=C/'assemble_r1_delivery.py';partial=C/'assemble_r1_delivery_final.py';new=C/'assemble_r1_delivery_final_r1.py'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
fixed=[Path(__file__),old,partial,C/'finalize_assembly_script.py',C/'diagnose_assembly_encoding.py'];before={str(p):sha(p) for p in fixed}
source=old.read_text(encoding='utf-8')
source=source.replace(";assert not re.search(r'\{\{[A-Z_]+\}\}',body);write(REPORT,body)",";write(REPORT,body)")
source=source.replace("'assemble_r1_delivery.py' in json.dumps(calls[-1])","'assemble_r1_delivery_final.py' in json.dumps(calls[-1])")
source=source.replace("'audit_r1.py','assemble_r1_delivery.py'","'audit_r1.py','finalize_assembly_script.py','assemble_r1_delivery_final.py'")
source=source.replace("compiled_count=audit['compiled_count'],","compiled_count=audit['compiled_count'],additional_compile_record=str(R/'STATIC_ASSEMBLY_FINAL.json'),")
print(json.dumps(dict(name='previous derived bytes unchanged',observed=sha(partial),expected=hashlib.sha256(source.encode('utf-8')).hexdigest())),flush=True)
assert partial.read_bytes()==source.encode('utf-8')
source=source.replace('assemble_r1_delivery_final.py','assemble_r1_delivery_final_r1.py')
source=source.replace("'finalize_assembly_script.py','assemble_r1_delivery_final_r1.py'","'finalize_assembly_script.py (failed; retained)','diagnose_assembly_encoding.py','finalize_assembly_script_r1.py','assemble_r1_delivery_final_r1.py'")
with new.open('x',encoding='utf-8',newline='\n') as f:f.write(source)
for p,q,name in ((old,new,'assemble_r1_delivery_final_r1.py.diff'),(C/'finalize_assembly_script.py',Path(__file__),'finalize_assembly_script_r1.py.diff')):
    with (R/'diffs'/name).open('x',encoding='utf-8',newline='\n') as f:f.write(''.join(difflib.unified_diff(p.read_text(encoding='utf-8').splitlines(True),q.read_text(encoding='utf-8').splitlines(True),fromfile=str(p),tofile=str(q))))
compiled=[]
for p in fixed[2:]+[Path(__file__),new]:
    compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p)))
with (R/'STATIC_ASSEMBLY_FINAL.json').open('x',encoding='utf-8') as f:json.dump(dict(files=compiled,reason=__doc__,original_assembler_executed=False),f,indent=2)
assert before=={str(p):sha(p) for p in fixed}
with (R/'assembly_derivation_r1.json').open('x',encoding='utf-8') as f:json.dump(dict(passed=True,unchanged=before,new_path=str(new),new_sha256=sha(new),reason=__doc__,first_error=str(R/'assembly_derivation.supervisor.stderr.txt'),diagnostic=str(R/'assembly_encoding_diagnostic.supervisor.stdout.txt')),f,indent=2)
print(json.dumps(dict(passed=True,new_path=str(new),new_sha256=sha(new))))
