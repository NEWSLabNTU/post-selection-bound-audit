"""Create rcharv4tools04 by rebinding the reviewed tools03 package locally.

The embedded shell bytes, eight remote objects and remote target directory are
unchanged.  Only the batch id and the manifest's plan pin/path are changed.
This program connects to nothing and refuses to overwrite any output.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
HANDOFF = HERE.parents[3]
SCALEOUT = (HANDOFF / "runs" / "SF-OBS-BOUNDARY-20261026-v1" /
            "local_engineering_batch3" / "SCALEOUT_BATCHES_20261031")
SOURCE = SCALEOUT / "rcharv4tools03"
TARGET = SCALEOUT / "rcharv4tools04"


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def write_new(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(raw)


def main() -> int:
    if TARGET.exists():
        raise RuntimeError("rcharv4tools04 already exists")
    source_plan_raw = (SOURCE / "plan.json").read_bytes()
    source_script_raw = (SOURCE / "control_upload.sh").read_bytes()
    source_manifest_raw = (SOURCE / "control_upload_manifest.json").read_bytes()
    plan = json.loads(source_plan_raw)
    manifest = json.loads(source_manifest_raw)
    if plan["batch_id"] != "rcharv4tools03" or manifest["batch_id"] != "rcharv4tools03":
        raise RuntimeError("source batch identity differs")
    plan["batch_id"] = "rcharv4tools04"
    plan_raw = (json.dumps(plan, indent=1, ensure_ascii=False) + "\n").encode("utf-8")
    plan_path = TARGET / "plan.json"
    write_new(plan_path, plan_raw)
    write_new(TARGET / "control_upload.sh", source_script_raw)
    manifest["batch_id"] = "rcharv4tools04"
    manifest["plan"] = {"path": str(plan_path.resolve()), "sha256": sha(plan_raw)}
    manifest_raw = (json.dumps(manifest, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")
    write_new(TARGET / "control_upload_manifest.json", manifest_raw)
    if (TARGET / "control_upload.sh").read_bytes() != source_script_raw:
        raise RuntimeError("control_upload.sh bytes changed")
    if plan["remote_directory"] != "/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2":
        raise RuntimeError("remote target directory changed")
    if manifest["files"] != json.loads(source_manifest_raw)["files"]:
        raise RuntimeError("remote file closure changed")
    print(json.dumps({
        "batch_id": "rcharv4tools04",
        "plan_sha256": sha(plan_raw),
        "script_sha256": sha(source_script_raw),
        "manifest_sha256": sha(manifest_raw),
        "source_script_sha256": sha((SOURCE / "control_upload.sh").read_bytes()),
        "remote_directory": plan["remote_directory"],
        "file_count": len(manifest["files"]),
        "server_connection_performed": False,
    }, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
