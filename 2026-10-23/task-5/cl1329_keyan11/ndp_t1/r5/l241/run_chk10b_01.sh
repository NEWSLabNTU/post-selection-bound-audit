# Item 2b on 241 (research 11, 2026-12-24; coordinator arrangement ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md item 2b,
# which lifts "the locator file is not opened" for this step only).  In the rehearsal root r10: writes chk10b_01.py
# (embedded below, digest checked) into the root's launch folder and runs it once under the production interpreter on
# the release's 8 cores (8,11,15,16,17,18,21,22), nice 19, idle I/O.  The program opens the real locator file, roster and
# cache through kit05's FormalTruth.plan; the label guard stays on and only the locator path is let through.  No scene
# is opened.  The locator file is stat-ed here before and after (never opened by this shell).  Writes only in the r10
# root.  Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
A=NDPNet-T1-REHEARSAL-r10
R=/home/thsxw/cl1330_ndp_t1_$A
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
LOC=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json
CHK=bec6e49b31a6085487d262f140b585f8ce7b1ba012a7263161d3d89e2ea43274
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
say "CHK10B start"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
say "DF_HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 10485760 ]; then say "STOP home below 10 GiB"; exit 3; fi
if [ -e "$RF" ]; then say "STOP real root exists"; exit 3; fi
if [ ! -d "$R" ] || ! grep -qF '"dry": "ok"' "$R/launch/dry.txt"; then say "STOP r10 dry not ok"; exit 3; fi
if [ -e "$R/launch/chk10b_01.py" ] || [ -e "$R/launch/chk10b.txt" ]; then say "STOP check file exists"; exit 3; fi
say "LOAD $(cat /proc/loadavg)"
say "BEFORE restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT ) journal=$(ls -A "$R/journal" | wc -l) admin=$(ls -A "$R/admin" | wc -l)"
cat > "$R/launch/chk10b_01.py" <<'EOF_CHK10B_01'
"""Item 2b of the coordinator arrangement 12-24 (ORDER_TONGCHOU_LOCKS_PRESTART_20261224.md): the locating and
window-ordering half of the formal truth source, on the REAL locator file, roster and cache, label-free.

Runs kit05's FormalTruth.plan (t1_site.py lines 157-194) unchanged, from outside the package, in the unpacked rehearsal
root r10, under the production interpreter, with the imports of t1_run.body in the same order (as chk10a_01.py).
Differences from chk10a_01.py: t1_site.bound_bytes is NOT replaced, so plan opens the real locator file; the label
guard t1_site.LabelGuard stays on, and this program's audit hook in front of it lets through exactly one path,
t1_site.LOCATOR_FILE, and only while the allowance is switched on; every other path goes to the guard unchanged.
main.identity is wrapped by a recorder that returns the same value, so the two digests plan compares (lines 192, 193)
are printed.  Every open event while plan runs is recorded.  Before plan, three probes must be refused by the guard:
a real open() of the locator file with the allowance off (shows the hook is installed and the allowance is needed), and,
with the allowance on, the hook called directly, without any system call, for a name in the locator folder and a name
under the truth root (shows the allowance is the one exact path and the truth root stays refused).  After the base
pass, two single-field changes of the configuration must stop plan at line 192 (order digest) and line 193 (fold
digest) on the real locator.  Prints counts, digests, paths and line numbers only; never prints the content of the
locator, roster or cache.  Writes nothing.  Usage: python -I -B chk10b_01.py ROOT"""
import hashlib
import json
import os
import sys
import traceback
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
CORES = {8, 11, 15, 16, 17, 18, 21, 22}
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
SITE_SHA = '5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b'
BASE_10A = '16b67c79d2703acd2d0e1b414144b7a9ce331410919299515be077fff8b5699b'  # run_chk10a_01_call01.txt line 11


def sha(b):
    return hashlib.sha256(b).hexdigest()


def say(*a):
    print(*a, flush=True)


code, t1 = ROOT / 'code', ROOT / 't1'
sys.path[:0] = [str(t1), str(code / ENTRY), str(code)]
import t1_site as site
guard = site.LabelGuard(ROOT, sys.prefix)
WIN = dict(on=False, allow=False)
SEEN, LOCOPEN = [], []


