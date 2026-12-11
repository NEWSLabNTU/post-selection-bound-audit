"""Read-only: how the receipt is written, what acceptance and the reader open in gates/, and where the archive put it."""
import hashlib
import json
import pathlib
import re

W = pathlib.Path(__file__).resolve().parent.parent
D = W.parent
R = D.parent / 'cl436_womd_reader_implementation' / 'code' / 'womdr'


def lines(p):
    b = p.read_bytes()
    print('##', p.relative_to(D.parent).as_posix(), hashlib.sha256(b).hexdigest())
    return b.decode('utf-8', 'replace').splitlines()


t = lines(D / 'wave1/code/cl308_common.py')
for i, x in enumerate(t):
    if x.startswith('def write_json_new') or x.startswith('def write_new'):
        for j in range(i, min(i + 14, len(t))):
            if j > i and t[j].startswith('def '):
                break
            print('%4d %s' % (j + 1, t[j]))
t = lines(D / 'wave1/code/cl308_consumer.py')
inside = False
for i, x in enumerate(t, 1):
    if x.startswith('def '):
        inside = x.startswith('def accept')
    if inside or re.search(r'open\(|listdir|glob|gates', x):
        print('%4d %s' % (i, x[:230]))
for p in sorted(R.rglob('*.py')):
    hits = [(i, x) for i, x in enumerate(p.read_text(encoding='utf-8').splitlines(), 1)
            if re.search(r'gates_dir|listdir|scandir|glob\(|os\.walk', x)]
    if hits:
        lines(p)
        for i, x in hits:
            print('%4d %s' % (i, x.strip()[:230]))
print('## s62 archive script')
print((W / 'ssh/s62_w2_archive.sh').read_text(encoding='utf-8'))
raw = (W / 'records/ARCHIVE_WAVE1.json').read_text(encoding='utf-8')
print('## ARCHIVE_WAVE1.json', hashlib.sha256(raw.encode('utf-8')).hexdigest())
print('keys', sorted(json.loads(raw)))
for m in re.finditer(r'ACCEPT_20261006', raw):
    print('  ', raw[max(0, m.start() - 200):m.end() + 200].replace('\n', ' '))
