# Step 10a label-free walk on 241 (research 11, 2026-12-24; coordinator acceptance ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md
# item 2).  In the rehearsal root r10 after its dry run: writes chk10a_01.py (embedded below, digest checked) into the
# root's launch folder and runs it once under the production interpreter on the release's 8 cores, nice 19, idle I/O.
# The locator file is stat-ed once here (size and modification time) and is never opened; no scene is opened.  The
# DenseTNT T1 provider file is hashed once.  Writes only in the r10 root.  Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
A=NDPNet-T1-REHEARSAL-r10
R=/home/thsxw/cl1330_ndp_t1_$A
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
LOC=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/bindings/RELEASE.json
DP=/home/thsxw/womd_recv_v1/DenseTNT_CL1330_T1/code/provider24.py
CHK=9500304855db007f4a517346cec06437e8aa8dda6f20b3a4e62fcff7093497da
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
say "CHK10A start"
if [ -e "$RF" ]; then say "STOP real root exists"; exit 3; fi
if [ ! -d "$R" ] || ! grep -qF '"dry": "ok"' "$R/launch/dry.txt"; then say "STOP r10 dry not ok"; exit 3; fi
if [ -e "$R/launch/chk10a_01.py" ]; then say "STOP check file exists"; exit 3; fi
cat > "$R/launch/chk10a_01.py" <<'EOF_CHK10A_01'
"""Step 10a label-free walk (research 11, 2026-12-24; coordinator acceptance ORDER_TONGCHOU_ACCEPT_DRY_10A_20261224.md
item 2).  Runs the kit05 FormalTruth.plan (t1_site.py lines 157-194) unchanged, in the unpacked rehearsal root r10, under
the production interpreter, with the rehearsal label guard of t1_site active (it refuses any open under the truth root
and the locator folder) and the imports of t1_run.body in the same order.  Only the locator source is replaced:
t1_site's module-level bound_bytes is wrapped so that the locator file is never opened; plan gets a stand-in built from
the roster in its place (the 5,858 names with their sdc ids, 9 filler names, paths under a STANDIN folder that does not
exist, digests of a fixed text).  The roster and the cache are read once through the real bound_bytes with their bound
digests (cfg from bind_pc.fields, as t1_run).  Then one base pass, which must pass, and single-field changes, each of
which must stop plan at the named line.  Also the comparison with the roster DenseTNT's first read used (provider24.py
lines 23-27, 206-207: same paths, same digests).  Prints counts, digests, line numbers and exception types only.
Writes nothing.  Usage: python -I -B chk10a_01.py ROOT"""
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
# DenseTNT T1 provider (provider24.py 17f514aa..., lines 23, 24, 26, 27), read on the PC from the delivered copy.
DENSE_MENU = '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl'
DENSE_CACHE_FILE = '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl'
DENSE_INDEX = '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'
DENSE_CACHE = 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f'
K, J = 100, 200          # fixed rows changed by the must-fail cases


def sha(b):
    return hashlib.sha256(b).hexdigest()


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
import entry37 as t
t.version()
import main
import bind_pc
say('SITE', Path(site.__file__).resolve(), sha(Path(site.__file__).read_bytes()) == SITE_SHA)
if sha(Path(site.__file__).read_bytes()) != SITE_SHA:
    raise SystemExit('t1_site digest')
bind_pc.CODE = code
bind_pc.PC = t1 / 'ndp'
cfg, _ = bind_pc.fields()
say('CFG native', cfg['native'], 'cache', cfg['cache'])
say('CFG roster', cfg['roster'], 'cache_sha', cfg['cache_sha'], 'order_sha', cfg['order_sha'][:8], 'folds', cfg['folds'][:8])

# The two label-free inputs, read once with the bound digests (t1_site.bound_bytes, lines 131-143).
real = site.bound_bytes
NATIVE = real(cfg['native'], cfg['roster'])
CACHE = real(cfg['cache'], cfg['cache_sha'])
say('READ native_bytes', len(NATIVE), 'sha', sha(NATIVE), 'cache_bytes', len(CACHE), 'sha', sha(CACHE))
nl, cl = NATIVE.splitlines(), CACHE.splitlines()
nrows = [json.loads(x) for x in nl]
crows = [json.loads(x) for x in cl]
say('LINES native', len(nl), 'cache', len(cl))

