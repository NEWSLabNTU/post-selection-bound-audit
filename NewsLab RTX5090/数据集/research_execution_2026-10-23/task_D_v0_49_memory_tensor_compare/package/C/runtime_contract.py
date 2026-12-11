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
    if int(raw.split("(", 1)[0].strip()) != int(pid):
        raise RuntimeError("proc PID field mismatch")
    fields = raw[raw.rfind(")") + 2:].split()
    result = {"pid": int(pid), "start_ticks": int(fields[19]), "session_id": int(fields[3]),
              "process_group_id": int(fields[2]), "parent_pid": int(fields[1])}
    if result["start_ticks"] < 0 or any(result[k] <= 0 for k in ("pid", "session_id", "process_group_id")):
        raise RuntimeError("incomplete proc identity")
    return result


def _same_uid_identities():
    """Only owner + stat; never read unrelated argv/cwd/fd or process names."""
    observed = []
    for entry in Path("/proc").iterdir():
        if not entry.name.isdigit() or int(entry.name) == os.getpid():
            continue
        try:
            if entry.stat().st_uid != os.getuid():
                continue
            p = proc_identity(int(entry.name))
            if proc_identity(int(entry.name)) != p:
                raise RuntimeError("process identity changed during scan")
            observed.append(p)
        except (FileNotFoundError, ProcessLookupError):
            if entry.exists():
                raise RuntimeError("incomplete live process identity: " + entry.name)
        # PermissionError in identity acquisition is NOT ignored. No sensitive
        # cwd/fd read is needed: any identified domain member already fails.
    return observed


def _domain_members(worker, observed):
    """Pure classification; a distinct old identity cannot be this child.

    SID/PGID capture orphaned descendants that retained the controlled session.
    Traceable live parent chains also fail even if a child changed its group.
    Deliberately no claim to catch an unobservable native detached/reparented
    process: the worker's no-create/no-detach contract is a required premise.
    """
    by_pid = {p["pid"]: p for p in observed}
    if len(by_pid) != len(observed):
        raise RuntimeError("duplicate process identity observation")
    found = {}
    older_unrelated = 0
    for p in observed:
        if p["pid"] == worker["pid"] and p["start_ticks"] == worker["start_ticks"]:
            found[p["pid"]] = {**p, "reason": "exact_worker_still_present"}
        elif p["session_id"] == worker["session_id"] or p["process_group_id"] == worker["process_group_id"]:
            # Even an impossible older collision is rejected, not whitelisted.
            found[p["pid"]] = {**p, "reason": "controlled_session_or_group"}
        elif p["start_ticks"] < worker["start_ticks"]:
            older_unrelated += 1
    changed = True
    while changed:
        changed = False
        for p in observed:
            if p["pid"] in found or p["start_ticks"] < worker["start_ticks"]:
                continue
            parent = by_pid.get(p["parent_pid"])
            if p["parent_pid"] in found:
                if parent is None or parent["start_ticks"] > p["start_ticks"]:
                    raise RuntimeError("inconsistent writer ancestry identity")
                found[p["pid"]] = {**p, "reason": "traceable_controlled_descendant"}
                changed = True
            elif p["parent_pid"] == worker["pid"] and parent is None:
                # Parent disappeared mid scan: cannot prove this candidate safe.
                found[p["pid"]] = {**p, "reason": "unresolved_worker_parent_identity"}
    return list(found.values()), older_unrelated


def no_writers(worker, roots, wait_evidence):
    """Primary proof: exact parent's wait + controlled session identity closure.

    Not an all-UID open-file proof. v1.2 still does its independent best-effort
    path-reference scan. No PID/name whitelist or PermissionError bypass.
    """
    require_linux()
    required = {"pid", "start_ticks", "session_id", "process_group_id", "parent_pid"}
    if set(worker) != required or any(type(worker[k]) is not int for k in required):
        raise RuntimeError("complete integer worker identity required")
    if (worker["parent_pid"] != os.getpid() or worker["pid"] <= 0 or worker["start_ticks"] < 0
        or worker["session_id"] != worker["pid"] or worker["process_group_id"] != worker["pid"]):
        raise RuntimeError("worker is not this parent's independent session/group")
    if (wait_evidence.get("worker") != worker or wait_evidence.get("mechanism") != "Popen.communicate_wait_returned"
        or type(wait_evidence.get("returncode")) is not int or wait_evidence["returncode"] != 0
        or type(wait_evidence.get("wait_return_unix_ns")) is not int):
        raise RuntimeError("actual successful parent wait evidence required")
    observed = _same_uid_identities()
    found, older = _domain_members(worker, observed)
    if found:
        raise RuntimeError("controlled writer domain not exited: " + json.dumps(found, sort_keys=True))
    return {"status": "PASS", "proof_scope": "CONTROLLED_WRITER_DOMAIN_ONLY", "worker": worker,
        "wait_evidence": wait_evidence, "identity_records_checked": len(observed),
        "older_unrelated_identities_excluded": older, "unrelated_cwd_fd_reads": 0,
        "observed_unix_ns": time.time_ns(), "absolute_external_writer_proof": False,
        "native_detached_process_proof": False}


def install_no_detach_boundary(sync_font_policy=None, runtime_guard=None):
    """Install before SDK imports; no subreaper, system setting or privilege use.

    Audit events alone are NOT claimed to cover setsid/setpgid. Replace Python
    os/posix detach and raw child-launch entrypoints; native direct syscalls are
    outside this engineering contract and must not be an SDK execution path.
    """
    if sys.platform != "linux":
        raise RuntimeError("Linux worker process boundary required")
    import posix
    import _posixsubprocess
    runner=None
    if sync_font_policy is not None:
        from sync_font_discovery import SyncFontDiscovery
        if runtime_guard is None:raise RuntimeError("font helper must share reserved runtime guard")
        runner=SyncFontDiscovery(sync_font_policy,runtime_guard)
    def denied(*args, **kwargs):
        raise RuntimeError("controlled recording worker forbids child creation or session/group escape")
    blocked = []
    names = ("setsid", "setpgid", "setpgrp", "fork", "forkpty", "posix_spawn", "posix_spawnp")
    for module in (os, posix):
        for name in names:
            if hasattr(module, name):
                setattr(module, name, denied)
                blocked.append(module.__name__ + "." + name)
    _posixsubprocess.fork_exec = denied
    blocked.append("_posixsubprocess.fork_exec")
    if runner is not None:
        result=runner.install()
        result["blocked_entrypoints"]=blocked
        return result
    return {"policy": "no-python-child-or-detach-v1", "blocked_entrypoints": blocked,
            "installed_before_sdk_import": True, "native_direct_syscalls_covered": False}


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
            runner=getattr(self,"sync_font_discovery",None)
            if runner is not None and runner.permit_audit(event,args):
                return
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
