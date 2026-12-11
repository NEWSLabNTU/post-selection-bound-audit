"""CL849 local controls. Only generated files under the supplied empty output root are used."""
import contextlib
import errno
import hashlib
import json
import os
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.dont_write_bytecode = True
from instrumentation import install_scope, operations, record_identity, record_receipt
install_scope()
sys.path.insert(0, 'D:\\Codex\\2026-10-23\\task-5\\cl286_noise_controls_execution\\amendment04_revision12_candidate\\amendment04')
import cl286_runtime as runtime
import cl286_truth as truth


def observe(case, value, expected):
    print(json.dumps(dict(case=case, observed=value, expected=expected)), flush=True)
    assert value == expected, case


def disposition(call):
    try:
        call()
    except (OSError, ValueError) as exc:
        return type(exc).__name__
    return "accepted"


def digest_files(directory):
    return {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in directory.rglob("*") if p.is_file()}


def eligibility_tests(base):
    for mode, status, marker, expected in [
        ("truth", "failed", None, "accepted"), ("truth", "capacity_refused", None, "accepted"),
        ("preflight", "failed", None, "ValueError"), ("truth", "completed", None, "ValueError"),
        ("truth", "failed", "draft", "ValueError"), ("truth", "failed", "opened", "ValueError"),
        ("truth", "failed", "interrupted", "ValueError"), ("truth", "failed", "actual", "ValueError")]:
        root = base / ("_".join([mode,status,str(marker)]))
        root.mkdir()
        (root / "terminal.json").write_text(json.dumps(dict(status=status)))
        if marker:
            (root / ("A3." + marker + ".json")).write_text('{"role":"A3","status":"stopped"}')
        before = digest_files(root)
        observe(root.name, disposition(lambda: truth.continuation_eligible(root, dict(mode=mode))), expected)
        observe(root.name + " bytes unchanged", digest_files(root) == before, True)


def mutation_controls(base):
    root = base / "mutation"
    root.mkdir()
    targets = ["A3.draft.json", "A3.opened.json", "A3.actual.json", "A3.interrupted.json",
               "A3.result.json", "DATA/continuation/token/A3.result.json"]
    protected = set()
    for name in targets:
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"{}")
        protected.add(path)
    armed = False
    class EvidenceMutation(ValueError):
        pass
    def audit(event, args):
        if not armed:
            return
        if event == "open" and isinstance(args[0], str) and Path(args[0]) in protected:
            if args[2] & (os.O_WRONLY | os.O_RDWR | os.O_TRUNC | os.O_CREAT | os.O_APPEND):
                raise EvidenceMutation("write")
        if event in ("os.remove", "os.rename") and any(
                isinstance(arg, str) and Path(arg) in protected for arg in args[:2]):
            raise EvidenceMutation(event)
    sys.addaudithook(audit)
    original = truth.optional_record
    before = digest_files(root)
    armed = True
    for op in ("overwrite", "rename", "delete"):
        for name in targets:
            target = root / name
            def injected(*args):
                if op == "overwrite":
                    target.write_bytes(b"{}")  # even an identical overwrite must fail
                elif op == "rename":
                    target.rename(target.with_name(target.name + ".moved"))
                else:
                    target.unlink()
                return original(*args)
            with patch.object(truth, "optional_record", injected):
                observe("reject injected " + op + " " + name, disposition(
                    lambda: truth.continuation_eligible(root, dict(mode="truth"))), "EvidenceMutation")
    observe("unmodified eligibility", disposition(lambda: truth.continuation_eligible(root, dict(mode="truth"))), "ValueError")
    armed = False
    observe("all mutation controls preserved bytes", digest_files(root) == before, True)


def capacity_tests(base):
    folder = base / "capacity"
    data = folder / "data"
    data.mkdir(parents=True)
    cfg = dict(free_bytes=1000, paths=dict(data=str(data)))
    floor = truth.ROLE_WRITE_RESERVE + cfg["free_bytes"]
    # Each rejection case starts with authentic-shaped but entirely synthetic filenames.
    for name in ("A1.draft.json", "A1.opened.json", "A1.actual.json", "A1.interrupted.json",
                 "A1.result.json", "data/continuation/token/A1.result.json"):
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"{}")
    before = digest_files(folder)
    for free_run, free_data, label in [(floor, floor, "accepted"), (floor-1,floor,"CapacityRefusal"),
                                       (floor,floor-1,"CapacityRefusal")]:
        with patch.object(truth.shutil, "disk_usage", side_effect=lambda p: SimpleNamespace(
                free=free_data if Path(p) == data else free_run)):
            observe(f"run={free_run} DATA={free_data}", disposition(lambda: truth.require_role_capacity(folder, cfg)), label)
        observe("protected evidence unchanged", digest_files(folder) == before, True)
    sample = dict(status="completed")
    remaining = truth.COMPLETION_LIMIT - len(truth.document_bytes(sample)) - 1
    for extra, verdict in ((0,"accepted"),(1,"ValueError")):
        observe(f"three bytes={truth.COMPLETION_LIMIT + extra}",
                disposition(lambda: truth.require_completion_budget(bytes(remaining+extra), b"x", sample)), verdict)


