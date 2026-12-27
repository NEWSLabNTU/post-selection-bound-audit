"""The small receipts of the 08 checks, from the hex block of a record, each checked against the digest that 118 printed.  usage: unpack_receipts.py RECORD OUT_DIR (new)"""
import hashlib
import io
import re
import sys
import tarfile
from pathlib import Path
text = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace').replace('\r', '')
out = Path(sys.argv[2])
want = {m.group(2): m.group(1) for m in re.finditer(r'(?m)^SUM ([0-9a-f]{64})  (\S+)$', text)}
data = bytes.fromhex(''.join(text.split('TAR_BEGIN\n')[1].split('TAR_END')[0].split()))
out.mkdir()
got = {}
with tarfile.open(fileobj=io.BytesIO(data)) as t:
    for m in t.getmembers():
        assert m.isfile() and m.name in want, m.name
        b = t.extractfile(m).read()
        assert hashlib.sha256(b).hexdigest() == want[m.name], m.name
        name = m.name.split('/')[0].replace('_s08', '') + '_RESULT.json' if m.name.endswith('/RESULT.json') else ('SINGLE_RUN_CAUSE_' if 'k7' in m.name else '') + m.name.split('/')[-1]
        with open(out / name, 'xb') as f:
            f.write(b)
        got[m.name] = name
assert set(got) == set(want) and len(set(got.values())) == len(got)
(out / 'SUMS.txt').write_bytes(''.join('%s  %s  <- %s\n' % (want[k], v, k) for k, v in sorted(got.items(), key=lambda x: x[1])).encode())
print('SAME', len(got))
