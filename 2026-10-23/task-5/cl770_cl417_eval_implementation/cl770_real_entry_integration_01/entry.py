"""Launch the admitted native evaluation in one scoped worker subprocess."""
import argparse
from contextlib import contextmanager
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback

PROJECT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT))
from amendment01.common import digest, load, require, write_once
from amendment01.native_inputs import InputInventory, MODE, confined, immutable_inputs, request_path


def valid_public(value):
    return (isinstance(value, dict) and
            (set(value) == {"append"} and type(value["append"]) is bool
             or set(value) == {"status"} and value["status"] in {"pending", "integrity_stop", "pass", "fail"}))


@contextmanager
def observe_fixture_opens(root, output):
    with output.open("x", encoding="utf-8") as stream:
        def observe(event, args):
            if event != "open" or not isinstance(args[0], str) or stream.closed:
                return
            path = Path(args[0])
            if path.name not in {"labels.h5", "unadmitted.h5"} and "scenes" not in path.parts:
                return
            admitted = path.is_absolute() and path.is_relative_to(root)
            stream.write(json.dumps({"path": path.relative_to(root).as_posix() if admitted else path.name,
                                     "within_bundle": admitted, "mode": args[1],
                                     "monotonic_ns": time.monotonic_ns(), "pid": os.getpid()}, sort_keys=True) + "\n")
            stream.flush()

        sys.addaudithook(observe)
        yield


def launch(path, sha, request):
    root = path.parent
    control = root / "parent_control"
    control.mkdir(mode=0o700)
    with observe_fixture_opens(root, control / "input_opens.jsonl"):
        return launch_observed(path, sha, request, root, control)


def launch_observed(path, sha, request, root, control):
    from amendment01.native_provider import stamp
    result = {"status": "integrity_stop"}
    try:
        require(request["registry"] == str(root / "registry"), "rehearsal registry is fixed to the admitted fixture")
        if (root / "registry").exists() or (root / "registry").is_symlink():
            confined(root, "registry", directory=True)
        inputs = InputInventory(root, request["inventory"])
        before = immutable_inputs(root, inputs, request["p6_baseline"])
        write_once(control / "P6_before.json", dict(stamp(), state="pass", originals=before))
        process = [sys.executable, "-I", "-B", "-X", "utf8", str(PROJECT / "entry.py"), str(path),
                   "--expect-request-sha", sha, "--worker-parent-pin"]
        parent_pin = write_once(control / "launch.json", dict(stamp(), request_sha256=sha, argv_prefix=process,
                                                            cwd=str(PROJECT), scope=MODE))
        with (control / "worker.stdout.txt").open("xb") as out, (control / "worker.stderr.txt").open("xb") as err:
            child = subprocess.Popen([*process, parent_pin], stdin=subprocess.DEVNULL, stdout=out, stderr=err, cwd=PROJECT)
            write_once(control / "child_started.json", dict(stamp(), child_pid=child.pid, launch_sha256=parent_pin))
            try:
                rc = child.wait(timeout=600)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
                raise
        write_once(control / "child_closed.json", dict(stamp(), child_pid=child.pid, rc=rc,
                   stdout_sha256=digest(control / "worker.stdout.txt"), stderr_sha256=digest(control / "worker.stderr.txt")))
        after = immutable_inputs(root, inputs, request["p6_baseline"])
        require(after == before, "P6 stand-in differs after the worker and streams close")
        write_once(control / "P6_after.json", dict(stamp(), state="pass", originals=after,
                   last_writer_receipt_sha256=digest(control / "child_closed.json")))
        worker_public = load(control / "worker.stdout.txt")
        require(valid_public(worker_public) and (control / "worker.stderr.txt").stat().st_size == 0,
                "unexpected worker public stream")
        require(rc == (2 if worker_public.get("status") == "integrity_stop" else 0), "worker status and exit differ")
        result = worker_public
    except Exception:
        with (control / "failure.txt").open("x", encoding="utf-8") as trace:
            traceback.print_exc(file=trace)
    write_once(control / "status.json", result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request")
    parser.add_argument("--expect-request-sha", required=True)
    parser.add_argument("--worker-parent-pin")
    args = parser.parse_args()
    try:
        path = request_path(args.request)
        require(digest(path) == args.expect_request_sha, "request SHA differs")
        request = load(path)
        require(request["mode"] == MODE and request["root"] == str(path.parent), "no local rehearsal admission")
        if args.worker_parent_pin is not None:
            from amendment01.workflow import run_request
            with observe_fixture_opens(path.parent, path.parent / "parent_control/worker_input_opens.jsonl"):
                answer = run_request(path, args.expect_request_sha, args.worker_parent_pin)
        else:
            answer = launch(path, args.expect_request_sha, request)
    except Exception:
        answer = {"status": "integrity_stop"}
    print(json.dumps(answer, sort_keys=True), flush=True)
    return 2 if answer.get("status") == "integrity_stop" else 0


if __name__ == "__main__":
    sys.exit(main())
