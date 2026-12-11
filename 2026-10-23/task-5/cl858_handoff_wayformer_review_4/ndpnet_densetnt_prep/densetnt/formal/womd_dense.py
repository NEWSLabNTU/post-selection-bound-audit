"""Build one WOMD training shard or train DenseTNT in a supplied physical seed order."""
import argparse
from collections import defaultdict
import hashlib
import json
import os
from pathlib import Path
import pickle
import random
import sqlite3
import struct
import sys
import tempfile
import time
import zlib

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "native"))
sys.path.insert(0, str(HERE.parents[1] / "shared"))

import numpy as np
import torch
import yaml
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory

from modeling.vectornet import VectorNet
import utils
from scenario_to_m2i import roadgraph, vector_input
from womd_roster import ranked_track_ids


def model_args(log_dir):
    parser = argparse.ArgumentParser()
    utils.add_argument(parser)
    args = parser.parse_args(["--waymo", "--do_train", "--future_frame_num", "60",
                              "--agent_type", "vehicle", "--nms_threshold", "7.2"])
    for key, value in yaml.safe_load((HERE / "densetnt.yaml").read_text()).items():
        setattr(args, key, value)
    args.other_params = dict.fromkeys(args.other_params, True)
    args.log_dir = str(log_dir)
    utils.args = args
    return args


def scenarios(path, descriptor):
    schema = descriptor_pb2.FileDescriptorSet.FromString(descriptor.read_bytes())
    pool = descriptor_pool.DescriptorPool()
    for item in schema.file:
        pool.Add(item)
    cls = message_factory.GetMessageClass(pool.FindMessageTypeByName("waymo.open_dataset.Scenario"))
    with path.open("rb") as source:
        while header := source.read(12):
            size, _ = struct.unpack("<QI", header)
            data = source.read(size)
            if len(data) != size or len(source.read(4)) != 4:
                raise ValueError(f"Truncated training record in {path.name}")
            yield cls.FromString(data)


def build(opts):
    raw_selection = opts.selection.read_bytes()
    selection = json.loads(raw_selection)
    shard = selection["shard"]
    targets = defaultdict(set)
    for scenario_id, track_id in selection["selected_ids"]:
        targets[scenario_id].add(int(track_id))
    count = sum(map(len, targets.values()))
    opts.output.mkdir(exist_ok=True, parents=True)
    final = opts.output / f"training-{shard}.sqlite"
    binding = hashlib.sha256(raw_selection).hexdigest()
    if final.exists():
        with sqlite3.connect(final.as_uri() + "?mode=ro", uri=True) as db:
            if db.execute("SELECT selection, members FROM metadata").fetchone() != (binding, count):
                raise ValueError(f"Existing {final.name} does not match its selection")
        return
    args = model_args(opts.output)
    raw = opts.raw / f"training.tfrecord-{shard}-of-01000"
    start = time.monotonic()
    with tempfile.TemporaryDirectory(dir=opts.output) as staging:
        partial = Path(staging) / final.name
        with sqlite3.connect(partial) as db:
            db.execute("CREATE TABLE members (scene TEXT, center INTEGER, data BLOB, PRIMARY KEY(scene, center)) WITHOUT ROWID")
            db.execute("CREATE TABLE metadata (selection TEXT, members INTEGER, goals BLOB)")
            goal_grid = None
            written = 0
            for scene in scenarios(raw, opts.descriptor):
                sid = scene.scenario_id.split("|")[0]
                centers = targets.pop(sid, ())
                if not centers:
                    continue
                world_map = roadgraph(scene)
                for center in sorted(centers):
                    roster = ranked_track_ids(scene, center)[:32]
                    item = vector_input(scene, roster, 20, 60, args, True, world_map)
                    goals = item.pop("goals_2D")
                    if goal_grid is None:
                        goal_grid = goals
                    elif not np.array_equal(goals, goal_grid):
                        raise ValueError("DenseTNT local candidate grid changed within the shard")
                    item["actor_ids"] = roster
                    blob = zlib.compress(pickle.dumps(item, protocol=4), level=1)
                    db.execute("INSERT INTO members VALUES (?, ?, ?)", (sid, center, blob))
                    written += 1
            if targets or written != count:
                raise ValueError(f"{shard}: built {written} of {count} selected training pairs")
            db.execute("INSERT INTO metadata VALUES (?, ?, ?)",
                       (binding, count, pickle.dumps(goal_grid, protocol=4)))
        db.close()
        os.replace(partial, final)
    print(json.dumps(dict(shard=shard, members=count, bytes=final.stat().st_size,
                          seconds=time.monotonic()-start)), flush=True)


