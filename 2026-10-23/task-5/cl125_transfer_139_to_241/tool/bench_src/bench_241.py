import json, multiprocessing as mp, os, subprocess, sys, time
# CL125 B1 on 241 (copied from CL123 bench_139.py, 24f257fc..., paths only): root 0001's 0.h5 on /mnt/evo (NVMe), cold cache before every mode.
# CL123 header: CL123 B1 (copied from CL119 bench.py, ed035b46..., and changed for 139): root 0001's 0.h5 on /mnt/wd (HDD), cold cache before every mode.
# argv: H N SEED2_MANIFEST SEED1_MANIFEST.  Modes: seq_1proc, seq_4proc (file order), rand_1proc, rand_4proc (seed-2 order), raw_seq_2GiB.
H = sys.argv[1]
N = int(sys.argv[2])
SEED2_MANIFEST, SEED1_MANIFEST = sys.argv[3], sys.argv[4]
BATCH = 128
WORKERS = 4
out = {"h5": H, "n_per_mode": N, "modes": {}}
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

def fincore_pages():
    p = subprocess.run(["fincore", "--bytes", "--noheadings", "--output", "PAGES", H], stdin=subprocess.DEVNULL, capture_output=True, text=True)
    try:
        return int(p.stdout.split()[0])
    except (IndexError, ValueError):
        return "unknown: rc=%s out=%r err=%r" % (p.returncode, p.stdout[:200], p.stderr[:200])

def cold():
    """evict, then fincore; once more if any page is left. Returns the pages fincore saw last."""
    evict()
    pages = fincore_pages()
    if pages != 0:
        evict()
        pages = fincore_pages()
    return pages

def physical_order():
    t0 = time.time()
    names, none_count = [], 0
    offsets = {}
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
            offsets[n] = best
    rows.sort()
    names = [n for _, n in rows]
    return names, len(keys), none_count, time.time() - t0, offsets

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

def manifest_keys(path):
    with open(path, "rb") as fh:
        return [json.loads(x)["record_key"] for x in fh if x.strip()]

def one(label, names, procs):
    pages = cold()
    if procs == 1:
        b, dt = timed(read_samples, names)
    else:
        ctx = mp.get_context("fork")
        t = time.time()
        with ctx.Pool(procs) as p:
            res = p.map(read_samples, worker_lists(names))
        dt = time.time() - t
        b = sum(res)
    out["modes"][label] = {"samples": len(names), "procs": procs, "seconds": round(dt, 3), "samples_per_s": round(len(names) / dt, 1),
                           "MB_per_s": round(b / dt / 1e6, 1), "bytes": b, "fincore_pages_before": pages}

try:
    names, total, none_count, t_meta, offsets = physical_order()
    out.update({"groups": total, "groups_without_offset": none_count, "metadata_pass_s": round(t_meta, 3)})
    if len(names) < N:
        out["error"] = "not enough groups"; emit(); sys.exit(0)
    seed1 = manifest_keys(SEED1_MANIFEST)
    out["file_order_equals_seed1_manifest_order"] = names == seed1
    out["file_order_positions_equal_to_seed1"] = sum(1 for a, b in zip(names, seed1) if a == b)
    try:
        seed2 = manifest_keys(SEED2_MANIFEST)
        out["seed2_order_source"] = "S4 manifest (order diagnostic): %s" % SEED2_MANIFEST
    except (OSError, ValueError, KeyError) as e:
        perm = np.random.RandomState(20261007).permutation(len(names))
        seed2 = [sorted(names)[i] for i in perm]
        out["seed2_order_source"] = "fallback numpy.random.RandomState(20261007).permutation over the sorted group names (not the file_list.pkl order): %r" % (e,)
    if sorted(seed2) != sorted(names):
        out["error"] = "the seed-2 order does not hold the groups of the file"; emit(); sys.exit(0)
    pos = {n: i for i, n in enumerate(names)}
    rand = seed2[:N]
    p = [pos[n] for n in rand]
    jumps = sorted(abs(b - a) for a, b in zip(p, p[1:]))
    out["seed2_first_n_positions"] = {"min": min(p), "max": max(p), "distinct": len(set(p)), "median_jump_groups": jumps[len(jumps) // 2],
                                      "adjacent_steps": sum(1 for j in jumps if j == 1), "first10": p[:10],
                                      "first10_offsets": [offsets[n] for n in rand[:10]]}
    seq = names[:N]
    one("seq_1proc", seq, 1)
    one("rand_1proc", rand, 1)
    one("seq_4proc", seq, WORKERS)
    one("rand_4proc", rand, WORKERS)
    pages = cold()
    L = 2 << 30
    g, dt = timed(raw_seq, 4 << 30, L)
    out["modes"]["raw_seq_2GiB"] = {"bytes": g, "seconds": round(dt, 3), "MB_per_s": round(g / dt / 1e6, 1), "fincore_pages_before": pages}
    out["fincore_pages_at_end"] = cold()
except Exception as e:
    out["error"] = repr(e)
emit()
