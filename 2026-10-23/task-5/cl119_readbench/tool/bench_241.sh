#!/usr/bin/env bash
# CL119 read benchmark on 10.4.42.241 (CPU only, read-only on data). Reads root 0001's 0.h5 on /mnt/evo (NVMe) the way the
# UniTraj loader does (open file, read every dataset of each sample group, samples in physical/train order), cold cache.
# Writes only under /mnt/evo/thsxw/cl119_readbench. One-shot.
set -u
export LC_ALL=C
B=/mnt/evo/thsxw/unitraj_av2_v1
PY=$B/env/miniforge3/envs/unitraj_cu128/bin/python
H=$B/data/h5_trainorder/train-s02-batch-0001-autobot-full/0.h5
RUN=/mnt/evo/thsxw/cl119_readbench
echo "=== gpu (checked first)"; nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv 2>&1
echo "=== host"; hostname; date -Is; uptime; nproc
echo "=== precheck"
if [ -e "$RUN" ]; then echo "STOP: $RUN already exists"; echo "=== end"; exit 3; fi
if [ ! -x "$PY" ]; then echo "STOP: $PY missing"; echo "=== end"; exit 3; fi
SZ=$(stat -c %s "$H" 2>/dev/null || echo missing); echo "h5_size=$SZ"
if [ "$SZ" != "10747758300" ]; then echo "STOP: $H size is not the expected 10747758300"; echo "=== end"; exit 3; fi
echo "cl116_status=$(cat /mnt/evo/thsxw/cl116_transfer/STATUS 2>&1)"
cat /proc/pressure/io; cat /proc/loadavg
mkdir -p "$RUN" || { echo "STOP: mkdir failed"; echo "=== end"; exit 3; }
cat > "$RUN/bench.py" <<'PY_EOF'
import json, multiprocessing as mp, os, sys, time
H = sys.argv[1]
N = int(sys.argv[2])
BATCH = 128
WORKERS = 4
out = {"h5": H, "n_per_mode": N}
def emit():
    print("RESULT_JSON " + json.dumps(out, sort_keys=True), flush=True)
try:
    import h5py
    import numpy as np
    out["python"] = sys.version.split()[0]
    out["h5py"] = h5py.__version__
    out["numpy"] = np.__version__
    out["hdf5"] = h5py.version.hdf5_version
except Exception as e:
    out["import_error"] = repr(e)
    emit()
    sys.exit(0)

def evict():
    fd = os.open(H, os.O_RDONLY)
    try:
        os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)
    finally:
        os.close(fd)

def physical_order():
    t0 = time.time()
    names, none_count = [], 0
    with h5py.File(H, "r") as f:
        keys = list(f.keys())
        rows = []
        for n in keys:
            g = f[n]
            best = None
            if isinstance(g, h5py.Group):
                for k in g.keys():
                    d = g[k]
                    if isinstance(d, h5py.Dataset):
                        off = d.id.get_offset()
                        if off is not None and (best is None or off < best):
                            best = off
            if best is None:
                none_count += 1
            rows.append((best if best is not None else -1, n))
    rows.sort()
    names = [n for _, n in rows]
    return names, len(keys), none_count, time.time() - t0

def read_samples(names):
    nbytes = 0
    with h5py.File(H, "r") as f:
        for n in names:
            g = f[n]
            for k in g.keys():
                v = g[k][()]
                nbytes += int(getattr(v, "nbytes", 0))
    return nbytes

def timed(fn, *a):
    t = time.time(); r = fn(*a); return r, time.time() - t

def worker_lists(names):
    batches = [names[i:i + BATCH] for i in range(0, len(names), BATCH)]
    lists = [[] for _ in range(WORKERS)]
    for i, b in enumerate(batches):
        lists[i % WORKERS].extend(b)
    return lists

def raw_seq(offset, length, chunk=8 << 20):
    fd = os.open(H, os.O_RDONLY)
    got = 0
    try:
        os.lseek(fd, offset, os.SEEK_SET)
        while got < length:
            b = os.read(fd, min(chunk, length - got))
            if not b:
                break
            got += len(b)
    finally:
        os.close(fd)
    return got

try:
    names, total, none_count, t_meta = physical_order()
    out.update({"groups": total, "groups_without_offset": none_count, "metadata_pass_s": round(t_meta, 3)})
    if len(names) < 2 * N:
        out["error"] = "not enough groups"; emit(); sys.exit(0)
    seg1, seg2 = names[:N], names[N:2 * N]
    evict()
    b, dt = timed(read_samples, seg1)
    out["A_1proc_cold"] = {"samples": N, "seconds": round(dt, 3), "samples_per_s": round(N / dt, 1), "MB_per_s": round(b / dt / 1e6, 1), "bytes": b}
    b, dt = timed(read_samples, seg1)
    out["A_1proc_warm_repeat"] = {"samples": N, "seconds": round(dt, 3), "samples_per_s": round(N / dt, 1), "MB_per_s": round(b / dt / 1e6, 1), "bytes": b}
    evict()
    lists = worker_lists(seg2)
    ctx = mp.get_context("fork")
    t = time.time()
    with ctx.Pool(WORKERS) as p:
        res = p.map(read_samples, lists)
    dt = time.time() - t
    b = sum(res)
    out["B_4proc_cold"] = {"samples": N, "seconds": round(dt, 3), "samples_per_s": round(N / dt, 1), "MB_per_s": round(b / dt / 1e6, 1), "bytes": b}
    evict()
    L = 2 << 30
    g, dt = timed(raw_seq, 4 << 30, L)
    out["C_raw_sequential_2GiB_cold"] = {"bytes": g, "seconds": round(dt, 3), "MB_per_s": round(g / dt / 1e6, 1)}
    evict()
except Exception as e:
    out["error"] = repr(e)
emit()
PY_EOF
sha256sum "$RUN/bench.py"
echo "=== fincore before"; fincore "$H" 2>&1
echo "=== run"
timeout 900 "$PY" -I "$RUN/bench.py" "$H" 4096 > "$RUN/bench.out" 2> "$RUN/bench.err"; echo "bench_rc=$?"
cat "$RUN/bench.out"; echo "--- stderr (first 40 lines)"; head -40 "$RUN/bench.err"
echo "=== fincore after"; fincore "$H" 2>&1
cat /proc/pressure/io; cat /proc/loadavg
echo "=== end"