@contextlib.contextmanager
def directory_sync_observer():
    original_open, original_close, original_sync = os.open, os.close, os.fsync
    events = []
    sentinel = -4242
    def opened(path, flags, *args):
        if Path(path).is_dir():
            events.append("open_dir")
            return sentinel
        return original_open(path, flags, *args)
    def synced(fd):
        events.append("sync_dir" if fd == sentinel else "sync_file")
        if fd != sentinel:
            original_sync(fd)
    def closed(fd):
        if fd == sentinel:
            events.append("close_dir")
        else:
            original_close(fd)
    with patch.object(os, "open", opened), patch.object(os, "close", closed), patch.object(os, "fsync", synced):
        yield events


class SyntheticRoles:
    synthetic = True
    cache = "synthetic"
    factory = None
    def __init__(self, root, initial_error):
        self.root, self.initial_error = root, initial_error
        self.paths = {"h5": "synthetic"}
    def roster(self, seed):
        return {}
    def share(self, seed, eps):
        return self.root
    def seed(self, seed):
        return {"unlock":str(self.root / "unlock")}
    def input_identities(self, seed, eps):
        return {}
    def describe(self, seed, eps, access):
        if self.initial_error:
            raise ValueError("original role fault")
        access.record["opens"] = 1


def exercise_child(base, case, io_fault=False, first_error=False, small_cap=False):
    root = base / case
    data = root / "data"
    data.mkdir(parents=True)
    (root / "desc").mkdir()
    (root / "unlock").write_bytes(b"fixture")
    cfg = dict(paths=dict(data=str(data)), free_bytes=1000, split="synthetic", h5_sha256="synthetic")
    auth = ("synthetic", "1"*64, "bindings", "2"*64)
    sender = Mock()
    original = truth.atomic_bytes
    def publish(path, body, replace=False):
        if io_fault and Path(path).is_relative_to(data):
            raise OSError(errno.ENOSPC, "synthetic ENOSPC")
        return original(path, body, replace)
    with patch.object(truth, "authenticated", return_value=(cfg, {}, None)), patch.object(
        truth, "freeze_time", return_value="synthetic"), patch.object(truth, "atomic_bytes", publish), patch.object(
        truth.shutil, "disk_usage", return_value=SimpleNamespace(free=999)), patch.object(
        truth, "COMPLETION_LIMIT", 32 if small_cap else 64*1024*1024):
        truth.run_role(sender, auth, lambda c,b: SyntheticRoles(root, first_error), "C1",
                       truth.AN.SEEDS[0], truth.AN.EPS[0], root)
    receipt, _ = sender.send.call_args.args[0]
    record_receipt(receipt, case)
    observe(case + " final status", receipt["status"], "stopped" if io_fault or small_cap else "completed")
    observe(case + " disk=IPC", (root / "C1.actual.json").read_bytes() == truth.document_bytes(receipt), True)
    if io_fault or small_cap:
        observe(case + " error kept", "original role fault" in receipt["error"] if first_error
                else "continuation payload persistence failed" in receipt["error"], True)
        observe(case + " failure attributed", ("synthetic ENOSPC" if io_fault else "limit=32") in
                receipt.get("continuation_error", receipt["error"]), True)
        observe(case + " no result reference", (root / "C1.result.json").exists(), False)
    else:
        ref = root / "C1.result.json"
        payload = Path(json.loads(ref.read_bytes())["path"])
        observe(case + " empty C continuation", json.loads(payload.read_bytes())["is_none"], True)
        size = sum(p.stat().st_size for p in (payload, ref, root / "C1.actual.json"))
        observe(case + " three byte total", size <= truth.COMPLETION_LIMIT, True)
        print("measured_three_bytes", size, flush=True)


if __name__ == "__main__":
    record_identity(truth, runtime)
    with operations():
        base = Path(sys.argv[1]).resolve()
        base.mkdir()
        observe("B and reserve", [truth.COMPLETION_LIMIT, truth.ROLE_WRITE_RESERVE], [67108864, 2376177815])
        capacity_tests(base)
        eligibility_tests(base)
        mutation_controls(base)
        with directory_sync_observer() as events:
            for suffix in (".draft.json", ".opened.json"):
                events.clear()
                runtime.write_json(base / ("unit" + suffix), {})
                observe("fsync order " + suffix, list(events), ["sync_file","open_dir","sync_dir","close_dir"])
            exercise_child(base, "C_low")
            exercise_child(base, "C_over_budget", small_cap=True)
            exercise_child(base, "C_ENOSPC", io_fault=True)
            exercise_child(base, "C_dual_failure", io_fault=True, first_error=True)
