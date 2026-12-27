# Item 1 of the start conditions 2026-12-24 16:07 (main.py line 82 context coverage), research 11.  In the rehearsal root r10:
# writes chk82_01.py (embedded below, digest checked) into the root's launch folder and runs it once under the
# production interpreter on the release's 8 cores (8,11,15,16,17,18,21,22), nice 19, idle I/O.  Part A reads the real
# roster, cache and features rows (label-free) through main.s own functions with the label guard on.
# Opens no scene, no truth, no locator, no ledger.  Writes only in the r10 root.  Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
A=NDPNet-T1-REHEARSAL-r10
R=/home/thsxw/cl1330_ndp_t1_$A
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
CHK=2699a2c9950ddc4014e99225a18bfc5add83f636350f0fb0684ad4a1b925222e
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
say "CHK82 start"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
say "DF_HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 10485760 ]; then say "STOP home below 10 GiB"; exit 3; fi
MA=$(awk '/^MemAvailable:/{print $2}' /proc/meminfo)
say "MEM_AVAILABLE_KIB $MA MEM_TOTAL_KIB $(awk '/^MemTotal:/{print $2}' /proc/meminfo)"
if [ "$MA" -lt 41943040 ]; then say "STOP MemAvailable below 40 GiB"; exit 3; fi
if [ -e "$RF" ]; then say "STOP real root exists"; exit 3; fi
if [ ! -d "$R" ] || ! grep -qF '"dry": "ok"' "$R/launch/dry.txt"; then say "STOP r10 dry not ok"; exit 3; fi
if [ -e "$R/launch/chk82_01.py" ] || [ -e "$R/launch/chk82.txt" ]; then say "STOP check file exists"; exit 3; fi
say "LOAD $(cat /proc/loadavg)"
cat > "$R/launch/chk82_01.py" <<'EOF_CHK82_01'
"""Item 1 of the coordinator's start conditions of 2026-12-24 16:07 (ORDER_OWNER_T1_FIRST_READ_APPROVAL_20261224.md):
main.py line 82 ("context coverage") runs only in formal mode, and the formal --dry returns before main.bind
(t1_run.py line 352, before journal 'begin' and t.bind).  This outside program checks the same condition, window by
window, on the real label-free inputs, with main's own ledger.roster, common.fold_of and identity, in the order of
main.py lines 56-82: input digests, features rows, roster, history coverage, folds, then per window the line-80
history check and the line-82 context check.  Then three must-fail changes, each to one window only: L + 1; N + 1;
eligible_context flipped on a window without a menu.  Label guard on, no allowance.  Opens no scene, no truth, no
locator, no ledger.  Writes nothing.  Usage: python -I -B chk82_01.py ROOT"""
import hashlib
import json
import math
import os
import sys
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
CORES = {8, 11, 15, 16, 17, 18, 21, 22}
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
SITE_SHA = '5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b'
MAIN_SHA = '267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e'


def say(*a):
    print(*a, flush=True)


code, t1 = ROOT / 'code', ROOT / 't1'
sys.path[:0] = [str(t1), str(code / ENTRY), str(code)]
import t1_site as site
guard = site.LabelGuard(ROOT, sys.prefix)
sys.addaudithook(guard.hook)
guard.active = True
os.sched_setaffinity(0, CORES)
import numpy as np
import torch
torch.set_num_threads(1)
torch.set_num_interop_threads(1)
if hashlib.sha256(Path(site.__file__).read_bytes()).hexdigest() != SITE_SHA:
    raise SystemExit('t1_site digest')
import entry37 as t
t.version()
import main
import bind_pc
main_sha = hashlib.sha256(Path(main.__file__).read_bytes()).hexdigest()
say('MAIN', Path(main.__file__).resolve(), main_sha == MAIN_SHA)
if main_sha != MAIN_SHA:
    raise SystemExit('main digest')
