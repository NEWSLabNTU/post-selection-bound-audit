"""CL436 supplement 10A, stop record S12: where the name of the failed C02 item occurs, and the state at the stop.

Read-only. It lists; it gives no pass or fail for C02, and it neither repeats nor replaces C02.
A lines that differ between the two saved C02 outputs.
B every line of dev30 and dev31 (.py) that holds the text coordinate_system, with the enclosing function.
C every call of release_identity and product_bindings in dev30 and dev31, with the enclosing function.
D what exists at the stop.
E SHA-256 of the supplement 10 files outside the two trees, and of the files delivered or frozen earlier.
"""
import ast
import difflib
import hashlib
import pathlib
import time

S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


print('time', time.strftime('%F %T %z'))
print('## A differing lines of the two saved C02 outputs')
a, b = [(S / 'records' / ('C02_static_%s.txt' % n)).read_text(encoding='utf-8', errors='replace').splitlines()
        for n in ('dev30', 'dev31')]
for line in difflib.unified_diff(a, b, 'dev30', 'dev31', n=0, lineterm=''):
    print(line)
print('lines', len(a), len(b))

for name in ('dev30', 'dev31'):
    T = S / 'stage' / name
    text_hits, calls = [], []
    for p in sorted(T.rglob('*.py')):
        src = p.read_text(encoding='utf-8')
        funcs = [n for n in ast.walk(ast.parse(src)) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]

        def owner(line):
            inside = [f for f in funcs if f.lineno <= line <= f.end_lineno]
            return max(inside, key=lambda f: f.lineno).name if inside else '<module>'
        for i, line in enumerate(src.splitlines(), 1):
            where = '%s %s:%d in %s | %s' % (name, p.relative_to(T).as_posix(), i, owner(i), line.strip())
            if 'coordinate_system' in line:
                text_hits.append(where)
            if 'release_identity(' in line or 'product_bindings(' in line:
                calls.append(where)
    print('## B text coordinate_system in', name, len(text_hits))
    print('\n'.join(text_hits))
    print('## C functions in', name, len(calls))
    print('\n'.join(calls))

print('## D existence')
for rel in ('s10/stage/dev31.tar', 's10/tests', 'REPORT_CL436_SUPPLEMENT_10.md', 'FREEZE_CANDIDATE_CL436_dev31.md',
            'CODE_SHA256SUMS_CL436_dev31.txt'):
    print('exists' if (R / rel).exists() else 'absent', rel)

print('## E digests')
trees = (S / 'stage' / 'dev30', S / 'stage' / 'dev31')
for p in sorted(S.rglob('*')):
    if p.is_file() and not any(t in p.parents for t in trees) and not p.name.startswith('S12_'):
        print(sha(p), 's10/' + p.relative_to(S).as_posix())
for rel in ('STOP_REPORT_CL436_SUPPLEMENT_10_C02.md', 'FREEZE_CANDIDATE_CL436.md', 'CODE_SHA256SUMS.txt',
            'SURVEY_PROJECTION_SIGN_MODULE.md', 'SURVEY_REVISION_NOTE.md', 'exec/stage/dev29.tar'):
    print(sha(R / rel), rel)
