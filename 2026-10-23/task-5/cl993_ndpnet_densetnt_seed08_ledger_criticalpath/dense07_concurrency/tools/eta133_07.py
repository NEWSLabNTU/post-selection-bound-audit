"""Rate and end estimate of the DenseTNT 20261007 ledger on 133, from saved read133 records only (no server access).

Usage: python -B eta133_07.py <first record> <latest record>
Points: the first record's 20261007 snapshot and the latest record's boundary (or snapshot when no boundary).
Total rows: readings.total_rows() (bound windows file, sha checked; the same file 06 used).
Rate = rows between the two points / seconds between them (both 133 clock). Estimates assume the rate holds.
Also prints the card's compute apps and the pmon process lines of the latest record.
"""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import readings as rd  # noqa: E402

SEED = '20261007'
a, b = rd.load(sys.argv[1]), rd.load(sys.argv[2])


def point(j, prefer):
    led = j['ledgers'][SEED]
    for k in prefer:
        p = led.get(k)
        if p and p.get('rows') is not None:
            t = p.get('seen') or p.get('time')
            return k, rd.ts(t), int(p['rows']), int(p['windows'])
    raise SystemExit(f'no point in {prefer}')


ka, ta, ra, wa = point(a, ['snapshot'])
kb, tb, rb, wb = point(b, ['boundary', 'snapshot'])
total = rd.total_rows()
secs = (tb - ta).total_seconds()
rate = (rb - ra) / secs
left = total - rb
end = tb + datetime.timedelta(seconds=left / rate)
print(f'first  {ka} {ta.isoformat(timespec="seconds")} windows {wa} rows {ra:,}')
print(f'latest {kb} {tb.isoformat(timespec="seconds")} windows {wb} rows {rb:,}')
print(f'total rows {total:,}; done {rb / total:.2%}; left {left:,}')
print(f'rate {rate:.2f} rows/s over {secs / 60:.1f} min')
print(f'end estimate {end.isoformat(timespec="minutes")} ({left / rate / 3600:.1f} h from the latest point)')
led = b['ledgers'][SEED]
print('writer', led.get('writer_pid'), 'supervisor_live', led.get('supervisor_live'), 'cpu cores', round(led['cpu']['cores'], 3))
print('card', rd.gpu_state(b))
print('pmon:')
for x in b['pmon']['stdout'].splitlines():
    print('  ', x.rstrip())
print('lock_waits', b.get('lock_waits'))
