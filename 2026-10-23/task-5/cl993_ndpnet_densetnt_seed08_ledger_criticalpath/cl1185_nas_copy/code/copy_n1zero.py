"""CL1185 section 5 step 1 on 118: copies the 36 result files of DenseTNT's zero-amplitude N1 from / to the NAS and verifies them. Copies only: the source is opened read-only, nothing is deleted or renamed outside the new NAS folder.
Usage: copy_n1zero.py <source job folder> <new NAS folder> <out folder for the records> <MB per s>
Per shard named by done/: source digest while copying (compared with the digest the entry recorded in receipt.json when the shard was made), written as .part, flushed, renamed. When all are there: every NAS file is read back from the NAS (cached pages dropped first) and digested. One line per file; MANIFEST.tsv: host path, NAS path, bytes, sha256.
Exit 0 all 36 equal three ways; 2 the list or a source digest is not as recorded; 3 a read-back differs."""
import hashlib, json, os, sys, time
from pathlib import Path
Z, N, O, rate = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), float(sys.argv[4]) * 1e6; B = 8 << 20; say = lambda *a: print(time.strftime('%FT%T%z'), *a, flush=True)
tags = [f'{s}_s{k:02d}' for s in (20261006, 20261007, 20261008) for k in range(12)]; have = sorted(p.name for p in (Z / 'done').iterdir() if '_s' in p.name); runs = {t: Path((Z / 'done' / t).read_text().split()[1]) for t in tags}
if have != sorted(tags) or len(set(runs.values())) != 36 or any(r.parent != Z / 'runs' or not r.name.startswith(t + '_') for t, r in runs.items()): say('COPY_END rc=2 the list of shards is not the 36 expected'); sys.exit(2)
want = {t: json.loads((r / 'receipt.json').read_text())['arms']['N1_0'] for t, r in runs.items()}
def pace(t0, n): w = n / rate - (time.time() - t0); w > 0 and time.sleep(w)
N.mkdir(); O.mkdir(); rows, bad = [], 0
for t in tags:
    src, dst = runs[t] / 'N1_0.sqlite', N / 'runs' / runs[t].name / 'N1_0.sqlite'; dst.parent.mkdir(parents=True); h, n, t0 = hashlib.sha256(), 0, time.time(); before = src.stat()
    with src.open('rb') as f, (dst.parent / 'N1_0.sqlite.part').open('xb') as g:
        while b := f.read(B): h.update(b); g.write(b); n += len(b); pace(t0, n)
        g.flush(); os.fsync(g.fileno())
    (dst.parent / 'N1_0.sqlite.part').rename(dst); d, after = h.hexdigest(), src.stat(); ok = d == want[t]['sha256'] and n == want[t]['sqlite_bytes'] == before.st_size == after.st_size == dst.stat().st_size and before.st_mtime_ns == after.st_mtime_ns; bad += not ok
    rows.append([str(src), str(dst), n, d]); say('COPIED', t, n, d, 'equals the digest the entry recorded' if ok else 'NOT THE RECORDED DIGEST', f'{n / (time.time() - t0) / 1e6:.0f} MB/s')
if bad: say('COPY_END rc=2'); sys.exit(2)
for src, dst, n, d in rows:
    h, m, t0 = hashlib.sha256(), 0, time.time()
    with open(dst, 'rb') as f:
        os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
        while b := f.read(B): h.update(b); m += len(b); pace(t0, m)
    ok = h.hexdigest() == d and m == n; bad += not ok; say('READ_BACK', Path(dst).parent.name, m, h.hexdigest(), 'SAME' if ok else 'DIFFERS', f'{m / (time.time() - t0) / 1e6:.0f} MB/s')
text = ''.join('\t'.join(map(str, r)) + '\n' for r in rows); (O / 'MANIFEST.tsv').open('x').write(text); (N / 'MANIFEST.tsv').open('x').write(text); x = bytearray(Path(rows[0][0]).open('rb').read(B)); one = hashlib.sha256(x).digest(); x[12345] ^= 1
say('TOTAL files', len(rows), 'bytes', sum(r[2] for r in rows), 'manifest sha256', hashlib.sha256(text.encode()).hexdigest(), 'one byte changed gives another digest', hashlib.sha256(x).digest() != one); say(f'COPY_END rc={3 if bad else 0}'); sys.exit(3 if bad else 0)
