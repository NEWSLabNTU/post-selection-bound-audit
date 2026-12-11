nvidia-smi || exit $?
CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -I -B - <<'WOMD_READER'
"""Read original WOMD train shard 00008 and emit one serialized joined example."""
import base64
import hashlib
import json
import struct
import time
from pathlib import Path


def emit(label, value):
    print(label, json.dumps(value, sort_keys=True), flush=True)


def survey_training_shard(shard, member_file):
    from scenarionet.converter.waymo.waymo_protos import scenario_pb2
    from google.protobuf.descriptor_pb2 import FileDescriptorSet
    schema = FileDescriptorSet()
    seen_files = set()

    def add_descriptor(item):
        if item.name in seen_files:
            return
        for dependency in item.dependencies:
            add_descriptor(dependency)
        item.CopyToProto(schema.file.add())
        seen_files.add(item.name)

    add_descriptor(scenario_pb2.Scenario.DESCRIPTOR.file)
    descriptor_bytes = schema.SerializeToString()
    emit("schema", {"sha256": hashlib.sha256(descriptor_bytes).hexdigest(),
                    "message": scenario_pb2.Scenario.DESCRIPTOR.full_name,
                    "files": [item.name for item in schema.file]})
    print("SCHEMA_BYTES", base64.b64encode(descriptor_bytes).decode("ascii"), flush=True)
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
            matched_center_ids = sorted(centers, key=int) if counts['matched'] == 0 else None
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
                          "sdc_id": scenario.tracks[scenario.sdc_track_index].id,
                          "member_track_ids": matched_center_ids})
                    print("SCENARIO_BYTES", base64.b64encode(payload).decode("ascii"), flush=True)
                counts["matched"] += 1
                counts["valid_current"] += track.states[20].valid
                counts["valid_endpoint60"] += validity[-1]
                counts["missing_intermediate"] += not all(validity[:-1])
                counts["no_future"] += not any(validity)
                counts["full_future"] += all(validity)
    counts.update(reference_members=total, unmatched=total - counts["matched"],
                  elapsed_seconds=time.monotonic() - start, scanned_bytes=shard.stat().st_size)
    emit("shard00008_training_support", counts)


shard = Path("/mnt/evo/thsxw/womd_train/raw/training/training.tfrecord-00008-of-01000")
members = Path("/home/thsxw/mtr_formal_241/membership_v1/membership.jsonl")
survey_training_shard(shard, members)

WOMD_READER
