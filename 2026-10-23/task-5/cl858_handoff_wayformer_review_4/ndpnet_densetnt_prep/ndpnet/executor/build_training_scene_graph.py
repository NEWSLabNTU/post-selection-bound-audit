"""Build NDPNet's native CPU input graph for a decoded training Scenario."""

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "native"))
sys.path.insert(0, str(HERE / "graph_deps"))

import torch
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
from torch_geometric.data import HeteroData
from datasets import waymo_dataset


class SingleSceneFeatures(waymo_dataset.WaymoDataset):
    """Use the published feature methods without invoking split-level preprocessing."""

    @property
    def has_download(self):
        return False

    @property
    def has_process(self):
        return False


def load_scenario(payload, schema):
    pool = descriptor_pool.DescriptorPool()
    for definition in descriptor_pb2.FileDescriptorSet.FromString(schema).file:
        pool.Add(definition)

    def message(name):
        return message_factory.GetMessageClass(pool.FindMessageTypeByName("waymo.open_dataset." + name))

    names = ("LaneCenter", "RoadEdge", "RoadLine", "TrafficSignalLaneState")
    waymo_dataset.map_pb2 = SimpleNamespace(**{name: message(name) for name in names})
    return message("Scenario").FromString(payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("payload", type=Path)
    parser.add_argument("schema", type=Path)
    parser.add_argument("members", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    members = json.loads(args.members.read_text(encoding="utf-8"))
    payload = args.payload.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    if digest != members["sha256"]:
        raise ValueError("Scene payload differs from the training-shard receipt")
    t0 = time.perf_counter()
    scene = load_scenario(payload, args.schema.read_bytes())
    if scene.scenario_id.split("|", 1)[0] != members["scenario_id"]:
        raise ValueError("Scene identifier differs from the member receipt")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    features = SingleSceneFeatures(str(args.output.parent), split="train")
    t1 = time.perf_counter()
    agent = features.get_agent_features(scene)
    t2 = time.perf_counter()
    map_data = features.get_map_features(scene)
    t3 = time.perf_counter()
    graph = HeteroData({"agent": agent, **map_data})
    graph.scenario_id = scene.scenario_id
    graph.validate(raise_on_error=True)
    native_indices = {track_id: i for i, track_id in enumerate(agent["id"].tolist())}
    raw_indices = {track.id: i for i, track in enumerate(scene.tracks)}
    member_rows = []
    for track_id in map(int, members["member_track_ids"]):
        raw_index = raw_indices[track_id]
        native_index = native_indices.get(track_id)
        row = {"track_id": track_id, "raw_index": raw_index, "native_index": native_index,
               "raw20_valid": scene.tracks[raw_index].states[20].valid}
        if native_index is not None:
            row.update(native_target=bool(agent["target_mask"][native_index]),
                       history_vector_rows=int(agent["valid_mask"][native_index, :11].sum()),
                       native_future_valid_rows=int(agent["predict_mask"][native_index, 11:].sum()))
        member_rows.append(row)
    with args.output.open("xb") as stream:
        torch.save(graph, stream)
    t4 = time.perf_counter()
    polygon = graph["map_polygon"]
    print(json.dumps({
        "scenario_id": graph.scenario_id, "payload_sha256": digest, "raw_tracks": len(scene.tracks),
        "native_agents": agent["num_nodes"], "sdc_id": int(agent["id"][agent["av_index"]]),
        "native_target_ids": agent["id"][agent["target_mask"]].tolist(), "members": member_rows,
        "raw_frames": len(scene.timestamps_seconds), "native_history": features.num_historical_steps,
        "native_future": features.num_future_steps, "polygons": polygon.num_nodes,
        "points": graph["map_point"].num_nodes, "edges": {str(k): graph[k].num_edges for k in graph.edge_types},
        "signal_mask_shape": list(polygon.trafic_signal_mask.shape), "signal_valid_cells": int(polygon.trafic_signal_mask.sum()),
        "point_side_counts": {side: int((graph["map_point"].side == i).sum()) for i, side in enumerate(features._point_sides)},
        "polygon_types": {kind: int((polygon.type == i).sum()) for i, kind in enumerate(features._polygon_types)},
        "seconds": {"decode_and_schema": t1-t0, "agent": t2-t1, "map": t3-t2, "assemble_validate_save": t4-t3},
        "serialized_bytes": args.output.stat().st_size,
    }, sort_keys=True))


if __name__ == "__main__":
    main()
