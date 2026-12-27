nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
# read only: digest of (window, action, tied rows) from the 100-window geometry run, for a comparison with the CPU count on 241
G=/home/thsxw/mtr_eval_118_20261212/prod_r1/score_gates_r2
F=$(ls -d $G/near_r1/g*/ROWS.json $G/near_r1/*/ROWS.json 2>/dev/null | sort -u); for f in $F; do echo "$f $(sha256sum $f | cut -d' ' -f1)"; done
/home/thsxw/cl820/cl823/venv/bin/python -B - $F <<'PY'
import sys, json, hashlib
for f in sys.argv[1:]:
    rows = json.load(open(f))
    if 'boundary_ties' not in rows[0]:
        continue
    d = {(r['window'], r['q']): (r['tokens'], r['boundary_ties']) for r in rows}
    s = '\n'.join('%s %d %d %d' % (w, q, a, b) for (w, q), (a, b) in sorted(d.items()))
    print('GEO_DIGEST', hashlib.sha256(s.encode()).hexdigest(), 'actions', len(d), 'tied rows', sum(b for a, b in d.values()), 'with', sum(b > 0 for a, b in d.values()))
PY
sha256sum $G/B10_ORDERS.json
S=/home/thsxw/cl820/cl823/src/unitraj
sed -n 776,790p $S/datasets/base_dataset.py
grep -n -i "center_offset_of_map\|CENTER_OFFSET" -r $S/configs/method/MTR.yaml $S/models/mtr/MTR.py $S/datasets/base_dataset.py | head
sed -n 180,196p $S/models/mtr/MTR.py
echo G_END
