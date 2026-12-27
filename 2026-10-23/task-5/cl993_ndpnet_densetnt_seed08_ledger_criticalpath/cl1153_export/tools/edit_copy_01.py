"""copy_verified.py: the landed bytes are read back and compared while still named .part, then renamed. must_fail: T1 keeps the file time, T1b also checks that no finished file is left."""
from pathlib import Path
C = Path(__file__).resolve().parents[1] / 'code_cl1156'
def sub(name, pairs):
    p = C / name; s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a); s = s.replace(a, b)
    p.write_bytes(s.encode()); print(name, 'edited', len(pairs))
sub('copy_verified.py', [
 ("def copy_one(cfg, src, dst):\n    \"\"\"Returns (bytes, sha256 of the source as read, seconds reading the source, seconds in all, bytes taken over from a .part, state).\"\"\"",
  "def copy_one(cfg, src, dst, expect=None):\n    \"\"\"Returns (bytes, sha256, seconds reading the source, seconds in all, bytes taken over from a .part, state, seconds of the read back).\n    expect None: sha256 of the source as read. expect given: sha256 of the target read back from disk; it must equal expect before the rename.\"\"\""),
 ("        return size, digest(src, False), None, time.perf_counter() - t0, 0, 'ACCEPTED_IDENTICAL'",
  "        a = time.perf_counter(); d = digest(dst if expect else src, bool(expect))\n        if expect and d != expect:\n            stop(6, f'{dst}: digest {d}, source {expect}')\n        return size, d, None, time.perf_counter() - t0, 0, 'ACCEPTED_IDENTICAL', time.perf_counter() - a"),
 ("    if dst.exists():\n        stop(5, f'{dst} appeared while copying')\n    os.rename(part, dst)\n    return size, h.hexdigest(), rd[0], time.perf_counter() - t0, have, 'COPIED'",
  "    sec = time.perf_counter() - t0; a = time.perf_counter(); d = digest(part, True) if expect else h.hexdigest(); back = time.perf_counter() - a\n    if expect and d != expect:\n        stop(6, f'{part}: digest {d}, source {expect}; not renamed')\n    if dst.exists():\n        stop(5, f'{dst} appeared while copying')\n    os.rename(part, dst)\n    return size, d, rd[0], sec, have, 'COPIED', back"),
 ("size, sha, rd, sec, had, state = copy_one(dict(cfg, floor_bytes=None), src / n, mid / n)", "size, sha, rd, sec, had, state, _ = copy_one(dict(cfg, floor_bytes=None), src / n, mid / n)"),
 ("start = now(); size, via, rd, sec, had, state = copy_one(cfg, mid / n, dst / n); free = gate(cfg, dst)\n            a = time.perf_counter(); sha = digest(dst / n, True); back = time.perf_counter() - a\n            if sha != r['sha256']:\n                stop(6, f'{n}: landed digest {sha}, source {r[\"sha256\"]}')\n",
  "start = now(); size, sha, rd, sec, had, state, back = copy_one(cfg, mid / n, dst / n, r['sha256']); free = gate(cfg, dst)\n"),
])
sub('must_fail_cl1156.py', [
 ("flip = lambda p, k: (os.chmod(p, 0o644), (lambda b: (b.__setitem__(k, b[k] ^ 1), Path(p).write_bytes(b)))(bytearray(Path(p).read_bytes())))",
  "\n\ndef flip(p, k):\n    \"\"\"One bit of byte k changed; the file keeps its time, so only a digest can tell.\"\"\"\n    st = os.stat(p); os.chmod(p, 0o644); b = bytearray(Path(p).read_bytes()); b[k] ^= 1; Path(p).write_bytes(b); os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))\n\n"),
 ("landing stops, no receipt, no marker', (run(r, 'land'), (r / 'receipts' / f'{big}.landed.json').exists(), run(r, 'finalize'), mark(r)), (6, False, 7, False))",
  "landing stops, no finished file, no receipt, no marker', (run(r, 'land'), (r / 'land' / big).exists(), (r / 'receipts' / f'{big}.landed.json').exists(), run(r, 'finalize'), mark(r)), (6, False, False, 7, False))"),
])
