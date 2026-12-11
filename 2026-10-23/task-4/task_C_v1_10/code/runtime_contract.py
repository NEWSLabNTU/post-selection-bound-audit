"""Bounded runtime client and Linux exit fence; no ledger/schema changes.

The audit hook is an engineering control for this Python SDK, not a sandbox or
an absolute filesystem upper bound. Native-library direct syscalls are not
intercepted. The complete runtime cap is authorized before SDK import/work;
actual allocation and fresh df are checked at Python write-open/mkdir and scene
boundaries. No extension, background converter or unaccounted runtime root.
"""
from __future__ import annotations
import hashlib
import json
import os
import sys
import time
from pathlib import Path
from native_h5_ledger_adapter import tree_allocated_bytes, sha256_manifest


def require_linux():
    if sys.platform != "linux" or not Path("/proc/self/stat").is_file():
        raise RuntimeError("real lifecycle requires Linux /proc; no reservation made")


def tree_snapshot(root):
    root = Path(root)
    entries = []
    for path in [root, *sorted(root.rglob("*"))]:
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            raise RuntimeError("non-regular publication/runtime entry")
        st = path.stat()
        h = None
        if path.is_file():
            hsh = hashlib.sha256()
            with path.open("rb") as f:
                for block in iter(lambda: f.read(1 << 20), b""):
                    hsh.update(block)
            h = hsh.hexdigest()
        entries.append({"path": "." if path == root else path.relative_to(root).as_posix(),
            "kind": "file" if path.is_file() else "directory", "size": st.st_size,
            "allocated": st.st_blocks * 512 if hasattr(st, "st_blocks") else (st.st_size if path.is_file() else 0),
            "mtime_ns": st.st_mtime_ns, "ctime_ns": st.st_ctime_ns, "inode": st.st_ino, "sha256": h})
    return {"entries": entries, "tree_sha256": sha256_manifest(root),
            "allocated_bytes": tree_allocated_bytes(root)}


def proc_identity(pid):
    raw = Path(f"/proc/{pid}/stat").read_text()
    fields = raw[raw.rfind(")") + 2:].split()
    return {"pid": int(pid), "start_ticks": int(fields[19]), "session_id": int(fields[3])}


def no_writers(worker, roots):
    """Fail closed on unreadable same-user processes, reused PID or descendants.

    Popen wait has already reaped the exact worker. Worker uses a new session;
    Python process creation/exec is denied by its audit hook. Also inspect every
    same-uid live process (not unrelated users) for cwd, argv, and fd references.
    Races with a fully exited process are harmless, permission failures are not.
    """
    if sys.platform != "linux" or not Path("/proc").is_dir():
        raise RuntimeError("Linux /proc process fence required; no simulated production proof")
    roots = [str(Path(r).resolve()) for r in roots]
    checked = 0
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit() or int(entry.name) == os.getpid():
            continue
        try:
            if entry.stat().st_uid != os.getuid():
                continue
            p = proc_identity(int(entry.name))
            if p["pid"] == worker["pid"] and p["start_ticks"] == worker["start_ticks"]:
                raise RuntimeError("worker identity still alive")
            if p["session_id"] == worker["session_id"]:
                raise RuntimeError("worker session has a remaining process")
            argv = (entry / "cmdline").read_bytes().replace(b"\0", b" ").decode("utf-8", "replace")
            cwd = os.readlink(entry / "cwd")
            targets = []
            for fd in (entry / "fd").iterdir():
                try:
                    targets.append(os.readlink(fd))
                except FileNotFoundError:
                    continue  # fd closed while enumerating; process is still checked.
            for root in roots:
                if root in argv or cwd == root or cwd.startswith(root + "/") or any(
                    t.removesuffix(" (deleted)") == root or t.startswith(root + "/") for t in targets):
                    raise RuntimeError("process references controlled root: " + str(p["pid"]))
            checked += 1
        except (FileNotFoundError, ProcessLookupError):
            if entry.exists():
                raise RuntimeError("incomplete live process scan: " + entry.name)
        # PermissionError and other errors propagate, never become a PASS.
    return {"status": "PASS", "worker": worker, "same_uid_processes_checked": checked,
            "observed_unix_ns": time.time_ns(), "absolute_external_writer_proof": False}


class RuntimeGuard:
    def __init__(self, client, reservation, root, publish_root):
        self.client, self.reservation = client, reservation
        self.task_root, self.publish_root = Path(root).resolve(), Path(publish_root).resolve()
        self.cap = int(reservation["reserved_bytes"])
        self.held = False
        self.check_count = 0
        self._checking = False

    def authorize_remaining(self):
        if self.held:
            raise RuntimeError("runtime already HELD; no further creation/write authorization")
        actual = tree_allocated_bytes(self.task_root)
        if actual >= self.cap:
            raise RuntimeError("runtime exhausted explicit cap; no extension")
        result = self.client.authorize_write(token=self.reservation["token"],
            actual_written_bytes=actual, next_write_bytes=self.cap-actual)
        self.check_count += 1
        return result

    def hold_actual(self):
        actual, observed = tree_allocated_bytes(self.task_root), time.time_ns()
        result = self.client.hold(token=self.reservation["token"], actual_written_bytes=actual,
            reason="v1.10 runtime writes complete; PREEXIT actual; wait+fence+postexit close required")
        self.held = True
        return {"receipt": result, "measured_actual_bytes": actual, "measured_unix_ns": observed,
                "hold_return_unix_ns": time.time_ns(), "write_checks": self.check_count}

    def audit(self, event, args):
        if self._checking:
            return
        if event in ("subprocess.Popen", "os.fork", "os.forkpty", "os.posix_spawn", "os.exec", "os.system"):
            raise RuntimeError("recording worker may not launch/exec another process")
        paths, deletion = [], False
        if event == "open":
            path, mode, flags = args
            if isinstance(path, int):
                return  # already-open standard pipes; paths are checked at opening.
            if not ((isinstance(mode, str) and any(c in mode for c in "wax+")) or
                    (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC))):
                return
            if os.fsdecode(path) == os.devnull:
                return
            paths = [path]
        elif event == "os.mkdir":
            if args[2] not in (-1, None):
                raise RuntimeError("relative-dirfd mkdir is not supported")
            paths = [args[0]]
        elif event in ("os.remove", "os.rmdir"):
            deletion = True
            path, dirfd = args
            if dirfd not in (-1, None):
                path = Path(os.readlink(f"/proc/self/fd/{dirfd}")) / os.fsdecode(path)
            paths = [path]
        elif event in ("os.rename", "os.link", "os.symlink"):
            if event != "os.rename":
                raise RuntimeError("links are forbidden in controlled roots")
            if any(fd not in (-1, None) for fd in args[2:]):
                raise RuntimeError("relative-dirfd rename is not supported")
            paths = list(args[:2])
        else:
            return
        for raw in paths:
            path = Path(os.fsdecode(raw)).absolute()
            # os.open dirfd cleanup uses resolved absolute paths above.
            if any(p.is_symlink() for p in (path, *path.parents)):
                raise RuntimeError("write through symlink forbidden")
            path = path.resolve()
            runtime = path == self.task_root or self.task_root in path.parents
            publish = path == self.publish_root or self.publish_root in path.parents
            if not runtime and not publish:
                raise RuntimeError("write outside reserved roots: " + str(path))
            if publish and deletion:
                raise RuntimeError("publication deletion forbidden")
            if self.held and (not runtime or not deletion):
                raise RuntimeError("only runtime cleanup permitted after HELD")
            if runtime and not deletion:
                self._checking = True
                try:
                    self.authorize_remaining()
                finally:
                    self._checking = False
