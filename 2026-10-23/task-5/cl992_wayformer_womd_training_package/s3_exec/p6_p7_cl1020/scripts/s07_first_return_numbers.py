"""Estimates and gaps quoted in the first return under CL1058, each from a saved console."""
import datetime as dt, json, re
from pathlib import Path
R = Path(__file__).resolve().parents[1] / 'records'
T = lambda s: dt.datetime.fromisoformat(s)
t = (R / 'READ_CKPT_TIMES_S07_END.txt').read_text(encoding='utf-8')
at = {(m[2], int(m[1])): int(m[0]) for m in re.findall(r'^(\d{10}) .*?epoch=(\d+)-(\w+)\.ckpt', t, re.M)}
eight = 'bf41ce3af9768476e'
pace = (at[eight, 78] - at[eight, 1]) / 77
end = dt.datetime.fromtimestamp(at[eight, 78] + 72 * pace, dt.timezone(dt.timedelta(hours=8)))
print('seed 08: %.0f s per epoch over epochs 2 to 78; epoch 150 at about %s' % (pace, end.isoformat(timespec='minutes')))
ev = [json.loads(x) for x in (R / 'READ_LATER_S06_AFTER_REBOOT.txt').read_text(encoding='utf-8').splitlines() if x.startswith('{"')]
s = {(e['kind'], e.get('n')): e['time'] for e in ev if 'n' in e}
led = T(s['segment_end', 0]) - T(s['segment_start', 0]) if ('segment_start', 0) in s else None
print('seed 06 ledger wall time', led)
f = (R / 'FETCH_CHAIN_LOG_console.txt').read_text(encoding='utf-8')
for n in (4, 5, 6):
    m = re.search(r'"kind": "segment_end", "n": %d,.*?"time": "([^"]+)", "wall_seconds": ([\d.]+)' % n, f)
    print('segment', n, 'ended', m.group(1), 'wall', m.group(2), 's') if m else print('segment', n, 'end not in the log')
late = (at[eight, 78] - at[eight, 75]) / 3
print('seed 08: %.0f s per epoch over epochs 76 to 78; epoch 150 at about %s' % (late, dt.datetime.fromtimestamp(at[eight, 78] + 72 * late, dt.timezone(dt.timedelta(hours=8))).isoformat(timespec='minutes')))
gates = (T(s['segment_end', 1]) - T(s['segment_start', 1])).total_seconds()
n1, n2 = s06 = 2796.0, 3151.8
print('from the ledger on, one seed needs %.1f h of card time (gates %.0f s, 8 sets of %.0f s, 2 of %.0f s)' % ((gates + 8 * n1 + 2 * n2) / 3600, gates, n1, n2))
