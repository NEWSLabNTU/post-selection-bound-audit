# Label-free: entries whose object appears in another replaceable window of the same recording in the OTHER role
# (cross-role persistence), and in either role; weights as recompute_neff.py.
import csv, json, sys
from collections import defaultdict, Counter
ids_path, ev_path = sys.argv[1], sys.argv[2]
ev = list(csv.DictReader(open(ev_path, encoding='utf-8')))
rec_wins = Counter(r['recording_id'] for r in ev)
day_recs = defaultdict(set)
for r in ev: day_recs[r['vehicle_day']].add(r['recording_id'])
share = {r['window_id']: 1.0 / (len(day_recs[r['vehicle_day']]) * rec_wins[r['recording_id']]) for r in ev}
repl = {r['window_id']: int(r['replaceable']) for r in ev}
wins = [w for w in json.load(open(ids_path, encoding='utf-8'))['windows'] if repl.get(w['window_id'])]
where = defaultdict(lambda: {'s': set(), 'c': set()})   # (rec, obj) -> windows by role
for w in wins:
    for o in w['slot_ids']: where[(w['recording_id'], o)]['s'].add(w['window_id'])
    for i in w['cand_ids']: where[(w['recording_id'], i)]['c'].add(w['window_id'])
both_roles_ids = sum(1 for v in where.values() if v['s'] and v['c'])
for role, other in (('s', 'c'), ('c', 's')):
    n = cov_same = cov_cross = cov_any = 0; sw = sw_cross = sw_any = 0.0
    for w in wins:
        objs = w['slot_ids'] if role == 's' else w['cand_ids']
        wt = share[w['window_id']] / (14 if role == 's' else len(w['cand_ids']))
        for o in objs:
            d = where[(w['recording_id'], o)]
            same = bool(d[role] - {w['window_id']}); cross = bool(d[other] - {w['window_id']})
            n += 1; sw += wt
            cov_same += same; cov_cross += cross; cov_any += (same or cross)
            sw_cross += wt * cross; sw_any += wt * (same or cross)
    print(f"{'slot' if role=='s' else 'cand'}: entries {n}; covered same-role {cov_same} ({cov_same/n:.4%}); "
          f"other-role in another window {cov_cross} ({cov_cross/n:.4%}, weighted {sw_cross/sw:.4%}); "
          f"either {cov_any} ({cov_any/n:.4%}, weighted {sw_any/sw:.4%})")
print('identities (recording, object) seen in both roles across replaceable windows:', both_roles_ids)
