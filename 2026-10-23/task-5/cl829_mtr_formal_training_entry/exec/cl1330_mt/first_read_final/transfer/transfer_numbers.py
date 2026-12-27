"""The numbers of the transfer that the delivery names, from the eight receipts and the two logs (unpack_dress.py). Usage: transfer_numbers.py <folder>"""
import json, re, sys
from pathlib import Path
O = Path(sys.argv[1])
got = [json.loads(p.read_text('utf-8')) for p in sorted(O.glob('ACCEPTED_0*.json'))]
for x in got:
    print('%s accepted %s windows %d files %d bytes %d checked against the ledger %d | without a digest on record %s | wrong %s and %d | %.1f GB read at %.0f MB/s' % (x['name'], x['accepted'], x['windows'], x['files'], x['bytes'], x['checked_against_the_ledger'],
          json.dumps(x['without_a_digest_on_record'])[:160], json.dumps(x['wrong'])[:120], x['wrong_extra'], x['bytes'] / 1e9, x['read_MB_per_s']))
rate = [x['read_MB_per_s'] for x in got]
print('ledgers %d all accepted %s windows each %s files %d bytes %d = %.1f GB' % (len(got), all(x['accepted'] for x in got), sorted({x['windows'] for x in got}), sum(x['files'] for x in got), sum(x['bytes'] for x in got), sum(x['bytes'] for x in got) / 1e9))
print('reading back on 241: %.0f to %.0f MB/s, all together %.0f MB/s, %.0f s' % (min(rate), max(rate), sum(x['bytes'] for x in got) / 1e6 / sum(x['read_seconds'] for x in got), sum(x['read_seconds'] for x in got)))
log = (O / 'receive_r4.log').read_text('utf-8').splitlines()
print('log r4 from', log[0][:19], 'to', log[-1][:19], '| last line', log[-1][:120])
came = [float(m[1]) for m in (re.search(r'came MB/s (\d+)', x) for x in log) if m]
print('pieces in this log %d, MB/s from %.0f to %.0f' % (len(came), min(came), max(came)))
b = [x for x in (O / 'govern_r3.log').read_text('utf-8').splitlines() if 'since the last line' in x]
print('brake lines', len(b), 'at the floor', sum('-> 3.0' in x for x in b))
