# 243, read-only, research 11 (coordination). Owner grant of 12-19 (ndp243/OWNER_GRANT_CHECKS_20261219.txt):
# READ /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/checks. Reads the check records of the shards
# that hold a failing window (N1 08 s18; N2 06 s01 s14 s17 s29 s36 s40 s41 s42 s43 s44): the
# summary json and the per-row difference file (window, key, largest differences, same first
# choice). No prediction, no label, no ledger, no run folder. Writes nothing, starts nothing.
# The per-row file is read with the interpreter the job itself used for its checks, CPU only.
cd /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/checks || exit 1
test "$(pwd -P)" = /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243/checks || exit 2
date -Is
PY=/mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
ls | wc -l
for s in N1_20261008_s18 N2_20261006_s01 N2_20261006_s14 N2_20261006_s17 N2_20261006_s29 N2_20261006_s36 N2_20261006_s40 N2_20261006_s41 N2_20261006_s42 N2_20261006_s43 N2_20261006_s44; do
  echo "#### $s"
  ls -l --time-style=long-iso ${s}_* | cut -c1-200
  for f in ${s}_*.npz; do
    sha256sum "$f"
    j="${f%.npz}.json"
    CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 "$PY" -I -B - "$j" "$f" <<'PYEOF'
import json, sys
import numpy as np
r = json.load(open(sys.argv[1])); z = np.load(sys.argv[2])
print('numpy', np.__version__, '| json npz_sha256', r['npz_sha256'], '| rows', r['rows'], '| exit', r['exit'])
print('windows_over_1e4_or_top [window, rows, largest 60, largest first 30, rows with another first choice]:')
for x in r['windows_over_1e4_or_top']: print('  ', x)
w, k, d60, d30, ds, same = z['window'], z['key'], z['max_m'], z['max_m_first30'], z['max_score'], z['same_first_choice'].astype(bool)
bad = sorted(set(w[(d60 > 1e-3) | ~same].tolist()))
for b in bad:
    m = w == b; n = int(m.sum()); ch = m & ~same; ov = m & (d60 > 1e-3)
    print('WINDOW', b, 'rows', n, 'first choice differs', int(ch.sum()), 'over 1e-3 m', int(ov.sum()), 'both in one row', int((ch & ov).sum()), 'over 1e-4 m', int((m & (d60 > 1e-4)).sum()))
    trip = set(zip(d60[m].tolist(), d30[m].tolist(), ds[m].tolist()))
    print('  distinct (largest 60, largest 30, score difference) triples among the rows of the window:', len(trip), 'of', n, 'rows')
    q = lambda a: [float(np.quantile(a, p)) for p in (0, .5, .9, 1)]
    print('  all rows of the window, min/median/0.9/max: largest 60 m', q(d60[m]), '| first 30 m', q(d30[m]), '| score', q(ds[m]))
    kk = k[m]; parts = [x.split(':') for x in kk.tolist()]
    kinds = sorted({p[0] for p in parts})
    print('  key kinds', kinds, '| objects', len({p[1] for p in parts if len(p) > 1}), '| third field values', len({p[2] for p in parts if len(p) > 2}))
    for name, sel in (('first choice differs', ch), ('over 1e-3 m', ov)):
        if not sel.any(): continue
        print('  rows with', name + ':')
        for i in np.flatnonzero(sel).tolist():
            print('    key', k[i], '| largest 60 m', float(d60[i]), '| first 30 m', float(d30[i]), '| score difference', float(ds[i]), '| same first choice', bool(same[i]))
        obj = {}
        for i in np.flatnonzero(sel).tolist():
            p = k[i].split(':'); obj.setdefault(p[1] if len(p) > 1 else p[0], []).append(p[2] if len(p) > 2 else '')
        print('    by object:', {o: len(v) for o, v in sorted(obj.items())})
        if name == 'first choice differs':
            print('    score difference of the changed rows min/max', float(ds[sel].min()), float(ds[sel].max()), '| of the unchanged rows of the window max', float(ds[m & same].max()) if (m & same).any() else None)
            for o in sorted(obj):
                mo = m & np.array([x.split(':')[1] == o if ':' in x else False for x in k.tolist()])
                print('    object', o, 'rows', int(mo.sum()), 'changed', int((mo & ~same).sum()))
PYEOF
  done
done
date -Is
