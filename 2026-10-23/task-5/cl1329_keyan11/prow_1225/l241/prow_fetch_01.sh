# NDPNet WOMD T1: read-only re-export of the accepted main table (research 11, 2026-12-25).
# Order: owner 12-25 afternoon and coordinator (ORDER_OWNER_TONGCHOU_PRIMARY_ROWS_20261225.md): main board note
# d814078a... section 2 item 1 - bring out journal/primary of the rejoin root as it is; section 3 - the six F0-29
# points equal the points the export program checks (ndpx3.views, reused unchanged).  Read only: no truth, none of the
# three per-seed private folders (restricted/<seed>/) is opened, nothing is written on 241.
# Opened per root, through ndpx4.reader (owner, modes, one link, no symlink): journal/primary,
# restricted/restricted_summary.json, restricted/joint.json; and the two deployed programs x4/ndpx3.py, x4/ndpx4.py
# (digest-checked before import).  Printed: digests, check words and key names, and the journal/primary record
# itself (base64) - the main table, 8 rows per group, no per-window, per-action or per-draw value.
# First the r08 rehearsal rejoin root (synthetic truth); the formal rejoin root only if that gives RESULT PASS.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1"
echo "STEP host $(hostname) $(date '+%F %T %z')"
run_one() {
  RX=/home/thsxw/cl1330_ndp_t1_$1_rejoin_r01
  echo "== ROOT $RX"
  ls -ld "$RX" "$RX/journal" "$RX/restricted" "$RX/x4" | awk '{print "LS", $1, $3, $NF}'
  cd /home/thsxw || return 3
  nice -n 19 taskset -c 8,11,15,16,17,18,21,22 $ENVV "$PY" -I -B - "$RX" "$1" "$2" <<'PYEOF'
import base64
import hashlib
import math
import sys
from contextlib import ExitStack

RX, ATTEMPT, PSHA = sys.argv[1:4]
X4DIR = RX + '/x4'
WANT = (('ndpx3.py', '0a90b8439bfdb07ea6f4aeaff4413654319e65f8262d4a8b0a758f5b7960b84f'),
        ('ndpx4.py', '9fa2ec64467ad63596ce783cfc0a58ccdd1304f82d037b82eac4c66f8b919ec3'))
print('PY', sys.version.split()[0], 'isolated', sys.flags.isolated, 'nobytecode', sys.dont_write_bytecode, flush=True)
for name, want in WANT:
    with open(X4DIR + '/' + name, 'rb') as f:
        got = hashlib.sha256(f.read()).hexdigest()
    print('PROG', name, got, 'MATCH' if got == want else 'MISMATCH', flush=True)
    if got != want:
        print('RESULT HOLD program', flush=True)
        sys.exit(5)
sys.path.insert(0, X4DIR)
import ndpx4 as N4
X = N4.X
REQ = ('journal/primary', 'restricted/restricted_summary.json', 'restricted/joint.json')
bad = []
with ExitStack() as stack:
    seen, ids = [], set()
    read = N4.reader(stack, RX, REQ, (), seen, ids)
    raw = read('journal/primary')
    print('PRIMARY_BYTES', len(raw), hashlib.sha256(raw).hexdigest(), flush=True)
    try:
        points, P = X.primary(raw, PSHA, ATTEMPT + '-rejoin')
    except X.Hold as e:
        print('RESULT HOLD primary', e.args[0], flush=True)
        sys.exit(6)
    print('PRIMARY_GROUPS', ' '.join(X.groups(P)), 'POINTS', len(points), flush=True)
    docs = (('restricted_summary', X.parse(read('restricted/restricted_summary.json'), 'restricted_summary')),
            ('joint', X.parse(read('restricted/joint.json'), 'joint')))
    print('OPENED', ' '.join(sorted(seen[0])), flush=True)
    if seen[0] != set(REQ):
        bad.append('opened')
    for name, doc in docs:
        try:
            X.views(doc, points, P)
            print('VIEWS', name, 'PASS', len(points), flush=True)
        except X.Hold as e:
            print('VIEWS', name, 'HOLD', e.args[0], flush=True)
            bad.append('views ' + name)
    key = sorted(points)[0]
    moved = dict(points)
    moved[key] = math.nextafter(points[key], math.inf)
    for name, doc in docs:
        try:
            X.views(doc, moved, P)
            print('MUSTFAIL', name, 'NOT_REFUSED', key, flush=True)
            bad.append('mustfail ' + name)
        except X.Hold as e:
            same = e.args[0] == key
            print('MUSTFAIL', name, 'HOLD', e.args[0], 'EXPECTED' if same else 'OTHER', flush=True)
            if not same:
                bad.append('mustfail ' + name)
print('PRIMARY_B64', base64.b64encode(raw).decode('ascii'), flush=True)
print('RESULT', 'PASS' if not bad else 'HOLD ' + ','.join(bad), flush=True)
PYEOF
  echo "RC $1 $?"
}
OUT1="$(run_one NDPNet-T1-REHEARSAL-r08 4c8787f1a6888d3a93767cb1ca31a66d2d248f7f543e97ea33ff80a0140c7162 2>&1)"
echo "$OUT1"
if echo "$OUT1" | grep -q '^RESULT PASS$'; then
  run_one NDPNet-CL1330-T1-a01 863dcf6c8c686c47a78c6c29a4e3b9e9d376cb095a39f8f2bf665831a2539955 2>&1
else
  echo "STOP rehearsal did not pass; formal root not opened"
fi
date '+DATE %F %T %z'
