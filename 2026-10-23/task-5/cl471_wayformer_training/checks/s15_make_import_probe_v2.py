"""CL539: build the import probe v2 from v1 by asserted replacements (reason: checks/s15_import_writes_v2.reason.txt)."""
import ast
import difflib
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
old = (H / 'checks/s13_import_writes_142_v1.sh').read_bytes().decode('utf-8')
new = old
for a, b in (
    ("resource.setrlimit(resource.RLIMIT_CORE, (0, 0))",
     "real_mkdtemp = tempfile.mkdtemp\n"
     "\n\n"
     "def recorded_mkdtemp(suffix=None, prefix=None, dir=None):\n"
     "    if 'filelock' in sys._getframe(1).f_code.co_filename or any('/filelock/' in x for x in where()):\n"
     "        return real_mkdtemp(suffix, prefix, dir)  # as in v1: the hook refuses it and filelock copes\n"
     "    path = '%s/%scl539-not-created-%d%s' % (dir or tempfile.gettempdir(), prefix or 'tmp', len(seen), suffix or '')\n"
     "    seen.append(('tempfile.mkdtemp', path, where()))\n"
     "    return path\n"
     "\n\n"
     "tempfile.mkdtemp = recorded_mkdtemp\n"
     "resource.setrlimit(resource.RLIMIT_CORE, (0, 0))"),
    ("    print('STAGE failed %r' % exc, flush=True)",
     "    print('STAGE failed %r at %s' % (exc, ' < '.join('%s:%d' % (f.filename, f.lineno) for f in reversed(traceback.extract_tb(exc.__traceback__)[-5:]))), flush=True)"),
):
    assert new.count(a) == 1, a
    new = new.replace(a, b)
ast.parse(re.search(r"<<'IMPORTS'\n(.*?)^IMPORTS$", new, re.S | re.M).group(1))
with open(H / 'checks/s15_import_writes_142_v2.sh', 'xb') as f:
    f.write(new.encode('utf-8'))
with open(H / 'records/s15_import_writes_v1_v2.diff', 'x', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(difflib.unified_diff(old.splitlines(), new.splitlines(), 'v1', 'v2', lineterm='', n=0)) + '\n')
print('GENERATED %s checks/s15_import_writes_142_v2.sh' % hashlib.sha256(new.encode('utf-8')).hexdigest())