# Stand-in for the locator member: built from the roster only.
loc = {}
for r in nrows:
    w = r['window_id']
    loc[w] = dict(scenario_id=w, sdc_id=r['sdc_id'], path=site.TRUTH_ROOT + '/STANDIN-NOT-A-SCENE/' + w + '.pkl',
                  sha256=sha(('STANDIN:' + w).encode()))
for n in range(5867 - len(loc)):
    w = 'STANDIN-FILLER-%d' % n
    loc[w] = dict(scenario_id=w, sdc_id=0, path=site.TRUTH_ROOT + '/STANDIN-NOT-A-SCENE/' + w + '.pkl',
                  sha256=sha(('STANDIN:' + w).encode()))
STANDIN = json.dumps(dict(locators=loc)).encode()
CUR = dict(native=NATIVE, cache=CACHE)
CALLS = dict(locator=0)


def bound_standin(p, h):
    p = str(p)
    if p == site.LOCATOR_FILE:
        if h != site.RELEASE:
            raise SystemExit('stand-in: release digest')
        CALLS['locator'] += 1
        return STANDIN
    if p == cfg['native'] and h == cfg['roster']:
        return CUR['native']
    if p == cfg['cache'] and h == cfg['cache_sha']:
        return CUR['cache']
    raise SystemExit('stand-in: unexpected path ' + p)


site.bound_bytes = bound_standin


def plan_with(native, cache, c):
    CUR['native'], CUR['cache'] = native, cache
    tr = site.FormalTruth(main, c)
    tr.plan()
    return tr


def pairs_digest(rows):
    return sha(json.dumps([[v[0], v[1]] for v in rows.values()], separators=(',', ':')).encode())


# Base pass.
tr = plan_with(NATIVE, CACHE, cfg)
base = pairs_digest(tr.rows)
ok_base = len(tr.rows) == 5858
say('BASE plan passed rows', len(tr.rows), 'window_sdc_digest', base, 'locator_standin_calls', CALLS['locator'])


def swap(lines, k, row):
    out = list(lines)
    out[k] = json.dumps(row).encode()
    return b'\n'.join(out) + b'\n'


def mustfail(name, native, cache, c, kind, line):
    try:
        plan_with(native, cache, c)
    except Exception as e:
        here = [f.lineno for f in traceback.extract_tb(e.__traceback__)
                if Path(f.filename).resolve() == Path(site.__file__).resolve() and f.name == 'plan']
        at = here[-1] if here else None
        good = type(e).__name__ == kind and at == line
        say('MUSTFAIL', name, 'REFUSED' if good else 'WRONG_PLACE', type(e).__name__, 'line', at,
            'expected', kind, line)
        return good
    say('MUSTFAIL', name, 'PASSED_WRONGLY')
    return False


