"""Rehearsal only: noise_share.py with the 4th shard write failing once as a NAS error would. Arguments as noise_share.py."""
import sys
import threading
import noise_share as s
real, lock, n = s.b.atomic_write_bytes, threading.Lock(), [0]
def failing(path, data):
    if path.endswith(".npz"):
        with lock:
            n[0] += 1
            k = n[0]
        if k >= 4:
            raise OSError(5, "stand-in NAS error", path)
    return real(path, data)
s.b.atomic_write_bytes = failing
try:
    s.main()
except (s.WriteFailed, OSError) as exc:
    print("NOISE_FILE_ERROR", repr(exc), flush=True)
    sys.exit(5)
