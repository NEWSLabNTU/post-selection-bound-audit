"""Locally verify the read-only recovery request and its exact C07 result."""

import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import Mock, patch


HERE = Path(__file__).resolve().parent
JOURNAL = HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log"
REQUEST = HERE / "status_direct_241.sh"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(label, observed, expected):
    if observed != expected:
        print(f"{label} observed={observed!r} expected={expected!r}", flush=True)
        raise RuntimeError(label)
    print(f"{label} observed={observed!r} expected={expected!r}", flush=True)


def classify(report, config):
    state = report["state"]
    if not state:
        return "OWNER_UNRESOLVED"
    phase = state["phase"]
    current = state["verified_epoch"]
    seed = config["seed"]["verified_epoch"]
    check("cursor is within signed bounds", seed <= current <= config["last_epoch"], True)
    if phase in {"WAITING", "COMPARING"} and not (report["lock_held"] and report["owner_matches"]):
        return "OWNER_UNRESOLVED"
    if phase not in {"WAITING", "COMPARING", "COMPLETE"}:
        return "STOP_EVIDENCED"
    if "first_receipt" not in state:
        return "LIVE_PENDING"
    first = report["receipts"][state["first_receipt"]]
    record = first["receipt"]
    check("first receipt starts at accepted desktop boundary", record["previous_verified_epoch"], seed)
    check("first target epoch", record["target_epochs"][0], seed + 1)
    check("first comparator rc", record["comparator"]["rc"], 0)
    check("first judge rc", record["judge"]["rc"], 0)
    check("first judge disposition", record["verdict"]["status"], "ALL_HOLD")
    verified = record["verdict"]["verified_epoch"]
    check("first receipt advanced through its trigger", seed < max(record["target_epochs"]) <= verified <= current, True)
    check("first verified prefix", record["verdict"]["epochs"], list(range(1, verified + 1)))
    check("raw comparison framing", [line.split(" ", 1)[0].split("|", 1)[0]
                                     for line in first["stdout_head_tail"]], ["R_BEGIN", "B_PAIR", "R_END"])
    check("final raw judge line", first["judge_summaries"][-1], "JUDGE ALL_HOLD")
    return "HANDOVER_CONFIRMED"


def selfcheck(config):
    content = REQUEST.read_bytes()
    check("readonly request starts with the GPU identity command", content.split()[0], b"nvidia-smi")
    check("readonly request is byte-stable ASCII LF", b"\r" not in content and content.decode("ascii").encode() == content, True)
    python = content.split(b"<<'CL417_S1_DIRECT'\n", 1)[1].rsplit(b"CL417_S1_DIRECT", 1)[0]
    compiled = compile(python, REQUEST.name, "exec")
    report_script = {"__name__": "_cl417_direct_fixture"}
    mock = Mock(LOCK_SH=1, LOCK_NB=2, LOCK_UN=4)
    with patch.dict(sys.modules, {"fcntl": mock}):
        exec(compiled, report_script)
    root = config["root"]
    location = root + "/records/after_023"
    owner = {"pid": 124, "sid": 124, "birth_ticks": 789, "boot_id": config["host_identity"]["boot_id"]}
    receipt = {"run_ids": {k: v["id"] for k, v in config["runs"].items()}, "owner": owner,
               "manifest_sha256": report_script["MANIFEST_SHA"],
               "previous_verified_epoch": 23, "target_epochs": [24], "trigger_publications": {"24": {}},
               "comparator": {"rc": 0}, "judge": {"rc": 0}, "saved_at": "test",
               "verdict": {"status": "ALL_HOLD", "verified_epoch": 24, "epochs": list(range(1, 25))}}
    raw = {"stdout.txt": b"R_BEGIN fixture\nB_PAIR|fixture\nR_END|fixture\n",
           "judge_stdout.txt": b"SUMMARY E5 PASS\nJUDGE ALL_HOLD\n",
           "stderr.txt": b"", "judge_stderr.txt": b""}
    for name, (step, stream) in report_script["STREAMS"].items():
        receipt[step][stream + "_sha256"] = sha(raw[name])
    raw["receipt.json"] = json.dumps(receipt).encode()
    synthetic_read = lambda path, **kwargs: raw[path.name]
    reports = {}
    with patch.dict(report_script, {"read": synthetic_read}):
        with patch.object(Path, "resolve", lambda path: path):
            # Use a real pathlib Windows spelling for the fixture path and
            # the same lexical parent check as the Linux readback.
            local_root = HERE / "records" / "synthetic_server"
            local_location = str(local_root / "records" / "after_023")
            reports[location] = report_script["read_receipt"](local_root, local_location, owner, config)
            check("synthetic receipt rehashes raw stdout",
                  reports[location]["sha256"]["stdout.txt"], sha(raw["stdout.txt"]))
            raw["stdout.txt"] += b"changed"
            try:
                report_script["read_receipt"](local_root, local_location, owner, config)
            except RuntimeError as err:
                check("changed raw stream is refused", str(err).startswith("stream digest differs:"), True)
            else:
                raise RuntimeError("tamper fixture was accepted")
    state = {"phase": "WAITING", "verified_epoch": 23, "owner": owner}
    frame = {"state": state, "owner_matches": True, "lock_held": True, "receipts": reports}
    check("live identity without formal receipt is pending", classify(frame, config), "LIVE_PENDING")
    state.update(first_receipt=location, verified_epoch=24)
    check("first complete receipt confirms handover", classify(frame, config), "HANDOVER_CONFIRMED")
    check("same receipt but missing live owner stays unresolved",
          classify(dict(frame, owner_matches=False), config), "OWNER_UNRESOLVED")
    print("RESULT: PASS")