res = []
r = dict(nrows[K]); r['anchor'] = 21
res.append(mustfail('anchor_21', swap(nl, K, r), CACHE, cfg, 'RuntimeError', 170))
r = dict(nrows[K]); r['sdc_id'] = float(r['sdc_id'])
res.append(mustfail('sdc_id_float', swap(nl, K, r), CACHE, cfg, 'RuntimeError', 171))
r = dict(nrows[K]); r['sdc_id'] = r['roster'][0] + 1
res.append(mustfail('sdc_id_not_roster0', swap(nl, K, r), CACHE, cfg, 'RuntimeError', 171))
c = dict(crows[K]); c['status'] = 'pending'
res.append(mustfail('cache_status_pending', NATIVE, swap(cl, K, c), cfg, 'RuntimeError', 178))
c = dict(crows[K]); c['superset_index'] = crows[J]['superset_index']
res.append(mustfail('cache_index_duplicate', NATIVE, swap(cl, K, c), cfg, 'RuntimeError', 179))
c = dict(crows[K]); c['superset_index'] = 5867
res.append(mustfail('cache_index_5867', NATIVE, swap(cl, K, c), cfg, 'RuntimeError', 179))
c = dict(crows[K]); c['superset_index'] = -1
res.append(mustfail('cache_index_minus1', NATIVE, swap(cl, K, c), cfg, 'RuntimeError', 179))
c = dict(crows[K]); c['window_id'] = c['scenario_id'] = 'STANDIN-NOT-IN-ROSTER'
res.append(mustfail('cache_window_not_in_roster', NATIVE, swap(cl, K, c), cfg, 'KeyError', 180))
w = nrows[K]['window_id']
n2 = b'\n'.join(x for x, y in zip(nl, nrows) if y['window_id'] != w) + b'\n'
c2 = b'\n'.join(x for x, y in zip(cl, crows) if y['window_id'] != w) + b'\n'
res.append(mustfail('cache_one_window_missing', NATIVE, c2, cfg, 'RuntimeError', 190))
res.append(mustfail('both_one_window_fewer', n2, c2, cfg, 'RuntimeError', 190))
c = dict(crows[K]); c['superset_index'] = crows[J]['superset_index']
d = dict(crows[J]); d['superset_index'] = crows[K]['superset_index']
cx = list(cl); cx[K] = json.dumps(c).encode(); cx[J] = json.dumps(d).encode()
res.append(mustfail('cache_two_indices_swapped', NATIVE, b'\n'.join(cx) + b'\n', cfg, 'RuntimeError', 192))
cf = dict(cfg); cf['folds'] = ('0' if cfg['folds'][0] != '0' else '1') + cfg['folds'][1:]
res.append(mustfail('folds_digest_one_char', NATIVE, CACHE, cf, 'RuntimeError', 193))

# DenseTNT first read: same paths and same digests; the bytes read here have that digest.
dense = [cfg['native'] == DENSE_MENU, cfg['cache'] == DENSE_CACHE_FILE, cfg['roster'] == DENSE_INDEX,
         cfg['cache_sha'] == DENSE_CACHE, sha(NATIVE) == DENSE_INDEX, sha(CACHE) == DENSE_CACHE]
say('DENSE paths_equal', dense[0], dense[1], 'digests_equal', dense[2], dense[3], 'bytes_equal', dense[4], dense[5])
r = dict(nrows[K]); r['sdc_id'] = r['roster'][0] + 1
m = swap(nl, K, r)
dense_mf = sha(m) != DENSE_INDEX
say('MUSTFAIL dense_one_sdc_changed', 'REFUSED' if dense_mf else 'PASSED_WRONGLY', 'digest_differs', dense_mf)
say('GUARD refused', guard.refused, 'outside_files', len(guard.outside))
for p in sorted(guard.outside):
    if not p.startswith(str(ROOT) + '/'):
        say('GUARD outside', p)
deny = [p for p in guard.outside if p.startswith(site.DENY)]
allok = ok_base and all(res) and len(res) == 12 and all(dense) and dense_mf and not guard.refused and not deny \
    and CALLS['locator'] == 1 + len(res)
say('CHK10A_RESULT', 'PASS' if allok else 'FAIL', 'base', ok_base, 'mustfail', sum(res), 'of', len(res),
    'dense', all(dense) and dense_mf, 'deny_opened', len(deny), 'standin_calls', CALLS['locator'])
EOF_CHK10A_01
G=$(sha256sum "$R/launch/chk10a_01.py" | awk '{print $1}')
say "CHK_FILE $G"
if [ "$G" != "$CHK" ]; then say "STOP check digest"; exit 3; fi
say "LOCATOR_STAT $(stat -c 'size=%s mtime=%y' "$LOC")"
say "DENSE_PROVIDER $(sha256sum "$DP" | awk '{print $1}')"
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/launch/chk10a_01.py" "$R" > "$R/launch/chk10a.txt" 2> "$R/launch/chk10a.err" < /dev/null
RC=$?
say "CHK rc=$RC seconds=$(( $(date +%s) - T0 ))"
cat "$R/launch/chk10a.txt"
tail -c 3000 "$R/launch/chk10a.err"
say "AFTER real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT ) journal=$(ls -A "$R/journal" | wc -l) admin=$(ls -A "$R/admin" | wc -l)"
say "CHK10A end"
