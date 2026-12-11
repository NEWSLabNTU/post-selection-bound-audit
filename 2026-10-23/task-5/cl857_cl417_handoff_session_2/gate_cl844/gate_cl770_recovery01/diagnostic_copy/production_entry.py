"""Draft CLI for the trusted 241 supervisor, one pinned approval per operation."""
import argparse
from datetime import datetime, timezone
import fcntl
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import traceback

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from formal_contract import approved_site, check, check_package, digest, json_pin, p6, pinned, real


def environment(site):
    binding = site["environment"]
    executable = pinned(binding["interpreter"], readonly=True)
    check(Path(sys.executable).resolve() == executable and sys.flags.isolated == 1 and sys.dont_write_bytecode
          and os.environ.get("PYTHONDONTWRITEBYTECODE") in (None, "1"), "interpreter or isolation differs")
    result = {}
    check(set(binding["packages"]) == {"numpy", "h5py", "torch", "omegaconf"}, "package pins incomplete")
    for name, row in binding["packages"].items():
        spec = importlib.util.find_spec(name)
        check(spec is not None and Path(spec.origin).resolve() == pinned(row["source"], readonly=True)
              and importlib.metadata.version(name) == row["version"], "native package differs: " + name)
        result[name] = row
    return {"interpreter": str(executable), "packages": result, "pid": os.getpid(), "parent_pid": os.getppid()}


def final_writers(op, output):
    from amendment01.common import load
    entries = op["writer_receipts"]
    operation_root = output / "operations"
    found = {str(real(path, directory=True) / "closed.json") for path in operation_root.iterdir()}
    check(entries and {entry["path"] for entry in entries} == found and len(found) == len(entries),
          "last writers not covered")
    for entry in entries:
        path = pinned(entry, under=output / "operations")
        receipt = load(path)
        check(path.name == "closed.json" and receipt["writers_closed"] is True, "writer exit not established")
    check(pinned(op["terminal_report"], under=output) == output / "terminal_report.json", "terminal report binding differs")


def p6_before(site, op, control):
    return p6("before", site["P6"]["manifest"], op["p6_before"], site["P6"]["site_metadata"], control)


def parent(args, site, op, control, output):
    from amendment01.common import write_once
    p6_sha = p6_before(site, op, control)
    operations = output / "operations"
    operations.mkdir(exist_ok=True)
    check(real(operations, directory=True) == operations, "invalid operation writer path")
    fd = os.open(output / ".operation.lock", os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "rb+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        final = output / "P6_FINAL_CLOSED.json"
        check(not final.exists() and not final.is_symlink(), "P6 final closure is latched")
        if op["phase"] == "p6_final":
            final_writers(op, output)
            proof = json_pin(op["p6_after"], under=control, readonly=True)
            check(proof["writer_receipts"] == op["writer_receipts"]
                  and proof["terminal_report_sha256"] == op["terminal_report"]["sha256"], "after-P6 scope differs")
            p6("after_last_writer", site["P6"]["manifest"], op["p6_after"], site["P6"]["site_metadata"], control)
        folder = operations / op["operation_id"]
        folder.mkdir(mode=0o700)
        command = [sys.executable, "-I", "-B", "-X", "utf8", str(ROOT / "production_entry.py"),
                   "--site", args.site, "--site-sha", args.site_sha, "--operation", args.operation,
                   "--operation-sha", args.operation_sha, "--source-lock-sha", args.source_lock_sha]
        parent_sha = write_once(folder / "parent.json", {
            "parent_pid": os.getpid(), "operation_sha256": args.operation_sha, "site_sha256": args.site_sha,
            "source_lock_sha256": args.source_lock_sha, "p6_before_sha256": p6_sha, "argv": command})
        outcome = {"status": "integrity_stop"}
        with (folder / "stdout.txt").open("xb") as stdout, (folder / "stderr.txt").open("xb") as stderr:
            child = subprocess.Popen([*command, "--parent-sha", parent_sha], cwd=ROOT,
                      stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr, start_new_session=True)
            try:
                status = child.wait(timeout=op["timeout_seconds"])
            except subprocess.TimeoutExpired:
                os.killpg(child.pid, signal.SIGKILL)
                child.wait()
                status = "timeout"
        write_once(folder / "closed.json", {"writer_pid": child.pid, "status": status, "writers_closed": True,
                   "closed_at_utc": datetime.now(timezone.utc).isoformat(),
                   "stdout_sha256": digest(folder / "stdout.txt"), "stderr_sha256": digest(folder / "stderr.txt")})
        # Always recheck local P6 witnesses after all subprocess streams close.
        p6_sha_after = p6_before(site, op, control)
        write_once(folder / "P6_local_after.json", {"before_proof_sha256": p6_sha, "after_local_proof_sha256": p6_sha_after,
                   "writer_close_sha256": digest(folder / "closed.json")})
        if status == 0 and (folder / "result.json").is_file():
            observed = json.loads((folder / "result.json").read_bytes())
            allowed = (set(observed) == {"status"} and observed["status"] in {"pass", "fail", "pending", "integrity_stop"}
                       or set(observed) == {"append"} and type(observed["append"]) is bool and op["phase"] == "decision")
            check(allowed, "output crossed the approved disclosure boundary")
            outcome = observed
        if op["phase"] == "p6_final" and outcome == {"status": "pass"}:
            write_once(final, {"p6_after_sha256": op["p6_after"]["sha256"], "closed_sha256": digest(folder / "closed.json"),
                               "terminal_report_sha256": op["terminal_report"]["sha256"]})
        return outcome


def work(args, site, op, control, output, registry, modules):
    from amendment01.common import write_once
    from amendment01.release import verify_implementation
    folder = real(output / "operations" / op["operation_id"], directory=True)
    launcher = json_pin({"path": str(folder / "parent.json"), "sha256": args.parent_sha}, under=folder)
    check(launcher["parent_pid"] == os.getppid() and launcher["operation_sha256"] == args.operation_sha
          and launcher["site_sha256"] == args.site_sha and launcher["source_lock_sha256"] == args.source_lock_sha,
          "worker must come from the approved parent")
    try:
        write_once(folder / "actual_environment.json", environment(site))
        from formal_phases import process
        result = process(site, op, control, output, registry, verify_implementation(modules), folder)
        write_once(folder / "result.json", result)
    except Exception:
        traceback.print_exc()
        return 2
    return 0


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("site", "site-sha", "operation", "operation-sha", "source-lock-sha"):
        parser.add_argument("--" + name, required=True)
    parser.add_argument("--parent-sha")
    args = parser.parse_args()
    try:
        site, op, control, output, registry = approved_site({"path": args.site, "sha256": args.site_sha},
                          {"path": args.operation, "sha256": args.operation_sha}, args.source_lock_sha)
        modules = check_package(args.source_lock_sha)
        if args.parent_sha:
            return work(args, site, op, control, output, registry, modules)
        environment(site)
        result = parent(args, site, op, control, output)
    except Exception:
        result = {"status": "integrity_stop"}
    print(json.dumps(result, sort_keys=True))
    return 2 if result == {"status": "integrity_stop"} else 0


if __name__ == "__main__":
    sys.exit(main())
