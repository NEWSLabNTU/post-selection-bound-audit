"""Read-only: every line that names the acceptance receipt, or tests a file's type, in the CL308 and CL436 reader code."""
import hashlib
import pathlib
import re

W = pathlib.Path(__file__).resolve().parent.parent
D = W.parent
ROOTS = [D / 'wave1' / 'code', D / 'wave2_plan' / 'proposed', D.parent / 'cl436_womd_reader_implementation' / 'code' / 'womdr']
PAT = re.compile(r'ACCEPT|is_file|isfile|islink|is_symlink|lstat|st_nlink|S_ISREG|S_ISLNK|O_NOFOLLOW|realpath|os\.link|hardlink|os\.symlink')
n = 0
for root in ROOTS:
    files = sorted(p for p in root.rglob('*') if p.is_file() and p.suffix in ('.py', '.sh', '.json'))
    print('## root', root.relative_to(D.parent).as_posix(), 'files searched', len(files))
    for p in files:
        b = p.read_bytes()
        hits = [(i, x.strip()[:230]) for i, x in enumerate(b.decode('utf-8', 'replace').splitlines(), 1) if PAT.search(x)]
        if hits:
            print('#', p.relative_to(root).as_posix(), hashlib.sha256(b).hexdigest())
            for i, x in hits:
                print('  %4d %s' % (i, x))
            n += len(hits)
print('lines', n)
