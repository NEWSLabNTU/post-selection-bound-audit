# Label-free: time gaps of adjacent pairs, counted per window pair sharing objects and per matched object pair.
import csv, statistics as st, sys
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
def gap(r): return (int(r['window_2'].split('|')[1]) - int(r['window_1'].split('|')[1])) / 1e6
for role in ('slot', 'cand'):
    win = [gap(r) for r in rows if int(r[role + '_inter']) > 0]
    obj = [g for r in rows for g in [gap(r)] * int(r[role + '_inter'])]
    qo = st.quantiles(obj, n=4)
    print(f'{role}: window pairs {len(win)} median {st.median(win):.1f}s; object pairs {len(obj)} median {st.median(obj):.1f}s '
          f'q1 {qo[0]:.1f} q3 {qo[2]:.1f} min {min(obj):.1f} max {max(obj):.1f}')
