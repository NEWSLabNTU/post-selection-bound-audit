"""Verify CL765 transport and the original M_Y completion records."""

import base64
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
WORKSPACE = HERE.parent
LOG = WORKSPACE / "cl131_post_seed2_tools/phase_b/ssh_log"
REQUEST = HERE / "read_241_my_terminal_originals_once.sh"
REQUEST_SHA = "1b466f50757d19e0c3ad3dd19383c0321118ce5fe68c5d23a0b6ab0a6e659062"
HOST = "10.4.42.241"
ARM = "/home/thsxw/cl417_exposure/my_r3"
IDENTITY = "cl417-my-s20261007-v3"
NATIVE = "7c6db4d36cb24edea677b09ab14d1b18"
RUNTIME = f"{ARM}/runtime/{IDENTITY}"
FILES = {
    "terminal.json": (f"{ARM}/code/job/terminal.json", 256 * 1024),
    "run_record.json": (f"{RUNTIME}/runs/{NATIVE}/run_record.json", 1024 * 1024),
    "RUN_LINEAGE.jsonl": (f"{RUNTIME}/RUN_LINEAGE.jsonl", 2 * 1024 * 1024),
}


class Mismatch(ValueError):
    pass


def check(ok, label):
    if not ok:
        raise Mismatch(label)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def read_receipt(folder, number, request_sha):
    meta = json.loads((folder / "meta.json").read_bytes())
    raw = (folder / "stdout.txt").read_bytes()
    err = (folder / "stderr.txt").read_bytes()
    request = (folder / "request.txt").read_text(encoding="utf-8").encode()
    verify_transport(meta, number, request_sha, request, raw, err)
    return meta, raw


def verify_transport(meta, number, request_sha, request, raw, err):
    observed = [meta["n"], meta["host"], meta["rc"], meta["request_sha256"], sha(request),
                meta["stdout_sha256"], meta["stderr_sha256"]]
    expected = [number, HOST, 0, request_sha, request_sha, sha(raw), sha(err)]
    check(observed == expected, f"SSH receipt mismatch: observed={observed}, expected={expected}")
    return {"number": number, "rc": 0, "request_sha256": request_sha,
            "stdout_sha256": sha(raw), "stderr_sha256": sha(err)}


def decode(raw):
    records = [json.loads(line[11:]) for line in raw.splitlines() if line.startswith(b"CL765_FILE ")]
    check(len(records) == len(FILES) and {row["name"] for row in records} == set(FILES), "unexpected file set")
    outputs = {}
    for row in records:
        name = row["name"]
        path, limit = FILES[name]
        data = base64.b64decode(row.pop("base64"), validate=True)
        check(path == row["path"] and 0 < len(data) <= limit and len(data) == row["bytes"]
              and sha(data) == row["sha256"], f"file transfer mismatch: {name}")
        outputs[name] = data
    return records, outputs


