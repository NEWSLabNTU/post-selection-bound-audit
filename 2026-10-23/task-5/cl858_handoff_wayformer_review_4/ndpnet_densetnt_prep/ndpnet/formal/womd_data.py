"""Build and consume native per-scene graphs from a WOMD training shard."""
import argparse
import hashlib
import io
import json
import sqlite3
import struct
import sys
import time
import zlib
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "executor"))
sys.path.insert(0, str(HERE.parents[1] / "shared"))
from build_training_scene_graph import SingleSceneFeatures, load_scenario
from transforms import TargetBuilder
from torch_geometric.data import HeteroData
from womd_roster import rank_history

HISTORY = 21
FUTURE = 60
BUDGET = 31


def native_scene(scene, features, member_ids):
    """Build one scene, sharing the map and history across its target records."""
    ids = [track.id for track in scene.tracks]
    states = [track.states[:HISTORY] for track in scene.tracks]
    valid = np.asarray([[s.valid for s in history] for history in states], dtype=bool)
    position = np.asarray([[(s.center_x, s.center_y, s.center_z) for s in history]
                           for history in states], dtype=np.float32)
    ranks = {
        int(track_id): rank_history(ids, position, valid, states[ids.index(int(track_id))][20].heading, int(track_id))
        for track_id in member_ids
    }
    # The upstream feature builder requires an in-graph AV index. This training
    # task records the physical SDC separately and does not use AV as a loss mask.
    sdc = scene.sdc_track_index
    proxy = SimpleNamespace(tracks=scene.tracks, sdc_track_index=sdc if valid[sdc].any() else ids.index(next(iter(ranks))),
                            tracks_to_predict=(), objects_of_interest=())
    agent = features.get_agent_features(proxy)
    del agent["av_index"], agent["interact_mask"], agent["target_mask"]
    for field in ("position", "heading", "velocity", "valid_mask", "predict_mask"):
        agent[field] = agent[field][:, :HISTORY + FUTURE].contiguous()
    return {"scenario_id": scene.scenario_id.split("|", 1)[0], "sdc_id": ids[sdc],
            "agent": agent, "map": features.get_map_features(scene), "ranks": ranks}


def target_graph(record, center_id, roster=None, training=True):
    center_id = int(center_id)
    order = record["ranks"][center_id]
    roster = order[:BUDGET + 1] if roster is None else list(roster)
    if not roster or roster[0] != center_id or len(roster) != len(set(roster)) or len(roster) > BUDGET + 1:
        raise ValueError("The explicit actor list must contain the fixed center first and at most 31 unique neighbours")
    if not set(roster).issubset(order):
        raise ValueError("An explicit actor is outside the history-eligible pool")
    src = record["agent"]
    index = {track_id: i for i, track_id in enumerate(src["id"].tolist())}
    rows = torch.tensor([index[track_id] for track_id in roster], dtype=torch.long)
    data = HeteroData()
    for key, fields in record["map"].items():
        data[key].update(fields)
    agent = data["agent"]
    agent.num_nodes = len(rows)
    for name in ("id", "type", "length", "width", "height"):
        agent[name] = src[name].index_select(0, rows)
    steps = HISTORY + FUTURE if training else HISTORY
    for name in ("position", "heading", "velocity", "valid_mask"):
        agent[name] = src[name][:, :steps].index_select(0, rows)
    center_mask = torch.zeros((len(rows),), dtype=torch.bool)
    center_mask[0] = True
    agent.target_mask = center_mask
    # The native decoder uses any(predict_mask) as its query gate. It receives
    # the designated subject, independently of training-label availability.
    agent.predict_mask = center_mask[:, None]
    if training:
        agent.loss_valid = src["predict_mask"][:, HISTORY:].index_select(0, rows) & center_mask[:, None]
        data = TargetBuilder(HISTORY, FUTURE)(data)
    data.scenario_id = record["scenario_id"]
    data.sdc_id = record["sdc_id"]
    return data


def member_groups(path, root_id):
    groups = {}
    with path.open(encoding="utf-8") as stream:
        if path.suffix == ".json":
            if path.stem != root_id.removeprefix("training-"):
                raise ValueError("Per-shard member filename differs from the raw shard")
            pairs = json.load(stream)["selected_ids"]
        else:
            rows = (json.loads(line) for line in stream)
            pairs = ((row["scenario_id"], row["center_objects_id"]) for row in rows if row["root_id"] == root_id)
        for scene_id, track_id in pairs:
            ids = groups.setdefault(scene_id, set())
            target = int(track_id)
            if target in ids:
                raise ValueError(f"Repeated physical member in {root_id}: {scene_id}/{target}")
            ids.add(target)
    if not groups:
        raise ValueError(f"No manifest members for {root_id}")
    return groups


