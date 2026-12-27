# Item 3 of the coordinator's ruling 2026-12-24 15:20 (G_rank batch bound), research 11.  In the rehearsal root r10:
# writes chk13_01.py (embedded below, digest checked) into the root's launch folder and runs it once under the
# production interpreter on the release's 8 cores (8,11,15,16,17,18,21,22), nice 19, idle I/O.  Part A reads the real
# roster and cache (label-free) through kit05's ledger.roster with the label guard on; Part B uses random numbers only.
# Opens no scene, no truth, no locator.  Writes only in the r10 root.  Deletes nothing, signals nothing.
set -u
umask 077
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
A=NDPNet-T1-REHEARSAL-r10
R=/home/thsxw/cl1330_ndp_t1_$A
RF=/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01
CHK=44f580436a312b7fcc52f1fc973c5bb616562fdede16c6e6be09a22e93cf80cb
ENVV="env -i PATH=/usr/bin:/bin HOME=/home/thsxw LANG=C.UTF-8 USER=thsxw CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1"
say() { echo "$(date '+%F %T') $*"; }
say "CHK13 start"
AV=$(df -Pk /home | awk 'NR==2{print $4}')
say "DF_HOME_AVAIL_KIB $AV"
if [ "$AV" -lt 10485760 ]; then say "STOP home below 10 GiB"; exit 3; fi
MA=$(awk '/^MemAvailable:/{print $2}' /proc/meminfo)
say "MEM_AVAILABLE_KIB $MA MEM_TOTAL_KIB $(awk '/^MemTotal:/{print $2}' /proc/meminfo)"
if [ "$MA" -lt 41943040 ]; then say "STOP MemAvailable below 40 GiB"; exit 3; fi
if [ -e "$RF" ]; then say "STOP real root exists"; exit 3; fi
if [ ! -d "$R" ] || ! grep -qF '"dry": "ok"' "$R/launch/dry.txt"; then say "STOP r10 dry not ok"; exit 3; fi
if [ -e "$R/launch/chk13_01.py" ] || [ -e "$R/launch/chk13.txt" ]; then say "STOP check file exists"; exit 3; fi
say "LOAD $(cat /proc/loadavg)"
cat > "$R/launch/chk13_01.py" <<'EOF_CHK13_01'
"""Item 3 of the coordinator's ruling of 2026-12-24 15:20 (ORDER_TONGCHOU_ACCEPT_E49F_GRANK_20261224.md): the
label-free upper bound of one G_rank training step's forward rows, and the memory one such step takes.
Part A reads the real roster and cache through kit05's own ledger.roster (label guard on, no allowance), checks their
digests against the release fields, and counts the menu sizes L = len(outside).  No scene, no truth, no label.
Part B builds the policy net with the package's own core.make_net and setup_torch (8 threads), fills the training
table with random numbers (no input file at all), and runs one replica of the G_rank step (core.py lines 521-544:
gather, forward, BCE + pair softplus, backward, AdamW) at three row counts; it reads VmRSS/VmHWM around each step.
Writes nothing.  Usage: python -I -B chk13_01.py ROOT"""
import hashlib
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(sys.argv[1]).resolve()
CORES = {8, 11, 15, 16, 17, 18, 21, 22}
ENTRY = 'tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main'
CL162 = 'tree/cl829_mtr_formal_training_entry/exec/mtr_apply_20261212/r3/code/cl162'
SITE_SHA = '5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b'


def say(*a):
    print(*a, flush=True)


def status():
    out = {}
    with open('/proc/self/status') as f:
        for line in f:
            if line.startswith(('VmRSS:', 'VmHWM:')):
                out[line.split(':')[0]] = int(line.split()[1])
    return out


code, t1 = ROOT / 'code', ROOT / 't1'
sys.path[:0] = [str(t1), str(code / ENTRY), str(code)]
import t1_site as site
guard = site.LabelGuard(ROOT, sys.prefix)
sys.addaudithook(guard.hook)
guard.active = True
os.sched_setaffinity(0, CORES)
import numpy as np
import torch
if hashlib.sha256(Path(site.__file__).read_bytes()).hexdigest() != SITE_SHA:
    raise SystemExit('t1_site digest')
import entry37 as t
t.version()
import ledger as l
import bind_pc
bind_pc.CODE = code
bind_pc.PC = t1 / 'ndp'
cfg, _ = bind_pc.fields()
native, cache = Path(cfg['native']), Path(cfg['cache'])
say('A_DIGESTS roster', l.digest(native) == cfg['roster'], 'cache', l.digest(cache) == cfg['cache_sha'])
ros = l.roster(native, cache)
L = np.array(sorted(len(m['outside']) for m in ros.values()), dtype=np.int64)
pos = L[L > 0]
say('A_WINDOWS', len(L), 'with_menu', len(pos), 'empty', int((L == 0).sum()))
say('A_L max', int(L.max()), 'count_at_max', int((L == L.max()).sum()), 'mean_nonzero %.3f' % pos.mean(),
    'median_nonzero', float(np.median(pos)), 'top10', [int(v) for v in L[-10:][::-1]])
