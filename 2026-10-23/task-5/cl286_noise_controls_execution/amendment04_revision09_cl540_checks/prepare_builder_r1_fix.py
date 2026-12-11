"""One template-only fix after raw diagnosis; no comparison or expectation changes."""
from pathlib import Path
import ast,difflib,hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';old=C/'build_candidate_r1.py';new=C/'build_candidate_r1_fixed.py'
a=old.read_text();lines=a.splitlines(True)
diagnostic=json.loads((R/'builder_parenthesis.diagnostic.json').read_bytes())
for i,line in enumerate(lines):
    if line.startswith('replacement='):
        value=ast.literal_eval(ast.parse(line).body[0].value)
        assert value==diagnostic['replacement'] and value.endswith('))))')
        lines[i]='replacement='+ascii(value[:-1])+'\n'
b=''.join(lines).replace('candidate_r1.before.json','candidate_r1_fixed.before.json').replace('candidate_r1.after.json','candidate_r1_fixed.after.json').replace('candidate_r1_vs_rev09.diff','candidate_r1_fixed_vs_rev09.diff')
with new.open('x',encoding='ascii',newline='\n') as f:f.write(b)
with (R/'builder_r1_fix.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(old),tofile=str(new))))
with (R/'builder_r1_fix.reason.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),cause='Builder replacement template emitted one surplus closing parenthesis (old line 14/14, draft 14/15). compile caught it before candidate directory creation. Remove that single parenthesis; give retry records new filenames. No candidate had been written and no assertion or expected comparison is changed.',old_sha256=hashlib.sha256(old.read_bytes()).hexdigest(),new_sha256=hashlib.sha256(new.read_bytes()).hexdigest(),retry_limit=1),f,indent=2)
print(str(new))
