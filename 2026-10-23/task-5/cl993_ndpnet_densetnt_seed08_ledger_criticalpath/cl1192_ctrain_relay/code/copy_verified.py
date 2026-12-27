"""CL1156: copy the three derived DenseTNT files with their lists, 133 -> lab share -> 241, every landed byte checked. Reads no labels.

Usage: python3 -B copy_verified.py relay    <config.json> [seed]   on 133: source folder -> share; digest of the source file in <name>.relay.json
       python3 -B copy_verified.py land     <config.json> [seed]   on 241: share -> landing folder; digest of the landed file, read back from disk
       python3 -B copy_verified.py check    <config.json>          on 241: digests of all landed files again, against the relay receipts
       python3 -B copy_verified.py finalize <config.json>          on 241: LANDED_CL1156.json, only when every file has a matching receipt
Exit: 0 done; 3 a seed was not exported and verified, so not sent; 4 free space below the floor, nothing more written; 5 another file of the
same name is at the target; 6 digest or prefix differs; 7 a receipt is missing or does not match; 8 waited too long for the relay.
Never overwrites and never deletes: data goes to <name>.part, which is continued after a break (its bytes are first compared with the source)
and renamed when complete. A file already at the target is accepted only when it is byte for byte the source."""
import hashlib, json, os, sys, time
from pathlib import Path

CHUNK = 8 << 20
GATE_EVERY = 1 << 30
PARTS = ('first30.bin', 'windows.jsonl', 'manifest.json', 'source_receipt.json', 'verify.json')
now = lambda: time.strftime('%Y-%m-%dT%H:%M:%S%z')


def say(*a):
    print(now(), *a, flush=True)


def stop(code, text):
    say('STOP', code, text); sys.exit(code)


def names(seed):
    return [f'densetnt_{seed}_{p}' for p in PARTS]


def gate(cfg, target):
    """Free bytes of the target's file system, read before writing. cfg['test_free_bytes'] feeds a reading in the failure case only."""
    if cfg['floor_bytes'] is None:
        return None
    free = cfg.get('test_free_bytes')
    if free is None:
        v = os.statvfs(target); free = v.f_bavail * v.f_frsize
    if free < cfg['floor_bytes']:
        stop(4, f'free {free} below {cfg["floor_bytes"]} on {target}; nothing more is written')
    return free


def read(f, t):
    a = time.perf_counter(); b = f.read(CHUNK); t[0] += time.perf_counter() - a; return b


def digest(path, drop):
    """SHA-256 of the file as read from disk: with drop, the cached pages are given up first."""
    h = hashlib.sha256()
    with open(path, 'rb', buffering=0) as f:
        if drop:
            os.fsync(f.fileno()); os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
        while b := f.read(CHUNK):
            h.update(b)
    return h.hexdigest()


def same_bytes(a, b, limit=None):
    """True when the first `limit` bytes (default: all) of a and b are equal."""
    left = limit
    with open(a, 'rb') as x, open(b, 'rb') as y:
        while left is None or left > 0:
            n = CHUNK if left is None else min(CHUNK, left); p, q = x.read(n), y.read(n)
            if p != q:
                return False
            if not p:
                return left is None
            if left is not None:
                left -= len(p)
    return True


