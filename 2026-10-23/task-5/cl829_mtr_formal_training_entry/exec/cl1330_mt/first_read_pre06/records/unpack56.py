"""Unpacks what c01_fetch.sh printed into records/site/final, new files only, each against the digest 241 printed. Usage: unpack56.py <saved output> <new folder>"""
import base64
import io
import sys
import tarfile
from hashlib import sha256
from pathlib import Path

t = Path(sys.argv[1]).read_text('utf-8', 'replace').replace('\r', '')
part = lambda a, b: t.split('=== %s\n' % a, 1)[1].split('=== %s' % b, 1)[0]
sums = dict(reversed(x.replace('*', ' ').split(None, 1)) for x in part('SUMS', 'APART').splitlines() if x.strip())
out, bad = Path(sys.argv[2]), 0
out.mkdir()
with tarfile.open(fileobj=io.BytesIO(base64.b64decode(part('PACK', 'END')))) as z:
    names = z.getnames()
    for n in names:
        b = z.extractfile(n).read()
        p = out / n.replace('run/', '').replace('/', '__')
        with open(p, 'xb') as f:
            f.write(b)
        ok = sha256(b).hexdigest() == sums.get(n)
        bad += not ok
        print('ok ' if ok else 'BAD', p.name, len(b))
bad += set(names) != set(sums)
with open(out / 'APART.txt', 'x', encoding='utf-8', newline='\n') as f:
    f.write(part('APART', 'PACK'))
print('files', len(names), 'of', len(sums), '| faults', bad)
sys.exit(1 if bad else 0)
