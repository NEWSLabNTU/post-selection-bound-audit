"""Local failure-path tests for readonly_server_probe_v2 (no SSH).

1. Shell semantics: the exact remote command string runs in WSL /bin/sh with PATH shims that make ps, the
   first nvidia-smi, or the second nvidia-smi fail; each must give a nonzero status and stop there.
2. Python handling: nonzero SSH exit, timeout with partial output, and startup error each write a complete
   record and return nonzero, with exactly one runner call.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import readonly_server_probe_v2 as probe  # noqa: E402

REPORT = {}


def wsl_shell(fail):
    """Run the probe's remote command through WSL sh with shims; `fail` names the command that fails."""
    shims = {"ps": "echo PSOK", "nvidia-smi": 'case "$1" in --query-gpu*) echo GPUOK;; *) echo APPSOK;; esac'}
    if fail == "ps":
        shims["ps"] = "exit 3"
    elif fail == "gpu":
        shims["nvidia-smi"] = 'case "$1" in --query-gpu*) exit 4;; *) echo APPSOK;; esac'
    elif fail == "apps":
        shims["nvidia-smi"] = 'case "$1" in --query-gpu*) echo GPUOK;; *) exit 5;; esac'
    setup = " && ".join("printf '%%s\\n' '#!/bin/sh' '%s' > $D/%s && chmod +x $D/%s" % (body.replace("'", "'\\''"), name, name)
                        for name, body in shims.items())
    script = "D=$(mktemp -d) && %s && PATH=$D:/usr/bin:/bin %s; echo EXIT=$?" % (setup, probe.REMOTE)
    done = subprocess.run(["wsl.exe", "-e", "sh", "-c", script], capture_output=True, timeout=60)
    return done.stdout.decode("utf-8", "replace")


class Result:
    def __init__(self, code, stdout=b"", stderr=b""):
        self.returncode, self.stdout, self.stderr = code, stdout, stderr


def run_case(label, runner):
    calls = []

    def counted(*args, **kwargs):
        calls.append(args)
        return runner(*args, **kwargs)

    name = "TEST_%s_%x" % (label, time.time_ns() % 0xffffff)
    code = probe.main(name, argv=["ssh-placeholder"], runner=counted)
    record = json.loads((HERE / "SERVER_PROBES" / name / "PROBE.json").read_bytes())
    return code, record, len(calls)


def main():
    shell = {fail: wsl_shell(fail) for fail in ("none", "ps", "gpu", "apps")}
    assert "PSOK" in shell["none"] and "GPUOK" in shell["none"] and "APPSOK" in shell["none"] and "EXIT=0" in shell["none"]
    assert "EXIT=3" in shell["ps"] and "GPUOK" not in shell["ps"], shell["ps"]
    assert "EXIT=4" in shell["gpu"] and "APPSOK" not in shell["gpu"], shell["gpu"]
    assert "EXIT=5" in shell["apps"], shell["apps"]
    REPORT["shell_semantics"] = {key: value.strip().splitlines()[-1] for key, value in shell.items()}

    def nonzero(*a, **k):
        return Result(255, b"", b"ssh: connect to host failed")

    def timeout(*a, **k):
        raise subprocess.TimeoutExpired("ssh", 90, output=b"PARTIAL", stderr=b"late")

    def startup(*a, **k):
        raise OSError("ssh.exe not found")

    def success(*a, **k):
        return Result(0, b"ok", b"")

    for label, runner, outcome in (("nonzero", nonzero, "NONZERO_EXIT"), ("timeout", timeout, "TIMEOUT"),
                                   ("startup", startup, "STARTUP_ERROR"), ("success", success, "COMPLETED")):
        code, record, calls = run_case(label, runner)
        assert record["outcome"] == outcome and calls == 1, (label, record)
        assert (code == 0) == (outcome == "COMPLETED"), (label, code)
        if label == "timeout":
            assert (HERE / "SERVER_PROBES" / record["label"] / "stdout.txt").read_bytes() == b"PARTIAL"
        REPORT[label] = {"outcome": record["outcome"], "exit": code, "runner_calls": calls}
    REPORT["status"] = "PASS"
    print(json.dumps(REPORT, indent=1))


if __name__ == "__main__":
    main()
