# Reviewer's independent recomputation of the label-free effective-sample ratios (supplement 04 r2 item 3) from
# the fetched object-ID table and eval_windows.csv.  Weights follow core.Dev / TrainTable: window share
# 1 / (recordings of the day x evaluation windows of the recording), split equally over the window's entries
# (slot: /14, candidate: /L_w, action: /(14 L_w)).  Identity = (recording, object) per role, any two windows.
import csv, json, sys, math
from collections import defaultdict, Counter
ids_path, ev_path = sys.argv[1], sys.argv[2]
ev = list(csv.DictReader(open(ev_path, encoding='utf-8')))
rec_wins = Counter(r['recording_id'] for r in ev)
day_recs = defaultdict(set)
for r in ev:
    day_recs[r['vehicle_day']].add(r['recording_id'])
share = {r['window_id']: 1.0 / (len(day_recs[r['vehicle_day']]) * rec_wins[r['recording_id']]) for r in ev}
repl = {r['window_id']: int(r['replaceable']) for r in ev}
rec_of = {r['window_id']: r['recording_id'] for r in ev}
tab = json.load(open(ids_path, encoding='utf-8'))
wins = [w for w in tab['windows'] if repl.get(w['window_id'])]
print('replaceable windows in ID table:', len(wins), ' eval rows:', len(ev))
out = {}
for level in ('slot', 'cand', 'action'):
    N = 0; sw = sw2 = 0.0; idw = defaultdict(float); idn = Counter(); idrec = {}
    for w in wins:
        wid = w['window_id']; r = rec_of[wid]; s = share[wid]
        S, Cc = list(w['slot_ids']), list(w['cand_ids'])
        if level == 'slot':
            items = [((r, 's', o), s / 14) for o in S]
        elif level == 'cand':
            items = [((r, 'c', i), s / len(Cc)) for i in Cc]
        else:
            wt = s / (14 * len(Cc)); items = [((r, 'a', o, i), wt) for o in S for i in Cc]
        for key, wt in items:
            N += 1; sw += wt; sw2 += wt * wt; idw[key] += wt; idn[key] += 1; idrec[key] = r
    sid = math.fsum(v * v for v in idw.values())
    ncorr, nind = sw * sw / sid, sw * sw / sw2
    cid = sum(c * c for c in idn.values())
    out[level] = {'entries': N, 'identities': len(idw), 'covered_entries_any_two': sum(c for c in idn.values() if c >= 2),
                  'ratio_weighted': ncorr / nind, 'ratio_equal': (N * N / cid) / N}
    print(level, json.dumps(out[level]))
# per-recording excess E and the ratio with the top recording removed (slot level, any-two identities)
for level in ('slot',):
    wts = defaultdict(list)
    for w in wins:
        wid = w['window_id']; r = rec_of[wid]; s = share[wid]
        for o in w['slot_ids']:
            wts[(r, o)].append(s / 14)
    sw = sum(sum(v) for v in wts.values()); sw2 = sum(x * x for v in wts.values() for x in v)
    E = defaultdict(float)
    for (r, o), v in wts.items():
        E[r] += sum(v) ** 2 - sum(x * x for x in v)
    tot = sum(E.values())
    top = sorted(E.items(), key=lambda t: -t[1])[:3]
    print('slot excess total', tot, 'top3 shares', [(r, round(e / tot, 4)) for r, e in top])
    r0 = top[0][0]
    keep = {k: v for k, v in wts.items() if k[0] != r0}
    sw_ = sum(sum(v) for v in keep.values()); sw2_ = sum(x * x for v in keep.values() for x in v)
    sid_ = sum(sum(v) ** 2 for v in keep.values())
    print('slot ratio without', r0, '=', (sw_ * sw_ / sid_) / (sw_ * sw_ / sw2_))
