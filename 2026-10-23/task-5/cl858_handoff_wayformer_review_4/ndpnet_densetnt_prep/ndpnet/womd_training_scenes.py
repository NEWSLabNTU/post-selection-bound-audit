"""Read native WOMD training scenes together with their accepted physical targets."""

import argparse
import json
import re
from pathlib import Path


def iter_training_scenes(shard, membership):
    """Yield (Scenario, tuple of accepted original track indices) in shard order."""
    import tensorflow as tf
    from waymo_open_dataset.protos import scenario_pb2

    shard = Path(shard)
    filename = re.fullmatch(r"training\.tfrecord-(\d{5})-of-01000", shard.name)
    if filename is None:
        raise ValueError(f"Unrecognized WOMD training shard: {shard.name}")
    root_id = f"training-{filename.group(1)}"
    members = {}
    with Path(membership).open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row["root_id"] != root_id:
                continue
            scene_id = row["scenario_id"]
            track_id = int(row["center_objects_id"])
            targets = members.setdefault(scene_id, set())
            if track_id in targets:
                raise ValueError(f"Repeated target in membership: {scene_id}/{track_id}")
            targets.add(track_id)
    if not members:
        raise ValueError(f"No reference targets for {root_id}")

    for record in tf.data.TFRecordDataset(str(shard)):
        scene = scenario_pb2.Scenario.FromString(record.numpy())
        scene_id = scene.scenario_id.split("|", 1)[0]
        targets = members.pop(scene_id, None)
        if targets is None:
            continue
        indices = tuple(i for i, track in enumerate(scene.tracks) if track.id in targets)
        found = {scene.tracks[i].id for i in indices}
        if found != targets or len(indices) != len(targets):
            raise ValueError(f"Physical targets disagree in {root_id}/{scene_id}")
        yield scene, indices
    if members:
        raise ValueError(f"{root_id} ended with {len(members)} unmatched member scenes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("training_shard", type=Path)
    parser.add_argument("membership", type=Path)
    args = parser.parse_args()
    scene, indices = next(iter_training_scenes(args.training_shard, args.membership))
    print(json.dumps({
        "shard": args.training_shard.name,
        "scenario_id": scene.scenario_id,
        "target_track_ids": [scene.tracks[i].id for i in indices],
        "sdc_track_id": scene.tracks[scene.sdc_track_index].id,
        "frame_count": len(scene.timestamps_seconds),
        "actor_count": len(scene.tracks),
        "map_feature_count": len(scene.map_features),
        "dynamic_map_frame_count": len(scene.dynamic_map_states),
    }))
