"""Short-path launcher for the initialized clock-v2 policy-copy test.

Attempt 1 is preserved.  It opened the copied policy but Windows rejected a
deep runner evidence filename before SSH.  This launcher runs the unchanged v1
test in a short, automatically removed workspace temp directory, then copies
only its top-level audit artifacts into the requested evidence directory.  The
runner record tree is deliberately not copied because it recreates the host
path-length problem; the v1 test result records the reached SSH boundary.
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROJECT = Path(r"D:\Codex\Skillformer")
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import test_initialized_clock_v2_policy_copy_to_ssh_boundary_v1 as v1


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("evidence_dir")
    parser.add_argument("review_response_sha256")
    args = parser.parse_args(argv)
    evidence = Path(args.evidence_dir).resolve()
    if not evidence.is_dir() or evidence.is_symlink() or any(evidence.iterdir()):
        raise RuntimeError("final evidence directory must exist, be plain and empty")

    temp_name = None
    with tempfile.TemporaryDirectory(dir=str(PROJECT), prefix="clockv2_") as temp:
        temp_root = Path(temp)
        temp_name = temp_root.name
        result = v1.main([str(temp_root), args.review_response_sha256])
        if result != 0:
            return result
        for source in sorted(temp_root.iterdir(), key=lambda path: path.name):
            if source.name == "records":
                continue
            if not source.is_file() or source.is_symlink():
                raise RuntimeError("unexpected top-level test artifact: %s" % source)
            target = evidence / source.name
            if os.path.lexists(target):
                raise RuntimeError("final evidence target already exists: %s" % target)
            shutil.copyfile(source, target)
    if temp_name is None or (PROJECT / temp_name).exists():
        raise RuntimeError("short test temp root was not removed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
