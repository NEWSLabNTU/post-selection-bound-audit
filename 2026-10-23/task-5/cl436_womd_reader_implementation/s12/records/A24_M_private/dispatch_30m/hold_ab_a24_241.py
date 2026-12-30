"""Install the ordinary bundle and record the original worker's Linux wait status."""

from datetime import datetime, timezone
from hashlib import sha256
import csv
import ctypes
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import signal
import socket
import stat
import subprocess
import sys
from zipfile import ZipFile


ROOT = Path("/home/thsxw/cl436_womd_reader/a24_ab_direct_30g")
HOLDER = ROOT.parent / "a24_ab_direct_30g_admin"
ATTEMPT = "A24-AB-30G-01"
BUNDLE_SHA = "1fb4bae94ef4f90bbe344d5d5fb6472f2310031f4eb52a418fb5c46f39e4cc25"
LAUNCH_SHA = "603739c7ed95b77c54b9bf732fa7cd934c454c421b582f38c4758be446bb6161"
MANIFEST_SHA = "c5a8e1abd1aeb52eca3620988791fe10c0398fdcc7d20b7d8da54b549aabc203"
ROOTS_SHA = "4c4842f32c4a05700ea97f9423f642fd11096c3f56f95e498ef2363f5febe9d5"
PYTHON = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
ROOTS_WORKER = HOLDER / "roots_ab_a24_241.py"
MANIFEST = "MODULES_AB_A24_30D.tsv"
BASE = frozenset(("launch_ab_a24_30g.sh", "run_ab_a24_live.py",
                  "ab_a24_selective_30d.py", MANIFEST, "config.json"))
HEX = re.compile(r"[0-9a-f]{64}")


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(raw):
    return sha256(raw).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def guarded_read(path):
    require(path.resolve(strict=True) == path, "canonical-path")
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as stream:
        state = os.fstat(stream.fileno())
        require(stat.S_ISREG(state.st_mode) and state.st_uid == os.geteuid()
                and stat.S_IMODE(state.st_mode) == 0o600, "private-file")
        return stream.read()


def private_directory(path):
    state = path.lstat()
    require(path.resolve(strict=True) == path and stat.S_ISDIR(state.st_mode)
            and stat.S_IMODE(state.st_mode) == 0o700 and state.st_uid == os.geteuid(),
            "private-directory")


