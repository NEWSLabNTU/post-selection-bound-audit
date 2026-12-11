"""CL417 S1. Server-local trigger and receipt keeper for the registered C05/C06."""

import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import socket
import stat
import subprocess
import sys
import time


class Blocked(RuntimeError):
    pass


def require(condition, message):
    if not condition:
        raise Blocked(message)


def now():
    taipei = datetime.timezone(datetime.timedelta(hours=8))
    return datetime.datetime.now(taipei).isoformat(timespec="seconds")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def sync_dir(path):
    descriptor = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def write_json(path, value, replace=False):
    destination = path.with_name(path.name + ".new") if replace else path
    with destination.open("xb") as handle:
        handle.write(json_bytes(value))
        handle.flush()
        os.fsync(handle.fileno())
    if replace:
        os.replace(destination, path)
    sync_dir(path.parent)


def read_json(path):
    return json.loads(path.read_bytes())


def process(pid):
    try:
        path = Path("/proc") / str(pid)
        fields = (path / "stat").read_text().rsplit(")", 1)[1].split()
        if fields[0] in {"Z", "X"}:
            return None
        return {"pid": pid, "birth_ticks": int(fields[19]), "sid": int(fields[3]),
                "uid": path.stat().st_uid,
                "argv": (path / "cmdline").read_bytes().decode().rstrip("\0").split("\0")}
    except (FileNotFoundError, ProcessLookupError):
        return None


def host_identity(config):
    observed = {"host": socket.gethostname(), "uid": os.getuid(),
                "boot_id": Path("/proc/sys/kernel/random/boot_id").read_text().strip()}
    require(observed == config["host_identity"], f"wrong host identity: {observed}")
    return observed


def file_present(path):
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return False
    require(stat.S_ISREG(mode), f"not a regular file: {path}")
    return True


def checkpoint_path(run, epoch):
    return str(Path(run["root"]) / "checkpoints" /
               f"epoch={epoch:03d}-b{run['id'][:16]}.ckpt").replace("\\", "/")


def published(run, last_epoch):
    root = Path(run["root"])
    require(file_present(root / "runs" / run["id"] / "step_log_rank0.jsonl"),
            f"absent native run {run['id']}")
    path = root / "RUN_LINEAGE.jsonl"
    require(file_present(path), f"absent lineage: {path}")
    with path.open("rb") as handle:
        data = handle.read(4 * 1024 * 1024 + 1)
    require(len(data) <= 4 * 1024 * 1024, f"lineage exceeds bound: {path}")
    # A concurrent writer can leave a final fragment. It is not a publication.
    rows = data.split(b"\n")[:-1]
    records = {}
    for raw in rows:
        row = json.loads(raw)
        if row.get("kind") not in {"run_start", "checkpoint_complete"}:
            continue
        require(row.get("run_id", run["id"]) == run["id"], f"wrong run in {path}")
        if row["kind"] != "checkpoint_complete":
            continue
        epoch = row.get("epoch")
        require(type(epoch) is int and 1 <= epoch <= last_epoch and epoch not in records,
                f"invalid or duplicate epoch in {path}: {epoch}")
        require(row.get("checkpoint_path") == checkpoint_path(run, epoch),
                f"checkpoint identity mismatch in {path}: epoch {epoch}")
        digest = row.get("checkpoint_sha256")
        step = row.get("global_step")
        require(isinstance(digest, str) and re.fullmatch("[0-9a-f]{64}", digest)
                and type(step) is int and step > 0, f"invalid publication: {path} epoch {epoch}")
        records[epoch] = {"sha256": digest, "global_step": step,
                          "present": file_present(Path(row["checkpoint_path"]))}
    ready, pending = publication_sets(records)
    return ready, pending


def publication_sets(records):
    require(sorted(records) == list(range(1, max(records, default=0) + 1)),
            f"published epochs have a gap: {sorted(records)}")
    return ({epoch: record for epoch, record in records.items() if record["present"]},
            sorted(epoch for epoch, record in records.items() if not record["present"]))


