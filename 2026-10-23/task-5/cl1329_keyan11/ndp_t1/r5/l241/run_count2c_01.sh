# Item 2c on 241 (research 11, 2026-12-24; coordinator arrangement ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md item 2c):
# counts, per seed and per field, rows with and without a value of win35's four per-window quantities in the r08
# rehearsal's restricted files (final and early-seal copies).  Counts only; no value is printed.  Writes count2c_01.py
# (embedded below, digest checked) into the r10 root's launch folder and runs it once under the production interpreter
# on the release's 8 cores, nice 19, idle I/O, with the r08 root as a read-only argument.  Writes nothing in r08.
# Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
R=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r10
R8=/home/thsxw/cl1330_ndp_t1_NDPNet-T1-REHEARSAL-r08
CHK=51d35400b6c67017b6abc09b271e3751a1c3f689a50a3b9ad9a5cc02eadc3606
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
say "COUNT2C start"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
say "DF_HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 10485760 ]; then say "STOP home below 10 GiB"; exit 3; fi
if [ ! -d "$R/launch" ] || [ ! -d "$R8/restricted" ]; then say "STOP roots"; exit 3; fi
if [ -e "$R/launch/count2c_01.py" ]; then say "STOP count file exists"; exit 3; fi
for s in 20261006 20261007 20261008; do say "FILE final $s $(stat -c 'size=%s' "$R8/restricted/$s/actions.jsonl" 2>&1) early $(stat -c 'size=%s' "$R8/restricted/early_seal/$s/actions.jsonl" 2>&1)"; done
cat > "$R/launch/count2c_01.py" <<'EOF_COUNT2C_01'
"""Item 2c of the coordinator arrangement 12-24 (ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md): in the r08 rehearsal's
restricted files, count per seed and per field of the four per-window quantities of win35 (row['F0-29'][field], fields
win35.FIELDS) how many rows hold a value and how many hold None.  Counts only: no value, no window id, no row is printed.
Also counted, per seed: rows, rows whose replacement menu is empty (len(row['outside']) == 0, which win35 line 103 ties
to None), rows where a value and an empty menu disagree, values written as a string (win35 line 13: not finite), rows
missing the F0-29 dict or a field.  Both the final files restricted/<seed>/actions.jsonl and the early-seal copies
restricted/early_seal/<seed>/actions.jsonl are counted.  win35's own LOG lines from admin/result.json (win_log) are
printed as (seed, view, kind, count) with any free text left out.  A synthetic self-test of the counter runs first and
must give its known counts.  Reads only; writes nothing.  Usage: python -I -B count2c_01.py R08_ROOT"""
import json
import os
import sys
from pathlib import Path

R = Path(sys.argv[1])
FIELDS = ('N6_projection', 'N6_threshold', 'N6_fit_mm', 'S_fit_mm')   # win35.py line 41
VIEW = 'F0-29'
SEEDS = ('20261006', '20261007', '20261008')
os.sched_setaffinity(0, {8, 11, 15, 16, 17, 18, 21, 22})


def count(lines):
    c = dict(rows=0, empty_menu=0, no_view=0, missing_field=0, disagree=0)
    for f in FIELDS:
        c[f + ':value'] = c[f + ':none'] = c[f + ':string'] = 0
    for line in lines:
        if not line.strip():
            continue
        row = json.loads(line)
        c['rows'] += 1
        empty = len(row['outside']) == 0
        c['empty_menu'] += empty
        v = row.get(VIEW)
        if not isinstance(v, dict):
            c['no_view'] += 1
            continue
        for f in FIELDS:
            if f not in v:
                c['missing_field'] += 1
                continue
            x = v[f]
            if x is None:
                c[f + ':none'] += 1
            else:
                c[f + ':value'] += 1
                c[f + ':string'] += isinstance(x, str)
            c['disagree'] += (x is None) != empty
    return c


def selftest():
    rows = [dict(outside=[1], **{VIEW: dict(zip(FIELDS, (0.5, 1.0, 2.0, 3.0)))}),
            dict(outside=[1, 2], **{VIEW: dict(zip(FIELDS, (-0.5, 1.0, 'nan', 3.0)))}),
            dict(outside=[], **{VIEW: dict(zip(FIELDS, (None,) * 4))}),
            dict(outside=[1], **{VIEW: dict(zip(FIELDS, (None,) * 4))}),       # a seed-wide missing record
            dict(outside=[], **{VIEW: dict(zip(FIELDS[:3], (None,) * 3))}),    # one field absent
            dict(outside=[1])]                                                 # no view
    got = count(json.dumps(r).encode() for r in rows)
    want = dict(rows=6, empty_menu=2, no_view=1, missing_field=1, disagree=4)
    for f in FIELDS:
        want[f + ':value'] = 2
        want[f + ':none'] = 3 if f != 'S_fit_mm' else 2
        want[f + ':string'] = 1 if f == 'N6_fit_mm' else 0
    return got == want


ok = selftest()
print('SELFTEST', 'PASS' if ok else 'FAIL', flush=True)
if not ok:
    raise SystemExit(2)
order = ['rows', 'empty_menu'] + [f + k for f in FIELDS for k in (':value', ':none', ':string')] + \
        ['disagree', 'no_view', 'missing_field']
for kind, base in (('final', R / 'restricted'), ('early_seal', R / 'restricted' / 'early_seal')):
    for s in SEEDS:
        p = base / s / 'actions.jsonl'
        if not p.is_file():
            print('COUNT', kind, s, 'ABSENT', flush=True)
            continue
        with open(p, 'rb') as fh:
            c = count(fh)
        print('COUNT', kind, s, ' '.join('%s=%d' % (k, c[k]) for k in order), flush=True)
res = R / 'admin' / 'result.json'
if res.is_file():
    with open(res, 'rb') as fh:
        wl = json.load(fh).get('win_log')
    print('WIN_LOG entries', None if wl is None else len(wl), flush=True)
    for e in wl or []:
        tail = e[3] if len(e) > 3 and e[3].isdigit() else ('<text>' if len(e) > 3 else '')
        print('WIN_LOG', e[0], e[1], e[2], tail, flush=True)
else:
    print('WIN_LOG result.json ABSENT', flush=True)
print('COUNT2C end', flush=True)
EOF_COUNT2C_01
G=$(sha256sum "$R/launch/count2c_01.py" | awk '{print $1}')
say "COUNT_FILE $G"
if [ "$G" != "$CHK" ]; then say "STOP count digest"; exit 3; fi
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/launch/count2c_01.py" "$R8" < /dev/null
RC=$?
say "COUNT rc=$RC seconds=$(( $(date +%s) - T0 ))"
say "COUNT2C end"
