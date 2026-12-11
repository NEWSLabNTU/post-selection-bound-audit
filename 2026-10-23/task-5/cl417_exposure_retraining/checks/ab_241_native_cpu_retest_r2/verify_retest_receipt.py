"""Verify the one saved retest request and the stages it actually reached."""
import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RECORDS = HERE / "records"
OWN_REQUEST = HERE / "run_241_cpu_retest_frozen.sh"
DOMAIN = re.compile(r"\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=(.*)$")
DESTRUCTIVE = re.compile(r"\b(?:sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|rmdir|mv)\s+-?[\w/\"]")


def emit(item, **fields):
    print(json.dumps({"item": item, **fields}, sort_keys=True), flush=True)


def check(item, got, want):
    emit(item, observed=got, expected=want, match=got == want)
    if got != want:
        raise ValueError(item)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def line_json(stdout):
    return [json.loads(line) for line in stdout.splitlines() if line.startswith("{")]


def main():
    local = (RECORDS / "ssh_wrapper_output.txt").read_text(encoding="utf-8")
    lines = [(line, DOMAIN.fullmatch(line)) for line in local.splitlines()]
    matches = [match for _, match in lines if match]
    if len(matches) != 1:
        emit("disposition", state="UNKNOWN", reason="single wrapper footer unavailable")
        return
    serial, rc = matches[0].groups()
    folder = ROOT / "cl131_post_seed2_tools" / "phase_b" / "ssh_log" / f"{int(serial):04d}_10.4.42.241"
    meta = json.loads((folder / "meta.json").read_bytes())
    request = (folder / "request.txt").read_text(encoding="utf-8")
    stdout = (folder / "stdout.txt").read_bytes()
    stderr = (folder / "stderr.txt").read_bytes()
    frozen = json.loads((RECORDS / "before_send.json").read_bytes())
    check("wrapper host, ID and rc", [meta["host"], str(meta["n"]), str(meta["rc"])],
          ["10.4.42.241", serial, rc])
    check("recorded request SHA", digest(request.encode()), frozen["complete_request_sha256"])
    check("actual wrapper request SHA", meta["request_sha256"], frozen["complete_request_sha256"])
    check("post-run local request SHA", digest(OWN_REQUEST.read_bytes()), frozen["complete_request_sha256"])
    check("raw stdout SHA", digest(stdout), meta["stdout_sha256"])
    check("raw stderr SHA", digest(stderr), meta["stderr_sha256"])
    emit("request provenance", serial=meta["n"], start=meta["start"], end=meta["end"],
         request_lines=len(request.splitlines()), stdout_lines=len(stdout.splitlines()),
         stderr_lines=len(stderr.splitlines()), destructive_mode_hits=DESTRUCTIVE.findall(request))
    output = stdout.decode("utf-8")
    rows = line_json(output)
    stages = sorted({row["stage"] for row in rows if "stage" in row})
    reached = [row["precheck"] for row in rows if "precheck" in row]
    child_rc = [int(line.split()[-1]) for line in output.splitlines() if line.startswith("NATIVE_SUBPROCESS_RC ")]
    emit("execution stages", stages=stages, prechecks=reached, child_rc=child_rc, remote_rc=meta["rc"])
    print("SCOPE: exact current Codex dispatch artifacts, one SSH wrapper request and that receipt")
    print("LOCAL_MANUAL: named-file reads, sealed request generation, verification and report")
    print("GAPS: textual scan cannot see other sessions or prove absence of side effects in C extensions")
    if not isinstance(meta["rc"], int) or meta["rc"] == 255:
        emit("disposition", state="UNKNOWN", reason="remote receipt unavailable")
        return
    if meta["rc"] != 0:
        emit("disposition", state="FAILED", reason="nonzero remote return code", stages=stages, prechecks=reached)
        return
    check("completed bounded CPU child", child_rc, [0])
    check("pre-site independent checks", reached, [
        "isolated pre-site flags", "process uid", "authority identity", "approved process env",
        "isolated network interfaces", "candidate purelib", "four site files",
        "metadrive canonical init file", "metadrive readable regular init file", "metadrive historical init SHA",
        "scenarionet canonical init file", "scenarionet readable regular init file", "scenarionet historical init SHA",
    ])
    check("independent check results", [row["observed"] == row["expected"] for row in rows if "precheck" in row],
          [True] * len(reached))
    source = next(row for row in rows if row.get("stage") == "normal_site_startup")
    config = json.loads((HERE / "input_241_cpu_effective.json").read_bytes())
    check("observed PYTHONPATH order", source["paths"][1:3], config["process"]["env"]["PYTHONPATH"].split(":"))
    identities = {row["module"]: row["observed"] for row in rows if row.get("stage") == "repository_identity"}
    check("two loaded package identities", identities, config["package_identity"])
    check("executed candidate runtime", next(row["ok"] for row in rows if row.get("stage") == "candidate_runtime"), True)
    check("scope of loaded package and runtime reports",
          [row["module"] for row in rows if row.get("stage") == "import" and row.get("ok")],
          ["metadrive.scenario.scenario_description", "scenarionet.common_utils",
           "pytorch_lightning", "torch", "h5py"])
    numbered = [(row["index"], row["worker"], row["count"], row["start"], row["end"], row["exact_h5_values"])
                for row in rows if row.get("stage") == "batch"]
    check("four worker batches", numbered, [(i, i, 128, 128 * i, 128 * (i + 1) - 1, True) for i in range(4)])
    workers = next(row["processes"] for row in rows if row.get("stage") == "worker_exit")
    check("four distinct workers", len({w["pid"] for w in workers}), 4)
    check("four normal exits", [(w["alive"], w["exit_code"]) for w in workers], [(False, 0)] * 4)
    check("rows/batches and CUDA status",
          [[row["rows"], row["batches"], row["cuda_initialized"]] for row in rows
           if row.get("stage") == "four_worker_result" and row.get("ok")], [[512, 4, False]])
    checks = [line for line in output.splitlines() if line.endswith(": OK")]
    check("initial and final package member equality",
          sorted(checks), sorted([name + ": OK" for name in frozen["file_sha256"] if name != "SHA256SUMS"] * 2))
    emit("disposition", state="PASSED")


if __name__ == "__main__":
    main()
