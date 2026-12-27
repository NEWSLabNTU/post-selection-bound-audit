from pathlib import Path
X = Path(__file__).resolve().parent
t = (X / 'receive241.py').read_text('utf-8')
for a, b in (("Usage: receive241.py <plan.json>\"\"\"", "Usage: receive241_r2.py <plan.json>\nSupersedes receive241.py (kept): four files at a time, and the files of a piece are synced together at its end; it goes on where that one stopped.\"\"\""),
             ("import time\nfrom pathlib import Path\n", "import time\nfrom concurrent.futures import ThreadPoolExecutor\nfrom pathlib import Path\n"),
             ("def drop(f):\n    os.fsync(f.fileno())\n    if hasattr(os, 'posix_fadvise'):\n        os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)\n",
              "def settle(path):\n    \"\"\"On the disk, and out of memory: what is hashed later comes from the disk.\"\"\"\n    with open(path, 'rb+', buffering=0) as f:\n        os.fsync(f.fileno())\n        if hasattr(os, 'posix_fadvise'):\n            os.posix_fadvise(f.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)\n"),
             ("            n += len(x)\n        drop(b)\n", "            n += len(x)\n"),
             ("                    got = {b: take(shared / name / b, home / name / b, a) for a, b in rows}\n",
              "                    with ThreadPoolExecutor(4) as pool:\n                        got = dict(zip([b for _, b in rows], pool.map(lambda r: take(shared / name / r[1], home / name / r[1], r[0]), rows)))\n"
              "                        list(pool.map(lambda r: settle(home / name / r[1]), rows))\n")):
    assert t.count(a) == 1, a[:50]
    t = t.replace(a, b)
(X / 'receive241_r2.py').write_text(t, 'utf-8', newline='\n')
u = (X / 'try_transfer.py').read_text('utf-8')
assert u.count("'receive241.py'") == 3, u.count("'receive241.py'")
u = u.replace("'receive241.py'", "'receive241_r2.py'")
(X / 'try_transfer_r2.py').write_text(u, 'utf-8', newline='\n')
