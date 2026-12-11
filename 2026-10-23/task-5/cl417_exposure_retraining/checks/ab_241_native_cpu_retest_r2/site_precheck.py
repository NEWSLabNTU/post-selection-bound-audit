"""Check frozen site and package identity without loading site or candidate packages."""
import hashlib
import json
import os
import socket
import sys
import sysconfig
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def check(label, observed, expected):
    print(json.dumps({"precheck": label, "observed": observed, "expected": expected}, sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(label)


def main():
    check("isolated pre-site flags", [sys.flags.isolated, sys.flags.no_site, sys.flags.dont_write_bytecode], [1, 1, 1])
    check("process uid", os.getuid(), 1000090)
    config = json.loads((ROOT / "input.json").read_bytes())
    check("authority identity", config["authority"], {
        "path": "D:/Codex/2026-10-23/task-5/RULING_CL417_241_NATIVE_CPU_RETEST_r2.md",
        "sha256": "64d4532d8a24d78bcb2d04da3f5cbfa050ebf5375e3c878303c85b86a58c78c5",
    })
    check("approved process env", {name: os.environ.get(name) for name in config["process"]["env"]},
          config["process"]["env"])
    check("isolated network interfaces", [name for _, name in socket.if_nameindex()], ["lo"])
    bindings = config["contract"]["site_pth_bindings"]
    check("candidate purelib", sysconfig.get_path("purelib"), bindings["purelib"])
    scope = {"os": os, "hashlib": hashlib}
    excerpt = (ROOT / "entry_site.py").read_bytes()
    exec(compile(excerpt, str(ROOT / "entry_site.py"), "exec"), scope)
    record = scope["check_pth"](bindings)
    check("four site files", {name: row["sha256"] for name, row in record["files"].items()}, bindings["files"])
    for name, identity in config["package_identity"].items():
        path = Path(identity["path"])
        check(name + " canonical init file", str(path.resolve(strict=True)), str(path))
        check(name + " readable regular init file", path.is_file() and os.access(path, os.R_OK), True)
        check(name + " historical init SHA", scope["sha256_file"](path), identity["sha256"])


if __name__ == "__main__":
    main()
