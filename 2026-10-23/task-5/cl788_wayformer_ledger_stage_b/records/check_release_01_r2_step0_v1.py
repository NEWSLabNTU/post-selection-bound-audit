"""Verify the three released documents and reconcile the Phase C host premise."""
from hashlib import sha256
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
TASK = ROOT / 'cl788_wayformer_ledger_stage_b'
DOCUMENTS = {
    'GATE_AND_RELEASE_01_CL788_REHEARSAL_r2': '5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b',
    'BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2': 'bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63',
    'SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2': '31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4',
}
PHASE = ROOT / 'cl722_mtr_trial_dispatch' / 'DELIVERY_CL722_PHASE_C_20261129.md'
PHASE_RECEIPTS = ROOT / 'cl447_wayformer_train_h5_build' / 'remote' / 'ssh142_log'
BINDINGS_RECEIPT = ROOT / 'cl471_wayformer_training' / 'remote' / 'ssh142_log' / '0168_10.2.15.142' / 'stdout.txt'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'


def hash_file(path):
    return sha256(path.read_bytes()).hexdigest()


def check(name, observed, expected):
    print(f'{name}: observed={observed!r}; expected={expected!r}')
    if observed != expected:
        raise ValueError(f'Bound premise differs: {name}')


def path_below_root(name):
    if name.startswith('T5\\'):
        name = name[3:]
    path = (ROOT / name.replace('\\', '/')).resolve()
    if ROOT not in path.parents:
        raise ValueError('Claim path leaves T5')
    return path


def check_document(name, digest):
    source = TASK / (name + '.md')
    receipt = TASK / ('CLAIMS_' + name + '.txt')
    check(name + ' byte SHA', hash_file(source), digest)
    lines = receipt.read_text(encoding='utf-8').splitlines()
    check(name + ' CLAIMS SHA', lines[1], 'draft sha256 after fill: ' + digest)
    check(name + ' CLAIMS result', lines[-1], 'RESULT: PASS')
    text = source.read_text(encoding='utf-8')
    fence = chr(96) * 3
    block = text.split(fence + 'claims\n')[-1].split('\n' + fence, 1)[0]
    checked, deferred = 0, 0
    for line in block.splitlines():
        ident, kind, name, *fields = (p.strip() for p in line.split('|'))
        if kind == 'server':
            deferred += 1
            continue
        target = path_below_root(name)
        if kind in ('sha', 'exec'):
            check(f'{source.stem}/{ident}', hash_file(target), fields[0])
        elif kind == 'line':
            index = int(fields[0])
            expected = re.fullmatch(r'contains "(.*)"', fields[1]).group(1)
            actual = target.read_text(encoding='utf-8').splitlines()[index - 1]
            check(f'{source.stem}/{ident} selected substring', expected if expected in actual else None, expected)
        else:
            raise ValueError('Unexpected claim kind: ' + kind)
        checked += 1
    print(f'{source.stem}: local checks={checked}; server checks deferred={deferred}')
    return text


release = None
for name, digest in DOCUMENTS.items():
    source_text = check_document(name, digest)
    if name.startswith('GATE_AND_RELEASE'):
        release = source_text

phrase = '\u4e0d\u540c\u4e3b\u673a'
premise_line = next((i for i, text in enumerate(release.splitlines(), 1) if phrase in text), 0)
check('Release certificate section says different host', premise_line > 0, True)
print('Release line with premise:', premise_line)
phase = PHASE.read_text(encoding='utf-8').splitlines()
for i, rate in ((53, '36.50'), (55, '128.58')):
    check('Phase C rate line ' + str(i), rate in phase[i - 1], True)
check('Phase C model weights caveat', 'untrained weights' in phase[45], True)

for path, segment, reference in (
    (PHASE_RECEIPTS / '0149_10.2.15.142' / 'stdout.txt', 'C4w1', 'C17'),
    (PHASE_RECEIPTS / '0159_10.2.15.142' / 'stdout.txt', 'C4w8', 'C19'),
):
    claims_line = next(row for row in phase if row.startswith(reference + ' | '))
    check(segment + ' referenced terminal receipt', path.parent.name in claims_line, True)
    rows = path.read_text(encoding='utf-8').splitlines()
    print(f'{segment}: {path.relative_to(ROOT).as_posix()} sha256={hash_file(path)}')
    check(segment + ' terminal rc=0', any(row.startswith(f'PHASE_C_TERMINAL {segment} ') and row.endswith('rc=0') for row in rows), True)
    check(segment + ' recorded address', path.parent.name.split('_', 1)[1], '10.2.15.142')
    device = next(row.strip() for row in rows[:5] if 'MIG-1' in row)
    check(segment + ' recorded MIG UUID', re.search(r'MIG-[0-9a-f-]+', device).group(), MIG)

rows = BINDINGS_RECEIPT.read_text(encoding='utf-8').splitlines()
check('CL788 #168 recorded address', BINDINGS_RECEIPT.parent.name.split('_', 1)[1], '10.2.15.142')
device = next(row.strip() for row in rows[:5] if 'MIG-1' in row)
check('CL788 #168 recorded MIG UUID', re.search(r'MIG-[0-9a-f-]+', device).group(), MIG)
check('CL788 released WALK pins this MIG', MIG in (TASK / 'WALK_CL788_DRAFT.md').read_text(encoding='utf-8'), True)
print('RESULT: HOLD AT STEP 0 (discipline v4 A9); the quoted Phase C runs used the same host and MIG.')