def write_new(path, raw):
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    with os.fdopen(os.open(path, flags, 0o600), "wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())


def write_json(path, record):
    write_new(path, (json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n").encode())


def members_of(raw):
    require(digest(raw) == BUNDLE_SHA, "bundle-sha")
    with ZipFile(io.BytesIO(raw)) as archive:
        names = archive.namelist()
        require(len(names) == len(set(names)) == 23, "bundle-count")
        manifest = archive.read(MANIFEST)
        require(digest(manifest) == MANIFEST_SHA, "manifest-sha")
        rows = list(csv.DictReader(io.StringIO(manifest.decode()), delimiter="\t"))
        pins = {"software/" + row["T5_relative_source"]: row["sha256"] for row in rows}
        require(len(pins) == 18 and set(names) == BASE | pins.keys(), "bundle-inventory")
        members = {}
        for name in names:
            local = PurePosixPath(name)
            require(not local.is_absolute() and name == local.as_posix()
                    and all(part not in (".", "..") for part in local.parts), "bundle-path")
            info = archive.getinfo(name)
            require(stat.S_ISREG(info.external_attr >> 16), "bundle-file-type")
            members[name] = archive.read(info)
    require(all(digest(members[name]) == value for name, value in pins.items())
            and digest(members["launch_ab_a24_30g.sh"]) == LAUNCH_SHA, "bundle-member-sha")
    return members


def install(root, raw):
    members = members_of(raw)
    root.mkdir(mode=0o700)
    for name, content in members.items():
        target = root / name
        target.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        write_new(target, content)
    require(all(guarded_read(root / name) == content for name, content in members.items()),
            "installed-readback")
    write_json(root / "installation.json", {"attempt": ATTEMPT, "bundle_sha256": BUNDLE_SHA,
                                           "members_verified": len(members), "installed": now()})


def place(root, raw, expected):
    require(HEX.fullmatch(expected) is not None and digest(raw) == expected, "authority-sha")
    packet = json.loads(raw)
    require(packet.get("attempt") == packet.get("release_ref") == ATTEMPT
            and packet.get("purpose") == "CL436-A24-AutoBot", "authority-scope")
    path = root / "authority.json"
    write_new(path, raw)
    require(guarded_read(path) == raw, "placed-readback")


def observed_exit(launcher_code, pid, raw_status, app_receipt):
    code = os.waitstatus_to_exitcode(raw_status)
    matched = type(app_receipt) is dict and app_receipt.get("pid") == pid
    done = (launcher_code == code == 0 and matched and app_receipt.get("exit") == 0
            and app_receipt.get("status") == "done")
    return {"attempt": ATTEMPT, "finished": now(), "launcher_exit": launcher_code,
            "worker_pid": pid, "kernel_wait_status": raw_status, "worker_exit": code,
            "worker_receipt_pid_matches": matched, "status": "done" if done else "held"}


def app_receipt():
    path = ROOT / ATTEMPT / "receipt.json"
    try:
        return json.loads(guarded_read(path))
    except (FileNotFoundError, ValueError):
        return None


def audit_worker(audit, expected, fd):
    proc = None
    confirmed = False
    try:
        os.setsid()
        with open(os.devnull, "r+b", buffering=0) as quiet:
            for stream in (0, 1, 2):
                os.dup2(quiet.fileno(), stream)
        libc = ctypes.CDLL(None, use_errno=True)
        require(libc.prctl(36, 1, 0, 0, 0) == 0, "child-subreaper")
        env = {**os.environ, "LC_ALL": "C", "CUDA_VISIBLE_DEVICES": "",
               "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
               "MKL_NUM_THREADS": "1", "NUMEXPR_NUM_THREADS": "1"}
        proc = subprocess.Popen(["/usr/bin/nice", "-n", "10", "/usr/bin/ionice", "-c", "3",
                                 PYTHON, "-IB", str(ROOTS_WORKER), expected],
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, env=env, cwd=ROOT)
        stdout, stderr = proc.communicate()
        if proc.returncode == 0 and stdout == f"{ATTEMPT} ACCEPTED\n".encode() and not stderr:
            write_json(audit / "accepted.json", {"attempt": ATTEMPT, "supervisor_pid": os.getpid(),
                                                "launcher_pid": proc.pid, "at": now()})
            os.write(fd, b"1")
            confirmed = True
    except BaseException:
        pass
    finally:
        os.close(fd)
    try:
        require(proc is not None and proc.returncode is not None, "launcher-exit-unobserved")
        worker_pid, raw_status = os.waitpid(-1, 0)
        record = observed_exit(proc.returncode, worker_pid, raw_status, app_receipt())
        if not confirmed:
            record["status"] = "held"
        write_json(audit / "terminal.json", record)
    except BaseException:
        write_json(audit / "observation.json", {"attempt": ATTEMPT, "status": "terminal-unobserved",
                                              "at": now(), "launcher_exit": None if proc is None
                                              else proc.returncode})


def start(expected):
    require(digest(guarded_read(ROOT / "authority.json")) == expected, "authority-sha")
    require(digest(guarded_read(ROOT / "launch_ab_a24_30g.sh")) == LAUNCH_SHA, "launcher-sha")
    require(digest(guarded_read(ROOTS_WORKER)) == ROOTS_SHA, "roots-worker-sha")
    receipt = json.loads(guarded_read(ROOT / "installation.json"))
    require(receipt["bundle_sha256"] == BUNDLE_SHA and receipt["members_verified"] == 23,
            "installation-receipt")
    audit = HOLDER / ATTEMPT
    audit.mkdir(mode=0o700)
    write_json(audit / "claim.json", {"attempt": ATTEMPT, "claimed": now()})
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    read_fd, write_fd = os.pipe()
    pid = os.fork()
    if pid == 0:
        os.close(read_fd)
        try:
            audit_worker(audit, expected, write_fd)
        finally:
            os._exit(0)
    os.close(write_fd)
    with os.fdopen(read_fd, "rb") as confirmation:
        require(confirmation.read() == b"1", "acceptance-unobserved")


def main(args):
    import pwd

    require(socket.gethostname() == "newslab-server-241"
            and pwd.getpwuid(os.geteuid()).pw_name == "thsxw", "original-host-role")
    require(Path(__file__).resolve(strict=True).parent == HOLDER, "administrative-location")
    private_directory(HOLDER)
    os.umask(0o077)
    if args == ["install"]:
        install(ROOT, guarded_read(HOLDER / "A24_AB_30G_STAGE.zip"))
        return "INSTALLED"
    private_directory(ROOT)
    if len(args) == 2 and args[0] == "place":
        place(ROOT, guarded_read(HOLDER / "authority.json"), args[1])
        return "AUTHORITY-PLACED"
    if len(args) == 2 and args[0] == "start":
        require(HEX.fullmatch(args[1]) is not None, "authority-sha")
        start(args[1])
        return "ACCEPTED"
    require(args == ["status"], "usage")
    audit = HOLDER / ATTEMPT
    private_directory(audit)
    try:
        terminal = json.loads(guarded_read(audit / "terminal.json"))
    except FileNotFoundError:
        return "TERMINAL-UNOBSERVED"
    return "DONE" if terminal.get("status") == "done" else "HELD"


if __name__ == "__main__":
    try:
        print(f"{ATTEMPT} {main(sys.argv[1:])}", flush=True)
    except BaseException:
        print(f"{ATTEMPT} HELD", flush=True)
        raise SystemExit(1)