def build_shard(shard, membership, schema, output, raw_sha=None):
    root_id = "training-" + shard.name.split("-")[-3]
    if not shard.name.startswith("training.tfrecord-") or not shard.name.endswith("-of-01000"):
        raise ValueError(f"Not a WOMD training shard: {shard}")
    groups = member_groups(membership, root_id)
    output.mkdir(parents=True, exist_ok=True)
    dest = output / (root_id + ".sqlite")
    db = sqlite3.connect(dest)
    digest = hashlib.sha256()
    count = targets = 0
    schema_bytes = schema.read_bytes()
    decoder = type(load_scenario(b"", schema_bytes)).FromString
    features = SingleSceneFeatures(str(output), split="train", num_historical_steps=HISTORY, num_future_steps=70)
    start = time.perf_counter()
    try:
        db.execute("BEGIN EXCLUSIVE")
        db.execute("CREATE TABLE scenes (id TEXT PRIMARY KEY, payload BLOB NOT NULL)")
        db.execute("CREATE TABLE metadata (value TEXT NOT NULL)")
        with shard.open("rb") as stream:
            while header := stream.read(12):
                length = struct.unpack("<QI", header)[0]
                payload = stream.read(length)
                footer = stream.read(4)
                if len(payload) != length or len(footer) != 4:
                    raise ValueError(f"Truncated record in {shard}")
                digest.update(header)
                digest.update(payload)
                digest.update(footer)
                scene = decoder(payload)
                scene_id = scene.scenario_id.split("|", 1)[0]
                member_ids = groups.pop(scene_id, None)
                if not member_ids:
                    continue
                record = native_scene(scene, features, sorted(member_ids))
                buffer = io.BytesIO()
                torch.save(record, buffer)
                db.execute("INSERT INTO scenes VALUES (?,?)", (scene_id, zlib.compress(buffer.getbuffer(), 1)))
                count += 1
                targets += len(member_ids)
        if groups or (raw_sha and digest.hexdigest() != raw_sha):
            raise ValueError(f"Input identity mismatch: {len(groups)} missing member scenes, shard SHA {digest.hexdigest()}")
        stats = dict(root_id=root_id, scenes=count, members=targets, raw_sha256=digest.hexdigest(),
                     schema_sha256=hashlib.sha256(schema_bytes).hexdigest())
        db.execute("INSERT INTO metadata VALUES (?)", (json.dumps(stats),))
        db.commit()
    finally:
        db.close()
    print(json.dumps(dict(stats, elapsed_seconds=time.perf_counter()-start, store_bytes=dest.stat().st_size)))


class OrderedTrainingDataset(torch.utils.data.Dataset):
    def __init__(self, root, order_path):
        self.root = Path(root)
        self.order = []
        self._db = {}
        with Path(order_path).open(encoding="utf-8") as stream:
            for line in stream:
                row = json.loads(line)
                self.order.append((row["root_id"], row["scenario_id"], int(row["center_objects_id"])))
        if not self.order:
            raise ValueError("Empty physical training order")

    def __len__(self):
        return len(self.order)

    def __getitem__(self, i):
        shard, scene_id, center = self.order[i]
        if shard not in self._db:
            loc = (self.root / (shard + ".sqlite")).resolve().as_uri()
            self._db[shard] = sqlite3.connect(loc + "?mode=ro&immutable=1", uri=True)
        value = self._db[shard].execute("SELECT payload FROM scenes WHERE id=?", (scene_id,)).fetchone()
        if value is None:
            raise KeyError(f"Missing training scene {shard}/{scene_id}")
        record = torch.load(io.BytesIO(zlib.decompress(value[0])), weights_only=True, map_location="cpu")
        return target_graph(record, center)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw_shard", type=Path)
    parser.add_argument("membership", type=Path)
    parser.add_argument("descriptor", type=Path)
    parser.add_argument("output_root", type=Path)
    parser.add_argument("--raw-sha", required=True)
    args = parser.parse_args()
    build_shard(args.raw_shard, args.membership, args.descriptor, args.output_root, args.raw_sha)

