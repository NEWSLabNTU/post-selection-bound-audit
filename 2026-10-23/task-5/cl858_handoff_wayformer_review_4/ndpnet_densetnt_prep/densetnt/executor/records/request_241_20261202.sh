nvidia-smi || exit $?
reader=/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python
if [ ! -x "$reader" ]; then reader=python3; fi
CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 "$reader" -I -B - 241 <<'WOMD_READBACK'
"""Read the two WOMD preparation hosts. Run from stdin; emit evidence to stdout."""

import hashlib
import importlib.metadata
import json
import os
import shutil
import struct
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path


def emit(label, value):
    print(label, json.dumps(value, sort_keys=True), flush=True)


def digest(path):
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            checksum.update(block)
    return checksum.hexdigest()


def storage(path):
    return {"path": str(path), "present": path.is_dir(),
            "free_bytes": shutil.disk_usage(path).free if path.is_dir() else None,
            "account_writable": os.access(path, os.W_OK) if path.is_dir() else None}


def host_118():
    for fields in ("--query-gpu=index,uuid,name,memory.total,memory.used,memory.free",
                   "--query-compute-apps=gpu_uuid,pid,used_gpu_memory"):
        subprocess.run(["nvidia-smi", fields, "--format=csv,noheader"], check=True)
    emit("memory", [v for v in Path("/proc/meminfo").read_text().splitlines()
                    if v.startswith(("MemTotal:", "MemAvailable:"))])
    mount = Path("/home/thsxw/labdrive_home")
    emit("storage", [storage(Path("/home/thsxw")), storage(mount)])
    emit("lab_mount", [v for v in Path("/proc/self/mountinfo").read_text().splitlines()
                       if v.split()[4] == str(mount)])
    venv = Path("/home/thsxw/cl820/cl823/venv")
    wanted = {"torch", "numpy", "cython", "protobuf", "tensorflow", "tensorflow-cpu",
              "pytorch-lightning", "lightning", "torch-geometric", "torch-cluster",
              "torch-scatter", "torch-sparse", "torchmetrics"}
    site_paths = [str(p) for p in venv.glob("lib/python*/site-packages")]
    found = {}
    for dist in importlib.metadata.distributions(path=site_paths):
        name = (dist.metadata.get("Name") or "").lower().replace("_", "-")
        if name in wanted or name.startswith("waymo-open-dataset"):
            found[name] = dist.version
    pyvenv = venv / "pyvenv.cfg"
    emit("candidate_environment", {"path": str(venv / "bin/python"),
                                  "exists": (venv / "bin/python").is_file(),
                                  "config": pyvenv.read_text() if pyvenv.is_file() else None,
                                  "metadata_paths": site_paths, "packages_here": found,
                                  "scope": "venv directory metadata; no ABI/import claim"})


def survey_training_shard(shard, member_file):
    try:
        from waymo_open_dataset.protos import scenario_pb2
    except ImportError as exc:
        emit("sample_unavailable", {"reason": str(exc), "interpreter": sys.executable})
        return
    by_scene = {}
    with member_file.open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row["root_id"] == "training-00008":
                by_scene.setdefault(row["scenario_id"], set()).add(row["center_objects_id"])
    total = sum(map(len, by_scene.values()))
    counts = dict(scenarios=0, matched=0, valid_current=0, valid_endpoint60=0,
                  missing_intermediate=0, no_future=0, full_future=0)
    start = time.monotonic()
    with shard.open("rb") as stream:
        while True:
            offset = stream.tell()
            header = stream.read(12)
            if not header:
                break
            size, _ = struct.unpack("<QI", header)
            payload = stream.read(size)
            if len(payload) != size or len(stream.read(4)) != 4:
                raise ValueError("short training TFRecord")
            scenario = scenario_pb2.Scenario.FromString(payload)
            sid = scenario.scenario_id.split("|")[0]
            centers = by_scene.pop(sid, set())
            counts["scenarios"] += 1
            for track in scenario.tracks:
                if str(track.id) not in centers:
                    continue
                centers.remove(str(track.id))
                if len(track.states) < 81:
                    raise ValueError("training track shorter than candidate window")
                validity = [state.valid for state in track.states[21:81]]
                if counts["matched"] == 0:
                    emit("first_matched_scenario",
                         {"shard": str(shard), "tfrecord_offset": offset, "payload_bytes": size,
                          "record_index": counts["scenarios"] - 1, "sha256": hashlib.sha256(payload).hexdigest(),
                          "scenario_id": sid, "center_id": track.id,
                          "sdc_id": scenario.tracks[scenario.sdc_track_index].id})
                counts["matched"] += 1
                counts["valid_current"] += track.states[20].valid
                counts["valid_endpoint60"] += validity[-1]
                counts["missing_intermediate"] += not all(validity[:-1])
                counts["no_future"] += not any(validity)
                counts["full_future"] += all(validity)
    counts.update(reference_members=total, unmatched=total - counts["matched"],
                  elapsed_seconds=time.monotonic() - start, scanned_bytes=shard.stat().st_size)
    emit("shard00008_training_support", counts)


