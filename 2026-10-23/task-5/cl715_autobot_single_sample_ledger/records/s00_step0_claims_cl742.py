"""CL742 ruling step 0 (check discipline v4, section C): ruling digest, CLAIMS file conditions, and a re-check of claims
K01-K13 of RULING_CL742_CL715_S21_SCOPE_AND_THREE_ITEMS.md.
Derived from s00_step0_claims_supp01.py: only the folder and the two file names differ.
Expected values are parsed from the dispatch's own ```claims block; the received digest is the one the user gave in chat.
usage: python -E -s -B s00_step0_claims_cl742.py <received dispatch sha256> <new output file>
"""
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(errors="backslashreplace")
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
FOLDER = T5/'cl742_cl715_s21_stop_ruling'
DISPATCH = FOLDER/'RULING_CL742_CL715_S21_SCOPE_AND_THREE_ITEMS.md'
CLAIMS = FOLDER/'CLAIMS_RULING_CL742_CL715_S21_SCOPE_AND_THREE_ITEMS.txt'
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
emit('ALL MATCH: %s (%d comparisons)' % (all(verdicts), len(verdicts)))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