def check_log(config, reqs):
    with (JOURNAL / "index.jsonl").open(encoding="utf-8") as stream:
        index = [json.loads(row) for row in stream]
    request_sha = sha(REQUEST.read_bytes())
    activation = [row for row in index if row["host"] == "10.4.42.241" and
                  row["request_sha256"] == reqs["request_sha256"]["activate_241.sh"]]
    check("activation only sent once", len(activation), 1)
    check("activation reporting error recorded", (activation[0]["n"], activation[0]["rc"]), (3024, 1))
    readings = [row for row in index if row["host"] == "10.4.42.241" and row["request_sha256"] == request_sha]
    check("at least one independent readback", len(readings) >= 1, True)
    latest = readings[-1]
    path = JOURNAL / f"{latest['n']:04d}_10.4.42.241"
    check("installed activation connection closed before independent readback",
          activation[0]["end"] <= latest["start"], True)
    check("wrapper readback meta agrees", json.loads((path / "meta.json").read_bytes()), latest)
    check("remote independent readback rc", latest["rc"], 0)
    raw = (path / "stdout.txt").read_bytes()
    check("readback stdout digest", sha(raw), latest["stdout_sha256"])
    check("readback stderr digest", sha((path / "stderr.txt").read_bytes()), latest["stderr_sha256"])
    check("readback request digest", sha((path / "request.txt").read_text(encoding="utf-8").encode()), request_sha)
    lines = [line for line in raw.decode().splitlines() if line.startswith("S1_DIRECT ")]
    check("one server readback payload", len(lines), 1)
    report = json.loads(lines[0].split(" ", 1)[1])
    check("remote root matches", report["root"], config["root"])
    check("remote site matches", report["site"], config["host_identity"])
    check("remote manifest matches", report["manifest_sha256"], reqs["manifest_sha256"])
    check("remote pinned bytes match", report["pins"], config["files"])
    print("C07_META " + json.dumps(latest, sort_keys=True))
    print("S1_EVIDENCE " + json.dumps(report, sort_keys=True))
    print("RESULT: " + classify(report, config))


if __name__ == "__main__":
    manifest = json.loads((HERE / "MANIFEST.json").read_bytes())
    frozen = json.loads((HERE / "REQUESTS.json").read_bytes())
    if sys.argv[1:] == ["--selfcheck"]:
        selfcheck(manifest)
    else:
        check_log(manifest, frozen)
