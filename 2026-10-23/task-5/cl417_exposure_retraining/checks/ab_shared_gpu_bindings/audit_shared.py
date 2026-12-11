"""Static, local-only artifact check. No shadow module or shell entry is executed."""
import ast
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
OLD = T5 / "cl613_cl417_cl612_gate/codex_repair_20261124/watch_241_v5r3.py"
OLD_SHA = "9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5"


def check(field, got, want):
    print(json.dumps({"field": field, "observed": got, "expected": want}, sort_keys=True))
    if got != want:
        raise ValueError(field)


def define(raw):
    return {n.name: ast.dump(n, include_attributes=False) for n in ast.parse(raw).body if isinstance(n, ast.FunctionDef)}


def main():
    original = OLD.read_bytes()
    check("original watcher pin", hashlib.sha256(original).hexdigest(), OLD_SHA)
    variants = (ROOT / "shadow/watch_shared.py").read_bytes()
    old, new = define(original), define(variants)
    procedures = ("cards", "wait_card", "gate", "wait_release", "run_start")
    for name in procedures:
        check(f"function {name} unchanged", old[name] == new[name], True)
    negative = variants.replace(b"v['free'] >= MIN_FREE", b"v['free'] >= MIN_FREE - 1", 1)
    check("single-threshold mutation is distinguished", define(negative)["cards"] != old["cards"], True)
    start = (ROOT / "shadow/start_shared.py").read_text()
    site = json.loads((ROOT / "staged/site_lock.shared.pending.json").read_bytes())
    check("reservation-field absence", any(key in start or key in site["site"] for key in ("slot_start", "slot_end")), False)
    check("monotonic evidence and consume ordering",
          start.index("started_ns = time.monotonic_ns()") < start.index("write_new(receipt") < start.index("subprocess.run("), True)
    check("outer timeout and exit reserve", "run_limit <= 2580" in start and '"exit_reserve_seconds": 120' in start, True)
    check("pending authority", [site["state"], site["execution_authority"]], ["PENDING", None])
    shadow_start = (ROOT / "shadow/start_241.sh").read_text()
    check("prepared script retains real W5 gates and detached process", all(x in shadow_start for x in (
          "idx=1; want=00000000:04:00.0", "FLOOR=150000000000", "QUOTA=4294967296",
          "none_qualified_bound_first_card_job_waits", 'nohup setsid env -u ATEN_CPU_CAPABILITY -u MKL_CBWR')), True)
    check("candidate production input literal absent from shadow start",
          "/mnt/evo/thsxw/cl417_exposure/h5_trainorder" in shadow_start, False)
    for name in ("shadow/start_shared.py", "shadow/watch_shared.py", "shadow/shared_common.py",
                 "shadow/observe_shared.py", "shadow/check_shared.py", "staged/verify_deploy.py"):
        ast.parse((ROOT / name).read_bytes(), filename=name)
    print("SHARED_SHADOW_STATIC watcher_function_matches=5 staged_python_parsed=6 launch_executed=0")


if __name__ == "__main__":
    main()