def inspect(data, sample, say):
    terminal = json.loads(data["terminal.json"])
    run = json.loads(data["run_record.json"])
    lineage = data["RUN_LINEAGE.jsonl"]
    result = terminal["result"]
    observed = (terminal["state"], result["terminal_state"])
    expected = (sample["terminal"], sample["terminal_result"])
    check(observed == expected, f"terminal state mismatch: {observed} != {expected}")
    say("terminal", observed, expected)
    check(lineage.endswith(b"\n"), "lineage tail incomplete")
    say("lineage tail newline", True, True)
    rows = [json.loads(line) for line in lineage.splitlines()]
    starts = [row["run_id"] for row in rows if row.get("kind") == "run_start"]
    observed = (run.get("run_identity"), starts)
    expected = (sample["identity"], [sample["native_run_id"]])
    check(observed == expected == (IDENTITY, [NATIVE]), f"run identity mismatch: {observed} != {expected}")
    for name in ("run_id", "native_run_id"):
        if name in run:
            check(run[name] == NATIVE, f"run_record.{name} mismatch")
    say("run identity and native run bound by returned path", observed, expected)
    checkpoints = [row for row in rows if row.get("kind") == "checkpoint_complete"]
    epochs = [row.get("epoch") for row in checkpoints]
    check(all(type(epoch) is int for epoch in epochs) and sorted(epochs) == list(range(1, 101))
          and sorted(epochs) == sample["published_epochs"], "checkpoint epochs incomplete or duplicated")
    last = next(row for row in checkpoints if row["epoch"] == 100)
    last_step = last.get("global_step")
    check(type(last_step) is int and last_step > 0 and last_step % 100 == 0,
          "last step is not a positive multiple of 100")
    per_epoch = last_step // 100
    for row in checkpoints:
        epoch = row["epoch"]
        check(type(row.get("global_step")) is int and row["global_step"] == epoch * per_epoch,
              f"wrong step at epoch {epoch}")
        check(isinstance(row.get("checkpoint_sha256"), str)
              and re.fullmatch("[0-9a-f]{64}", row["checkpoint_sha256"]), f"invalid checkpoint SHA at epoch {epoch}")
        if "run_id" in row:
            check(row["run_id"] == NATIVE, f"checkpoint belongs to a different run at epoch {epoch}")
    say("checkpoint coverage", [len(epochs), min(epochs), max(epochs), per_epoch, last_step],
        [100, 1, 100, sample["steps"]["latest"]["global_step"] // 100, sample["steps"]["latest"]["global_step"]])
    terminal_last = result["last_complete_checkpoint"]
    check(last["checkpoint_sha256"] == terminal_last["checkpoint_sha256"], "last checkpoint SHA differs from terminal")
    say("last checkpoint SHA", last["checkpoint_sha256"], terminal_last["checkpoint_sha256"])
    for key in ("epoch", "global_step"):
        check(last[key] == terminal_last[key] == sample["latest_checkpoint"][key], f"last checkpoint {key} mismatch")
    check(last["checkpoint_path"] == terminal_last["checkpoint_path"] == sample["latest_checkpoint"]["path"],
          "last checkpoint path differs from terminal or #3130")
    check(last_step == sample["steps"]["latest"]["global_step"] and result["completed_epochs"] == 100,
          "terminal steps or completed epochs mismatch")
    say("final checkpoint path and terminal epochs", [last["checkpoint_path"], result["completed_epochs"]],
        [sample["latest_checkpoint"]["path"], 100])
    return {key: result[key] for key in ("disturbed", "affected_epochs", "completed_epochs", "last_complete_checkpoint")}


def fixture():
    digest = "a" * 64
    last_path = f"{RUNTIME}/checkpoints/epoch=100-b{NATIVE[:16]}.ckpt"
    checkpoints = [{"kind": "checkpoint_complete", "epoch": n, "global_step": 4111 * n,
                    "checkpoint_sha256": digest, "checkpoint_path": last_path} for n in range(1, 101)]
    rows = [{"kind": "run_start", "run_id": NATIVE}, *checkpoints]
    term = {"state": "completed_finished", "result": {"terminal_state": "finished", "completed_epochs": 100,
            "disturbed": False, "affected_epochs": {},
            "last_complete_checkpoint": {k: v for k, v in checkpoints[-1].items() if k != "kind"}}}
    run = {"run_identity": IDENTITY}
    sample = {"terminal": "completed_finished", "terminal_result": "finished", "identity": IDENTITY,
              "native_run_id": NATIVE, "published_epochs": list(range(1, 101)),
              "steps": {"latest": {"global_step": 411100}},
              "latest_checkpoint": {"epoch": 100, "global_step": 411100, "path": last_path}}

    def encode(t, r, lin):
        return {"terminal.json": json.dumps(t).encode(), "run_record.json": json.dumps(r).encode(),
                "RUN_LINEAGE.jsonl": b"".join(json.dumps(row).encode() + b"\n" for row in lin)}

    data = encode(term, run, rows)
    payload = [{"name": name, "path": FILES[name][0], "bytes": len(raw), "sha256": sha(raw),
                "base64": base64.b64encode(raw).decode()} for name, raw in data.items()]

    def frame(items):
        return b"".join(b"CL765_FILE " + json.dumps(row).encode() + b"\n" for row in items)

    request = b"fixture request\n"
    stdout = frame(payload)
    meta = {"n": 1, "host": HOST, "rc": 0, "request_sha256": sha(request),
            "stdout_sha256": sha(stdout), "stderr_sha256": sha(b"")}
    verify_transport(meta, 1, sha(request), request, stdout, b"")
    _, observed = decode(stdout)
    check(observed == data, "fixture transport changes bytes")
    inspect(observed, sample, lambda *args: None)
    print("FIXTURE PASS positive: all six properties, plus snapshot binding")

    damaged = deepcopy(payload)
    damaged[0]["base64"] = base64.b64encode(data["terminal.json"][:-1] + b"]").decode()
    wrong_run = dict(run, run_identity=IDENTITY + "x")
    wrong_state = dict(term, state="other")
    wrong_step = deepcopy(rows)
    wrong_step[1]["global_step"] += 1
    missing_sha = deepcopy(rows)
    del missing_sha[1]["checkpoint_sha256"]
    wrong_last = deepcopy(term)
    wrong_last["result"]["last_complete_checkpoint"]["checkpoint_sha256"] = "b" + digest[1:]
    for label, run_check in (
        ("single transferred byte", lambda: decode(frame(damaged))),
        ("wrapper stdout digest", lambda: verify_transport(meta, 1, sha(request), request, stdout + b"x", b"")),
        ("wrapper rc", lambda: verify_transport(dict(meta, rc=1), 1, sha(request), request, stdout, b"")),
        ("terminal state", lambda: inspect(encode(wrong_state, run, rows), sample, lambda *args: None)),
        ("wrong run identity", lambda: inspect(encode(term, wrong_run, rows), sample, lambda *args: None)),
        ("extra run_start", lambda: inspect(encode(term, run, rows + rows[:1]), sample, lambda *args: None)),
        ("missing epoch", lambda: inspect(encode(term, run, rows[:1] + rows[2:]), sample, lambda *args: None)),
        ("duplicate epoch", lambda: inspect(encode(term, run, rows + rows[1:2]), sample, lambda *args: None)),
        ("wrong global step", lambda: inspect(encode(term, run, wrong_step), sample, lambda *args: None)),
        ("missing checkpoint SHA", lambda: inspect(encode(term, run, missing_sha), sample, lambda *args: None)),
        ("different final digest", lambda: inspect(encode(wrong_last, run, rows), sample, lambda *args: None)),
        ("missing final newline", lambda: inspect(dict(data, **{"RUN_LINEAGE.jsonl": data["RUN_LINEAGE.jsonl"][:-1]}),
                                                  sample, lambda *args: None)),
    ):
        try:
            run_check()
        except Mismatch as error:
            print(f"FIXTURE PASS negative: {label} rejected ({error})")
        else:
            raise Mismatch(f"fixture unexpectedly accepted: {label}")


def real(number):
    old = LOG / "3130_10.4.42.241"
    check(sha((old / "meta.json").read_bytes()) ==
          "8a5247ed62945b4d8ed9e787370b6bc3d715868f2f2140ea2e44e6c829887524", "#3130 meta SHA mismatch")
    _, prior_raw = read_receipt(old, 3130, "b183ff77da7690a52c8d393786c54984b124c50a00743e973ed925878efb85d0")
    check(sha(prior_raw) == "9559e52c843e2aed7cbf6bbf398a7b367c07dc96c778ea4a75a544a4020e746e", "#3130 stdout SHA mismatch")
    sample, = [json.loads(line[12:]) for line in prior_raw.splitlines() if line.startswith(b"MY_PROGRESS ")]
    folder = LOG / f"{number:04d}_{HOST}"
    check(sha(REQUEST.read_bytes()) == REQUEST_SHA, "local request drift")
    meta, raw = read_receipt(folder, number, REQUEST_SHA)
    print("TRANSPORT match", json.dumps(meta, sort_keys=True), flush=True)
    files, data = decode(raw)
    for row in files:
        print("FILE expected=remote manifest observed=local bytes and SHA match", json.dumps(row, sort_keys=True), flush=True)
    output = HERE / f"originals_{number}"
    output.mkdir()
    for name, body in data.items():
        (output / name).write_bytes(body)
    (output / "SHA256_MANIFEST.json").write_text(json.dumps({"ssh": meta, "files": files}, indent=2) + "\n",
                                               encoding="utf-8")
    facts = inspect(data, sample, lambda label, actual, expected:
                    print(f"CHECK {label} observed={actual} expected={expected}", flush=True))
    print("TERMINAL_FIELDS " + json.dumps(facts, sort_keys=True), flush=True)
    print("RESULT: PASS")


if __name__ == "__main__":
    if sys.argv[1:] == ["--fixture"]:
        fixture()
    else:
        real(int(sys.argv[1]))
