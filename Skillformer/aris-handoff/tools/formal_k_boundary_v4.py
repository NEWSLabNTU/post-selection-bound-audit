"""Standard-library authorization for D0/A input-only K; contract section 6.
v4/v3 (review 062): bound to the v5 data layer; logic unchanged.
v3 (scale-up 2026-10-29): v4 R03 tool gate and the v3 K file set; rules unchanged.

The 2026-10-29 user interpretation is pinned separately; registration is never
changed here. Engineering/calibration/training permissions cannot open K.
"""
import json
import math
import time
from datetime import datetime, timezone
from pathlib import Path

from formal_data_boundary_v5 import (CONTRACT, digest, load_controls, read_verified, require,
                                     validate_frozen_roles, validate_tools)

K_FILES = ("formal_k_boundary_v4.py", "formal_k_math_v2.py", "formal_k_select_v3.py", "formal_k_run_v4.py")
DECISION_SHA256 = "2c73e9b6e9b0bf570d2081adf1585ed0f78b6c6349d99fa8458ff8cc4ec011ef"
S2_SHA256 = "e4ce627ce7e2708ef7e045f7aee7c4bc8508bb14d252dab209d1ea3e6d9489c5"
K_ITEM = "K_E_K_M_K_N_n_min_and_input_only_selection"


def check_budget(deadline, expires_at):
    require(time.monotonic() < deadline, "K time budget exceeded")
    require(datetime.now(timezone.utc) < datetime.fromisoformat(expires_at), "K authorization expired")


def read_k_controls(entries, extras):
    data, hashes = load_controls(entries)
    require(set(extras) == {"preregistration", "decision"}, "two explicit K control files required")
    for key, entry in extras.items():
        data[key] = read_verified(*entry)
        hashes[key] = digest(data[key])
    return data, hashes


def k_gate(data, hashes, output):
    roles = validate_frozen_roles(data, hashes)
    require(all(digest(data[key]) == hashes[key] for key in ("request", "preregistration", "decision")),
            "K controls changed")
    request, policy, prereg = (json.loads(data[key]) for key in ("request", "policy", "preregistration"))
    auth = policy.get("input_only_K", {})
    require(auth.get("authorized") is True and auth.get("purpose") == "D0_A_INPUT_ONLY_K"
            and auth.get("request_sha256") == hashes["request"], "exact K operation not approved")
    require(auth.get("control_sha256") == {key: hashes[key] for key in ("freeze", "parents", "contract")}
            and auth.get("preregistration_sha256") == hashes["preregistration"], "K controls not approved")
    require(hashes["decision"] == auth.get("decision_sha256") == DECISION_SHA256,
            "approved K interpretation differs")
    require(request.get("contract_id") == prereg.get("contract_id") == CONTRACT
            and request.get("allocation_id") == "run03", "K contract/allocation differs")
    require(isinstance(request.get("attempt_id"), str) and request["attempt_id"].strip(), "K attempt ID required")
    expiry = datetime.fromisoformat(auth.get("expires_at", ""))
    require(expiry.tzinfo is not None and datetime.now(timezone.utc) < expiry, "K approval expired")
    require(auth.get("roles") == ["D0", "A"], "K permits only D0/A inputs")
    validate_tools(request, auth)
    codes = request.get("K_code_sha256", {})
    require(set(codes) == set(K_FILES) and codes == auth.get("K_tool_sha256"), "K tool approval missing")
    for name, expected in codes.items():
        read_verified(Path(__file__).resolve().parent / name, expected)
    artifacts = request.get("data_artifacts", {})
    require(set(artifacts) == {"D0", "A"}, "K input roles differ")
    for role, parts in artifacts.items():
        require(set(parts) == {"inputs"}, "K request must have no target artifact")
        item = parts["inputs"]
        parents = item.get("parent_logs", [])
        require(parents and parents == sorted(set(parents)) and all(roles.get(p) == role for p in parents),
                "K input parent outside frozen role")
        require(Path(item["path"]).is_absolute(), "K input path must be absolute")
    source = request.get("feature_source", {})
    require(source.get("sha256") == S2_SHA256 and Path(source.get("path", "")).is_absolute(),
            "reviewed S2 feature source required")
    feature_bytes = read_verified(source["path"], source["sha256"])
    rule = prereg["unresolved"][K_ITEM]["decision"]
    require(rule.get("candidates") == {"K_E": [4, 6, 8, 12, 16], "K_M": [2, 3, 4], "K_N": [2, 3]}
            and rule.get("n_min") == 30, "registered K candidates/n_min differ")
    limits = request.get("limits", {})
    require(limits == auth.get("limits") and type(limits.get("seconds")) in {int, float}
            and math.isfinite(limits["seconds"]) and limits["seconds"] > 0
            and type(limits.get("output_bytes")) is int and limits["output_bytes"] > 0,
            "K requires finite task time/storage limits")
    output = Path(output)
    require(output.is_absolute() and str(output) == request.get("output_dir") and not output.exists(),
            "K output is unapproved or already exists")
    return {"data": data, "hashes": hashes, "request": request, "auth": auth, "output": str(output),
            "feature_bytes": feature_bytes}
