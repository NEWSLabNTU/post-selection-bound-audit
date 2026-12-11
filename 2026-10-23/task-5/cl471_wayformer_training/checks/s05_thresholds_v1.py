"""CL471 supplement 05: derive the watcher's two disk lines from recorded readings, then write remote/watch_launch_v4.sh from its template.
Every number is read from a record file; the watcher is created exclusively."""
import datetime
import json
import math
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
T5 = H.parent
GB, GIB = 10 ** 9, 1 << 30


def ts(s):
    return datetime.datetime.fromisoformat(s)


def from_ssh_log(d, pattern):
    meta = json.loads((d / 'meta.json').read_text(encoding='utf-8'))
    found = re.findall(pattern, (d / 'stdout.txt').read_text(encoding='utf-8', errors='replace'), re.M)
    assert len(found) == 1, (d, found)
    return ts(meta['start']), int(found[0]), str(d.relative_to(T5))


df_row = r'^/dev/\S+\s+\d+\s+\d+\s+(\d+)\s+\d+% /home\s*$'
readings = [from_ssh_log(T5 / 'cl464_a100_pilot/remote/ssh142_log/0022_10.2.15.142', df_row),
            from_ssh_log(H / 'remote/ssh142_log/0002_10.2.15.142', df_row)]
for rel, pattern in (('records/home_space_142_v1.txt', r'^reading\d (\S+) avail=(\d+)'),
                     ('records/s04_home_142_v1.txt', r'^(\S+) home_avail=(\d+)')):
    for t, v in re.findall(pattern, (H / rel).read_text(encoding='utf-8'), re.M):
        readings.append((ts(t), int(v), rel))
readings.append(from_ssh_log(H / 'remote/ssh142_log/0043_10.2.15.142', r'^(\d{11,13})\s*$'))
sizes = (H / 'records/s05_sizes_142_v1.txt').read_text(encoding='utf-8')
readings.append((ts(re.search(r'^NOW (\S+)', sizes, re.M).group(1)), int(re.search(r'^AVAIL /home (\d+)', sizes, re.M).group(1)),
                 'records/s05_sizes_142_v1.txt'))
readings.sort()
print('/home readings')
worst = 0.0
for i, (t, v, src) in enumerate(readings):
    line = '  %s %d %s' % (t.isoformat(), v, src)
    if i:
        hours = (t - readings[i - 1][0]).total_seconds() / 3600
        if hours >= 10 / 60.0:  # shorter gaps say nothing about a sustained rate
            rate = (readings[i - 1][1] - v) / hours
            worst = max(worst, rate)
            line += '  decline %.1f GB/h over %.2f h' % (rate / GB, hours)
    print(line)
print('fastest decline between consecutive readings %.3f GB/h (an average over that gap; a shorter burst can be faster)' % (worst / GB))

bytes_g, rows_g = map(int, re.search(r'^MANIFEST_G0001 (\d+) (\d+)', sizes, re.M).groups())
manifest = math.ceil(bytes_g / rows_g * 705832)
used = int(re.search(r'^OUR_HOME (\d+)', sizes, re.M).group(1))
need = manifest + GIB  # 1 GiB is an allowance for logs, configs and state; it is far above what the whole directory holds now
response_h = 1.0       # 10 min poll + about 40 min from a report (audit, 18:05) to the dispatch that answered it (supplement 04, 18:45), rounded up
home_line = math.ceil((need + worst * response_h) / GB) * GB
print('manifest estimate %d; allowance %d; our directory now %d; need %d; response %.1f h; HOME_LINE %d' % (manifest, GIB, used, need, response_h, home_line))

cfg = json.loads((H / 'ref241/configs/formal-s20261007-v1.json').read_text(encoding='utf-8'))
floor = 150000000000
make_config = (H / 'remote/make_config.py').read_text(encoding='utf-8')
assert "'local_budget': {'quota_bytes': 40 * GIB, 'free_floor_bytes': 150000000000}" in make_config
base = floor + 3 * 40 * GIB
raw = max(int(x) for x in re.findall(r'^RAWDIR (\d+)', sizes, re.M))
lzf = max(int(x) for x in re.findall(r'^LZFDIR (\d+)', sizes, re.M))
per = math.ceil((raw + lzf) / GB) * GB
now_tmp3 = int(re.search(r'^AVAIL /tmp3 (\d+)', sizes, re.M).group(1))
print('TMP3_BASE %d (floor %d + 3 x 40 GiB); largest raw dir %d; largest lzf dir %d; TMP3_PER_BATCH %d' % (base, floor, raw, lzf, per))
print('line with 8 batches left %d; with 0 left %d; free now %d' % (base + 8 * per, base, now_tmp3))
print('HOME now %d = %.2f x the line' % (readings[-1][1], readings[-1][1] / home_line))

text = (H / 'checks/watch_launch_v4.template.sh').read_bytes().decode('utf-8')
for key, value in (('@HOME_LINE@', home_line), ('@TMP3_BASE@', base), ('@TMP3_PER_BATCH@', per)):
    assert text.count(key) == 1, key
    text = text.replace(key, str(value))
assert '\r' not in text
with open(H / 'remote/watch_launch_v4.sh', 'x', encoding='utf-8', newline='\n') as f:
    f.write(text)
print('watch_launch_v4.sh written')
