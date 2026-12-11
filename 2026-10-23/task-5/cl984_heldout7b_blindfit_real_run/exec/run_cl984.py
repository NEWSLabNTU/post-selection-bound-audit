"""PC coordinator. Each invocation advances the signed serial workflow or reports a wait."""
import argparse
import ast
import base64
from contextlib import contextmanager
import ctypes
from datetime import datetime, timezone
import json
import msvcrt
import os
from pathlib import Path
import re
import subprocess
import sys
import time

from preflight import HERE, LOG, SYSTEMS, WRAPPER, authority, numbered, require, sha

STATE = HERE / "state.json"
HOST = "10.4.42.241"
REMOTE_SOURCE = HERE / "remote_run.py"


def now():
    return datetime.now(timezone.utc).astimezone().isoformat()


def atomic(path, raw):
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("wb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    tmp.replace(path)


def save(state):
    atomic(STATE, (json.dumps(state, indent=2) + "\n").encode())


@contextmanager
def journal_handle():
    create = ctypes.WinDLL("kernel32", use_last_error=True).CreateFileW
    create.argtypes = [ctypes.c_wchar_p, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p,
                       ctypes.c_uint32, ctypes.c_uint32, ctypes.c_void_p]
    create.restype = ctypes.c_void_p
    handle = create(str(LOG), 0xC0000000, 1, None, 3, 0x80, None)
    if handle == ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    fd = msvcrt.open_osfhandle(handle, os.O_BINARY | os.O_RDWR)
    with os.fdopen(fd, "r+b") as stream:
        yield stream


def append_pending(state, stream, current):
    pending = state["pending"]
    digest = sha(current)
    require(digest in (pending["before"], pending["after"]), "journal changed during pending append")
    if digest == pending["before"]:
        stream.seek(0, os.SEEK_END)
        stream.write(base64.b64decode(pending["bytes"]))
        stream.flush()
        os.fsync(stream.fileno())
        stream.seek(0)
        current = stream.read()
    require(sha(current) == pending["after"], "journal append verification failed")
    state["sha"] = pending["after"]
    state["audit"].append({key: value for key, value in pending.items() if key != "bytes"})
    state["pending"] = None
    save(state)


def with_journal(state, action=None):
    with journal_handle() as stream:
        current = stream.read()
        if state["pending"] is not None:
            append_pending(state, stream, current)
            stream.seek(0)
            current = stream.read()
        check_snapshot(current, state["sha"])
        if action is None:
            return
        event, reservation = action
        last = numbered(current)[-1]
        number = event["number"]
        require(number == last + int(reservation), "incorrect journal number")
        suffix = ("\n## 第 %s 条（CL984 盲终拟合，scoring，系统 %s）\n"
                  % (number, event["system"])) if reservation else ""
        suffix += json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n"
        raw = suffix.encode("utf-8")
        state["pending"] = {"number": number, "last_before": last, "last_after": number,
                            "launch_id": event["launch_id"], "event": event["event"],
                            "before": state["sha"], "after": sha(current + raw),
                            "bytes": base64.b64encode(raw).decode()}
        save(state)
        append_pending(state, stream, current)


def remote(action, data):
    wire = base64.b64encode(json.dumps(data).encode()).decode()
    source = REMOTE_SOURCE.read_bytes()
    payload = base64.b64encode(source).decode()
    request = (
        "nvidia-smi\nfree -g\nset -eu\numask 077\n"
        "task=/home/thsxw/cl131/cl984_run\n"
        "mkdir -p \"$task\"\n"
        f"source=\"$task/remote_{sha(source)}.py\"\n"
        "if test ! -f \"$source\"; then\n"
        f"base64 -d >\"$source\" <<'PYDATA'\n{payload}\nPYDATA\n"
        "fi\n"
        f"printf '%s  %s\\n' {sha(source)} \"$source\" | sha256sum -c\n"
        "nice -n 19 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python "
        f"-I -B \"$source\" {action} {wire}\n"
    ).encode()
    script = HERE / f"request_{action}_{time.time_ns()}.sh"
    script.write_bytes(request)
    executed = subprocess.run([sys.executable, "-B", str(WRAPPER), HOST, "--script", str(script),
                               "--timeout", "90"], capture_output=True)
    token = re.search(rb"\[ssh_log\] #(\d+) host=", executed.stdout)
    require(token is not None, f"SSH log wrapper did not record {action}")
    directory = WRAPPER.parent / "ssh_log" / f"{int(token[1]):04d}_{HOST}"
    meta = json.loads((directory / "meta.json").read_bytes())
    stdout = (directory / "stdout.txt").read_bytes()
    require(meta["request_sha256"] == sha(request) and meta["stdout_sha256"] == sha(stdout),
            "SSH wrapper evidence drift")
    print(f"{action} SSH #{int(token[1])} rc={meta['rc']}", flush=True)
    require(meta["rc"] == 0, f"241 {action} failed; inspect SSH #{int(token[1])}")
    return stdout.decode("utf-8").splitlines()


def value(lines, prefix):
    return next((line[len(prefix):] for line in lines if line.startswith(prefix)), None)


def statically_check_receipt_source(source):
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call):
            continue
        fn = node.func
        if isinstance(fn, ast.Name) and fn.id == "open":
            operand = node.args[0]
        elif isinstance(fn, ast.Attribute) and fn.attr in ("open", "read_bytes", "read_text", "iterdir"):
            if isinstance(fn.value, ast.Name) and fn.value.id == "os" and fn.attr == "open":
                if len(node.args) > 1 and ast.unparse(node.args[1]) == "os.O_WRONLY":
                    continue
                operand = node.args[0]
            else:
                operand = fn.value
        else:
            continue
        require(not re.search(r"\b(?:sealed|private)\b", ast.unparse(operand)),
                "private/sealed data read in collector")
    require('root / "public" / launch / "RECEIPT.json"' in source, "receipt path is not public")