class OrderedTrainingSet(torch.utils.data.Dataset):
    def __init__(self, cache, order):
        self.cache = cache.resolve()
        self.rows = []
        with order.open(encoding="utf-8") as rows:
            for line in rows:
                row = json.loads(line)
                self.rows.append((row["root_id"], row["scenario_id"], int(row["center_objects_id"])))
        self.shards = {}

    def __len__(self):
        return len(self.rows)

    def __getitem__(self, index):
        root, scene, center = self.rows[index]
        if root not in self.shards:
            path = self.cache / f"{root}.sqlite"
            db = sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)
            (grid,) = db.execute("SELECT goals FROM metadata").fetchone()
            self.shards[root] = db, pickle.loads(grid)
        db, goals = self.shards[root]
        row = db.execute("SELECT data FROM members WHERE scene=? AND center=?", (scene, center)).fetchone()
        if row is None:
            raise ValueError(f"Missing selected center {root}/{scene}/{center}")
        item = pickle.loads(zlib.decompress(row[0]))
        item["goals_2D"] = goals
        return item


def keep_examples(batch):
    return batch


def train(opts):
    order_file = opts.cohort / f"order_{opts.seed}.jsonl"
    dataset = OrderedTrainingSet(opts.cache, order_file)
    if not dataset:
        raise ValueError("The seed order is empty")
    opts.output.mkdir(parents=True, exist_ok=opts.resume)
    config = model_args(opts.output)
    random.seed(opts.seed)
    np.random.seed(opts.seed)
    torch.manual_seed(opts.seed)
    device = torch.device("cuda")
    torch.cuda.reset_peak_memory_stats(device)
    peak_allocated = peak_reserved = 0
    model = VectorNet(config).to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=config.learning_rate)
    loader = torch.utils.data.DataLoader(dataset, batch_size=opts.batch_size, shuffle=False,
                                         num_workers=opts.workers, collate_fn=keep_examples,
                                         persistent_workers=opts.workers > 0,
                                         generator=torch.Generator().manual_seed(opts.seed))
    order_hash = hashlib.sha256(order_file.read_bytes()).hexdigest()
    run = dict(seed=opts.seed, order_sha256=order_hash, members=len(dataset),
               batch_size=opts.batch_size, updates_per_epoch=len(loader))
    print(json.dumps(run), flush=True)
    start_epoch = 0
    checkpoint = opts.output / "last.pt"
    if opts.resume:
        saved = torch.load(checkpoint, map_location="cpu", weights_only=False)
        if saved["run"] != run:
            raise ValueError("Checkpoint order, seed, membership or batch differs")
        model.load_state_dict(saved["model"])
        optimizer.load_state_dict(saved["optimizer"])
        torch.set_rng_state(saved["torch_rng"])
        torch.cuda.set_rng_state(saved["cuda_rng"])
        random.setstate(saved["python_rng"])
        np.random.set_state(saved["numpy_rng"])
        start_epoch = saved["epoch"]
        peak_allocated = saved.get("peak_allocated_bytes", 0)
        peak_reserved = saved.get("peak_reserved_bytes", 0)
    for epoch in range(start_epoch, int(config.num_train_epochs)):
        utils.i_epoch = epoch
        if epoch and epoch % 5 == 0:
            for group in optimizer.param_groups:
                group["lr"] *= config.weight_decay
        model.train()
        start = time.monotonic()
        for batch in loader:
            optimizer.zero_grad(set_to_none=True)
            loss, _, _ = model(batch, device)
            loss.backward()
            optimizer.step()
        peak_allocated = max(peak_allocated, torch.cuda.max_memory_allocated(device))
        peak_reserved = max(peak_reserved, torch.cuda.max_memory_reserved(device))
        print(json.dumps(dict(seed=opts.seed, epoch=epoch+1, seconds=time.monotonic()-start,
                              last_batch_loss=loss.item(), lr=optimizer.param_groups[0]["lr"],
                              peak_allocated_bytes=peak_allocated, peak_reserved_bytes=peak_reserved)), flush=True)
        partial = opts.output / "last.pt.partial"
        torch.save(dict(model=model.state_dict(), optimizer=optimizer.state_dict(), run=run,
                        epoch=epoch+1, torch_rng=torch.get_rng_state(), cuda_rng=torch.cuda.get_rng_state(),
                        python_rng=random.getstate(), numpy_rng=np.random.get_state(),
                        peak_allocated_bytes=peak_allocated, peak_reserved_bytes=peak_reserved), partial)
        os.replace(partial, checkpoint)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    build_parser = modes.add_parser("build")
    for name in ("raw", "selection", "descriptor", "output"):
        build_parser.add_argument("--" + name, type=Path, required=True)
    train_parser = modes.add_parser("train")
    for name in ("cache", "cohort", "output"):
        train_parser.add_argument("--" + name, type=Path, required=True)
    train_parser.add_argument("--seed", type=int, choices=[20261006, 20261007, 20261008], required=True)
    train_parser.add_argument("--batch-size", type=int, required=True)
    train_parser.add_argument("--workers", type=int, default=0)
    train_parser.add_argument("--resume", action="store_true", help="Resume from the last completed epoch")
    opts = parser.parse_args()
    if opts.mode == "build":
        opts.output = opts.output.resolve()
        build(opts)
    else:
        train(opts)


if __name__ == "__main__":
    main()
