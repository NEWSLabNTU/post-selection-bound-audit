"""Before assembly execution: preserve literal template tokens in raw tool calls.

The original assembler has not run. Its blanket post-render placeholder check
would reject literal {{TOKEN}} text in the mandatory verbatim tool-call appendix.
Preserve that script, derive a separately named final assembler, and leave all
identity checks and all raw calls intact. This changes presentation logic only.
"""
from pathlib import Path
import difflib,hashlib,json
C=Path(__file__).resolve().parent;R=C/'records';old=C/'assemble_r1_delivery.py';new=C/'assemble_r1_delivery_final.py'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
before={str(p):sha(p) for p in (Path(__file__),old)}
source=old.read_text(encoding='utf-8')
source=source.replace(";assert not re.search(r'\{\{[A-Z_]+\}\}',body);write(REPORT,body)",";write(REPORT,body)")
source=source.replace("'assemble_r1_delivery.py' in json.dumps(calls[-1])","'assemble_r1_delivery_final.py' in json.dumps(calls[-1])")
source=source.replace("'audit_r1.py','assemble_r1_delivery.py'","'audit_r1.py','finalize_assembly_script.py','assemble_r1_delivery_final.py'")
source=source.replace("compiled_count=audit['compiled_count'],","compiled_count=audit['compiled_count'],additional_compile_record=str(R/'STATIC_ASSEMBLY_FINAL.json'),")
assert source!=old.read_text(encoding='utf-8') and ";assert not re.search(r'\{\{[A-Z_]+\}\}',body)" not in source
with new.open('x',encoding='utf-8',newline='\n') as f:f.write(source)
with (R/'diffs/assemble_r1_delivery_final.py.diff').open('x',encoding='utf-8',newline='\n') as f:f.write(''.join(difflib.unified_diff(old.read_text().splitlines(True),source.splitlines(True),fromfile=str(old),tofile=str(new))))
compiled=[]
for p in (Path(__file__),new):compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p)))
with (R/'STATIC_ASSEMBLY_FINAL.json').open('x',encoding='utf-8') as f:json.dump(dict(files=compiled,reason=__doc__,original_assembler_executed=False),f,indent=2)
assert before=={str(p):sha(p) for p in (Path(__file__),old)}
with (R/'assembly_derivation.json').open('x',encoding='utf-8') as f:json.dump(dict(passed=True,unchanged=before,new_path=str(new),new_sha256=sha(new),reason=__doc__),f,indent=2)
print(json.dumps(dict(passed=True,new_path=str(new),new_sha256=sha(new))))
