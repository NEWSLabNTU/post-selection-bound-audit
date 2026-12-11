"""Bind the exact CL417 P1/P2 train-only source map into a 243 read-only request."""
import base64
import hashlib
import importlib.util
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
LISTS = T5 / "cl417_exposure_retraining/lists"


def pinned(path, expected):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f"input SHA differs: {path.name}")
    return json.loads(raw)


def verify_fixture(path):
    spec = importlib.util.spec_from_file_location("coverage_fixture", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    valid = np.ones(51, dtype=bool)
    scene = {"metadata": {"sdc_id": "fictional", "ts": np.arange(51) / 10},
             "tracks": {"fictional": {"state": {"valid": valid}}}}
    assert mod.valid_window(scene, (valid[:21], valid[21:]), 12000000) == "qualified"
    changed = valid[21:].copy()
    changed[1] = False
    assert mod.valid_window(scene, (valid[:21], changed), 12000000) == "mask_disagrees"
    valid[22] = False
    assert mod.valid_window(scene, (valid[:21], changed), 12000000) == "invalid_future"
    print("C_SYNTHETIC_POSITIVE_AND_SINGLE_FIELD_NEGATIVES_PASS")


def main():
    p1 = pinned(LISTS / "P1_P2_RESULT.json", "3012b9d0b12479edce7cc24c6979d44719cb14564dc1169c60038ee531fb467d")
    deletion = pinned(LISTS / "DELETION_SETS.json", "36d927e286097baae1e4b4963b964078d45a04af35336dc0c1652820cf696d83")
    plan = {"manifest_pins": {row["root_id"]: dict(row["scene_manifest"], batch_id=row["batch_id"]) for row in p1["per_root"]},
            "removed": {block: deletion["arms"][f"M_{block}"]["deleted_recordings"] for block in ("X", "Y")}}
    prior_path = T5 / "cl131_post_seed2_tools/phase_b/ssh_log/3219_10.4.42.243"
    meta = json.loads((prior_path / "meta.json").read_bytes())
    prior_raw = (prior_path / "stdout.txt").read_bytes()
    prior_digest = "e298698518a8d910a19a790fde3ba2fa10c739019143b63cd91e7877ff2fa3d5"
    if (meta["n"], meta["rc"], meta["host"], meta["request_sha256"], meta["stdout_sha256"]) != (
            3219, 124, "10.4.42.243", "6a29ffeec6a47215b8f349011561763a0167584acd94f2acfe921a7bc91bdf1a", prior_digest
    ) or hashlib.sha256(prior_raw).hexdigest() != prior_digest:
        raise ValueError("prior C root receipt not bound")
    rows = [json.loads(line.removeprefix("TRAIN_ROOT_DONE ")) for line in prior_raw.decode().splitlines()
            if line.startswith("TRAIN_ROOT_DONE ")]
    plan["previous"] = {row["root_id"]: row for row in rows}
    if len(rows) != 11 or len(plan["previous"]) != 11 or not plan["previous"].keys() <= plan["manifest_pins"].keys():
        raise ValueError("prior per-root counts are incomplete or duplicate")
    if len(plan["manifest_pins"]) != 20 or [len(plan["removed"][block]) for block in ("X", "Y")] != [69, 81]:
        raise ValueError("training-only mapping constituency differs")
    module = HERE / "count_train_ego_coverage.py"
    verify_fixture(module)
    encoded = base64.b64encode(json.dumps(plan, sort_keys=True, separators=(",", ":")).encode()).decode()
    prologue = (
        "nvidia-smi --query-gpu=index,pci.bus_id,memory.free --format=csv,noheader,nounits </dev/null || exit \"$?\"\n"
        "set -eu\n"
        "test \"$(id -u)\" = 1000090\n"
        "exec /usr/bin/timeout 5400s nice -n 19 env CUDA_VISIBLE_DEVICES= "
        "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B - \""
        + encoded + "\" <<'TRAIN_COUNT'\n"
    ).encode()
    script = prologue + module.read_bytes().rstrip(b"\n") + b"\nTRAIN_COUNT\n"
    request = HERE / "read_243_training_count_r4.sh"
    with request.open("xb") as stream:
        stream.write(script)
    print(f"C_REQUEST_SHA256 {hashlib.sha256(script).hexdigest()}")


if __name__ == "__main__":
    main()