def next_publications(ready, pending, verified):
    require(set(range(1, verified + 1)) <= set(ready), "verified lineage prefix is absent")
    hi = max(ready, default=verified)
    require(not any(epoch < hi for epoch in pending),
            f"missing checkpoint before another publication: {pending}")
    return list(range(verified + 1, hi + 1))


def site(config):
    observed = host_identity(config)
    for side, run in config["runs"].items():
        ready, pending = published(run, config["last_epoch"])
        epoch = config["seed"]["verified_epoch"]
        require(not [n for n in pending if n <= epoch], f"unavailable seed prefix: {side}")
        require(set(range(1, epoch + 1)) <= set(ready)
                and ready[epoch]["sha256"] == run["epoch_23_sha256"],
                f"run seed does not match accepted epoch {epoch}: {side}")
    for role, expected in config["training"].items():
        row = process(expected["pid"])
        require(row and row["uid"] == observed["uid"] and
                row["birth_ticks"] == expected["birth_ticks"], f"wrong or absent v3 {role}: {row}")
    return {"host": observed, "run_ids": {k: v["id"] for k, v in config["runs"].items()},
            "training": config["training"]}


def preflight(root, manifest_sha):
    require(root.is_absolute() and root.resolve() == root and root.is_dir(),
            f"incorrect control directory: {root}")
    manifest = root / "MANIFEST.json"
    require(file_present(manifest), "manifest absent")
    data = manifest.read_bytes()
    require(sha(data) == manifest_sha, "manifest digest differs")
    config = json.loads(data)
    require(str(root) == config["root"], "control root differs from manifest")
    pins = {}
    for name, expected in config["files"].items():
        path = root / name
        require(path.parent == root and file_present(path), f"pinned file absent: {path}")
        pins[name] = sha(path.read_bytes())
        require(pins[name] == expected, f"pinned file digest differs: {path}")
    return config, pins


def compare_argv():
    return ["/bin/bash", "--noprofile", "--norc", "-s"]


def judge_argv(root, raw):
    return [sys.executable, "-I", "-B", str(root / "judge_v3v2_cl612_r2.py"), str(raw)]


def capture(argv, stdout_path, stderr_path, timeout, stdin=None):
    start = now()
    with stdout_path.open("xb") as out, stderr_path.open("xb") as err:
        try:
            rc = subprocess.run(argv, input=stdin, stdout=out, stderr=err,
                                timeout=timeout, check=False).returncode
        except subprocess.TimeoutExpired:
            rc = 124
        os.fsync(out.fileno())
        os.fsync(err.fileno())
    return {"argv": argv, "start": start, "end": now(), "rc": rc,
            "stdout_sha256": sha(stdout_path.read_bytes()),
            "stderr_sha256": sha(stderr_path.read_bytes())}


def first_difference(raw_lines, judge_lines):
    for line in raw_lines:
        if line.startswith("B_FIRST_DIFF|") and "|observed=none|" not in line:
            return line
    for line in raw_lines:
        if line.startswith("B_CK_SHA|") and not line.endswith("|match"):
            return line
        if line.startswith("B_CK_DIFF_PATHS|") and line.split("|observed=", 1)[-1] not in {
                '["$.cl89_meta.binding_config_sha256"]|expected=[]', "[]|expected=[]"}:
            return line
    return next((line for line in judge_lines if line.startswith("SUMMARY ") and " FAIL" in line),
                "see unchanged judge output")


