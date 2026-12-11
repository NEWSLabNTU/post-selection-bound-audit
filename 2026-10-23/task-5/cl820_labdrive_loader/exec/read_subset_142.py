import hashlib
import json
import os
import pwd
import stat
import sys
from pathlib import Path


ROOT = Path("/tmp3/thsxw_cl722_mtr_trial_20261128/sample1024")
FILES = ("0.h5", "file_list.pkl")


def main():
    if pwd.getpwuid(os.geteuid()).pw_name != "thsxw" or ROOT.resolve(strict=True) != ROOT:
        raise RuntimeError("142 source identity or canonical path differs")
    if os.environ.get("CUDA_VISIBLE_DEVICES") != "":
        raise RuntimeError("CUDA visibility differs")
    binding = json.loads(sys.argv[1])
    if set(binding) != set(FILES):
        raise ValueError("Subset binding names differ")
    for name in FILES:
        expected = binding[name]
        descriptor = os.open(ROOT / name, os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(descriptor, "rb") as stream:
            before = os.fstat(stream.fileno())
            if not stat.S_ISREG(before.st_mode) or before.st_size != expected["bytes"]:
                raise ValueError(f"Bound source metadata differs: {name}")
            digest = hashlib.sha256()
            size = 0
            while size < expected["bytes"]:
                chunk = stream.read(min(2**20, expected["bytes"] - size))
                if not chunk:
                    raise EOFError(f"Bound source ended early: {name}")
                digest.update(chunk)
                size += len(chunk)
                sys.stdout.buffer.write(chunk)
            after = os.fstat(stream.fileno())
            observed = {"bytes": size, "sha256": digest.hexdigest()}
            print(json.dumps({"source": str(ROOT / name), "host": os.uname().nodename,
                              "observed": observed, "expected": expected}), file=sys.stderr, flush=True)
            if (after.st_size, after.st_mtime_ns, after.st_ctime_ns) != (before.st_size, before.st_mtime_ns, before.st_ctime_ns):
                raise ValueError(f"Source changed while streamed: {name}")
            if observed != expected:
                raise ValueError(f"Bound source digest differs: {name}")


if __name__ == "__main__":
    main()
