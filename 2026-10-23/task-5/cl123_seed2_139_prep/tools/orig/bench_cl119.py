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
