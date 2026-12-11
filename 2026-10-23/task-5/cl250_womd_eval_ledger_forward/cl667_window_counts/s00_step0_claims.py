"""CL667 step 0 (check discipline v4, section C): dispatch digest, CLAIMS file conditions, and a re-check of claims
C01-C15 of DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2.md (C07 is a server claim, checked in step 1).

Expected values are parsed from the dispatch's own ```claims block; the received digest is the one the user gave in chat.
usage: python -I -B s00_step0_claims.py <received dispatch sha256> <new output file>
"""
import hashlib
import pathlib
import re
import sys

T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
FOLDER = T5/'cl667_cl665_revisions_and_two_dispatches'
DISPATCH = FOLDER/'DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2.md'
CLAIMS = FOLDER/'CLAIMS_DISPATCH_CL667_241_WOMD_WINDOW_COUNTS_r2.txt'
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


digest = sha(DISPATCH)
verdict('dispatch sha256', digest, received, digest == received)
claims = CLAIMS.read_text(encoding='utf-8').splitlines()
verdict('CLAIMS file exists', CLAIMS.is_file(), True, CLAIMS.is_file())
verdict('CLAIMS last line', repr(claims[-1]), repr('RESULT: PASS'), claims[-1] == 'RESULT: PASS')
recorded = [m.group(1) for m in (re.match(r'draft sha256 after fill: ([0-9a-f]{64})$', s) for s in claims) if m]
verdict('CLAIMS recorded digest', recorded, [digest], recorded == [digest])

text = DISPATCH.read_text(encoding='utf-8')
block = re.search(r'```claims\n(.*?)\n```', text, re.S).group(1).splitlines()
emit('claims parsed from the dispatch: %d' % len(block))
for row in block:
    parts = [p.strip() for p in row.split(' | ')]
    cid, kind = parts[0], parts[1]
    if kind == 'sha':
        path = local(parts[2])
        verdict('%s sha %s' % (cid, parts[2]), sha(path), parts[3], sha(path) == parts[3])
    elif kind == 'line':
        path, number = local(parts[2]), int(parts[3])
        m = re.fullmatch(r'contains "(.*)"', parts[4])
        want = m.group(1)
        observed = path.read_text(encoding='utf-8').splitlines()[number - 1]
        verdict('%s line %s:%d contains %r' % (cid, parts[2], number, want), repr(observed[:160]), 'contains', want in observed)
    elif kind == 'output':
        path = local(parts[2])
        m = re.fullmatch(r'regex (.*)', parts[3])
        count = len(re.findall(m.group(1), path.read_text(encoding='utf-8')))
        want = int(re.fullmatch(r'exactly (\d+)', parts[4]).group(1))
        verdict('%s regex %r in %s' % (cid, m.group(1), parts[2]), count, want, count == want)
    elif kind == 'server':
        emit('%s server claim deferred to step 1: %s' % (cid, parts[2]))
    else:
        verdict('%s unknown kind %s' % (cid, kind), kind, 'sha/line/output/server', False)
emit('ALL MATCH: %s (%d comparisons)' % (all(verdicts), len(verdicts)))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