def copy_one(cfg, src, dst, expect=None):
    """Returns (bytes, sha256, seconds reading the source, seconds in all, bytes taken over from a .part, state, seconds of the read back).
    expect None: sha256 of the source as read. expect given: sha256 of the target read back from disk; it must equal expect before the rename."""
    size = src.stat().st_size; part = dst.with_name(dst.name + '.part'); t0 = time.perf_counter(); rd = [0.0]
    if dst.exists():
        if dst.stat().st_size != size or not same_bytes(src, dst):
            stop(5, f'{dst} exists and differs from the source; left as it is')
        a = time.perf_counter(); d = digest(dst if expect else src, bool(expect))
        if expect and d != expect:
            stop(6, f'{dst}: digest {d}, source {expect}')
        return size, d, None, time.perf_counter() - t0, 0, 'ACCEPTED_IDENTICAL', time.perf_counter() - a
    free = gate(cfg, dst.parent); have = part.stat().st_size if part.exists() else 0
    if have > size or (have and not same_bytes(src, part, have)):
        stop(6, f'{part} holds {have} bytes that are not the beginning of the source')
    h = hashlib.sha256(); since = 0
    with open(src, 'rb', buffering=0) as s:
        left = have                                       # the digest covers the whole source, also the part taken over
        while left:
            b = s.read(min(CHUNK, left)); h.update(b); left -= len(b)
        with open(part, 'ab') as d:
            while b := read(s, rd):
                h.update(b); d.write(b); since += len(b)
                if cfg.get('test_sleep'):
                    d.flush(); time.sleep(cfg['test_sleep'])
                if since >= GATE_EVERY:
                    free = gate(cfg, dst.parent); since = 0
            d.flush(); os.fsync(d.fileno())
    if part.stat().st_size != size:
        stop(6, f'{part} has {part.stat().st_size} bytes, source {size}')
    sec = time.perf_counter() - t0; a = time.perf_counter(); d = digest(part, True) if expect else h.hexdigest(); back = time.perf_counter() - a
    if expect and d != expect:
        stop(6, f'{part}: digest {d}, source {expect}; not renamed')
    if dst.exists():
        stop(5, f'{dst} appeared while copying')
    os.rename(part, dst)
    return size, d, rd[0], sec, have, 'COPIED', back


def put(path, doc):
    part = path.with_name(path.name + '.part')
    with open(part, 'w') as f:
        f.write(json.dumps(doc, indent=1)); f.flush(); os.fsync(f.fileno())
    if path.exists():
        stop(5, f'{path} exists')
    os.rename(part, path)


def relay(cfg, seeds):
    src, mid = Path(cfg['source']), Path(cfg['relay']); mid.mkdir(parents=True, exist_ok=True); held = []
    for seed in seeds:
        vf = src / f'densetnt_{seed}_verify.json'; v = json.loads(vf.read_text()) if vf.exists() else None
        m = json.loads((src / f'densetnt_{seed}_manifest.json').read_text()) if v else None
        if not v or v['differences'] != 0 or v['rows'] != cfg['rows'] or v['file_bytes'] != cfg['rows'] * 2933 or v['file_sha256'] != m['stream_sha256']:
            say('NOT_SENT', seed, 'no passed verification'); held.append(seed); continue
        want = {f'densetnt_{seed}_first30.bin': v['file_sha256'], f'densetnt_{seed}_windows.jsonl': m['windows_index']['sha256']}
        for n in names(seed):
            rc = mid / f'{n}.relay.json'
            if rc.exists():
                say('ALREADY', n); continue
            start = now(); size, sha, rd, sec, had, state, _ = copy_one(dict(cfg, floor_bytes=None), src / n, mid / n)
            if n in want and want[n] != sha:
                stop(6, f'{n}: source digest {sha}, exported {want[n]}')
            put(rc, dict(file=n, bytes=size, sha256=sha, digest_of='source file on 133', state=state, resumed_from=had, read_seconds=rd, seconds=sec, started=start, ended=now()))
            say('RELAYED', n, size, sha, f'seconds {sec:.1f} MB_per_s {size / 1e6 / max(sec, 1e-9):.1f} resumed_from {had} {state}')
    if held:
        stop(3, f'not sent: {held}')


def wait(path, limit, t0):
    while not path.exists():
        if time.time() - t0 > limit:
            stop(8, f'waited {limit} s for {path}')
        time.sleep(min(10, max(limit / 10, 0.1)))