def evaluate(raw, judge, compare_rc, judge_rc, config, target):
    raw_lines, judge_lines = raw.splitlines(), judge.splitlines()
    pair = "B_PAIR|v3-v2|observed=compared|expected=both sides present"
    for name, side in (("a", "v3"), ("b", "v2")):
        run = config["runs"][side]
        pair += f"|{name} {run['root']}/runs/{run['id']}"
    pairs = [line for line in raw_lines if line.startswith("B_PAIR|")]
    if pairs and pairs != [pair]:
        return {"status": "INCOMPLETE", "reason": "unbound or unconfirmed comparison pair"}
    if judge_rc == 10 and "JUDGE NOT_ALL_HOLD" in judge_lines:
        return {"status": "DISCREPANCY", "first_difference": first_difference(raw_lines, judge_lines)}
    try:
        require(compare_rc == 0 and judge_rc == 0 and pairs == [pair]
                and "R_NVSMI_RC=0" in raw_lines and "JUDGE ALL_HOLD" in judge_lines,
                "comparison or judge did not finish with a bound PASS")
        require(sum(line.startswith("R_BEGIN ") and
                    f" host={config['host_identity']['host']} " in line for line in raw_lines) == 1
                and raw_lines[-1].startswith("R_END|"), "comparison framing incomplete")
        for metric in range(1, 6):
            summary = [line for line in judge_lines if line.startswith(f"SUMMARY E{metric} ")]
            require(len(summary) == 1 and summary[0].startswith(f"SUMMARY E{metric} PASS"),
                    f"absent PASS summary for E{metric}")
        epochs = json.loads(summary[0].split("epochs=", 1)[1])
        require(type(epochs) is list and bool(epochs) and
                all(type(epoch) is int for epoch in epochs)
                and epochs == list(range(1, len(epochs) + 1))
                and target <= len(epochs) <= config["last_epoch"],
                "compared coverage is not contiguous through the published target")
        observed = {}
        for line in raw_lines:
            if not line.startswith("B_CK_SHA|E5|v3-v2|"):
                continue
            _, _, _, field, letter, path, recorded, expect, match = line.split("|")
            epoch = int(field.removeprefix("epoch "))
            side = {"a": "v3", "b": "v2"}[letter]
            digest = recorded.removeprefix("observed=")
            require(epoch in epochs and match == "match" and expect == f"expected={digest}"
                    and re.fullmatch("[0-9a-f]{64}", digest)
                    and path == checkpoint_path(config["runs"][side], epoch)
                    and (epoch, side) not in observed, "checkpoint digest or identity is invalid")
            observed[epoch, side] = digest
        require(len(observed) == 2 * len(epochs), "missing checkpoint digest evidence")
    except (Blocked, KeyError, IndexError, ValueError) as error:
        return {"status": "INCOMPLETE", "reason": str(error)}
    return {"status": "ALL_HOLD", "epochs": epochs, "verified_epoch": len(epochs),
            "checkpoint_sha256": {str(epoch): {side: observed[epoch, side] for side in ("v3", "v2")}
                                  for epoch in epochs}}


def run_receipt(root, config, manifest_sha, state, ready, targets):
    preflight(root, manifest_sha)
    after = state["verified_epoch"]
    receipt = root / "records" / f"after_{after:03d}"
    receipt.mkdir(mode=0o700)
    sync_dir(receipt.parent)
    state.update(phase="COMPARING", active_receipt=str(receipt), target_epochs=targets)
    write_json(root / "state.json", state, replace=True)
    compare = capture(compare_argv(), receipt / "stdout.txt", receipt / "stderr.txt",
                      config["compare_timeout_seconds"],
                      stdin=(root / "cmp_v3v2_cl612_241.sh").read_bytes())
    judge = capture(judge_argv(root, receipt / "stdout.txt"), receipt / "judge_stdout.txt",
                    receipt / "judge_stderr.txt", config["judge_timeout_seconds"])
    verdict = evaluate((receipt / "stdout.txt").read_text(encoding="utf-8"),
                       (receipt / "judge_stdout.txt").read_text(encoding="utf-8"),
                       compare["rc"], judge["rc"], config, targets[-1])
    if verdict["status"] == "ALL_HOLD":
        for epoch, info in ready.items():
            if epoch in verdict["epochs"] and verdict["checkpoint_sha256"][str(epoch)]["v3"] != info["sha256"]:
                verdict = {"status": "DISCREPANCY", "first_difference": f"v3 publication digest changed at epoch {epoch}"}
                break
    record = {"manifest_sha256": manifest_sha, "owner": state["owner"], "previous_verified_epoch": after,
              "target_epochs": targets, "trigger_publications": {e: ready[e] for e in targets},
              "run_ids": {k: v["id"] for k, v in config["runs"].items()},
              "comparator": compare, "judge": judge, "verdict": verdict, "saved_at": now()}
    write_json(receipt / "receipt.json", record)
    return str(receipt), verdict


