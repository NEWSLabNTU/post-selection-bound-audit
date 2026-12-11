"""CL436 supplement 10, stop record S03: state at the stop after C02. Read-only; does not repeat or replace C02.

A counts of the saved C02 output by section, with its failed lines.
B every line of dev30 that uses the failing key or the function that returns it.
C which supplement 10 outputs exist.
D SHA-256 of the supplement 10 files outside the dev30 tree.
E delivered files against the digest prefixes recorded at their delivery.
"""
import hashlib
import pathlib
import re
import time

S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
DELIVERED = {'REPORT_CL436_SUPPLEMENT_04.md': '33e60b6a', 'REPORT_CL436_SUPPLEMENT_05.md': '710d5664',
             'REPORT_CL436_SUPPLEMENT_06.md': '30b620f1', 'REPORT_CL436_SUPPLEMENT_07.md': '38eddcf1',
             'SURVEY_PROJECTION_SIGN_MODULE.md': '05660da6', 'SURVEY_REVISION_NOTE.md': 'e1b6aa94',
             'FREEZE_CANDIDATE_CL436.md': '355ec5ac', 'CODE_SHA256SUMS.txt': 'f45bbac8', 'SUPP02_NOTES.md': '930735da',
             'exec/stage/dev29.tar': 'c38b1237'}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


print('time', time.strftime('%F %T %z'))
print('## A saved C02 output')
part, count = None, {}
for line in (S / 'records' / 'C02_static_dev30.txt').read_text(encoding='utf-8', errors='replace').splitlines():
    if re.match(r'## [ABC] ', line):
        part = line
        count[part] = {'ok': 0, 'FAIL': 0, 'not compared': 0}
    elif part and line.startswith('ok  '):
        count[part]['ok'] += 1
    elif part and line.startswith('FAIL'):
        count[part]['FAIL'] += 1
        print('failed line:', line)
    elif part and line.startswith('input name, not a field'):
        count[part]['not compared'] += 1
        print('not compared:', line)
for k, v in count.items():
    print(k, v)

print('## B uses in dev30')
T = S / 'stage' / 'dev30'
for p in sorted(T.rglob('*.py')):
    for i, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
        if re.search(r'release_identity\(|coordinate_system', line):
            print('%s:%d | %s' % (p.relative_to(T).as_posix(), i, line.strip()))

print('## C outputs')
for rel in ('s10/stage/dev30.tar', 's10/build/build_dev31.py', 's10/stage/dev31', 's10/stage/dev31.tar', 's10/tests',
            'REPORT_CL436_SUPPLEMENT_10.md', 'FREEZE_CANDIDATE_CL436_dev31.md'):
    print('exists' if (R / rel).exists() else 'absent', rel)

print('## D files')
for p in sorted(S.rglob('*')):
    if p.is_file() and T not in p.parents and not p.name.startswith('S03_'):
        print(sha(p), p.relative_to(S).as_posix())

print('## E delivered files')
bad = 0
for rel, pre in DELIVERED.items():
    h = sha(R / rel)
    bad += not h.startswith(pre)
    print('same' if h.startswith(pre) else 'DIFFERENT', h, rel)
print('compared', len(DELIVERED), 'different', bad)
raise SystemExit(1 if bad else 0)
