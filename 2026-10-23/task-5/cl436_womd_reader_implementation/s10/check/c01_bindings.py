"""CL436 supplement 10, check 01: the bindings named by the dispatch, and the seven files of the freeze record.

Reads files and recomputes SHA-256; writes nothing. Every expected digest of the seven bound files is parsed from the
freeze record itself. Exit 1 on any difference or absent file.

Scope (printed item by item):
  A the dispatch, the freeze record, and the other files whose digest the dispatch states (full or prefix);
  B every row of the freeze record's table, at its working path and at its copy in the push-59 staging folder if present;
  C dev29.tar, every member digest of its list, and the local womdr/ and standin/ sources against those members.
"""
import hashlib
import pathlib
import re
import sys
import tarfile

T5 = pathlib.Path(__file__).resolve().parents[3]
R = T5 / 'cl436_womd_reader_implementation'
PUSH = T5 / 'cl489_push59/staging/push59_2026-11-22'
REC = PUSH / 'FREEZE_RECORD_PROJECTION_SIGN_v0_10.md'
BARE = {'cl474_core.py': ['cl474_projection_sign_deletion_minade6/code/cl474_core.py'],
        'cl240_core.py': ['cl298_womd_one_forward_port/exec/code/cl240_core.py']}
n = [0, 0]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def one(label, path, want):
    n[0] += 1
    got = sha(path) if path.is_file() else 'ABSENT'
    ok = got.startswith(want)
    n[1] += not ok
    print('%s | %s | want %s | got %s | %s' % ('equal' if ok else 'DIFFERENT', label, want, got, path.as_posix()))


print('## A dispatch and stated digests')
one('dispatch', T5 / 'cl496_s1_projection_sign_hook/PROMPT_CL436_SUPPLEMENT_10_S1_projection_sign_hook.md',
    'c1343b9676adfe3824526d0fc876515285a398cd3392707923c62802d0eb8ff7')
one('freeze record', REC, '3fb122e495c6e212b006673f8f90e2275ccc200184d2c27892f4bac2fb454bbf')
for label, rel, want in (
        ('addendum v0.10', 'cl486_projection_sign_v0_4/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md', '3c21d155'),
        ('implementation spec', 'cl488_projection_sign_core/IMPLEMENTATION_SPEC_v1.md', 'fa00ddd2'),
        ('cl485_core', 'cl488_projection_sign_core/cl485_core.py', '67a947f1'),
        ('cl474_core', BARE['cl474_core.py'][0], '5998c8fe'),
        ('cl240_core', BARE['cl240_core.py'][0], '00ddbf73'),
        ('survey', 'cl436_womd_reader_implementation/SURVEY_PROJECTION_SIGN_MODULE.md', '05660da6'),
        ('reader spec v0.3', 'cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md', '6c92681d'),
        ('discipline v2', 'cl494_executor_violations/DISPATCH_CHECK_DISCIPLINE_v2.md',
         '56103a646fba23d003cac63cf7b83ce38842512e66d43eca26b70478ae8b9c7d')):
    one(label, T5 / rel, want)

print('## B seven bound files of the freeze record')
rows = re.findall(r'^\| `([^`]+)`[^|]*\| `([0-9a-f]{64})` \|\s*$', REC.read_text(encoding='utf-8'), re.M)
print('rows parsed', len(rows))
n[0] += 1
if len(rows) != 7:
    n[1] += 1
    print('DIFFERENT | row count | want 7')
for name, want in rows:
    for rel in BARE.get(name, [name]):
        one('record row ' + name, T5 / rel, want)
    copies = [p for p in PUSH.rglob(pathlib.PurePosixPath(name).name) if p.is_file()]
    if not copies:
        print('not compared | no staging copy of', name)
    for p in copies:
        one('staging copy ' + name, p, want)

print('## C starting package dev29')
tar = R / 'exec/stage/dev29.tar'
one('dev29.tar', tar, 'c38b1237faa42c33ffea3220a83e316cbb785588707a8532c385d0704d5413bc')
lines = (R / 'exec/stage/dev29.tar.sha256').read_text(encoding='utf-8').splitlines()[1:]
listed = {x.split('  ', 1)[1]: x.split('  ', 1)[0] for x in lines}
with tarfile.open(str(tar)) as t:
    members = {m.name: hashlib.sha256(t.extractfile(m).read()).hexdigest() for m in t.getmembers() if m.isfile()}
for name in sorted(set(listed) | set(members)):
    n[0] += 1
    if listed.get(name) != members.get(name):
        n[1] += 1
        print('DIFFERENT | member', name, listed.get(name), members.get(name))
print('members compared', len(set(listed) | set(members)))
local = {d + '/' + p.name: p for d in ('womdr', 'standin') for p in (R / 'code' / d).glob('*.py')}
packed = {m for m in members if m.startswith(('womdr/', 'standin/'))}
for name in sorted(set(local) | packed):
    if name in local and name in members:
        one('source ' + name, local[name], members[name])
    else:
        n[0] += 1
        n[1] += 1
        print('DIFFERENT | only on one side', name)

print('## total compared %d, different %d' % (n[0], n[1]))
sys.exit(1 if n[1] else 0)
