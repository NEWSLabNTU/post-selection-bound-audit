nvidia-smi || exit $?
CUDA_VISIBLE_DEVICES= PYTHONDONTWRITEBYTECODE=1 /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -I -B - <<'ENDPOINTS'
"""Count training support at candidate supervision times on the bound 00008 shard."""
import collections
import json
import struct
from pathlib import Path
from scenarionet.converter.waymo.waymo_protos import scenario_pb2


members = collections.defaultdict(set)
with Path("/home/thsxw/mtr_formal_241/membership_v1/membership.jsonl").open() as stream:
    for line in stream:
        row = json.loads(line)
        if row["root_id"] == "training-00008":
            members[row["scenario_id"]].add(row["center_objects_id"])

by_pattern = collections.Counter()
last_valid = collections.Counter()
shard = Path("/mnt/evo/thsxw/womd_train/raw/training/training.tfrecord-00008-of-01000")
with shard.open("rb") as stream:
    while True:
        header = stream.read(12)
        if not header:
            break
        length, _ = struct.unpack("<QI", header)
        data = stream.read(length)
        if len(data) != length or len(stream.read(4)) != 4:
            raise ValueError("short training TFRecord")
        scene = scenario_pb2.Scenario.FromString(data)
        target_ids = members.get(scene.scenario_id.split("|")[0], set())
        for track in scene.tracks:
            if str(track.id) in target_ids:
                pattern = "".join(str(int(track.states[i].valid)) for i in (50, 70, 80))
                by_pattern[pattern] += 1
                valid = [i for i in range(1, 61) if track.states[20 + i].valid]
                last_valid[max(valid, default=0)] += 1
print("CANDIDATE_SUPPORT", json.dumps(dict(
    frame_indices=[50, 70, 80], member_total=sum(map(len, members.values())),
    matched=sum(by_pattern.values()), valid_by_pattern=dict(sorted(by_pattern.items())),
    last_valid_step=dict(sorted(last_valid.items()))), sort_keys=True))

ENDPOINTS
