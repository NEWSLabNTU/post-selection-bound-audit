"""Numbers of CL1162 section 3 from the stored readings: what seed 07's chain still writes at the sizes of seed 06's sets of the same name, the free space at its end,
who wrote since the reading of 2026-12-13 19:46:55, and what seed 08 would write.  Bytes are allocated bytes; GB = 1e9."""
import datetime as dt, json, re
from pathlib import Path
D = Path(__file__).resolve().parents[1]
t = (D / 'records/READ_EVO_SPACE_CL1162_241.txt').read_text(encoding='utf-8')
old = (D / 'records/READ_AFTER_CL1095_241.txt').read_text(encoding='utf-8')
assert 'READ_OK' in t and 'RC 0' in t and 'READ_OK' in old
gb = lambda x: '%.2f GB' % (x / 1e9)
sets = {m[0]: (m[1], json.loads(m[2])) for m in re.findall(r'^SET (\S+) (SEAL|OPEN) (\{.*\})$', t, re.M)}
parts = {m[0]: json.loads(m[1]) for m in re.findall(r'^PART (\S+) (\{.*\})$', t, re.M)}
free = [int(x) for x in re.findall(r'^FREE (\d+) ', t, re.M)]
chain = re.search(r'^CHAIN07 (.*)$', t, re.M).group(1).split()
assert len(chain) == 11 and len(free) == 3
six = {n[4:]: v[1]['alloc'] for n, v in sets.items() if n.startswith('s06_')}
assert len(six) == 13 and all(v[0] == 'SEAL' for n, v in sets.items() if n.startswith('s06_'))
left = 0
for n in chain:
    state, row = sets.get(n, ('ABSENT', dict(alloc=0)))
    rest = 0 if state == 'SEAL' else six[n[4:]] - row['alloc']
    left += rest
    print('%-14s %-6s written %-9s seed 06 %-9s still to write %s' % (n, state, gb(row['alloc']), gb(six[n[4:]]), gb(rest)))
done = [n for n in chain if sets.get(n, ('',))[0] == 'SEAL']
print('sealed %d of %d; not sealed yet %d (one of them in writing)' % (len(done), len(chain), len(chain) - len(done)))
end = free[0] - left
print('still to write by the seed 07 chain: %d bytes = %s' % (left, gb(left)))
print('free now %d bytes = %s; free when the seed 07 chain ends, if nobody else writes: %s' % (free[0], gb(free[0]), gb(end)))
print('end value under 85 GB: %s' % (end < 85e9))
before = int(re.search(r'^DISK_FREE (\d+)$', old, re.M).group(1))
new = {k: v['new'] for k, v in parts.items() if v['new']}
drop = before - free[0]
own = new['womd_eval/wf_p7_cl1020']
print('free at 2026-12-13 19:46:55 %s; drop until now %s' % (gb(before), gb(drop)))
for k, v in sorted(new.items(), key=lambda x: -x[1]): print('written since then by our account in %s: %s' % (k, gb(v)))
print('drop not explained by the seed 07 chain: %s; under 20 GB: %s' % (gb(drop - own), drop - own < 20e9))
print('drop not explained by our account at all: %.1f MB' % ((drop - sum(new.values())) / 1e6))
whole = sum(six.values())
print('one whole seed (13 sets of seed 06): %s; seed 08 on /mnt/evo after seed 07 would leave %s' % (gb(whole), gb(end - whole)))
for s in ('06', '07'): print('seed %s sets now: %s' % (s, gb(sum(v[1]['alloc'] for n, v in sets.items() if n.startswith('s' + s)))))
print('folder wf_p7_cl1020 %s; our parts measured together %s' % (gb(parts['womd_eval/wf_p7_cl1020']['alloc']), gb(sum(v['alloc'] for v in parts.values()))))
used = int(re.search(r'^/dev/\S+\s+\d+\s+(\d+)', t, re.M).group(1))
print('used on /mnt/evo %s; not measured (other users, womd_eval/raw, protected names): %s' % (gb(used), gb(used - sum(v['alloc'] for v in parts.values()))))
print('protected names not entered below wf_p7_cl1020: %d' % parts['womd_eval/wf_p7_cl1020']['protected'])
ends = {int(n): dt.datetime.fromisoformat(x) for n, x in re.findall(r'"kind": "segment_end", "n": (\d+),.*?"time": "([^"]+)"', t.split('EXIT waiter_s07_later')[0])}
print('seed 07 segments ended: ' + ', '.join('%s %s' % (chain[n], e.strftime('%H:%M')) for n, e in sorted(ends.items())))
took = [2729.5, 3303.4, 2908.6]
assert all('"wall_seconds": %s' % x in t for x in took)
began = dt.datetime.fromisoformat(re.search(r'"kind": "segment_start", "n": 6,.*?"time": "([^"]+)"', t).group(1))
print('five segments from %s at the shortest and longest N1 or N1b time of seed 07 so far: %s to %s' % (began.strftime('%H:%M'), *[(began + dt.timedelta(seconds=5 * x)).strftime('%m-%d %H:%M') for x in (min(took), max(took))]))
