"""Numbers for the 2026-12-13 network-drop status note, all read from stored records. Usage: python -B numbers_after_drop.py <out (new)>"""
import re, sys
from datetime import datetime, timedelta
from pathlib import Path
CP = Path(__file__).resolve().parents[1]; T = lambda s: datetime.fromisoformat(s); out = []
p = lambda *a: out.append(' '.join(str(x) for x in a))
w = (CP / 'dense_n1zero118/watch/watch_long_02.log').read_text(encoding='utf-8'); rec = (CP / 'n0_entry/records/afterdrop_read118_01.txt').read_text(encoding='utf-8')
now = T(re.search(r'^NOW (\S+)$', rec, re.M).group(1)); free = int(re.search(r'^/ +(\d+)$', rec, re.M).group(1)) / 1e9
done = sorted(set(re.findall(r'\b(2026100[678]_s\d\d)\b', re.search(r'^2026\d+_s00 .*$', rec, re.M).group(0)))); chk = re.findall(r'SHARD_CHECK (\S+) rc=(\d+)', w)
for lab, txt in (('watch 01', (CP / 'dense_n1zero118/watch/watch_long_01.log').read_text(encoding='utf-8')), ('watch 02', w)):
    p(lab, 'READ_FAILED lines', len(re.findall('READ_FAILED', txt)), re.findall(r'(\S+) READ_FAILED', txt))
fail = re.findall(r'(\S+) READ_FAILED', w); ok = [T(x) for x in re.findall(r'^(2026\S+)$', w, re.M)]
p('118 last reading before the failures', max(x for x in ok if x < T(fail[0])).isoformat(), 'first after', min(x for x in ok if x > T(fail[-1])).isoformat())
p('118 readings between 18:24 and 19:30 that succeeded', len([x for x in ok if T('2026-12-13T18:24:00+08:00') < x < T('2026-12-13T19:30:00+08:00')]))
p('118 shards done', len(done), 'of 36;', 'done list', ' '.join(done)); rcs = {k: v for k, v in re.findall(r'SHARD_CHECK (2026\d+_s\d\d) rc=(\d+)', (CP / 'dense_n1zero118/watch/watch_long_01.log').read_text(encoding='utf-8') + w + rec)}
p('118 done shards whose check is rc=0', sum(rcs.get(k) == '0' for k in done), 'of', len(done))
ev = {(b, k): T(a) for a, b, k in re.findall(r'(\S+) (SHARD_START|SHARD_END) (2026\d+_s\d\d) ', rec)}
d = {k: ev['SHARD_END', k] - ev['SHARD_START', k] for k in done if ('SHARD_START', k) in ev and ('SHARD_END', k) in ev}; p('118 shard durations in the record', {k: str(v) for k, v in d.items()})
in_drop = [k for (b, k), t in ev.items() if b == 'SHARD_END' and T('2026-12-13T18:24:00+08:00') < t]; p('118 shards that ended after 18:24', sorted(in_drop))
for a, b in (('20261006_s07', '20261006_s08'), ('20261007_s07', '20261007_s08')): p('gap end to next start', a, b, ev['SHARD_START', b] - ev['SHARD_END', a])
lo, hi = min(d.values()), max(d.values()); st = [ev['SHARD_START', '20261006_s08'], ev['SHARD_START', '20261007_s08']]; left = 36 - len(done); p('118 shards left', left, 'running now 2, per card', left // 2)
e0, e1 = min(st) + left // 2 * lo, max(st) + left // 2 * hi; p('118 estimated end', e0.isoformat(), 'to', e1.isoformat())
pts = [(T(a), int(b) / 1e9) for a, b in re.findall(r'NOW (\S+)\n\s+FREE (\d+)', w)]; pts = [x for x in pts if x[0] >= T('2026-12-13T14:10:00+08:00') and x[0] < now] + [(now, free)]
x = [(a - pts[0][0]).total_seconds() / 3600 for a, _ in pts]; y = [b for _, b in pts]; mx, my = sum(x) / len(x), sum(y) / len(y); s = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
p('118 free now', round(free, 1), 'GB at', now.isoformat(), 'slope', round(s, 2), 'GB/h over', len(pts), 'readings since', pts[0][0].isoformat())
p('118 free under 45 GB at about', (now + timedelta(hours=(free - 45) / -s)).isoformat()); p('118 free at the estimated end', round(free + s * (e1 - now).total_seconds() / 3600, 1), 'GB; floor 30')
n = (CP / 'net_20261213/records/ndp08_243_01.txt').read_text(encoding='utf-8'); pr = re.findall(r'NDP_LEDGER_PROGRESS windows=(\d+) actions=(\d+)', n)[-1]
off = T(re.search(r'PC_START (\S+)', n).group(1)) - T(re.search(r'^NOW (\S+)$', n, re.M).group(1)); p('243 NDPNet 08 windows', pr[0], 'of 5858 actions', pr[1]); p('243 clock behind the PC by about', off)
p('243 last progress line age', T(re.search(r'^NOW (\S+)$', n, re.M).group(1)) - T(re.search(r'^(\S+ \S+) 239452 .*production\.log$', n, re.M).group(1).replace(' ', 'T') + '+08:00'))
Path(sys.argv[1]).open('x', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n'); print('\n'.join(out))
