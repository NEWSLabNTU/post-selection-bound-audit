"""CL999D walk: distinct (city, city_status) per vehicle_day in the DEV list (not the confirmation list).
Prints counts only: vehicle days and recordings per (city, city_status) pair, and whether any vehicle day has more
than one pair. usage: python -B dev_city_pairs.py DEV_LIST_CSV
"""
import collections
import csv
import sys

rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8-sig', newline='')))
print('rows', len(rows), 'split values', sorted(collections.Counter(r['split'] for r in rows).items()))
by_day = collections.defaultdict(set)
for r in rows:
    by_day[r['vehicle_day']].add((r['city'], r['city_status']))
print('vehicle days', len(by_day), 'days with more than one pair', sum(1 for v in by_day.values() if len(v) > 1))
pairs = collections.Counter(next(iter(v)) for v in by_day.values() if len(v) == 1)
recs = collections.Counter((r['city'], r['city_status']) for r in rows)
for p in sorted(set(pairs) | set(recs)):
    print('pair', p, 'vehicle days', pairs.get(p, 0), 'recordings', recs.get(p, 0))
