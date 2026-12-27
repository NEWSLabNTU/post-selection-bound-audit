# 243, read-only, research 11 (coordination). Owner grant of 12-19 (ndp243/OWNER_GRANT_CHECKS_20261219.txt):
# READ /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/checks. Reads the per-row difference files of
# the four finished groups (48 shards each; window, key, largest differences, same first choice)
# and prints how the rows over 1e-4 m and the rows with another first choice are grouped.
# No prediction, no label, no ledger, no run folder. Writes nothing, starts nothing. CPU only,
# with the interpreter the job itself used for its checks.
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/checks || exit 1
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/checks || exit 2
date -Is
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
for g in N1_20261006 N1_20261007 N1_20261008 N2_20261006; do
  echo "#### $g files $(ls ${g}_s??_*_a1.npz | wc -l) other attempts $(ls ${g}_s* | grep -vc '_a1\.\(npz\|json\|txt\)$')"
  CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 "$PY" -I -B - ${g}_s??_*_a1.npz <<'PYEOF'
import sys
from collections import Counter, defaultdict
import numpy as np
U = 2.0 ** -24
W, K, D60, D30, DS, SAME = [], [], [], [], [], []
for f in sys.argv[1:]:
    z = np.load(f)
    W.append(z['window']); K.append(z['key']); D60.append(z['max_m']); D30.append(z['max_m_first30']); DS.append(z['max_score']); SAME.append(z['same_first_choice'].astype(bool))
w, k, d60, d30, ds, same = (np.concatenate(x) for x in (W, K, D60, D30, DS, SAME))
n = len(w)
print('rows', n, '| windows', len(set(w.tolist())), '| over 1e-4 m', int((d60 > 1e-4).sum()), '| over 1e-3 m', int((d60 > 1e-3).sum()), '| first choice differs', int((~same).sum()))
print('rows with every difference zero (coordinates and scores):', int(((d60 == 0) & (ds == 0)).sum()), '| rows with score difference zero:', int((ds == 0).sum()))
steps = ds / U
print('score differences are whole multiples of 2^-24:', bool(np.all(steps == np.round(steps))), '| in units of 2^-24, quantiles 0.5 0.9 0.99 0.999 max:', [float(np.quantile(steps, p)) for p in (.5, .9, .99, .999, 1)])
big = d60 > 1e-4
kind = np.array([x.split(':')[0] for x in k[big].tolist()])
print('over 1e-4 m by key kind:', dict(Counter(kind.tolist())), '| of them over 1e-4 m in the first 30 frames:', int((d30[big] > 1e-4).sum()))
print('over 1e-4 m: score difference in units of 2^-24, min median max:', [float(np.quantile(steps[big], p)) for p in (0, .5, 1)], '| all rows median', float(np.median(steps)))
cl = defaultdict(list)
for i in np.flatnonzero(big).tolist():
    p = k[i].split(':')
    # N1:<object>:<slot>, R:<object>:<outside>, D:<object>, S0. The inserted or perturbed partner is the last field.
    cl[(w[i], p[0], p[-1] if len(p) == 3 else '-')].append(i)
print('over 1e-4 m rows fall into', len(cl), 'groups of (window, kind, last key field) in', len({c[0] for c in cl}), 'windows')
sizes = Counter(len(v) for v in cl.values())
print('group sizes (rows over 1e-4 m in the group: number of groups):', dict(sorted(sizes.items())))
show =sorted(cl.items(), key=lambda kv: -max(d60[kv[1]]))[:14]
for (win, kd, last), idx in show:
    p = k[idx[0]].split(':')
    m = (w == win)
    kk = k[m].tolist(); sel = np.array([(x.split(':')[0] == kd and (x.split(':')[-1] == last if x.count(':') == 2 else last == '-')) for x in kk])
    dd = d60[m][sel]
    print('  window', win, 'kind', kd, 'last field', last, '| rows of this group in the window', int(sel.sum()), 'over 1e-4 m', len(idx), 'over 1e-3 m', int((dd > 1e-3).sum()),
          '| largest 60 mm %.6f median of the group mm %.6f | median of the other rows of the window mm %.6f' % (dd.max() * 1e3, float(np.median(dd)) * 1e3, float(np.median(d60[m][~sel])) * 1e3 if (~sel).any() else float('nan')),
          '| objects over 1e-4 m', sorted({k[i].split(':')[1] for i in idx if ':' in k[i]}, key=lambda s: int(s))[:12])
fl = np.flatnonzero(~same)
print('rows with another first choice:', len(fl), 'in', len({w[i] for i in fl.tolist()}), 'windows | score difference in units of 2^-24:', sorted(float(steps[i]) for i in fl.tolist()))
print('  their largest 60-frame difference mm, min max: %s' % ([float(d60[fl].min() * 1e3), float(d60[fl].max() * 1e3)] if len(fl) else None), '| any of them over 1e-4 m:', bool((d60[fl] > 1e-4).any()) if len(fl) else None)
fw = {w[i] for i in fl.tolist()}; bw = {x for x in set(w[d60 > 1e-3].tolist())}; b4 = set(w[big].tolist())
print('  windows with another first choice that also hold a row over 1e-3 m:', len(fw & bw), '| that also hold a row over 1e-4 m:', len(fw & b4))
PYEOF
done
date -Is