def land(cfg, seeds):
    mid, dst, rec = Path(cfg['relay']), Path(cfg['landing']), Path(cfg['receipts'])
    for d in (dst, rec):
        gate(cfg, next(p for p in (d, *d.parents) if p.exists())); d.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    for seed in seeds:
        for n in names(seed):
            rc = rec / f'{n}.landed.json'
            if rc.exists():
                say('ALREADY', n); continue
            wait(mid / f'{n}.relay.json', cfg['wait_seconds'], t0); r = json.loads((mid / f'{n}.relay.json').read_text())
            if (mid / n).stat().st_size != r['bytes']:
                stop(6, f'{n}: share {(mid / n).stat().st_size} bytes, source {r["bytes"]}')
            start = now(); size, sha, rd, sec, had, state, back = copy_one(cfg, mid / n, dst / n, r['sha256']); free = gate(cfg, dst)
            os.chmod(dst / n, 0o444); st = (dst / n).stat()
            put(rc, dict(file=n, bytes=size, sha256_landed=sha, sha256_source=r['sha256'], digest_of='landed file on 241, read back after the cached pages were given up', mtime_ns=st.st_mtime_ns, state=state,
                         resumed_from=had, share_read_seconds=rd, seconds=sec, read_back_seconds=back, free_after=free, started=start, ended=now()))
            say('LANDED', n, size, sha, f'share_read_s {-1 if rd is None else rd:.1f} share_MB_per_s {0 if not rd else (size - had) / 1e6 / rd:.1f} copy_s {sec:.1f} read_back_s {back:.1f} resumed_from {had} {state}')


def landed(cfg, again):
    """Every file of every seed: receipt there, digests equal, size and time as in the receipt; with `again` the digest anew from disk."""
    mid, dst, rec = Path(cfg['relay']), Path(cfg['landing']), Path(cfg['receipts']); bad, files = [], {}
    for seed in cfg['seeds']:
        for n in names(seed):
            p, q = rec / f'{n}.landed.json', mid / f'{n}.relay.json'
            if not p.exists() or not q.exists() or not (dst / n).exists():
                bad.append(f'{n} missing'); continue
            a, b, st = json.loads(p.read_text()), json.loads(q.read_text()), (dst / n).stat()
            if not (a['sha256_landed'] == a['sha256_source'] == b['sha256'] and a['bytes'] == b['bytes'] == st.st_size and a['mtime_ns'] == st.st_mtime_ns):
                bad.append(f'{n} receipt, size or time differs')
            if again:
                d = digest(dst / n, True); say('CHECK', n, d, 'OK' if d == b['sha256'] else 'DIFFERENT')
                if d != b['sha256']:
                    bad.append(f'{n} digest differs')
            files[n] = dict(bytes=b['bytes'], sha256=b['sha256'])
    if bad:
        stop(7, '; '.join(bad))
    return files


def finalize(cfg):
    files = landed(cfg, False); out = Path(cfg['landing']) / 'LANDED_CL1156.json'
    if out.exists():
        stop(5, f'{out} exists')
    gate(cfg, out.parent)
    put(out, dict(task='CL1156', what='DenseTNT derived files, first 30 steps, three seeds', written=now(), landing=cfg['landing'], rows_per_seed=cfg['rows'], row_bytes=2933,
                  data={s: {n: files[n] for n in names(s)[:1]} for s in map(str, cfg['seeds'])}, lists={s: {n: files[n] for n in names(s)[1:]} for s in map(str, cfg['seeds'])}))
    os.chmod(out, 0o444); say('FINAL', out, digest(out, False), f'files {len(files)}')


if __name__ == '__main__':
    mode, cfg = sys.argv[1], json.loads(Path(sys.argv[2]).read_text()); seeds = [int(sys.argv[3])] if len(sys.argv) > 3 else cfg['seeds']
    say('START', mode, seeds, 'script', digest(__file__, False), 'config', digest(sys.argv[2], False))
    if mode == 'relay': relay(cfg, seeds)
    elif mode == 'land': land(cfg, seeds)
    elif mode == 'check': landed(cfg, True)
    elif mode == 'finalize': finalize(cfg)
    else: sys.exit(2)
    say('OK', mode, seeds)