say('A_SUM_L', int(L.sum()), 'n_oi_rows_31xSumL', int(31 * L.sum()))
K, W, P = 31, 64, 512
nmax = 2 * W * P + W * K * int(L.max())
ntop = 2 * W * P + K * int(L[-W:].sum())
nmean = 2 * W * P + int(round(W * K * pos.mean()))
say('A_BOUND rows_max', nmax, '= 65536 + 64*31*', int(L.max()), '| distinct_top64', ntop, '| at_mean_L', nmean)

# Part B: synthetic numbers only.
spec = importlib.util.spec_from_file_location('chk13_core', code / CL162 / 'core.py')
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)
torch_ = core.setup_torch(type('C', (), {'threads': 8})())
say('B_TORCH', torch.__version__, 'threads', torch.get_num_threads(), 'numpy', np.__version__)
S = int(31 * L.sum())
gen = np.random.Generator(np.random.PCG64(20261224))
Z = gen.standard_normal((S, 111)).astype(np.float32)
Zt = torch.from_numpy(Z)
net = core.make_net(111, 1)
opt = torch.optim.AdamW(net.parameters(), lr=1e-3, betas=(0.9, 0.999), eps=1e-8, weight_decay=1e-4)
import torch.nn.functional as Fn


def step(nrows):
    nr = nrows - 2 * W * P
    R = gen.integers(0, S, nr)
    A = gen.integers(0, S, W * P)
    B = gen.integers(0, S, W * P)
    allrows = torch.from_numpy(np.concatenate([R, A, B]))
    sc = net(Zt[allrows])
    s_r, s_a, s_b = sc[:nr], sc[nr:nr + W * P], sc[nr + W * P:]
    cb = torch.from_numpy(np.full(nr, 1.0 / nr).astype(np.float32))
    tg = torch.from_numpy((gen.random(nr) > 0.5).astype(np.float32))
    cp = torch.from_numpy(np.full(W * P, 1.0 / (W * P)).astype(np.float32))
    sg = torch.from_numpy(np.sign(gen.standard_normal(W * P)).astype(np.float32))
    bce = Fn.binary_cross_entropy_with_logits(s_r, tg, reduction='none')
    loss = 2.0 * torch.sum(cb * bce) + torch.sum(cp * Fn.softplus(-sg * (s_a - s_b)))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    opt.step()
    return float(loss.detach())


step(2 * W * P + K)                                   # warm-up: optimizer states, thread pools
base = status()
say('B_BASE table_rows', S, 'VmRSS_kib', base['VmRSS'], 'VmHWM_kib', base['VmHWM'])
for n in sorted({nmean, ntop, nmax}):
    t0 = time.time()
    before = status()
    v = step(n)
    after = status()
    say('B_STEP rows', n, 'loss_finite', bool(np.isfinite(v)), 'seconds %.2f' % (time.time() - t0),
        'HWM_before', before['VmHWM'], 'HWM_after', after['VmHWM'], 'HWM_rise_kib', after['VmHWM'] - before['VmHWM'],
        'HWM_over_base_kib', after['VmHWM'] - base['VmHWM'], 'RSS_after', after['VmRSS'])
say('CHK13_END')
EOF_CHK13_01
G=$(sha256sum "$R/launch/chk13_01.py" | awk '{print $1}')
say "CHK_FILE $G"
if [ "$G" != "$CHK" ]; then say "STOP check digest"; exit 3; fi
cd "$R" || exit 3
T0=$(date +%s)
nice -n 19 ionice -c3 $ENVV "$PY" -I -B "$R/launch/chk13_01.py" "$R" > "$R/launch/chk13.txt" 2> "$R/launch/chk13.err" < /dev/null
RC=$?
say "CHK rc=$RC seconds=$(( $(date +%s) - T0 ))"
cat "$R/launch/chk13.txt"
tail -c 3000 "$R/launch/chk13.err"
say "AFTER real_root=$( [ -e "$RF" ] && echo EXISTS || echo ABSENT ) restricted=$( [ -e "$R/restricted" ] && echo EXISTS || echo ABSENT )"
say "MEM_AVAILABLE_KIB_AFTER $(awk '/^MemAvailable:/{print $2}' /proc/meminfo)"
say "CHK13 end"
