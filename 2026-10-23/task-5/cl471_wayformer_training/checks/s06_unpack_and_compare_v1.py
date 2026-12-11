"""CL471 supplement 06: unpack the rerun's raw outputs into a new local directory; compare it case by case with supplement 05's run;
compare the live snapshots before and after, listing every difference."""
import base64
import hashlib
import io
import pathlib
import re
import tarfile

H = pathlib.Path(__file__).resolve().parent.parent
text = (H / 'records/s06_collect_142_v1.txt').read_text(encoding='utf-8', errors='replace')
data = base64.b64decode(re.search(r'@@RAW\s+(.*?)@@END', text, re.S).group(1))
assert hashlib.sha256(data).hexdigest() == re.search(r'^SHA ([0-9a-f]{64})', text, re.M).group(1)
out = H / 'raw/rehearsal_s06_20261122T193953'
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
print('driver.log', hashlib.sha256((files / 'driver.log').read_bytes()).hexdigest())
print('added_case.log', hashlib.sha256((files / 'added_case.log').read_bytes()).hexdigest())


def cases(path):
    rows = []
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith(('CASE ', '  B ', '  C ')):
            line = re.sub(r'rehearsal_s0[56]_\d{8}T\d{6}', 'REHEARSAL', line)
            line = re.sub(r'PRECONDITIONS_OK [0-9a-f]+', 'PRECONDITIONS_OK <config sha>', line)  # configs embed the rehearsal path
            line = re.sub(r'sha [0-9a-f]{8,64}', 'sha <sha>', line)  # so do the manifests' neighbours
            rows.append(line)
    return rows


a, b = cases(H / 'raw/rehearsal_s05_20261122T190841/files/driver.log'), cases(files / 'driver.log')
diff = [(i, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
print('against supplement 05: %d lines vs %d; case lines %d; differing after normalizing path and SHA: %d'
      % (len(a), len(b), sum(l.startswith('CASE ') for l in b), len(diff)))
for i, x, y in diff:
    print('  s05', x[:230])
    print('  s06', y[:230])


def snap(name):
    lines = (H / 'records' / name).read_text(encoding='utf-8', errors='replace').splitlines()
    return lines[lines.index('SNAPSHOT') + 1:lines.index('END_SNAPSHOT')]


a, b = snap('s06_live_before_v1.txt'), snap('s06_live_after_v1.txt')
gone, new = sorted(set(a) - set(b)), sorted(set(b) - set(a))
print('live snapshot: %d lines before, %d after, %d only before, %d only after' % (len(a), len(b), len(gone), len(new)))
for line in gone:
    print('  before', line)
for line in new:
    print('  after ', line)
