"""CL471 supplement 06: unpack the candidates' raw outputs, compare the live snapshots, and compute /home's trend from recorded readings."""
import base64
import datetime
import hashlib
import io
import pathlib
import re
import tarfile

H = pathlib.Path(__file__).resolve().parent.parent
rec = H / 'records'


def text(name):
    return (rec / name).read_text(encoding='utf-8', errors='replace')


collect = text('s06_collect_candidates_v2.txt')
data = base64.b64decode(re.search(r'@@RAW\s+(.*?)@@END', collect, re.S).group(1))
assert hashlib.sha256(data).hexdigest() == re.search(r'^SHA ([0-9a-f]{64})', collect, re.M).group(1)
out = H / 'raw/rehearsal_s06_candidates_20261122T201611'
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
for name in ('start.log', 'extra.log'):
    print(name, hashlib.sha256((files / name).read_bytes()).hexdigest())


def snap(name):
    lines = text(name).splitlines()
    return lines[lines.index('SNAPSHOT') + 1:lines.index('END_SNAPSHOT')]


a, b = snap('s06_candidates_live_before.txt'), snap('s06_candidates_live_after.txt')
gone, new = sorted(set(a) - set(b)), sorted(set(b) - set(a))
print('live snapshot: %d lines before, %d after, %d only before, %d only after' % (len(a), len(b), len(gone), len(new)))
for line in gone:
    print('  before', line)
for line in new:
    print('  after ', line)

ts = datetime.datetime.fromisoformat
facts = text('s06_facts_142_v1.txt')
home = [(ts(re.search(r'^CLOCK142 (\S+)', facts, re.M).group(1)), int(re.search(r'^/home +(\d+)', facts, re.M).group(1)))]
home.append((ts(re.search(r'^(2026-\S+)', collect, re.M).group(1)), int(re.search(r'^AVAIL /home (\d+)', collect, re.M).group(1))))
s05 = text('s05_sizes_142_v1.txt')
home.append((ts(re.search(r'^NOW (\S+)', s05, re.M).group(1)), int(re.search(r'^AVAIL /home (\d+)', s05, re.M).group(1))))
home.sort()
last_t, last_v = home[-1]
for t, v in home[:-1]:
    hours = (last_t - t).total_seconds() / 3600
    rate = (v - last_v) / hours
    line = 'HOME %s %d -> %s %d: %.1f GB/h over %.2f h' % (t.isoformat(), v, last_t.isoformat(), last_v, rate / 1e9, hours)
    if rate > 0:
        line += '; at that rate 82 GB at %s, empty at %s' % ((last_t + datetime.timedelta(hours=(last_v - 82e9) / rate)).strftime('%m-%d %H:%M'),
                                                           (last_t + datetime.timedelta(hours=last_v / rate)).strftime('%m-%d %H:%M'))
    print(line)
