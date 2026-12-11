"""Read back only this handover's frozen requests and their C07 receipts."""

import hashlib
import json
from pathlib import Path
import sys


DIRECTORY = Path(__file__).resolve().parent
JOURNAL = DIRECTORY.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check(name, seen, expected):
    print(f"{name} observed={seen!r} expected={expected!r}", flush=True)
    if seen != expected:
        raise ValueError(name)


def main():
    command, = sys.argv[1:]
    manifest = json.loads((DIRECTORY / "MANIFEST.json").read_bytes())
    requests = json.loads((DIRECTORY / "REQUESTS.json").read_bytes())
    with (JOURNAL / "index.jsonl").open(encoding="utf-8") as stream:
        index = [json.loads(line) for line in stream]
    matching = {part: [row for row in index if row["host"] == "10.4.42.241" and
                       row["request_sha256"] == requests["request_sha256"][part + "_241.sh"]]
                for part in ("stage", "activate", "status")}
    check("staging requests", len(matching["stage"]), 1)
    check("activation request count", len(matching["activate"]), 0 if command == "stage" else 1)
    check("status requests so far", bool(matching["status"]), command == "status")
    rows = matching[command]
    meta = rows[-1]
    directory = JOURNAL / f"{meta['n']:04d}_10.4.42.241"
    check("journal meta", json.loads((directory / "meta.json").read_bytes()), meta)
    stdout = (directory / "stdout.txt").read_bytes()
    check("wrapper stdout SHA", sha(stdout), meta["stdout_sha256"])
    check("wrapper stderr SHA", sha((directory / "stderr.txt").read_bytes()), meta["stderr_sha256"])
    check("wrapper recorded the request digest", sha((directory / "request.txt").read_text(
        encoding="utf-8").encode("utf-8")), meta["request_sha256"])
    print("C07_META " + json.dumps(meta, sort_keys=True), flush=True)
    check("remote exit", meta["rc"], 0)
    marker = "S1_STAGE " if command == "stage" else "S1_STATUS "
    lines = [line[len(marker):] for line in stdout.decode().splitlines() if line.startswith(marker)]
    check("readback payload count", len(lines), 1)
    report = json.loads(lines[0])
    check("control root", report["root"], requests["control_root"])
    check("manifest SHA", report["manifest_sha256"], requests["manifest_sha256"])
    check("installed byte pins", report["pins"], manifest["files"])
    if command == "stage":
        check("native run identity", report["site"]["run_ids"],
              {k: v["id"] for k, v in manifest["runs"].items()})
        check("v3 job and entry", report["site"]["training"], manifest["training"])
        check("stage host and boot", report["site"]["host"], manifest["host_identity"])
        print("RESULT: STAGED")
        return
    check("stage completed before activation",
          matching["stage"][0]["end"] <= matching["activate"][0]["start"], True)
    check("readback host and boot", report["site"], manifest["host_identity"])
    if command == "status":
        check("status starts after activation SSH exit", matching["activate"][0]["end"] <= meta["start"], True)
    state = report["state.json"]
    if not state:
        raise ValueError("no authoritative observer state; preserve activation without retry")
    check("state manifest", state["manifest_sha256"], requests["manifest_sha256"])
    owner = state["owner"]
    print("S1_IDENTITY " + json.dumps({"owner": owner, "phase": state["phase"],
         "detached": owner["pid"] == owner["sid"], "verified_epoch": state["verified_epoch"],
         "independent": command == "status", "lock_held": report["lock_held"]}, sort_keys=True), flush=True)
    check("owner has its own session", owner["pid"] == owner["sid"], True)
    if state["phase"] in {"WAITING", "COMPARING"}:
        check("exact live owner identity", report["owner_matches"], True)
        check("exclusive server lock held", report["lock_held"], True)
    else:
        print("S1_STOP " + json.dumps(state, sort_keys=True), flush=True)
    if command == "status" and state.get("first_receipt"):
        first = report["receipts"][state["first_receipt"]]
        check("first receipt starts at desktop cursor", first["record"]["previous_verified_epoch"], 23)
        check("same detached owner signed first receipt", first["record"]["owner"], owner)
        check("first receipt run pair", first["record"]["run_ids"],
              {k: v["id"] for k, v in manifest["runs"].items()})
        print("S1_FIRST " + json.dumps({"path": state["first_receipt"],
              "digests": first["sha256"], "target_epochs": first["record"]["target_epochs"],
              "verdict": {k: v for k, v in first["record"]["verdict"].items() if k != "checkpoint_sha256"},
              "comparator": first["record"]["comparator"], "judge": first["record"]["judge"]}, sort_keys=True))
        if first["record"]["verdict"]["status"] == "ALL_HOLD" and state["phase"] in {"WAITING", "COMPARING", "COMPLETE"}:
            check("first server verification advanced the cursor",
                  23 < first["record"]["verdict"]["verified_epoch"] <= state["verified_epoch"], True)
            print("RESULT: HANDOVER_CONFIRMED")
        else:
            print("RESULT: STOP_EVIDENCED")
    elif state["phase"] in {"WAITING", "COMPARING"}:
        print("RESULT: LIVE_PENDING" if command == "status" else "RESULT: ACTIVATED")
    else:
        print("RESULT: STOP_EVIDENCED")


if __name__ == "__main__":
    main()
