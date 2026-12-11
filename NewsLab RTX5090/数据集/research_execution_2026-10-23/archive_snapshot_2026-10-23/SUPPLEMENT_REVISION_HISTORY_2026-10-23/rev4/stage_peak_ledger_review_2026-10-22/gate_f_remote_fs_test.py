import ctypes, datetime, errno, json, os, shutil, sys
from pathlib import Path

import h5py
import numpy as np

ROOT = Path("/mnt/disk1/thsxw/unitraj_av2_v1")
stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
TEST = ROOT / (".gate_f_fs_test_" + stamp)
MAX_LIVE = 16 * 1024 * 1024
result = {"schema": "gate-f-fs-synthetic-v1", "test_dir": str(TEST), "max_live_bytes": MAX_LIVE}

try:
    TEST.mkdir(mode=0o700)
    staging = TEST / "staging"
    published = TEST / "published"
    staging.mkdir(); published.mkdir()
    result["same_device"] = len({ROOT.stat().st_dev, staging.stat().st_dev, published.stat().st_dev}) == 1

    src = staging / "payload.bin"
    with open(src, "xb") as f:
        f.write(b"x" * (1024 * 1024)); f.flush(); os.fsync(f.fileno())
    st = src.stat()
    result["file_bytes"] = st.st_size
    result["allocated_bytes"] = st.st_blocks * 512
    result["statvfs_frsize"] = os.statvfs(TEST).f_frsize

    libc = ctypes.CDLL(None, use_errno=True)
    renameat2 = libc.renameat2
    renameat2.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint]
    renameat2.restype = ctypes.c_int
    dst = published / "payload.bin"
    rc = renameat2(-100, os.fsencode(src), -100, os.fsencode(dst), 1)
    if rc != 0: raise OSError(ctypes.get_errno(), "initial renameat2 failed")
    result["renameat2_noreplace"] = dst.is_file() and not src.exists()

    collision = staging / "collision.bin"
    collision.write_bytes(b"new")
    rc = renameat2(-100, os.fsencode(collision), -100, os.fsencode(dst), 1)
    err = ctypes.get_errno()
    result["no_clobber_errno"] = err
    result["no_clobber"] = rc == -1 and err in (errno.EEXIST, errno.ENOTEMPTY) and dst.stat().st_size == 1024 * 1024

    safe = TEST / "safe-target"; safe.write_bytes(b"safe")
    link = staging / "link"; link.symlink_to(safe)
    symlink_rejected = False
    try:
        fd = os.open(link, os.O_WRONLY | os.O_NOFOLLOW)
        os.close(fd)
    except OSError as exc:
        symlink_rejected = exc.errno == errno.ELOOP
    result["symlink_rejected"] = symlink_rejected and safe.read_bytes() == b"safe"

    with h5py.File("synthetic.h5", "w", driver="core", backing_store=False) as h:
        h.create_dataset("x", data=np.arange(1024, dtype=np.int64))
        h.flush(); image = h.id.get_file_image()
    if len(image) > MAX_LIVE: raise RuntimeError("HDF5 image exceeded cap")
    h5path = staging / "synthetic.h5"
    with open(h5path, "xb") as f:
        f.write(image); f.flush(); os.fsync(f.fileno())
    with h5py.File(h5path, "r") as h:
        result["hdf5_readable"] = int(h["x"][-1]) == 1023
    result["hdf5_image_bytes"] = len(image)

    for d in (staging, published, TEST):
        fd = os.open(d, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0)); os.fsync(fd); os.close(fd)
    result["fsync"] = True
    required = ["same_device", "renameat2_noreplace", "no_clobber", "symlink_rejected", "hdf5_readable", "fsync"]
    result["passed"] = all(result[k] for k in required)
    print(json.dumps(result, sort_keys=True))
    if not result["passed"]: raise RuntimeError("one or more checks failed")
    shutil.rmtree(TEST)
    print(json.dumps({"cleanup": "completed", "test_dir": str(TEST), "exists_after": TEST.exists()}, sort_keys=True))
except Exception as exc:
    result["passed"] = False
    result["error"] = repr(exc)
    print(json.dumps(result, sort_keys=True))
    print(json.dumps({"cleanup": "retained_on_failure", "test_dir": str(TEST), "exists_after": TEST.exists()}, sort_keys=True))
    sys.exit(1)