def ordered(reserved, start):
    require(datetime.fromisoformat(reserved).timestamp() < start, "intent is not before launch")


def check_snapshot(raw, expected):
    require(sha(raw) == expected, "journal changed since prior committed snapshot")


def self_checks(auth):
    raw = LOG.read_bytes()
    check_snapshot(raw, auth["baseline"])
    require(numbered(raw)[-1] == 69, "initial journal number")
    changed = bytearray(raw)
    changed[len(changed) // 2] ^= 1
    try:
        check_snapshot(changed, auth["baseline"])
    except ValueError:
        pass
    else:
        raise ValueError("mutated log passed digest")
    stamp = "2026-12-06T00:00:00+00:00"
    epoch = datetime.fromisoformat(stamp).timestamp()
    trial = raw + json.dumps({"event": "reserved_before_open", "timestamp": stamp}).encode() + b"\n"
    start = epoch + 1
    ordered(json.loads(trial.splitlines()[-1])["timestamp"], start)
    mutation = trial[:len(raw)] + trial[len(raw):].replace(stamp.encode(), b"2026-12-06T00:00:02+00:00")
    try:
        ordered(json.loads(mutation.splitlines()[-1])["timestamp"], start)
    except ValueError:
        pass
    else:
        raise ValueError("late intent mutation passed")
    source = REMOTE_SOURCE.read_text(encoding="utf-8")
    statically_check_receipt_source(source)
    try:
        statically_check_receipt_source(source + '\nopen(root / "sealed" / "HANDOFF.bin")\n')
    except ValueError:
        pass
    else:
        raise ValueError("sealed open mutation passed scan")
    print("P1_LATE_INTENT=REFUSED P2_MODIFIED_LOG=REFUSED P5_SEALED_OPEN=REFUSED", flush=True)


def prepare(auth):
    require(not STATE.exists(), "already prepared; use step")
    self_checks(auth)
    data = {key: auth[key] for key in ("sums", "manifest")}
    data["systems"] = {system: item["sha"] for system, item in auth["systems"].items()}
    lines = remote("prepare", data)
    require("PREFLIGHT_OK" in lines, "preflight did not complete")
    for line in lines:
        if line.startswith("RELEASE "):
            _, system, raw = line.split()
            (HERE / f"release_s{system}.json").write_bytes(base64.b64decode(raw))
    for system in SYSTEMS:
        path = HERE / f"release_s{system}.json"
        require(json.loads(path.read_bytes())["binding_sha256"] == auth["systems"][system]["sha"],
                f"local release copy does not match binding {system}")
    atomic(HERE / "preflight_241.txt", ("\n".join(lines) + "\n").encode())
    save({"sha": auth["baseline"], "last": 69, "pending": None, "audit": [], "attempts": []})
    print("PREPARED")


def chosen(attempts):
    for system in SYSTEMS:
        outcomes = [item for item in attempts if item["system"] == system]
        if not outcomes:
            return system, 1
        last = outcomes[-1]
        if "status" not in last or (last["status"] == "SUCCESS" and not last.get("seal")):
            return system, last["sequence"]
        if last["status"] == "SUCCESS":
            continue
        if last["status"] == "REFUSED" or last["sequence"] == 2:
            return None
        return system, 2
    return None


def reserve(state, auth, system, sequence):
    prior_w5 = state.get("w5_wait")
    if prior_w5 is not None and time.time() < prior_w5:
        print(f"WAIT_W5_UNTIL {prior_w5}")
        return None
    lines = remote("w5", {"threshold": auth["threshold"]})
    sample = json.loads(value(lines, "W5 "))
    with (HERE / "w5.jsonl").open("a", encoding="utf-8") as stream:
        print(json.dumps({"system": system, "sequence": sequence, **sample}), file=stream)
    if not sample["admit"]:
        state["w5_wait"] = time.time() + 600
        save(state)
        print(f"WAIT_W5_UNTIL {state['w5_wait']}")
        return None
    state.pop("w5_wait", None)
    selected = auth["systems"][system]
    launch = f"CL984_s{system}_a{sequence}"
    release = HERE / f"release_s{system}.json"
    event = {"event": "reserved_before_open", "number": state["last"] + 1, "task": "CL984",
             "system": system, "launch_id": launch, "timestamp": now(), "split": "dev",
             "reader": "CL449 frozen worker", "purpose": "scoring",
             "registration_sha256": auth["registration"],
             "unlock_sha256": selected["binding"]["labels"]["unlock_sha256"],
             "planned_reads": auth["count"], "binding_sha256": selected["sha"],
             "release_sha256": sha(release.read_bytes())}
    attempt = {"system": system, "sequence": sequence, "reservation": event, "w5": sample}
    state["attempts"].append(attempt)
    state["last"] = event["number"]
    with_journal(state, (event, True))
    return attempt


def close(state, attempt, status, result):
    record = attempt["reservation"]
    attempt["status"] = status
    attempt["receipt"] = result
    event = {"event": "closed", "number": record["number"], "task": "CL984",
             "system": record["system"], "launch_id": record["launch_id"], "purpose": "scoring",
             "timestamp": now(), "receipt_status": status,
             "receipt_utc": result["receipt_utc"] if result else None,
             "handoff_sha256": result["handoff_sha256"] if result else None,
             "no_view": "执行方未打开 H5、私有输出或封存物，仅查看公开回执"}
    with_journal(state, (event, False))
    print(f"CLOSED {record['launch_id']} {status}", flush=True)


def step(auth):
    state = json.loads(STATE.read_bytes())
    with_journal(state)
    choice = chosen(state["attempts"])
    if choice is None:
        print("ALL_SUCCESS" if len({x["system"] for x in state["attempts"] if x.get("seal")}) == 3
              else "STOP_NON_SUCCESS")
        return
    system, sequence = choice
    launch = f"CL984_s{system}_a{sequence}"
    selected = auth["systems"][system]
    attempt = next((x for x in state["attempts"] if x["reservation"]["launch_id"] == launch), None)
    payload = {"system": system, "launch": launch, "binding_sha256": selected["sha"],
               "manifest": auth["manifest"]}
    if attempt is None:
        earlier = [x for x in state["attempts"] if x["system"] == system]
        if earlier and earlier[-1]["status"] == "NO_RECEIPT":
            prior = dict(payload, launch=earlier[-1]["reservation"]["launch_id"])
            require(value(remote("poll", prior), "RECEIPT ") is None, "late receipt arrived; reconcile prior attempt")
        attempt = reserve(state, auth, system, sequence)
        if attempt is None:
            return
    if attempt.get("status") == "SUCCESS":
        seal = value(remote("seal", payload), "SEAL ")
        require(seal in ("BUSY", "READY", "RECOVERED"), "missing seal metadata result")
        if seal != "BUSY":
            attempt["seal"] = seal
            save(state)
        print(f"SEAL_{seal} {launch}")
        return

    # Once the durable remote launch marker exists, the command polls without relaunching.
    lines = remote("poll" if attempt.get("started") else "launch", payload)
    observed = json.loads(value(lines, "ATTEMPT "))
    if observed["started"] is not None:
        ordered(attempt["reservation"]["timestamp"], observed["started"])
        attempt["started"] = observed["started"]
        attempt["wrapper"] = observed["wrapper"]
        attempt["public"] = observed["public"]
        save(state)
    receipt = value(lines, "RECEIPT ")
    if receipt:
        raw = base64.b64decode(receipt, validate=True)
        result = json.loads(raw)
        status = result["status"]
        status_code = {"SUCCESS": 0, "REFUSED": 2, "FAILED": 3}
        require(result["launch_id"] == launch and result["system"] == system
                and result["exit_status"] == status_code[status], "receipt identity")
        if status == "SUCCESS":
            require(result["binding_sha256"] == selected["sha"] and result["code_manifest_sha256"] == auth["manifest"]
                    and result["h5_sha256"] == selected["binding"]["labels"]["h5_sha256"]
                    and re.fullmatch("[a-f0-9]{64}", result["handoff_sha256"]), "SUCCESS receipt binding")
        atomic(HERE / f"{launch}_RECEIPT.json", raw)
        close(state, attempt, status, result)
        return
    if observed["wrapper"] == f"refused {launch}" and not observed["public"]:
        close(state, attempt, "REFUSED", None)
        return
    require(observed["started"] is not None, "no launch marker; resume from journal")
    binding = selected["binding"]
    age = observed["time"] - observed["started"]
    if age >= binding["max_runtime_s"] + binding["publish_period_s"]:
        close(state, attempt, "NO_RECEIPT", None)
        return
    first = observed["started"] + binding["publish_delay_s"]
    print(f"WAIT_RECEIPT {launch} first_slot_near={first:.3f} age_s={age:.3f}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("prepare", "step"))
    action = parser.parse_args().action
    with (HERE / "controller.lock").open("a+b") as lock:
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        {"prepare": prepare, "step": step}[action](authority())


if __name__ == "__main__":
    main()
