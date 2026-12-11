"""Process isolation and sealed output for the CL770 synthetic evaluation."""
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys


STAGE_ORDER = ("prepare", "mx_f3", "my_f3", "mx_score", "my_score",
               "mx_reconcile", "my_reconcile", "trigger", "p6")
PUBLIC_STATES = {"pass", "fail", "not_run", "integrity_stop", "precision_undetermined"}
PUBLIC_COUNT_KEYS = {"windows", "actions", "recordings", "days", "truth_windows",
                     "files", "checked", "invalid_windows", "missing_days"}
NAME = re.compile(r"[a-z][a-z0-9_-]+\Z")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def write_once(path, data):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def public_status(stage, status, counts=None):
    counts = {} if counts is None else counts
    require(stage in STAGE_ORDER and status in PUBLIC_STATES, "invalid public status")
    require(set(counts) <= PUBLIC_COUNT_KEYS and all(type(count) is int and count >= 0 for count in counts.values()),
            "restricted fields in public output")
    return {"stage": stage, "status": status, "counts": counts}


@dataclass(frozen=True)
class Stage:
    name: str
    command: tuple


class SealedRun:
    def __init__(self, root):
        root = Path(root)
        parent = root.parent.resolve(strict=True)
        require(os.name == "posix" and root.is_absolute() and parent == root.parent and NAME.fullmatch(root.name),
                "sealed root must have a canonical trusted parent")
        root.mkdir(mode=0o700)
        require(root.resolve(strict=True) == root and root.stat().st_uid == os.getuid()
                and stat.S_IMODE(root.stat().st_mode) == 0o700, "sealed root privacy check failed")
        self.root = root
        self.next_stage = 0

    def bind(self, paths):
        """Resolve this input manifest before handing any numerical data to a child."""
        import numpy as np

        values = {str(path): digest(path) for path in paths}
        write_once(self.root / "binding.json", {"split": "synthetic", "numpy": np.__version__, "sha256": values})

    def start(self, stage, environment=None):
        require(self.next_stage < len(STAGE_ORDER) and stage.name == STAGE_ORDER[self.next_stage], "stage order differs")
        base = self.root / stage.name
        base.mkdir(mode=0o700)
        try:
            with (base / "stdout.txt").open("xb") as out, (base / "stderr.txt").open("xb") as err:
                with subprocess.Popen(stage.command, cwd=base, env=environment, stdin=subprocess.DEVNULL,
                                      stdout=out, stderr=err, close_fds=True, start_new_session=True, umask=0o077) as child:
                    rc = child.wait()
                out.flush()
                err.flush()
                os.fsync(out.fileno())
                os.fsync(err.fileno())
            write_once(base / "process.json", {"stage": stage.name, "pid": child.pid, "rc": rc,
                                             "stdout_sha256": digest(base / "stdout.txt"),
                                             "stderr_sha256": digest(base / "stderr.txt")})
        except OSError as error:
            raise RuntimeError("sealed stage I/O failure") from error
        self.next_stage += 1
        return base, rc

    def skip(self, stage):
        require(stage == STAGE_ORDER[self.next_stage], "skip order differs")
        base = self.root / stage
        base.mkdir(mode=0o700)
        write_once(base / "skipped.json", {"stage": stage, "status": "not_run"})
        self.next_stage += 1


def python_stage(name, module, *args):
    return Stage(name, (sys.executable, "-B", "-m", module, *map(str, args)))
