"""CL471 supplement 05: unpack the rehearsal's raw outputs into a new local directory, and compare the live snapshots before and after."""
import base64
import hashlib
import io
import pathlib
import re
import tarfile

H = pathlib.Path(__file__).resolve().parent.parent
text = (H / 'records/s05_collect_142_v1.txt').read_text(encoding='utf-8', errors='replace')
data = base64.b64decode(re.search(r'@@RAW\s+(.*?)@@END', text, re.S).group(1))
assert hashlib.sha256(data).hexdigest() == re.search(r'^SHA ([0-9a-f]{64})', text, re.M).group(1)
out = H / 'raw/rehearsal_s05_20261122T190841'
out.mkdir()
with open(out / 'raw_outputs.tgz', 'xb') as f:
    f.write(data)
files = out / 'files'
files.mkdir()
n = 0
with tarfile.open(fileobj=io.BytesIO(data)) as tar:
    for m in tar.getmembers():
        p = pathlib.PurePosixPath(m.name)
        assert m.isfile() and not p.is_absolute() and '..' not in p.parts and ':' not in m.name, m.name
        t = files.joinpath(*p.parts)
        t.parent.mkdir(parents=True, exist_ok=True)
        with open(t, 'xb') as f:
            f.write(tar.extractfile(m).read())
        n += 1
print('unpacked', n, 'files; tgz', hashlib.sha256(data).hexdigest())


def snap(name):
    lines = (H / 'records' / name).read_text(encoding='utf-8', errors='replace').splitlines()
    return lines[lines.index('SNAPSHOT') + 1:lines.index('END_SNAPSHOT')]


a, b = snap('s05_live_before_v1.txt'), snap('s05_live_after_v1.txt')
gone, new = sorted(set(a) - set(b)), sorted(set(b) - set(a))
print('live snapshot: %d lines before, %d after, %d only before, %d only after' % (len(a), len(b), len(gone), len(new)))
for line in gone:
    print('  before', line)
for line in new:
    print('  after ', line)
for n in ('make_frozen.py', 'make_config.py'):
    d = (files / ('substitutions_' + n + '.diff')).read_text(encoding='utf-8').splitlines()
    print('substituted lines in rehearsal %s: %d' % (n, sum(1 for l in d if l.startswith('>'))))
    for l in d:
        if l.startswith('>'):
            print('   ', l.strip()[:220])
