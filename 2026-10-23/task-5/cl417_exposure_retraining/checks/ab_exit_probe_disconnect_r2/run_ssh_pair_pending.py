"""One future, separately approved pair of dedicated OpenSSH requests."""
import argparse
import hashlib
import json
import queue
import subprocess
import threading
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CASE = "cl417-ab-exit-cpu-disconnect-r2"
INITIAL_DEADLINE = 12
READBACK_SECONDS = 7
SSH_BINARY = "C:/Windows/System32/OpenSSH/ssh.exe"
SSH_BINARY_SHA = "98d447730047f5df91373e852d057928a921c3d1e89938700ab656ba84b19dc8"
SSH = (
    SSH_BINARY, "-F", "none", "-T", "-o", "ControlMaster=no", "-o", "ControlPath=none", "-o", "ControlPersist=no",
    "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=4",
    "-o", "ConnectionAttempts=1", "thsxw@10.4.42.241", "bash --noprofile --norc -s",
)
APPROVAL_FIELDS = {"action", "case", "manifest_sha256", "ruling_path", "ruling_sha256", "approver_record"}


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def event():
    return {"utc_ns": time.time_ns(), "monotonic_ns": time.monotonic_ns()}


def save(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)


def save_json(path, body):
    save(path, (json.dumps(body, sort_keys=True, indent=2) + "\n").encode())


def parse_authority(approval_path, approval_sha, manifest_sha):
    raw = approval_path.read_bytes()
    require(sha(raw) == approval_sha, "supplied approval digest is not bound")
    approval = json.loads(raw)
    require(set(approval) == APPROVAL_FIELDS
            and (approval["action"], approval["case"], approval["manifest_sha256"]) ==
            ("APPROVED_CL417_CPU_EXIT_ONCE", CASE, manifest_sha), "approval does not bind this frozen CPU-only pair")
    ruling = Path(approval["ruling_path"])
    require(ruling.is_absolute() and ruling.resolve(strict=True) == ruling and ROOT in ruling.parents,
            "approval ruling must be an exact local workspace file")
    require(ruling.name != "RULING_CL417_EXIT_PROBE_IDENTITY_AND_DISCONNECT_r2.md",
            "the engineering ruling does not authorize starting the CPU substitute")
    require(sha(ruling.read_bytes()) == approval["ruling_sha256"], "approval ruling digest differs")
    require(isinstance(approval["approver_record"], str) and bool(approval["approver_record"].strip()),
            "original decision evidence reference required")
    return approval


def read_manifest(want):
    raw = (HERE / "FROZEN_REQUESTS.json").read_bytes()
    require(sha(raw) == want, "frozen request manifest differs")
    doc = json.loads(raw)
    require(doc["case"] == CASE and doc["ssh_argv"] == list(SSH), "transport scope differs")
    require(doc["ssh_binary_sha256"] == SSH_BINARY_SHA and sha(Path(SSH_BINARY).read_bytes()) == SSH_BINARY_SHA,
            "installed OpenSSH binary differs from the frozen dependency")
    expected = ("cpu_exit_probe_r2.py", "exit_identity_r2.py", "request_01_frozen.sh", "request_02_frozen.sh",
                "run_ssh_pair_pending.py", "REQUEST_AND_ACCEPTANCE_PLAN.md")
    require(set(doc["files"]) == set(expected), "manifest contents differ")
    source = {name: (HERE / name).read_bytes() for name in expected}
    require(all(sha(data) == doc["files"][name] for name, data in source.items()), "bound package member differs")
    return source["request_01_frozen.sh"], source["request_02_frozen.sh"]


def feed(stream, request, messages):
    try:
        with stream:
            stream.write(request)
            stream.flush()
    except OSError as exc:
        messages.put(("input_error", str(exc)))


def collect(stream, destination, messages):
    with stream, destination.open("xb") as output:
        while line := stream.readline(32768):
            output.write(line)
            output.flush()
            if line.startswith(b"CL417_READY "):
                messages.put(("ready", line[len(b"CL417_READY "):]))
    messages.put(("eof", None))


