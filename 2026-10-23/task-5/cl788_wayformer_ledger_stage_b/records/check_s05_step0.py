"""Read only the named CL788 Supplement 05 inputs and its claims witnesses."""
from hashlib import sha256
from pathlib import Path
import re


task = Path(__file__).resolve().parents[1]
root = task.parent
name = 'GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2'
expected = 'dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c'


def check(label, actual, reference):
    print(f'{label} observed={actual!r} expected={reference!r}')
    if actual != reference:
        raise ValueError(label)


document = (task / (name + '.md')).read_bytes()
check('dispatched file digest', sha256(document).hexdigest(), expected)
receipt = (task / ('CLAIMS_' + name + '.txt')).read_text(encoding='utf-8').splitlines()
check('adjacent CLAIMS terminal status', receipt[-1].strip(), 'RESULT: PASS')
check('adjacent CLAIMS exact digest line', receipt.count('draft sha256 after fill: ' + expected), 1)
claims = document.decode('utf-8').split('```claims', 1)[1].split('```', 1)[0].strip().splitlines()
check('named claims count', len(claims), 14)
for claim in claims:
    number, kind, name, *fields = [part.strip() for part in claim.split('|')]
    data = (root / name).read_bytes()
    if kind in ('sha', 'exec'):
        check(number + ' ' + name, sha256(data).hexdigest(), fields[0])
    elif kind == 'line':
        needle = fields[1].removeprefix('contains ').strip('"')
        check(number + ' at ' + fields[0], needle in data.decode('utf-8').splitlines()[int(fields[0]) - 1], True)
    elif kind == 'output':
        pattern = fields[0].removeprefix('regex ')
        check(number + ' match count', sum(bool(re.search(pattern, row)) for row in data.decode('utf-8').splitlines()), int(fields[1].split()[-1]))
    else:
        raise ValueError(f'unknown claim kind {kind}')

signature = task / 'SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md'
signature_sha = '31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4'
check('owner signature exact bytes', sha256(signature.read_bytes()).hexdigest(), signature_sha)
print('STEP0_PASS')
