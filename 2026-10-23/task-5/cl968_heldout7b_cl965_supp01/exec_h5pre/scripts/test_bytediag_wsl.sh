#!/bin/bash
# Tooling test for s05_bytediag.py (WSL, synthetic pickles): pair 1 dict key order swapped under tracks;
# pair 2 one array stored Fortran-order; pair 3 identical. Expect: order 1 file, contig/strides 1 file, bytes equal for 3.
set -u
X=/mnt/d/Codex/2026-10-23/task-5/cl968_heldout7b_cl965_supp01/exec_h5pre/scripts
B=/tmp/cl968_bytediag_test_${1:?tag}; [ -e "$B" ] && { echo "STOP: exists"; exit 2; }
mkdir -p "$B/o" "$B/d"
cat > "$B/mk.py" <<'PY'
import numpy as np, pickle, sys
B = sys.argv[1]
a = np.arange(12.0).reshape(3, 4)
def s(order, arr): return {'id': 'x', 'tracks': {k: {'state': {'position': arr}} for k in order}}
pairs = [(s(['aa11bb22', 'cc33dd44'], a), s(['cc33dd44', 'aa11bb22'], a)),
         (s(['aa11bb22'], a), s(['aa11bb22'], np.asfortranarray(a))),
         (s(['aa11bb22'], a), s(['aa11bb22'], a))]
for i, (x, y) in enumerate(pairs, 1):
    open('%s/o/p%d.pkl' % (B, i), 'wb').write(pickle.dumps(x, protocol=5))
    open('%s/d/p%d.pkl' % (B, i), 'wb').write(pickle.dumps(y, protocol=5))
PY
python3 "$B/mk.py" "$B"
python3 -I -B "$X/s05_bytediag.py" "$B/o" "$B/d"