bind_pc.CODE = code
bind_pc.PC = t1 / 'ndp'
cfg, _ = bind_pc.fields()
need, l, common, identity = main.need, main.l, main.common, main.identity
say('CFG scope', cfg['scope'], 'model', cfg['model'])
native, cache, features = [Path(cfg[k]) for k in ('native', 'cache', 'features')]
say('INPUTS', native, cache, features)
for k, p in zip(('roster', 'cache_sha', 'features_sha'), (native, cache, features)):
    need(l.digest(p) == cfg[k], k)
say('DIGESTS roster cache features True')
frows = []
with features.open(encoding='utf8') as f:
    for line in f:
        x = json.loads(line)
        frows.append({k: x[k] for k in ('id', 'fold', 'speed', 'N', 'L', 'eligible_context')})
by = {x['id']: x for x in frows}
roster = l.roster(native, cache)
need(set(roster) == set(by) and len(by) == len(frows), 'history coverage')
ordered = sorted(roster.values(), key=lambda x: x['index_number'])
folds = [[m['id'], common.fold_of(m['id'])] for m in ordered]
need(identity(folds) == cfg['folds'] and set(z[1] for z in folds) == set(range(5)), 'folds')
say('ROSTER windows', len(ordered), 'features rows', len(frows), 'folds identity True')


def history(m, fold, x):
    need(x['fold'] == fold and x['speed'] >= 0 and math.isfinite(x['speed']), 'history')


def context(m, x):                       # main.py line 81-82, formal mode
    L = len(m['outside'])
    need((x['N'], x['L'], x['eligible_context']) == (len(m['slots']) - 1 + L, L, L > 0), 'context coverage')


n_hist = n_ctx = n_menu = 0
fail = []
for m, (_, fold) in zip(ordered, folds):
    x = by[m['id']]
    try:
        history(m, fold, x)
        n_hist += 1
        context(m, x)
        n_ctx += 1
        n_menu += len(m['outside']) > 0
    except Exception as e:
        fail.append((m['id'], type(e).__name__, str(e)))
say('BASE windows', len(ordered), 'history_ok', n_hist, 'context_ok', n_ctx, 'with_menu', n_menu, 'failures', len(fail))
for z in fail[:5]:
    say('BASE_FAIL', *z)
base_ok = len(fail) == 0 and n_ctx == len(ordered) == 5858

with_menu = next(m for m in ordered if m['outside'])
without = next(m for m in ordered if not m['outside'])
cases = [('L_plus_1', with_menu, 'L', 1), ('N_plus_1', with_menu, 'N', 1), ('eligible_flip', without, 'eligible_context', None)]
refused = 0
for name, m, key, d in cases:
    x = dict(by[m['id']])
    x[key] = (not x[key]) if d is None else x[key] + d
    try:
        context(m, x)
        say('MUSTFAIL', name, 'window', m['id'], 'ACCEPTED')
    except Exception as e:
        ok = str(e).endswith('context coverage') or 'context coverage' in str(e)
        refused += ok
        say('MUSTFAIL', name, 'window', m['id'], 'REFUSED' if ok else 'OTHER', type(e).__name__, str(e)[:80])
say('GUARD refused', guard.refused, 'outside_opened', sorted(guard.outside))
say('CHK82_RESULT', 'PASS' if base_ok and refused == len(cases) else 'FAIL', 'base', base_ok, 'mustfail', refused, 'of',
    len(cases))
EOF_CHK82_01
G=$(sha256sum "$R/launch/chk82_01.py" | awk '{print $1}')
say "CHK_FILE $G"
if [ "$G" != "$CHK" ]; then say "STOP check digest"; exit 3; fi
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/launch/chk82_01.py" "$R" > "$R/launch/chk82.txt" 2> "$R/launch/chk82.err" < /dev/null
RC=$?
say "CHK rc=$RC seconds=$(( $(date +%s) - T0 ))"
cat "$R/launch/chk82.txt"
tail -c 3000 "$R/launch/chk82.err"
say "AFTER real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT )"
say "MEM_AVAILABLE_KIB_AFTER $(awk '/^MemAvailable:/{print $2}' /proc/meminfo)"
say "CHK82 end"
