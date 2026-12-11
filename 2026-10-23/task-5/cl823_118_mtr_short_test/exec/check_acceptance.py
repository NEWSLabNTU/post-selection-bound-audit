import argparse
import ast
import copy
import json
import sys
from pathlib import PurePosixPath, PureWindowsPath

from remote_io_r2 import HERE, RECORDS, T5, sha


OLD = T5 / "cl722_mtr_trial_dispatch"
REMOTE = PurePosixPath("/home/thsxw/cl820/cl823")
LOCAL = PureWindowsPath(str(HERE))
EXPECTED = {"batch": 64, "polylines": 768, "steps": 24, "warmup": 4, "workers": 8, "mode": "768",
            "allocator": "expandable_segments:True"}


def report(name, observed, expected):
    print(json.dumps({"name": name, "observed": observed, "expected": expected, "pass": observed == expected},
                     sort_keys=True), flush=True)
    if observed != expected:
        raise ValueError(name)


def normalized(code):
    source = ast.parse(code)
    source.body = [statement for statement in source.body if not (
        isinstance(statement, ast.FunctionDef) and statement.name == "gpu_state"
        or isinstance(statement, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id in ("ROOT", "CARD") for target in statement.targets))]
    del source.body[0]  # Module heading describes the host.
    root_tokens = {
        "118 task or allocator binding differs": "241 task or allocator binding differs",
        "CL823_GPU_BEFORE": "SUPP04_241_GPU_BEFORE",
        "CL823_TRAIN_RESULT": "SUPP04_241_TRAIN_RESULT",
    }
    for item in ast.walk(source):
        if isinstance(item, ast.Assign) and [getattr(target, "id", None) for target in item.targets] == ["data_root"]:
            item.value = ast.Constant("task data location")
        if isinstance(item, ast.Constant) and isinstance(item.value, str):
            item.value = root_tokens.get(item.value, item.value)
    return ast.dump(source)


def settings(observed):
    return {key: observed[key] for key in EXPECTED} == EXPECTED


def occupancy(info):
    target = info["selected"]
    the_run = set(info["task_pids"])
    return (target["name"] == "NVIDIA GeForce RTX 4090" and target["compute_cap"] == "8.9"
            and not any(gpu_uuid == target["uuid"] for gpu_uuid, _ in info["before_apps"])
            and not any(int(pid) in the_run for _, pid in info["after_apps"])
            and info["compute_verified"] and info["remaining_pids"] == [] and info["shm_residual"] == [])


def presentation(raw, summary):
    return {
        "rows": raw["rows"],
        "wait_s": summary([row["wait_s"] for row in raw["rows"]]),
        "compute_s": summary([row["compute_s"] for row in raw["rows"]]),
        "peak_allocated_bytes": raw["peak_allocated_bytes"], "peak_reserved_bytes": raw["peak_reserved_bytes"],
        "gpu_total_bytes": raw["gpu_total_bytes"],
        "allocation_percent": 100 * raw["peak_allocated_bytes"] / raw["gpu_total_bytes"],
        "reservation_percent": 100 * raw["peak_reserved_bytes"] / raw["gpu_total_bytes"],
    }


def within(path, root):
    return path.is_absolute() and ".." not in path.parts and (path == root or root in path.parents)


def writes_in_scope(writes):
    for write in writes:
        host, name = write["host"], write["path"]
        if host == "local" and within(PureWindowsPath(name), LOCAL):
            continue
        if host != "118":
            return False
        path = PurePosixPath(name)
        if within(path, REMOTE):
            continue
        if (path.parent == PurePosixPath("/dev/shm") and write["class"] == "auto-native-loader-ipc"
                and path.name.startswith(("sem.cl823-", "torch_"))):
            continue
        return False
    return True


def fixture(summary):
    ref = (OLD / "supp04_train_241.py").read_text(encoding="utf-8")
    current = (HERE / "supp04_train_118.py").read_text(encoding="utf-8")
    report("P1 positive original training and config AST", normalized(current) == normalized(ref), True)
    changed = current.replace("batch, cap = {'768': (64, 768)", "batch, cap = {'768': (32, 768)", 1)
    report("P1 negative one changed source parameter", normalized(changed) == normalized(ref), False)
    report("P1 positive launch settings", settings(EXPECTED.copy()), True)
    for name, different in {"batch": 32, "polylines": 256, "steps": 25, "warmup": 5, "workers": 7,
                            "mode": "256", "allocator": "expandable_segments:False"}.items():
        report(f"P1 negative launch {name}", settings({**EXPECTED, name: different}), False)
    available = {"selected": {"uuid": "target", "name": "NVIDIA GeForce RTX 4090", "compute_cap": "8.9"},
                 "before_apps": [["other", "88"]], "after_apps": [["other", "88"]], "task_pids": [414],
                 "remaining_pids": [], "compute_verified": True, "shm_residual": []}
    report("P2 positive free target and clean exit", occupancy(available), True)
    report("P2 negative other compute present before launch",
           occupancy({**available, "before_apps": [["target", "112"]]}), False)
    report("P2 negative lingering own compute PID",
           occupancy({**available, "after_apps": [["target", "414"]]}), False)
    raw = {"rows": [{"step": 4, "wait_s": 0.1, "compute_s": 0.2}], "peak_allocated_bytes": 150,
           "peak_reserved_bytes": 200, "gpu_total_bytes": 300}
    calculated = presentation(raw, summary)
    report("P3 positive recomputed presentation", calculated == presentation(raw, summary), True)
    adjusted = copy.deepcopy(calculated)
    adjusted["rows"][0]["wait_s"] = 0.3
    report("P3 negative one changed measured wait", adjusted == presentation(raw, summary), False)
    report("P3 negative one changed peak", {**calculated, "peak_allocated_bytes": 151} == presentation(raw, summary), False)
    allowed = [{"host": "local", "path": str(LOCAL / "records/fixture.txt"), "class": "explicit"},
               {"host": "118", "path": str(REMOTE / "trial_result.json"), "class": "explicit"},
               {"host": "118", "path": "/dev/shm/sem.cl823-414-1", "class": "auto-native-loader-ipc"}]
    report("P4 positive both write roots and native IPC", writes_in_scope(allowed), True)
    rejected = copy.deepcopy(allowed)
    rejected[1]["path"] = "/tmp/fixture.txt"
    report("P4 negative one write target outside task root", writes_in_scope(rejected), False)
    rejected = copy.deepcopy(allowed)
    rejected[1]["host"] = "142"
    report("P4 negative one write on source host", writes_in_scope(rejected), False)