def hook(event, args):
    if event == 'open' and args and isinstance(args[0], (str, bytes, os.PathLike)):
        p = os.path.abspath(os.fsdecode(args[0]))
        if WIN['on']:
            SEEN.append(p)
        if WIN['allow'] and p == site.LOCATOR_FILE:
            LOCOPEN.append(p)
            return
    guard.hook(event, args)


sys.addaudithook(hook)
guard.active = True
os.sched_setaffinity(0, CORES)
import numpy as np
import torch
torch.set_num_threads(1)
torch.set_num_interop_threads(1)
import entry37 as t
t.version()
import main
import bind_pc
site_ok = sha(Path(site.__file__).read_bytes()) == SITE_SHA
say('SITE', Path(site.__file__).resolve(), site_ok)
if not site_ok:
    raise SystemExit('t1_site digest')
bind_pc.CODE = code
bind_pc.PC = t1 / 'ndp'
cfg, _ = bind_pc.fields()
say('CFG native', cfg['native'], 'cache', cfg['cache'])
say('CFG roster', cfg['roster'], 'cache_sha', cfg['cache_sha'], 'order_sha', cfg['order_sha'], 'folds', cfg['folds'])
say('LOCATOR', site.LOCATOR_FILE, 'RELEASE', site.RELEASE, 'TRUTH_ROOT', site.TRUTH_ROOT)
say('AFFINITY', sorted(os.sched_getaffinity(0)))


def outside(p):
    """the label guard's own notion of 'outside' (t1_site.py LabelGuard.hook): not root, prefix, /proc, /sys, /dev."""
    return not (p.startswith(str(ROOT) + '/') or p.startswith(sys.prefix + '/') or p.startswith(('/proc/', '/sys/', '/dev/')))


def probe_open(path):
    WIN['allow'] = False
    try:
        with open(path, 'rb'):
            r = 'OPENED'
    except PermissionError:
        r = 'REFUSED'
    except Exception as e:
        r = type(e).__name__
    return r


def probe_hook(path):
    """the installed hook, called directly with an open event: no system call is made whatever it decides."""
    WIN['allow'] = True
    try:
        hook('open', (path, 'r', 0))
        r = 'LET_THROUGH'
    except PermissionError:
        r = 'REFUSED'
    except Exception as e:
        r = type(e).__name__
    WIN['allow'] = False
    return r


P0 = site.LOCATOR_FILE
P1 = str(Path(site.LOCATOR_FILE).parent / 'chk10b-probe-does-not-exist.json')
P2 = site.TRUTH_ROOT + '/chk10b-probe-does-not-exist.pkl'
probes = [('locator_real_open_allow_off', probe_open(P0)), ('locator_folder_other_name_allow_on', probe_hook(P1)),
          ('truth_root_name_allow_on', probe_hook(P2))]
for name, r in probes:
    say('PROBE', name, r)
probes_ok = [r for _, r in probes] == ['REFUSED'] * 3 and guard.refused == [P0, P1, P2] and not LOCOPEN

real_ident = main.identity
IDS = []


def ident_rec(x):
    v = real_ident(x)
    IDS.append(v)
    return v


def run_plan(c):
    """plan in the window; returns (FormalTruth or None, exception type, plan line, opens in the window, digests)."""
    del SEEN[:]
    del IDS[:]
    main.identity = ident_rec
    WIN['on'] = WIN['allow'] = True
    tr, kind, at = site.FormalTruth(main, c), None, None
    try:
        tr.plan()
    except Exception as e:
        kind = type(e).__name__
        here = [f.lineno for f in traceback.extract_tb(e.__traceback__)
                if Path(f.filename).resolve() == Path(site.__file__).resolve() and f.name == 'plan']
        at = here[-1] if here else None
        tr = None
    finally:
        WIN['on'] = WIN['allow'] = False
        main.identity = real_ident
    return tr, kind, at, list(SEEN), list(IDS)


want_files = sorted({site.LOCATOR_FILE, cfg['native'], cfg['cache']})


def under_truth(paths):
    return [p for p in paths if p == site.TRUTH_ROOT or p.startswith(site.TRUTH_ROOT + '/')]


