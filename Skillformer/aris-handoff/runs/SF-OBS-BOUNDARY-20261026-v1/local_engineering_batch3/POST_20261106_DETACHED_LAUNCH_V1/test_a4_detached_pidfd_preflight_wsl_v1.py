"""Exercise the remote preflight refusal and filesystem proof on local WSL."""
import errno
import io
import json
import os
import sys
import tempfile
import time
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "POST_20261106_SHARED_GPU_V1")]
import a4_detached_process_v3 as proc
import a4_detached_remote_v4 as remote


def main():
    proc.supported()
    with tempfile.TemporaryDirectory(prefix="a4_nonstart_") as scratch:
        parent = Path(scratch)
        name = "a4_test_pidfd_preflight"
        root = parent / name
        target = {"entry": name, "plan_sha256": "a" * 64, "remote_root": str(root),
                  "marker": name + ":1:" + "b" * 32}
        config = {"entry": name, "action": "task-launch", "plan_sha256": target["plan_sha256"],
                  "target": target, "transport_seconds": 3, "return_bytes": 65536,
                  "cutoff": "2099-01-01T00:00:00+00:00"}

        def refuse():
            output = io.BytesIO()
            with patch.object(remote.base, "WORK", str(parent)), \
                    patch.object(proc, "supported", side_effect=OSError(errno.ENOSYS, "synthetic refusal")), \
                    patch.object(remote, "launch") as launch, patch.object(remote.subprocess, "Popen") as spawn, \
                    patch.dict(os.environ, {"SF_A4_MONOTONIC_ORIGIN": str(time.monotonic())}), \
                    patch.object(sys, "stdout", SimpleNamespace(buffer=output)):
                assert remote.run(config) == 2
                launch.assert_not_called()
                spawn.assert_not_called()
            wire = json.loads(output.getvalue())
            assert wire["outcome"] == "LAUNCH_REFUSED" and wire["target"] == target
            return wire

        proof = refuse()["never_started"]
        assert proof == {"schema": remote.NEVER_STARTED_SCHEMA, "phase": "PIDFD_PREFLIGHT",
                         "task_root_absent": True, "marker_child_spawned": False}
        assert not os.path.lexists(root)
        root.mkdir()
        assert "never_started" not in refuse() and root.is_dir()
        root.rmdir()
        root.symlink_to(parent / "missing", target_is_directory=True)
        assert "never_started" not in refuse() and root.is_symlink()
        root.unlink()
        with patch.object(remote.os, "open", side_effect=PermissionError(errno.EACCES, "synthetic unreadable")):
            assert "never_started" not in refuse() and not os.path.lexists(root)

    result = {"status": "PASS", "python": sys.executable, "python_version": sys.version.split()[0],
              "pidfd_backend": "native" if proc.native_pidfd() else "libc.syscall",
              "remote_proof_only_for_absent_root": True, "existing_symlink_unreadable_rejected": True,
              "refusal_did_not_enter_launch_or_spawn": True}
    path = HERE / "test-evidence" / f"WSL_PIDFD_PREFLIGHT_{time.time_ns()}.json"
    with path.open("xb") as stream:
        stream.write(proc.canonical(result))
    print(path)


if __name__ == "__main__":
    main()
