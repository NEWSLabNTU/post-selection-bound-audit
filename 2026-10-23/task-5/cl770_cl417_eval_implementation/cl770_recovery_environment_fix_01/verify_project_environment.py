"""Compare the one project-environment receipt against the frozen probe and plan."""
import hashlib
import json
from pathlib import Path
import re
import sys

BASE = Path(__file__).resolve().parent
LOG = BASE.parents[1] / "cl131_post_seed2_tools/phase_b/ssh_log"
ENV = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128"
PYTHON = ENV + "/bin/python3.10"
REQUIRED = {"numpy", "h5py", "torch", "omegaconf"}
FIELDS = ("origin", "loaded", "sha256", "version", "distribution_version", "distribution_root")


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def witness(condition, observed, expected):
    print(f"observed={observed!r} expected={expected!r}", flush=True)
    if not condition:
        raise SystemExit(2)


def read_receipt(path):
    calls = re.findall(r"^\[ssh_log\] #(\d+) host=10\.4\.42\.241 rc=([^\r\n]+)$",
                       path.read_text(encoding="utf-8"), re.M)
    witness(len(calls) == 1, calls, "one invocation to 241")
    number, rc = calls[0]
    raw_dir = LOG / f"{int(number):04d}_10.4.42.241"
    meta = json.loads((raw_dir / "meta.json").read_bytes())
    witness(meta["host"] == "10.4.42.241" and str(meta["rc"]) == rc,
            (meta["host"], meta["rc"]), ("10.4.42.241", rc))
    sent = (BASE / "probe_project_environment_241.sh").read_bytes()
    copy = (raw_dir / "request.txt").read_text(encoding="utf-8").encode("utf-8")
    witness(sent == copy and sha(sent) == meta["request_sha256"], sha(sent), meta["request_sha256"])
    raw = {}
    for channel in ("stdout", "stderr"):
        raw[channel] = (raw_dir / (channel + ".txt")).read_bytes()
        actual = sha(raw[channel])
        witness(actual == meta[channel + "_sha256"], actual, meta[channel + "_sha256"])
    return raw_dir, meta, raw


def compare_views(rows):
    issues = []
    if [row["phase"] for row in rows] != ["outside", "inside"]:
        return ["missing the outside/inside pair"]
    outside, inside = rows
    for view in rows:
        if (view["python"], view["prefix"], view["uid"], view["isolation_flag"],
                view["dont_write_bytecode"], view["cuda_visible_devices"]) != (PYTHON, ENV, 1000090, 1, True, ""):
            issues.append(view["phase"] + " interpreter identity or flags differ")
        if set(view["packages"]) != REQUIRED or not view["passes"]:
            issues.append(view["phase"] + " package or isolation admission failed")
        libs = view["mapped_libraries"]
        if libs["outside_admitted_paths"] or libs["not_readonly_inside"]:
            issues.append(view["phase"] + " library scope differs")
    if outside.get("python_sha256") != inside.get("python_sha256"):
        issues.append("interpreter SHA differs")
    for name in sorted(REQUIRED):
        a, b = (row["packages"].get(name, {}) for row in rows)
        if ([a.get(key) for key in FIELDS] != [b.get(key) for key in FIELDS]
                or a.get("status") != "pass" or b.get("status") != "pass" or b.get("readonly") is not True):
            issues.append(name + " load binding differs")
    view = inside.get("namespace", {})
    flags = ("private", "pid_view", "readonly_project_env", "readonly_interpreter",
             "readonly_test_projection", "account_home_absent")
    if (view.get("project_mounts") != [ENV] or view.get("gpu_device_nodes") != []
            or any(view.get(key) is not True for key in flags)):
        issues.append("explicit namespace observations differ")
    return issues


def main():
    input_path, output_path = map(Path, sys.argv[1:])
    raw_dir, meta, raw = read_receipt(input_path)
    lines = raw["stdout"].decode("utf-8", errors="replace").splitlines()
    rows = [json.loads(line.removeprefix("ENVIRONMENT ")) for line in lines if line.startswith("ENVIRONMENT ")]
    issues = compare_views(rows)
    if (meta["rc"] != 0 or lines.count("CL770_PROJECT_ENVIRONMENT_PROBE_COMPLETE") != 1
            or lines.count("OUTSIDE_ENVIRONMENT_RC=0") != 1 or lines.count("INSIDE_ENVIRONMENT_RC=0") != 1):
        issues.append("foreground probe did not close with both successes")
    print(f"observed={issues!r} expected=[]", flush=True)
    with output_path.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump({"status": "stop" if issues else "pass", "receipt": str(raw_dir), "meta": meta,
                   "phases": rows, "issues": issues,
                   "system_blas_links": [line for line in lines if line.startswith("SYSTEM_BLAS_")]},
                  handle, indent=2, sort_keys=True)
        handle.write("\n")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
