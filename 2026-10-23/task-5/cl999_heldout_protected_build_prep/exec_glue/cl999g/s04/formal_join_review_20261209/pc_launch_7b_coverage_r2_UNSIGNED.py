"""Unsigned PC dispatcher for CL999G. Never run before owner release."""
import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
from datetime import datetime

from pc_audit_relay_candidate import pc_bridge

HERE = Path(__file__).resolve().parent
TASK = HERE.parents[3]
AUDIT = TASK / "access_log_ho7b" / "HO7B_LABEL_ACCESS_LOG.md"
RECEIPT = HERE / "HO7B_DISPATCH_COVERAGE_R2_ONCE_RECEIPT.json"
PRIOR_RECEIPT = HERE / "HO7B_DISPATCH_ONCE_RECEIPT.json"
root = "/home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2"
python = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
reader_code = HERE.parents[1] / "code"
hex64 = re.compile(r"[0-9a-f]{64}")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def reserve(path, payload):
    with path.open("x", encoding="utf-8") as out:
        json.dump(payload, out, sort_keys=True)
        out.write("\n")
        out.flush()
        os.fsync(out.fileno())


def main(path, expected):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("owner-bound dispatch bytes differ")
    binding = json.loads(raw)
    if binding.get("state") != "OWNER_AUTHORIZED_ONE_RUN":
        raise RuntimeError("the draft is not authorized")
    keys = ["config_sha256", "release_sha256", "reader_sha256", "seal_sha256",
            "code_manifest_sha256", "pc_audit_initial_sha256"]
    if any(not isinstance(binding.get(key), str) or not hex64.fullmatch(binding[key]) for key in keys):
        raise RuntimeError("complete approved digests required")
    sys.path.insert(0, str(reader_code))
    import ho7b_join_reader as r
    if r.own_sha256() != binding["reader_sha256"]:
        raise RuntimeError("PC reader bytes differ")
    initial = AUDIT.stat()
    identity = (initial.st_dev, initial.st_ino)

    def audit_identity():
        stat = AUDIT.stat()
        return stat.st_dev, stat.st_ino

    class BoundLog(r.AccessLog):
        def begin(self, *args):
            if audit_identity() != identity or sha(AUDIT) != binding["pc_audit_initial_sha256"]:
                raise RuntimeError("designated original PC log changed or is absent")
            return super().begin(*args)

        def finish(self, *args):
            if audit_identity() != identity:
                raise RuntimeError("designated original PC log was replaced")
            return super().finish(*args)

    log = BoundLog(AUDIT)
    if sha(AUDIT) != binding["pc_audit_initial_sha256"] or log._entries() != ([], []):
        raise RuntimeError("only the signed pristine original PC log is eligible")

    remote = ("set -eu; cd " + shlex.quote(root) + "; "
              + "printf '%s\\n' " + shlex.quote(binding["code_manifest_sha256"] + "  CODE_SHA256.txt")
              + " | sha256sum -c --status -; (cd code && sha256sum -c --status ../CODE_SHA256.txt); "
              + "exec env CUDA_VISIBLE_DEVICES= " + shlex.join([python, "-I", "-B", "-u",
                 root + "/code/run_join_preserving_audit_pipe_UNSIGNED.py",
                 root + "/REAL_BINDING_PC_AUDIT.json", binding["config_sha256"], root + "/private_once"]))
    command = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
               "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15", "-o",
               "ServerAliveCountMax=4", "thsxw@10.4.42.241", remote]
    if hashlib.sha256(remote.encode()).hexdigest() != binding.get("command_sha256"):
        raise RuntimeError("exact remote invocation does not match signed dispatch")
    if sha(PRIOR_RECEIPT) != binding.get("prior_spent_receipt_sha256"):
        raise RuntimeError("original spent receipt differs")
    reserve(RECEIPT, {"dispatch_sha256": expected, "spent_at": datetime.now().astimezone().isoformat(),
                      "command_sha256": binding["command_sha256"]})
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8") as child:
        return pc_bridge(child, log, [binding[k] for k in keys[1:4]], sys.stdout)


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1]), sys.argv[2]))