def host_241():
    raw = Path("/mnt/evo/thsxw/womd_train/raw/training")
    table = raw / "SHA256SUMS_RAW_TRAIN.txt"
    base = Path("/home/thsxw/mtr_formal_241/membership_v1")
    emit("source_location", {"raw": storage(raw), "membership": storage(base),
                             "reader": sys.executable})
    sources = {}
    if table.is_file():
        manifest_sha = digest(table)
        emit("raw_manifest", {"path": str(table), "sha256": manifest_sha})
        if manifest_sha != "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c":
            raise ValueError("raw manifest differs from historical training manifest")
        for line in table.read_text().splitlines():
            checksum, filename = line.split(maxsplit=1)
            sources[filename.lstrip("*")] = checksum
        missing = [name for name in sources if not (raw / name).is_file()]
        emit("raw_inventory", {"names": sorted(sources), "absent": missing,
                               "bytes_present": sum((raw / n).stat().st_size for n in sources if n not in missing)})
    else:
        emit("raw_inventory", {"reason": "manifest absent", "path": str(table)})
    shard = raw / "training.tfrecord-00008-of-01000"
    certificate = base / "complete.json"
    if not certificate.is_file():
        emit("member_inventory", {"reason": "certificate absent", "path": str(certificate)})
        return
    receipt_sha = digest(certificate)
    emit("certificate", {"path": str(certificate), "sha256": receipt_sha})
    if receipt_sha != "59c1e75c329131865934d3204c1aff87a2f5018a3def2d47d10a79c4e8c14b15":
        raise ValueError("membership certificate differs from production receipt")
    rows = json.loads(certificate.read_bytes())
    member = base / "membership.jsonl"
    for name, entry in [(member.name, rows["membership"])] + [
            ("order_" + seed + ".jsonl", rows["orders"][seed])
            for seed in ("20261006", "20261007", "20261008")]:
        path = base / name
        observed = digest(path) if path.is_file() else None
        emit("member_file", {"path": str(path), "sha256": observed,
                             "certificate_sha256": entry["sha256"], "certificate_rows": entry["rows"]})
        if observed != entry["sha256"] or str(path) != entry["path"]:
            raise ValueError("member or order file differs from certificate")
    if shard.name not in sources or not shard.is_file():
        emit("sample_unavailable", {"reason": "training sample shard or manifest absent", "path": str(shard)})
        return
    shard_sha = digest(shard)
    emit("sample_shard", {"path": str(shard), "sha256": shard_sha, "manifest_sha256": sources[shard.name]})
    if shard_sha != sources[shard.name]:
        raise ValueError("sample shard differs from raw manifest")
    survey_training_shard(shard, member)


if __name__ == "__main__":
    emit("observation", {"time": datetime.now(timezone.utc).isoformat(),
                         "host": os.uname().nodename, "interpreter": sys.executable})
    {"118": host_118, "241": host_241}[sys.argv[1]]()

WOMD_READBACK
