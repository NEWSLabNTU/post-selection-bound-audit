"""One allowed harness-only encoding repair; preserve all AST and test expectations."""
from pathlib import Path
import ast,difflib,hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';old=C/'prelaunch_static.py';new=C/'prelaunch_static_r1.py'
a=old.read_text(encoding='utf-8');b=a.encode('ascii','backslashreplace').decode('ascii')
reason='First native Python 3.9.13 file-start parser rejected non-ASCII source as non-UTF-8 before any check executed. Raw diagnostics show valid UTF-8, detected UTF-8, and both bytes/text compile to code. Failure is isolated to native file-start source decoding, not a candidate or data assertion. Preserve the source meaning using ASCII Unicode escapes; the exact low-level parser cause remains unproven. No expected value changes; one retry only.'
assert ast.dump(ast.parse(a))==ast.dump(ast.parse(b))
with new.open('xb') as f:f.write(b.encode('ascii'))
with (R/'prelaunch_static_r1.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(old),tofile=str(new))))
with (R/'prelaunch_static_repair.json').open('x',encoding='utf-8') as f:json.dump(dict(at=time.time(),reason=reason,old_sha256=hashlib.sha256(old.read_bytes()).hexdigest(),new_sha256=hashlib.sha256(new.read_bytes()).hexdigest(),ast_identical=True,first_exit=1,first_stdout=str(R/'prelaunch_static.stdout.txt'),first_stderr=str(R/'prelaunch_static.stderr.txt'),retry_limit=1),f,indent=2)
print(str(new))
