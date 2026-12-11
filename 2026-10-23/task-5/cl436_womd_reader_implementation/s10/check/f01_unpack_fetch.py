"""CL436 supplement 10: unpack the fetched raw outputs from the ssh log of r08_fetch.sh into a new directory.

usage: f01_unpack_fetch.py LOG_NUMBER     e.g. 1630
Verifies every file against the digest computed on 241, and the deployed test scripts against the fixed list.
Creates s10/records/r32/ exclusively; never overwrites.
"""
import base64
import gzip
import hashlib
import io
import pathlib
import re
import sys
import tarfile

S = pathlib.Path(__file__).resolve().parent.parent
LOG = S.parents[1] / 'cl131_post_seed2_tools/phase_b/ssh_log' / ('%04d_10.4.42.241' % int(sys.argv[1]))
OUT = S / 'records' / 'r32'
text = (LOG / 'stdout.txt').read_bytes().decode('utf-8', 'replace').replace('\r\n', '\n')


def section(name):
    m = re.search(r'== %s_BEGIN\n(.*?)\n?== %s_END' % (name, name), text, re.S)
    if not m:
        print('STOP: section absent', name)
        sys.exit(1)
    return m.group(1).strip()


def pairs(block):
    return {m.group(2): m.group(1) for m in re.finditer(r'^([0-9a-f]{64}) [ *](.+)$', block, re.M)}


want = pairs(section('FILE_SHA'))
with tarfile.open(fileobj=io.BytesIO(gzip.decompress(base64.b64decode(section('B64'))))) as t:
    got = {m.name: t.extractfile(m).read() for m in t.getmembers() if m.isfile()}
bad = sorted(k for k in set(want) | set(got) if k not in want or k not in got or hashlib.sha256(got[k]).hexdigest() != want[k])
print('fetched files compared', len(want), '| different', len(bad), bad)
after = pairs(section('SCRIPTS_AFTER'))
fixed_bytes = (S / 'tests' / 'TESTS.sha256').read_bytes()
fixed = dict(pairs(fixed_bytes.decode('utf-8')), **{'TESTS.sha256': hashlib.sha256(fixed_bytes).hexdigest()})
bad2 = sorted(k for k in set(after) | set(fixed) if after.get(k) != fixed.get(k))
print('test scripts on 241 after the runs, compared', len(fixed), '| different', len(bad2), bad2)
for k in sorted(after):
    print('  ', after[k], k)
if bad or bad2:
    sys.exit(1)
OUT.mkdir()
for rel in sorted(got):
    p = OUT / rel
    if OUT.resolve() not in p.resolve().parents:
        print('STOP: path', rel)
        sys.exit(1)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(str(p), 'xb') as f:
        f.write(got[rel])
    print(want[rel], 's10/records/r32/' + rel)