def actual(summary, bound):
    frozen = json.loads((RECORDS / "frozen_run.json").read_bytes())
    for name, expected in frozen["hashes"].items():
        report("frozen artifact " + name, sha(HERE / name), expected)
    raw_lines = (RECORDS / "short_test_118_ssh.txt").read_text(encoding="utf-8").splitlines()
    report("foreground run SSH exit", raw_lines[-1], "SSH_EXIT=0")
    events = [(line, json.loads(raw)) for line, raw in enumerate(raw_lines, 1)
              if raw.startswith("{") and '"event"' in raw]
    event = {value["event"]: (line, value) for line, value in events}
    started = event["launch"][1]
    report("P1 observed runtime settings", settings(started), True)
    report("P1 staged train implementation SHA-256", started["train_sha256"], bound["helpers"]["trial_train_r5.py"])
    report("P1 staged loader implementation SHA-256", started["loader_sha256"], bound["helpers"]["trial_data.py"])
    report("P1 staged 118 entry SHA-256", started["entry_sha256"], frozen["hashes"]["supp04_train_118.py"])
    report("P1 plan SHA-256 at launch", started["plan_sha256"], frozen["hashes"]["ACCEPTANCE_PLAN.md"])
    closeout = event["closeout"][1]
    report("P2 target occupancy and clean shutdown", occupancy(closeout), True)
    report("P2 own parent plus eight worker PIDs witnessed", len(closeout["task_pids"]) >= 9, True)
    before = [line.split(" ", 1)[1] for line in raw_lines if line.startswith("CL823_GPU_BEFORE ")]
    report("P2 single native GPU start record", len(before), 1)
    report("P2 selected GPU UUID in native entry", json.loads(before[0])["target"][1], closeout["selected"]["uuid"])
    result = event["result_file"][1]["result"]
    raw_result = next(json.loads(raw.split(" ", 1)[1]) for raw in raw_lines if raw.startswith("CL823_TRAIN_RESULT "))
    report("P3 result stdout and persisted result equality", result, raw_result)
    report("P1 unchanged native timing implementation parameters",
           [result[key] for key in ("batch_size", "polylines", "workers", "requested_steps", "warmup_steps")],
           [64, 768, 8, 24, 4])
    report("P3 complete native train status", result["status"], "complete")
    rows = result["rows"]
    report("P3 original zero-based measured steps", [row["step"] for row in rows], list(range(4, 24)))
    recomputed = presentation(result, summary)
    for key in ("wait_s", "compute_s"):
        report("P3 original summary reproduced " + key, recomputed[key], result[key])
    report("P3 peak bytes ordered within device total", 0 < result["peak_allocated_bytes"] <= result["peak_reserved_bytes"]
           <= result["gpu_total_bytes"], True)
    scope = json.loads((RECORDS / "scope_inventory.json").read_bytes())
    report("P4 explicit write and native IPC locations", writes_in_scope(scope["writes"]), True)
    report("P4 unexpected shell/SSH effects", scope["unexpected_effects"], [])
    report("P4 final task IPC residual", closeout["shm_residual"], [])
    with (RECORDS / "checked_result.json").open("x", encoding="utf-8") as stream:
        json.dump({"result": result, "computed": recomputed, "closeout": closeout,
                   "record_lines": {name: event[name][0] for name in ("launch", "closeout", "result_file")}},
                  stream, indent=2, sort_keys=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("fixtures", "actual"))
    opts = parser.parse_args()
    bound = json.loads((RECORDS / "bound_inputs.json").read_bytes())
    path = OLD / "trial_stats.py"
    report("verified CL722 summary implementation", sha(path), bound["helpers"][path.name])
    sys.path.insert(0, str(OLD))
    from trial_stats import summary

    fixture(summary)
    if opts.mode == "actual":
        actual(summary, bound)
    print(f"RESULT: PASS ({opts.mode})")


if __name__ == "__main__":
    main()
