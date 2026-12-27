"""Card hours on 118 GPU1 from measured development runs.  Prints one line per item; nothing is typed in that is not a measured time or a count."""
from datetime import datetime
h = lambda a, b: (datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds() / 3600
M = {'formal 06 (card alone)': h('2026-12-12T16:19:23', '2026-12-12T18:29:10'), 'formal 07 (shared card)': h('2026-12-22T22:29:08', '2026-12-23T01:59:48'),
     'certificate 06 (card alone)': h('2026-12-12T18:29:10', '2026-12-13T04:54:00'), 'certificate 07 (shared card)': h('2026-12-23T01:59:48', '2026-12-24T01:12:46'),
     'cause 07': h('2026-12-24T07:23:32', '2026-12-24T12:25:45'), 'cause 06': h('2026-12-24T07:23:32', '2026-12-24T14:47:51'), 'checks 07, start of checks to start of production': h('2026-12-22T20:38:15', '2026-12-22T22:29:08')}
for k, v in M.items():
    print('measured %s: %.2f h' % (k, v))
DEV, HELD = 2563170, 4975485
r = HELD / DEV
v = list(M.values())
dev = [v[6] + v[0] + v[2] + v[4], v[6] + v[1] + v[3] + v[5]]
print('08 development on GPU1: checks %.1f h, formal %.1f to %.1f h, certificate %.1f to %.1f h, cause %.1f to %.1f h, together %.1f to %.1f h' % (v[6], v[0], v[1], v[2], v[3], v[4], v[5], dev[0], dev[1]))
f, c = [3 * r * x for x in v[:2]], [3 * r * x for x in v[2:4]]
k = [3 * r * x for x in v[4:6]]
print('held-out, three seeds: formal %.1f to %.1f h, certificate %.1f to %.1f h, cause %.1f to %.1f h' % (*f, *c, *k))
print('08 development to the end of the held-out certificates, GPU1 only: %.0f to %.0f h, %.1f to %.1f days' % (dev[0] + f[0] + c[0], dev[1] + f[1] + c[1], (dev[0] + f[0] + c[0]) / 24, (dev[1] + f[1] + c[1]) / 24))
n = 2 * 4817
print('certificate for the native input and the chosen action only: at most %d actions per seed, %.0f to %.0f s of forward time, three seeds %.0f to %.0f min' % (n, n * v[2] * 3600 / DEV, n * v[3] * 3600 / DEV, 3 * n * v[2] * 60 / DEV, 3 * n * v[3] * 60 / DEV))
print('rigorous enclosures at the join: %.0f min per ledger with 16 processes, six ledgers %.0f min' % (HELD * 2.108e-3 / 16 / 60, 6 * HELD * 2.108e-3 / 16 / 60))
print('copying to 241 at 19 MB/s: six development ledgers 274 GB %.1f h, six held-out ledgers 533 GB %.1f h' % (274e3 / 19 / 3600, 533e3 / 19 / 3600))
