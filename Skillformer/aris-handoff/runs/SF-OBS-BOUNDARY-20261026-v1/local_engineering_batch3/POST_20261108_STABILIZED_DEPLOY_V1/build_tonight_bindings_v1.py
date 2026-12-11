"""Final READY bindings for tonight's two delegated actions: upload of the shared bundle and the raw launch.

Starts from the reviewed DRAFT plans in DEPLOY_DRAFTS_V5 and changes only what a final binding must:
plan status READY; for the launch, the projected calibration authorization (authorized, GPU startup
queries, expires_at) and the spec's readiness, whose control SHAs follow. Writes a field-by-field diff
against the drafts. Nothing here opens a gate or connects to the server.
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v20 as c  # noqa: E402
from a4_action_wire_v3 import canonical, digest, new_file, require  # noqa: E402

OUT = HERE / "TONIGHT_BINDINGS_V1"
READY = "READY_FOR_SEPARATE_USER_APPROVAL"
AUTH_EXPIRES_SERVER = "2026-11-08T09:45:00+00:00"  # launch must run by ~2026-11-07T23:30Z (07:30 local)


def save(path, value):
    raw = value if isinstance(value, bytes) else canonical(value)
    new_file(path, raw)
    return {"path": str(path.resolve()), "sha256": digest(raw)}


def diff(before, after, prefix=""):
    rows = []
    if isinstance(before, dict) and isinstance(after, dict):
        for key in sorted(before.keys() | after.keys()):
            rows += diff(before.get(key, "<absent>"), after.get(key, "<absent>"), prefix + "/" + key)
    elif before != after:
        rows.append({"pointer": prefix, "before": before, "after": after})
    return rows


def main():
    manifest_path = (HERE / "DEPLOY_DRAFTS_V5/MANIFEST_V1.json").resolve()
    manifest = c.json_pin({"path": str(manifest_path), "sha256": c.sha(manifest_path)})
    drafts = {name: c.json_pin(pin) for name, pin in manifest["plans"].items()}
    OUT.mkdir()
    upload = dict(drafts["upload"], status=READY)
    c.validate_plan(upload)
    upload_pin = save(OUT / "UPLOAD_FINAL_V1.json", upload)

    launch = copy.deepcopy(drafts["raw_launch"])
    launch["status"] = READY
    files = launch["payload"]["files"]
    spec, auth = (c.json_pin(files[name]) for name in ("task_spec.json", "task_policy.json"))
    old_controls = {"task_spec": copy.deepcopy(spec), "task_policy": copy.deepcopy(auth)}
    auth["calibration_pilot"].update(authorized=True, gpu_startup_queries_and_run_authorized=True,
                                     expires_at=AUTH_EXPIRES_SERVER)
    files["task_policy.json"] = save(OUT / "raw_task_policy.json", auth)
    spec.update(status=READY, per_task_user_execution_authorized=True)
    spec["controls"]["policy"]["sha256"] = files["task_policy.json"]["sha256"]
    files["task_spec.json"] = save(OUT / "raw_task_spec.json", spec)
    c.validate_plan(launch)
    launch_pin = save(OUT / "RAW_LAUNCH_FINAL_V1.json", launch)
    require(files["training_request.json"] == drafts["raw_launch"]["payload"]["files"]["training_request.json"],
            "training request must be the reviewed draft bytes")
    field_diff = {"upload": diff(drafts["upload"], upload),
                  "raw_launch_plan": diff(drafts["raw_launch"], launch),
                  "raw_task_policy": diff(old_controls["task_policy"], auth),
                  "raw_task_spec": diff(old_controls["task_spec"], spec),
                  "drafts": manifest["plans"], "manifest": {"path": str(manifest_path), "sha256": c.sha(manifest_path)}}
    diff_pin = save(OUT / "FIELD_DIFF_V1.json", field_diff)
    print(json.dumps({"upload": upload_pin, "raw_launch": launch_pin, "field_diff": diff_pin,
                      "auth_expires_server": AUTH_EXPIRES_SERVER,
                      "launch_action_seconds": c.action_seconds(launch)}, indent=1))


if __name__ == "__main__":
    main()
