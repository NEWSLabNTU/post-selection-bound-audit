"""CL720 step 0 (check discipline v4, section C): dispatch digest, its CLAIMS receipt, a re-check of claims C01-C11 of
DISPATCH_CL720_PRESEND_REVIEW_AND_FABLE_CALL.md, and the packet r1 receipt [C06] (exists, last line RESULT: PASS, recorded
digest equals the packet's digest).
Derived from cl713_batch_position_consultation/records/s00_step0_claims_cl713.py (dbbf46b5); only folder and file names differ.
Expected values are parsed from the dispatch's own ```claims block; the received digest is the one the user gave in chat.
usage: python -I -B s00_step0_claims_r7.py <received dispatch sha256> <new output file>
"""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(errors='backslashreplace')
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
FOLDER = T5/'cl720_planted_zero_seeds_consultation'
DISPATCH = FOLDER/'DISPATCH_CL720_PRESEND_REVIEW_AND_FABLE_CALL.md'
CLAIMS = FOLDER/'CLAIMS_DISPATCH_CL720_PRESEND_REVIEW_AND_FABLE_CALL.txt'
PACKET = FOLDER/'PACKET_ZERO_LEVEL_SEEDS_r1.md'
PACKET_CLAIMS = FOLDER/'CLAIMS_PACKET_ZERO_LEVEL_SEEDS_r1.txt'
received, out = sys.argv[1], pathlib.Path(sys.argv[2])
if out.exists():
    print('STOP: output exists; choose a new file name')
    sys.exit(2)
lines, verdicts = [], []


def emit(text):
    lines.append(text)
    print(text)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def local(path_text):
    assert path_text.startswith('T5\\'), path_text
    return T5/path_text[3:].replace('\\', '/')


def verdict(name, observed, expected, ok):
    verdicts.append(ok)
    emit('%s | observed %s | expected %s | %s' % (name, observed, expected, 'MATCH' if ok else 'DIFFERS'))


def receipt(label, path, target):
    verdict('%s exists' % label, path.is_file(), True, path.is_file())
    rows = path.read_text(encoding='utf-8').splitlines()
    verdict('%s last line' % label, repr(rows[-1]), repr('RESULT: PASS'), rows[-1] == 'RESULT: PASS')
    recorded = [m.group(1) for m in (re.match(r'draft sha256 after fill: ([0-9a-f]{64})$', s) for s in rows) if m]
    digest = sha(target)
    verdict('%s recorded digest vs %s' % (label, target.name), recorded, [digest], recorded == [digest])
    counts = [s for s in rows if s.startswith('claims: ') or s.startswith('flags: ')]
    emit('%s %s' % (label, ' | '.join(counts)))


digest = sha(DISPATCH)
verdict('dispatch sha256', digest, received, digest == received)
receipt('dispatch receipt', CLAIMS, DISPATCH)

text = DISPATCH.read_text(encoding='utf-8')
block = re.search(r'```claims\n(.*?)\n```', text, re.S).group(1).splitlines()
emit('claims parsed from the dispatch: %d' % len(block))
for row in block:
    parts = [p.strip() for p in row.split(' | ')]
    cid, kind = parts[0], parts[1]
    if kind in ('sha', 'exec'):
        path = local(parts[2])
        verdict('%s sha %s' % (cid, parts[2]), sha(path), parts[3], sha(path) == parts[3])
    elif kind in ('line', 'ruling'):
        path, number = local(parts[2]), int(parts[3])
        want = re.fullmatch(r'contains "(.*)"', parts[4]).group(1)
        observed = path.read_text(encoding='utf-8').splitlines()[number - 1]
        verdict('%s %s %s:%d contains %r' % (cid, kind, parts[2], number, want), repr(observed[:160]), 'contains', want in observed)
    elif kind == 'server':
        emit('%s server claim deferred to step 1: %s' % (cid, parts[2]))
    else:
        verdict('%s unknown kind %s' % (cid, kind), kind, 'sha/exec/line/ruling/server', False)

receipt('packet r1 receipt [C06]', PACKET_CLAIMS, PACKET)
emit('ALL MATCH: %s (%d comparisons)' % (all(verdicts), len(verdicts)))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
