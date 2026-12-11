"""Run the synthetic rehearsal in independently sealed child processes."""
import json
import os
from pathlib import Path
import subprocess
import sys

from sealed_eval import SealedRun, digest, public_status, python_stage, require, write_once


HERE = Path(__file__).resolve().parent
GATE = Path("/home/thsxw/cl131/cl149_gate")
FORMAL = Path("/home/thsxw/cl131/formal_s20261007")
BASE = Path("/home/thsxw/cl417_exposure")
FIXTURE = BASE / "cl770_b7_synthetic_20261129_01"
RUN = BASE / "cl770_b7_run_20261129_01"


def read_json(path):
    return json.loads(path.read_bytes())


def publish(stage, state, counts=None):
    print(json.dumps(public_status(stage, state, counts), sort_keys=True), flush=True)


def run_child(sealed, stage, *args):
    return sealed.start(python_stage(stage, *args))


def skipped(sealed, stage):
    sealed.skip(stage)
    publish(stage, "not_run")


def collect_negative(sealed):
    base = sealed.root / "edge_f3"
    base.mkdir(mode=0o700)
    command = (sys.executable, "-B", "-m", "b7_stages", "edge", str(FIXTURE), str(base), "--arm", "mx")
    with (base / "stdout.txt").open("xb") as out, (base / "stderr.txt").open("xb") as err:
        result = subprocess.run(command, cwd=base, stdin=subprocess.DEVNULL, stdout=out, stderr=err,
                                close_fds=True, start_new_session=True, umask=0o077)
    stderr = (base / "stderr.txt").read_text(errors="replace")
    actual_stop = result.returncode != 0 and ("ScoringStopped" in stderr)
    write_once(base / "control.json", {"status": "pass" if actual_stop else "fail", "rc": result.returncode,
                                      "stdout_sha256": digest(base / "stdout.txt"), "stderr_sha256": digest(base / "stderr.txt")})
    require(actual_stop, "synthetic ineligible F3 did not stop via the original gate")


def main():
    os.umask(0o077)
    sealed = SealedRun(RUN)
    files = [HERE / filename for filename in ("b7_flow.py", "b7_prepare.py", "b7_stages.py",
                                               "sealed_eval.py", "d5.py", "metrics.py")]
    sealed.bind(files + [FORMAL / "code/cl131/scoring.py", GATE / "cl149_gate.py"])
    base, rc = run_child(sealed, "prepare", "b7_prepare", FIXTURE)
    if rc:
        publish("prepare", "fail")
        return 2
    bind = read_json(FIXTURE / "binding.json")
    publish("prepare", "pass", {"windows": bind["arm_windows"], "actions": bind["arm_actions"],
                                 "invalid_windows": bind["synthetic_invalid_windows"],
                                 "missing_days": bind["edge_fixture_missing_days"]})
    collect_negative(sealed)
    gates = {}
    for arm in ("mx", "my"):
        name = arm + "_f3"
        base = RUN / name
        _, rc = run_child(sealed, name, "b7_stages", "f3", FIXTURE, base, "--arm", arm)
        if rc:
            publish(name, "fail")
            return 2
        result = read_json(base / "control.json")
        gates[arm] = result["passed"]
        publish(name, "pass" if gates[arm] else "fail", {"truth_windows": result["truth_windows"]})
    for arm in ("mx", "my"):
        name = arm + "_score"
        if not gates[arm]:
            skipped(sealed, name)
            continue
        base = RUN / name / "score"
        _, rc = run_child(sealed, name, "cl131.scoring", "--ledger", FIXTURE / arm,
                          "--cache", FIXTURE / "cache", "--h5", FIXTURE / "truth_synthetic.h5",
                          "--scorer-dir", GATE, "--out", base)
        if rc:
            publish(name, "fail")
            return 2
        result = read_json(base / "SUMMARY.json")
        publish(name, "pass", {"windows": result["windows"], "invalid_windows": result["windows"] - result["scorable"]})
    for arm in ("mx", "my"):
        name = arm + "_reconcile"
        if not gates[arm]:
            skipped(sealed, name)
            continue
        base = RUN / name
        _, rc = run_child(sealed, name, "b7_stages", "reconcile", FIXTURE, base,
                          "--arm", arm, "--source", RUN / (arm + "_score") / "score")
        if rc:
            publish(name, "fail")
            return 2
        publish(name, "pass", {"windows": read_json(base / "reconciliation.json")["windows"]})
    if all(gates.values()):
        name = "trigger"
        _, rc = run_child(sealed, name, "b7_stages", name, FIXTURE, RUN / name, "--source", RUN)
        if rc or not (RUN / name / "receipt.json").is_file():
            publish(name, "fail")
            return 2
        publish(name, "pass")
    else:
        skipped(sealed, "trigger")
    name = "p6"
    _, rc = run_child(sealed, name, "b7_stages", name, FIXTURE, RUN / name)
    if rc:
        publish(name, "fail")
        return 2
    publish(name, "pass", {"checked": read_json(RUN / name / "p6.json")["checked"]})
    return 0 if all(gates.values()) else 3


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, RuntimeError, OSError, KeyError):
        print('{"status":"integrity_stop"}', flush=True)
        sys.exit(2)