tr, kind, at, seen, ids = run_plan(cfg)
rows = len(tr.rows) if tr else None
pairs = sha(json.dumps([[v[0], v[1]] for v in tr.rows.values()], separators=(',', ':')).encode()) if tr else None
plan_rows = sha(json.dumps([[v[0], v[1], list(v[2]), str(v[3]), v[4]] for v in tr.rows.values()],
                           separators=(',', ':')).encode()) if tr else None
out_set = sorted({p for p in seen if outside(p)})
say('BASE plan', 'passed' if kind is None else 'FAILED %s line %s' % (kind, at), 'rows', rows)
say('BASE order_digest_computed', ids[0] if len(ids) > 0 else None, 'equals_cfg', len(ids) > 0 and ids[0] == cfg['order_sha'])
say('BASE fold_digest_computed', ids[1] if len(ids) > 1 else None, 'equals_cfg', len(ids) > 1 and ids[1] == cfg['folds'])
say('BASE window_sdc_digest', pairs, 'equals_10a_standin_run', pairs == BASE_10A)
say('BASE plan_rows_digest', plan_rows)
say('BASE opens_in_window', len(seen), 'outside_root_and_prefix', len(out_set))
for p in out_set:
    say('BASE opened_outside', p, 'times', seen.count(p))
say('BASE outside_set_equals_locator_roster_cache', out_set == want_files)
say('BASE opens_under_truth_root', len(under_truth(seen)))
base_ok = (kind is None and rows == 5858 and ids == [cfg['order_sha'], cfg['folds']] and pairs == BASE_10A
           and out_set == want_files and not under_truth(seen))


def mustfail(name, c, line):
    tr2, k, a, s, _ = run_plan(c)
    u = sorted({p for p in s if outside(p)})
    good = tr2 is None and k == 'RuntimeError' and a == line and u == want_files and not under_truth(s)
    say('MUSTFAIL', name, 'REFUSED' if good else 'WRONG', k, 'line', a, 'expected RuntimeError', line,
        'outside_set_ok', u == want_files, 'under_truth', len(under_truth(s)))
    return good


def one_char(h):
    return ('0' if h[0] != '0' else '1') + h[1:]


mf = [mustfail('order_digest_one_char', dict(cfg, order_sha=one_char(cfg['order_sha'])), 192),
      mustfail('fold_digest_one_char', dict(cfg, folds=one_char(cfg['folds'])), 193)]
g_out = sorted(p for p in guard.outside if not p.startswith(str(ROOT) + '/'))
say('GUARD refused_total', len(guard.refused), 'refused_are_the_three_probes', guard.refused == [P0, P1, P2])
say('GUARD outside_files', len(guard.outside), 'outside_root', len(g_out))
for p in g_out:
    say('GUARD outside', p, 'times', guard.outside[p])
g_ok = g_out == sorted({cfg['native'], cfg['cache']})
say('LOCATOR allowed_opens', len(LOCOPEN), 'expected', 3)
allok = probes_ok and base_ok and all(mf) and guard.refused == [P0, P1, P2] and g_ok and len(LOCOPEN) == 3
say('CHK10B_RESULT', 'PASS' if allok else 'FAIL', 'probes', probes_ok, 'base', base_ok, 'mustfail', sum(mf), 'of', len(mf),
    'guard_outside', g_ok, 'locator_opens', len(LOCOPEN))
EOF_CHK10B_01
G=$(sha256sum "$R/launch/chk10b_01.py" | awk '{print $1}')
say "CHK_FILE $G"
if [ "$G" != "$CHK" ]; then say "STOP check digest"; exit 3; fi
say "LOCATOR_STAT_BEFORE $(stat -c 'size=%s mtime=%y ctime=%z' "$LOC")"
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/launch/chk10b_01.py" "$R" > "$R/launch/chk10b.txt" 2> "$R/launch/chk10b.err" < /dev/null
RC=$?
say "CHK rc=$RC seconds=$(( $(date +%s) - T0 ))"
say "LOCATOR_STAT_AFTER $(stat -c 'size=%s mtime=%y ctime=%z' "$LOC")"
cat "$R/launch/chk10b.txt"
tail -c 3000 "$R/launch/chk10b.err"
say "AFTER real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT ) journal=$(ls -A "$R/journal" | wc -l) admin=$(ls -A "$R/admin" | wc -l)"
say "CHK10B end"
