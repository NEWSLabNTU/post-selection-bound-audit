"""Verify the fixed early CL770 receipts without starting any work on 241."""
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
LOG = T5 / "cl131_post_seed2_tools/phase_b/ssh_log"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def receipt(number, req, rc=0):
    root = LOG / f"{number}_10.4.42.241"
    meta = json.loads((root / "meta.json").read_bytes())
    require((meta["host"], meta["n"], meta["request_sha256"], meta["rc"]) == ("10.4.42.241", number, req, rc),
            f"receipt {number} binding")
    streams = []
    for name in ("stdout", "stderr"):
        raw = (root / f"{name}.txt").read_bytes()
        require(hashlib.sha256(raw).hexdigest() == meta[f"{name}_sha256"], f"receipt {number} {name} digest")
        streams.append(raw.decode("utf-8").splitlines())
    print(f"RECEIPT {number} rc={rc} start={meta['start']} end={meta['end']} stdout_sha256={meta['stdout_sha256']}")
    return streams


def by_prefix(rows, prefix):
    return [line.removeprefix(prefix) for line in rows if line.startswith(prefix)]


def main():
    a0_req = "4bcc4cccdf26d6a36a6aebb04923cfdfad242fd99bb7e71baea6ec3166369c3e"
    a4_req = "d93d6d45e35c8743c069aaa8d363d518a785151fdcb7f297563050b96fd1dd8a"
    launch_req = "e8bc457ddbe63995f8bbcd507014cbb2d3063ce19938b4b7d560f6595452bb8c"
    status_req = "a3a745bab4721c1a6c9e4ccc4a0786ff53c3b45a97094d4489a5edf9a328888a"
    readback, _ = receipt(3132, a0_req)
    require(by_prefix(readback, "RESULT ") == ['{"status": "READBACK_COMPLETE"}'], "A0 initial response incomplete")
    a4, _ = receipt(3133, a4_req)
    expected = {"M_X": ("a93dde243a8a4fddbdc3ff9f5bb9387b", 413700, 52949800),
                "M_Y": ("7c6db4d36cb24edea677b09ab14d1b18", 411100, 52620600)}
    rows = [json.loads(line) for line in by_prefix(a4, "A4_RESULT ")]
    require(len(rows) == 2 and {row["arm"] for row in rows} == expected.keys(), "A4 arm set")
    for row in rows:
        require((row["native_run_id"], row["step_rows"], row["sample_occurrences"]) == expected[row["arm"]],
                f"{row['arm']} A4 identity or counts")
        require(row["epochs"] == 100 and row["expected_manifest_sha256"] == row["observed_manifest_sha256"],
                f"{row['arm']} A4 order or count")
        print(f"A4_PASS {row['arm']} steps={row['step_rows']} samples={row['sample_occurrences']}")
    first, error = receipt(3137, launch_req, rc=255)
    require(not first and any("port 22 timed out" in line for line in error), "first delivery evidence")
    absent, _ = receipt(3142, status_req)
    root = "/home/thsxw/cl417_exposure/cl770_eval_20261129_01"
    require(by_prefix(absent, "CL770_ROOT_ABSENT ") == [root], "prior output root absence")
    launched, _ = receipt(3143, launch_req)
    require(any(line.startswith(f"CL770_ROOT {root} PID 793094 ") for line in launched) and
            any(line.startswith("mx ledger START ") for line in launched), "launch receipt")
    status, _ = receipt(3146, status_req)
    live, = [json.loads(line) for line in by_prefix(status, "CL770_STATUS ")]
    require(live["root"] == root and live["worker_pid"] == 793094 and live["same_worker_alive"] is True and
            live["mx"]["ledger_rows"] == 36, "first progress receipt")
    print("A0_A4_AND_FIRST_PROGRESS_RECEIPTS_PASS")


if __name__ == "__main__":
    main()