def claim(path):
    import fcntl

    handle = path.open("ab")
    try:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        handle.close()
        raise Blocked("S1 ownership lock is already held") from None
    return handle


def bounds(root, config):
    # Bound output produced by this controller and its children. The registered
    # comparison continues to enforce its own checkpoint budget and CPU policy.
    import resource

    byte_limit = config["per_file_max_bytes"]
    resource.setrlimit(resource.RLIMIT_FSIZE, (byte_limit, byte_limit))
    require(shutil.disk_usage(root).free >= config["reserve_free_bytes"] + config["max_receipt_bytes"],
            "insufficient free space above configured reserve")


def live_training(config):
    for expected in config["training"].values():
        row = process(expected["pid"])
        if not row or row["birth_ticks"] != expected["birth_ticks"] or row["uid"] != config["host_identity"]["uid"]:
            return False
    return True


def observe(root, manifest_sha, config):
    with claim(root / "owner.lock"):
        own = process(os.getpid())
        require(own["pid"] == own["sid"], "observer does not own a detached session")
        own["boot_id"] = host_identity(config)["boot_id"]
        state = {"owner": own, "manifest_sha256": manifest_sha, "started_at": now(),
                 "phase": "WAITING", "verified_epoch": config["seed"]["verified_epoch"]}
        write_json(root / "state.json", state)
        deadline = time.monotonic() + config["max_lifetime_seconds"]
        total_bytes = 0
        try:
            while time.monotonic() < deadline:
                latest = state["verified_epoch"]
                ready, pending = published(config["runs"]["v3"], config["last_epoch"])
                targets = next_publications(ready, pending, latest)
                if targets:
                    bounds(root, config)
                    require(total_bytes + config["max_receipt_bytes"] <= config["receipt_budget_bytes"],
                            "task receipt budget exhausted")
                    require(time.monotonic() + config["compare_timeout_seconds"] +
                            config["judge_timeout_seconds"] < deadline, "deadline too close for new receipt")
                    receipt, verdict = run_receipt(root, config, manifest_sha, state, ready, targets)
                    total_bytes += sum((Path(receipt) / name).stat().st_size for name in
                                       ("stdout.txt", "stderr.txt", "judge_stdout.txt", "judge_stderr.txt", "receipt.json"))
                    state.update(last_receipt=receipt, first_receipt=state.get("first_receipt", receipt),
                                 last_verdict=verdict["status"], last_receipt_at=now())
                    state.pop("active_receipt")
                    if verdict["status"] != "ALL_HOLD":
                        state.update(phase=verdict["status"], stop_reason=verdict)
                        break
                    state.update(phase="WAITING", verified_epoch=verdict["verified_epoch"])
                    if state["verified_epoch"] == config["last_epoch"]:
                        state.update(phase="COMPLETE", ended_at=now())
                        break
                    write_json(root / "state.json", state, replace=True)
                    continue
                if not live_training(config):
                    # Re-read once to close the publication/exit race.
                    fresh, unfinished = published(config["runs"]["v3"], config["last_epoch"])
                    if next_publications(fresh, unfinished, latest):
                        continue
                    state.update(phase="TERMINAL_SHORTFALL", pending_epochs=unfinished,
                                 terminal_path=config["terminal_path"],
                                 terminal_file_present=file_present(Path(config["terminal_path"])))
                    break
                time.sleep(min(config["publication_interval_seconds"], max(0, deadline - time.monotonic())))
            else:
                state.update(phase="INCOMPLETE", stop_reason="observer lifetime exhausted")
        except (OSError, Blocked, ValueError) as error:
            state.update(phase="INCOMPLETE", stop_reason=f"{type(error).__name__}: {error}")
        state["ended_at"] = now()
        write_json(root / "state.json", state, replace=True)