def first_connection(request, records):
    messages = queue.Queue()
    sent = event()
    with (records / "first_stderr.txt").open("xb") as errors:
        process = subprocess.Popen(SSH, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=errors)
        writer = threading.Thread(target=feed, args=(process.stdin, request, messages), daemon=True)
        reader = threading.Thread(target=collect, args=(process.stdout, records / "first_stdout.txt", messages), daemon=True)
        writer.start()
        reader.start()
        timeout_at = time.monotonic() + INITIAL_DEADLINE
        ready = None
        detail = {"ssh_client_pid": process.pid, "sent_at": sent}
        try:
            while time.monotonic() < timeout_at:
                kind, payload = messages.get(timeout=max(0.001, timeout_at - time.monotonic()))
                if kind != "ready":
                    raise ValueError(f"first dedicated SSH {kind}: {payload}")
                ready = json.loads(payload)
                require(ready["case"] == CASE and isinstance(ready["connection"], str), "unbound readiness marker")
                detail["ready"] = ready
                detail["ready_received_at"] = event()
                break
        except (queue.Empty, ValueError, KeyError) as exc:
            detail["ready_error"] = str(exc)
            ready = None
        finally:
            detail["alive_before_close"] = process.poll() is None
            if detail["alive_before_close"]:
                detail["close_requested_at"] = event()
                # This is the child SSH client created above. No shared transport is enabled.
                process.terminate()
            try:
                detail["ssh_rc"] = process.wait(timeout=2)
                detail["client_disconnected_at"] = event()
            except subprocess.TimeoutExpired:
                detail["close_error"] = "dedicated client exit not witnessed"
            reader.join(timeout=0.2)
            save_json(records / "first_connection.json", detail)
    return ready, detail


def second_connection(request, records, remaining):
    require(remaining > 0, "independent readback budget elapsed")
    started = event()
    try:
        process = subprocess.run(SSH, input=request, capture_output=True, timeout=remaining, check=False)
        rc, stdout, stderr = process.returncode, process.stdout, process.stderr
    except subprocess.TimeoutExpired as exc:
        rc, stdout, stderr = "timeout", exc.stdout or b"", exc.stderr or b""
    save(records / "second_stdout.txt", stdout)
    save(records / "second_stderr.txt", stderr)
    save_json(records / "second_connection.json", {"started_at": started, "finished_at": event(), "ssh_rc": rc})
    candidates = [json.loads(line) for line in stdout.splitlines() if line.startswith(b"{")]
    require(rc == 0 and len(candidates) == 1, "independent exit receipt unavailable")
    return candidates[0]


def validate_pair(ready, client, result):
    """Require both local transport closure and the independent server chain."""
    require(client["alive_before_close"] is True and client["ssh_rc"] != 0, "active dedicated client closure not witnessed")
    ordered = [client[key]["monotonic_ns"] for key in
               ("sent_at", "ready_received_at", "close_requested_at", "client_disconnected_at")]
    require(ordered == sorted(ordered), "local transport timeline differs")
    require(result["case"] == CASE and result["result"] == "PASS", "server-side exit evidence incomplete")
    native = result["native_disconnect"]
    require(native["transport"] == "ssh_stdout_epipe"
            and native["connection"] == result["first_connection"] == ready["connection"]
            and result["independent_connection"] != ready["connection"], "connection identities do not bind")
    require(native["disconnect_at"]["monotonic_ns"] >= ready["monotonic_ns"], "server disconnect precedes READY")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--execute", action="store_true")
    parser.add_argument("--manifest-sha", required=True)
    parser.add_argument("--approval", type=Path)
    parser.add_argument("--approval-sha")
    args = parser.parse_args()
    first, second = read_manifest(args.manifest_sha)
    if not args.execute:
        print(json.dumps({"state": "FROZEN_CHECK_ONLY", "case": CASE, "first": sha(first), "second": sha(second)}))
        return 0
    require(args.approval is not None and args.approval_sha is not None, "separate CPU approval is required")
    approval = parse_authority(args.approval, args.approval_sha, args.manifest_sha)
    records = HERE / "execution_records"
    records.mkdir()
    save_json(records / "one_cpu_dispatch.json", {"case": CASE, "approval": approval, "approval_sha": args.approval_sha,
                                                 "manifest_sha": args.manifest_sha, "ssh": SSH, "opened_at": event()})
    try:
        ready, detail = first_connection(first, records)
        require("client_disconnected_at" in detail, "first client exit could not be confirmed")
        elapsed = (time.monotonic_ns() - detail["client_disconnected_at"]["monotonic_ns"]) / 1e9
        result = second_connection(second, records, READBACK_SECONDS - elapsed)
        require(ready is not None, "readback available but readiness witness was not received")
        validate_pair(ready, detail, result)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        save_json(records / "disposition.json", {"case": CASE, "result": "UNKNOWN", "reason": str(exc)})
        return 2
    save_json(records / "disposition.json", {"case": CASE, "result": "PASS", "evidence": result})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
