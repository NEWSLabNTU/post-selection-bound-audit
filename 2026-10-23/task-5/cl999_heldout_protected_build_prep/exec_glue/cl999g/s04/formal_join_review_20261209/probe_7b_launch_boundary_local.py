"""Single local integration probe: actual launcher and actual entry log redirection."""
import hashlib
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import run_join_preserving_audit_pipe_UNSIGNED as launcher
from pc_launch_7b_once_UNSIGNED import reserve, AUDIT

HERE = Path(__file__).resolve().parent


def child(root):
    p = HERE / "join_entry.PC_AUDIT_UNSIGNED.py"
    spec = importlib.util.spec_from_file_location("candidate", p)
    entry = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = entry
    spec.loader.exec_module(entry)

    def probe(cfg, digest, priv, state):
        print("PRIVATE_STDOUT", flush=True)
        print("PRIVATE_STDERR", file=sys.stderr, flush=True)
        state["audit_stream"].write("AUDIT_LIVE\n")
        state["audit_stream"].flush()
        return 0

    entry.run = probe
    entry.write_public = lambda *args: None
    return launcher.run_with_audit_pipe(entry, [str(p), str(root / "unused-config"), "unused", str(root / "out")])


def parent():
    assert AUDIT == HERE.parents[3] / "access_log_ho7b" / "HO7B_LABEL_ACCESS_LOG.md"
    with tempfile.TemporaryDirectory(prefix="audit_fd_only_", dir=HERE) as folder:
        root = Path(folder)
        reserved = root / "dispatch.json"
        reserve(reserved, {"fixture": "local only"})
        original = reserved.read_bytes()
        try:
            reserve(reserved, {"fixture": "duplicate"})
        except FileExistsError:
            assert reserved.read_bytes() == original
        else:
            raise AssertionError("a second launch would be accepted")
        p = subprocess.run([sys.executable, "-B", __file__, "child", str(root)],
                           capture_output=True, encoding="utf-8", timeout=20)
        assert p.returncode == 0, (p.returncode, p.stderr)
        assert p.stdout == "AUDIT_LIVE\n", repr(p.stdout)
        assert not p.stderr, repr(p.stderr)
        raw_out = (root / "out/stdout.txt").read_bytes(); assert raw_out.rstrip(b"\r\n") == b"PRIVATE_STDOUT", repr(raw_out)
        raw_err = (root / "out/stderr.txt").read_bytes(); assert raw_err.rstrip(b"\r\n") == b"PRIVATE_STDERR", repr(raw_err)
    for path in ("join_entry.PC_AUDIT_UNSIGNED.py", "run_join_preserving_audit_pipe_UNSIGNED.py", "pc_launch_7b_once_UNSIGNED.py"):
        print(hashlib.sha256((HERE / path).read_bytes()).hexdigest(), path)
    print("LOCAL_PASS: actual entry redirection retained the separate audit stream; second reservation refused even without any begin entry.")


if __name__ == "__main__":
    sys.exit(child(Path(sys.argv[2])) if len(sys.argv) > 1 else parent())
