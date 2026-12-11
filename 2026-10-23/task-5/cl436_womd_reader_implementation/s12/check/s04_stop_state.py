"""CL436 supplement 12, state at the stop: digests only. Repeats no test.

A every script run through run_check.sh in s12: digest before and after, exit code
B remote scripts of supplements 11 and 12: the file's digest now against the request digest in the ssh log
C what exists of dev33
D files delivered earlier and scripts fixed in supplement 11, recomputed
"""
import hashlib
import json
import pathlib
import re

S = pathlib.Path(__file__).resolve().parent.parent
R = S.parent
T5 = R.parent
SSH = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def text(p):
    return p.read_text(encoding='utf-8', errors='replace')


print('## A runner records')
for p in sorted((S / 'records').glob('*.txt')):
    if p.name.startswith('S04_'):
        continue
    t = text(p)
    a, b = re.search(r'^script (\S+) sha256 before (\w+)', t, re.M), re.findall(r'^script sha256 after (\w+)', t, re.M)
    rc = re.findall(r'^===== end rc (\d+) (.*)$', t, re.M)
    if a and b and rc:
        print('%s | %s | %s | %s | rc %s | %s' % (p.name, a.group(1).split('/')[-1], a.group(2),
                                                'same after' if b[-1] == a.group(2) else 'DIFFERENT after', rc[-1][0], rc[-1][1]))

print('## B remote scripts')
sent = {}
for d in SSH.iterdir():
    m = d / 'meta.json'
    if d.is_dir() and m.is_file():
        meta = json.loads(text(m))
        sent.setdefault(meta.get('request_sha256'), []).append((meta['n'], str(meta['rc']), meta['start']))
for sub in ('s11', 's12'):
    for p in sorted((R / sub / 'remote').glob('*.sh')):
        print('%s/%s | %s | sent %s' % (sub, p.name, sha(p), sorted(sent.get(sha(p), [])) or 'not sent by itself'))

print('## C dev33')
for rel in ('stage/dev33.tar', 'stage/dev33.tar.sha256', 'stage/dev33_vs_dev32.diff', 'stage/dev33_vs_dev29.diff',
            'src/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md', 'preaccess/s1_prepare_check_r2.py',
            'tests/TESTS.sha256', 'tests/t33_leaves.py', 'tests/t33_boundary_leaves.py'):
    print(sha(S / rel), 's12/' + rel)

print('## D delivered or fixed earlier')
want = {}
for m in re.finditer(r'^same ([0-9a-f]{64}) (\S+)$', text(R / 's10/records/S25_summary.txt'), re.M):
    want[m.group(2)] = m.group(1)
want.update({
    'REPORT_CL436_SUPPLEMENT_10.md': '432332e39c9e79d02e0a09c60c90d1697b58b0a121cb5d1a0a4c17f21dffaa7e',
    'FREEZE_CANDIDATE_CL436_dev32.md': 'd5ae1f9373144091333f82e4640298c76b21dcb7c0dd033e5125750fa0681c14',
    'SPEC_WOMD_READER_v0_3_AMENDMENT_01_r2_projection_sign.md':
        '322b14268f0fb9000ed6c40614139d93f0b038d11310d21ef038bd59b1b0983c',
    'CODE_SHA256SUMS_CL436_dev32.txt': '097e00a79f87615be8fc80e7d5cc2a0d530d3212f009c2e0b73caefae775219c',
    's10/stage/dev32.tar': '9285466893a08a1bd3680a9258e957719e0c49a61aed482eb5717f729601ea3b',
})
for line in text(R / 's11/records/T00_TEST_SCRIPTS.txt').split('\n')[1:]:
    parts = line.split(' | ')
    if len(parts) == 3 and re.fullmatch('[0-9a-f]{64}', parts[2]) and parts[0].startswith('cl436_womd_reader_implementation/'):
        want[parts[0].split('/', 1)[1]] = parts[2]
for line in text(R / 's10/stage/dev32.tar.sha256').splitlines()[1:]:
    want['s10/stage/dev32/' + line[66:]] = line[:64]
bad = sorted(k for k, h in want.items() if not (R / k).is_file() or sha(R / k) != h)
for k in sorted(want):
    if not k.startswith('s10/stage/dev32/'):
        print('%s %s %s' % ('DIFF' if k in bad else 'same', want[k], k))
print('compared %d (of which dev32 members %d) | different %d %r' % (
    len(want), sum(k.startswith('s10/stage/dev32/') for k in want), len(bad), bad))