def activate(root, manifest_sha, config, pins):
    identity = site(config)
    argv = [sys.executable, "-I", "-B", "-S", str(root / "controller.py"), "run",
            str(root), manifest_sha]
    write_json(root / "ACTIVATION.json", {"argv": argv, "site": identity,
                                         "manifest_sha256": manifest_sha, "requested_at": now()})
    with (root / "observer.log").open("xb") as out:
        child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=out,
                                 stderr=subprocess.STDOUT, cwd=root, start_new_session=True)
    child_identity = process(child.pid)
    require(child_identity and child_identity["sid"] == child.pid, "detached child identity unavailable")
    write_json(root / "SPAWN.json", {"process": child_identity, "saved_at": now(),
                                    "manifest_sha256": manifest_sha})
    for _ in range(100):
        if (root / "state.json").is_file():
            status(root, manifest_sha, config, pins)
            return
        if child.poll() is not None:
            raise Blocked(f"observer exited before initialization: {child.returncode}")
        time.sleep(0.1)
    raise Blocked("observer initialization pending; read status independently")


def status(root, manifest_sha, config, pins):
    import fcntl

    identity = host_identity(config)
    result = {"observed_at": now(), "root": str(root), "site": identity, "pins": pins,
              "manifest_sha256": manifest_sha, "receipts": {}}
    for filename in ("ACTIVATION.json", "SPAWN.json", "state.json"):
        path = root / filename
        result[filename] = read_json(path) if file_present(path) else None
    lock_path = root / "owner.lock"
    result["lock_held"] = None
    if state and file_present(lock_path):
        result["lock_held"] = False
        with lock_path.open("rb") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_SH | fcntl.LOCK_NB)
            except BlockingIOError:
                result["lock_held"] = True
            else:
                fcntl.flock(lock, fcntl.LOCK_UN)
    state = result["state.json"]
    if state:
        owner = state["owner"]
        expected = {k: v for k, v in owner.items() if k != "boot_id"}
        result["owner_readback"] = process(owner["pid"])
        activation = result["ACTIVATION.json"]
        result["owner_matches"] = bool(activation and owner["boot_id"] == identity["boot_id"]
                                       and activation["argv"] == expected["argv"]
                                       and expected == result["owner_readback"])
        for key in ("first_receipt", "last_receipt"):
            if key not in state or state[key] in result["receipts"]:
                continue
            path = Path(state[key])
            require(path.parent == root / "records" and re.fullmatch(r"after_\d{3}", path.name),
                    "receipt path is outside task records")
            hashes = {name: sha((path / name).read_bytes()) for name in
                      ("receipt.json", "stdout.txt", "stderr.txt", "judge_stdout.txt", "judge_stderr.txt")}
            record = read_json(path / "receipt.json")
            require(record["owner"] == owner and record["manifest_sha256"] == manifest_sha
                    and all(record[step][f"{stream}_sha256"] == hashes[name]
                            for step, stream, name in
                            (("comparator", "stdout", "stdout.txt"), ("comparator", "stderr", "stderr.txt"),
                             ("judge", "stdout", "judge_stdout.txt"), ("judge", "stderr", "judge_stderr.txt"))),
                    f"receipt owner or raw digest mismatch: {path}")
            result["receipts"][str(path)] = {"sha256": hashes, "record": record}
    print("S1_STATUS " + json.dumps(result, sort_keys=True), flush=True)


def main():
    action, raw_root, manifest_sha = sys.argv[1:]
    root = Path(raw_root)
    config, pins = preflight(root, manifest_sha)
    if action == "activate":
        activate(root, manifest_sha, config, pins)
    elif action == "run":
        observe(root, manifest_sha, config)
    elif action == "status":
        status(root, manifest_sha, config, pins)
    else:
        raise Blocked(f"unknown action {action}")


if __name__ == "__main__":
    try:
        main()
    except (Blocked, OSError, ValueError) as error:
        sys.exit(f"S1_BLOCKED {type(error).__name__}: {error}")
