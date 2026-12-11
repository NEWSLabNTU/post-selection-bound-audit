"""CL772 supplement 03 step 0 (check discipline v4, section C): for supplement 03 of CL772, the received digest, the CLAIMS
file conditions (exists, last line RESULT: PASS, recorded digest equal), and a re-check of every claim in each file's ```claims block.
Derived from s00_step0_claims_cl772.py; only the document list differs (one document). Kept from it: the claim kind 'count' (number of files matching
the given path, a glob when it has '*', must equal the number given). A 'sha' claim on a file is checked by its digest only; a
'line' claim reads only that line. Expected values are parsed from the documents; the received digests are those given in chat.
usage: python -E -s -B s00_step0_claims_cl772_s03.py <supplement 03 sha256> <new output file>
"""
import glob
import hashlib
import pathlib
import re
import sys

sys.stdout.reconfigure(errors="backslashreplace")
T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
FOLDER = T5/'cl772_cl715_rulings_1936_supp02'
DOCS = [(FOLDER/'SUPPLEMENT_03_CL772_REBUILD_ON_GPU0_NOW.md', FOLDER/'CLAIMS_SUPPLEMENT_03_CL772_REBUILD_ON_GPU0_NOW.txt')]
received = sys.argv[1:2]
out = pathlib.Path(sys.argv[2])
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


for (doc, claims_file), want in zip(DOCS, received):
    emit('==== %s' % doc.name)
    digest = sha(doc)
    verdict('document sha256', digest, want, digest == want)
    verdict('CLAIMS file exists', claims_file.is_file(), True, claims_file.is_file())
    claims = claims_file.read_text(encoding='utf-8').splitlines()
    verdict('CLAIMS last line', repr(claims[-1]), repr('RESULT: PASS'), claims[-1] == 'RESULT: PASS')
    recorded = [m.group(1) for m in (re.match(r'draft sha256 after fill: ([0-9a-f]{64})$', s) for s in claims) if m]
    verdict('CLAIMS recorded digest', recorded, [digest], recorded == [digest])
    text = doc.read_text(encoding='utf-8')
    block = re.search(r'```claims\n(.*?)\n```', text, re.S).group(1).splitlines()
    emit('claims parsed: %d' % len(block))
    for row in block:
        parts = [p.strip() for p in row.split(' | ')]
        cid, kind = parts[0], parts[1]
        if kind in ('sha', 'exec'):
            path = local(parts[2])
            verdict('%s sha %s' % (cid, parts[2]), sha(path), parts[3], sha(path) == parts[3])
        elif kind == 'line':
            path, number = local(parts[2]), int(parts[3])
            want_text = re.fullmatch(r'contains "(.*)"', parts[4]).group(1)
            observed = path.read_text(encoding='utf-8').splitlines()[number - 1]
            verdict('%s line %s:%d contains %r' % (cid, parts[2], number, want_text), repr(observed[:160]), 'contains',
                    want_text in observed)
        elif kind == 'count':
            pattern = str(local(parts[2]))
            n = len(glob.glob(pattern)) if '*' in pattern else int(pathlib.Path(pattern).is_file())
            verdict('%s count %s' % (cid, parts[2]), n, int(parts[3]), n == int(parts[3]))
        else:
            verdict('%s unknown kind %s' % (cid, kind), kind, 'sha/exec/line/count', False)
emit('ALL MATCH: %s (%d comparisons)' % (all(verdicts), len(verdicts)))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
