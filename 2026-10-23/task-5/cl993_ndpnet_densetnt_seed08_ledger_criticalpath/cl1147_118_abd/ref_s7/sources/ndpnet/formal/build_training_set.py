"""Build the selected training shards and reconcile their physical centers with seed order."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import hashlib
import io
import json
import sqlite3
import time
import zlib
from pathlib import Path

import torch
from womd_data import OrderedTrainingDataset, build_shard


def file_hash(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(4 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_and_readback(raw, expected_raw_sha, selection, schema, store):
    torch.set_num_threads(1)
    sid = selection.stem
    root = f"training-{sid}"
    destination = store / f"{root}.sqlite"
    reused = False
    if destination.is_file():
        with sqlite3.connect(destination.resolve().as_uri() + "?mode=ro", uri=True) as db:
            reused = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='metadata'").fetchone() is not None
    if not reused:
        build_shard(raw, selection, schema, store, expected_raw_sha)
    wanted = set(map(tuple, json.loads(selection.read_text())["selected_ids"]))
    found = set()
    db = sqlite3.connect(destination.resolve().as_uri() + "?mode=ro&immutable=1", uri=True)
    try:
        meta = json.loads(db.execute("SELECT value FROM metadata").fetchone()[0])
        if meta["raw_sha256"] != expected_raw_sha or meta["schema_sha256"] != file_hash(schema):
            raise ValueError(f"Source binding differs for {root}")
        for scene_id, buf in db.execute("SELECT id, payload FROM scenes"):
            rec = torch.load(io.BytesIO(zlib.decompress(buf)), weights_only=True, map_location="cpu")
            if rec["scenario_id"] != scene_id or rec["agent"]["position"].shape[1] != 81:
                raise ValueError(f"Source window or scene identity differs: {root}/{scene_id}")
            ids = rec["agent"]["id"].tolist()
            for center, rank in rec["ranks"].items():
                idx = ids.index(center)
                if rank[0] != center or not rec["agent"]["predict_mask"][idx, 80]:
                    raise ValueError(f"Invalid selected center: {root}/{scene_id}/{center}")
                found.add((scene_id, str(center)))
        if found != wanted or len(found) != meta["members"]:
            raise ValueError(f"Physical membership differs for {root}")
    finally:
        db.close()
    return dict(root_id=root, reused=reused, physical_members=len(found), scenes=meta["scenes"],
                bytes=destination.stat().st_size, sha256=file_hash(destination)), found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ("raw_dir", "manifest", "cohort", "schema", "store", "report"):
        parser.add_argument(arg, type=Path)
    parser.add_argument("--workers", type=int, required=True)
    args = parser.parse_args()
    manifest_sha = file_hash(args.manifest)
    if manifest_sha != "a330ef4eef148e5a536045d3fe17a72ae3027e9579833372a34d4c370ec0a46c":
        raise ValueError("The 100-shard source inventory changed")
    jobs = [line.split(maxsplit=1) for line in args.manifest.read_text().splitlines() if line.strip()]
    if len(jobs) != 100:
        raise ValueError(f"Unexpected raw shard count {len(jobs)}")
    args.store.mkdir(parents=True, exist_ok=True)
    starts = time.monotonic()
    physical = set()
    receipts = []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        pending = []
        for expected, name in jobs:
            raw = args.raw_dir / name.lstrip("*")
            sid = raw.name.split("-")[-3]
            pending.append(pool.submit(build_and_readback, raw, expected, args.cohort/"shards"/(sid + ".json"),
                                       args.schema, args.store))
        for result in as_completed(pending):
            receipt, ids = result.result()
            physical.update((receipt["root_id"], scene, center) for scene, center in ids)
            receipts.append(receipt)
            print("BUILT", json.dumps(receipt), flush=True)
    orders = {}
    for name in ("membership", "order_20261006", "order_20261007", "order_20261008"):
        path = args.cohort / "final" / (name + ".jsonl")
        remaining = physical.copy()
        with path.open() as source:
            for line in source:
                row = json.loads(line)
                key = (row["root_id"], row["scenario_id"], row["center_objects_id"])
                remaining.remove(key)
        if remaining:
            raise ValueError(f"{name} misses {len(remaining)} built physical targets")
        entry = dict(rows=len(physical), sha256=file_hash(path))
        if name.startswith("order_"):
            dataset = OrderedTrainingDataset(args.store, path)
            first = dataset[0]
            entry.update(first_scene=first.scenario_id, first_center=int(first["agent"].id[0]))
        orders[name] = entry
    out = dict(shards=sorted(receipts, key=lambda r:r["root_id"]), inputs=orders, members=len(physical),
               scenes=sum(r["scenes"] for r in receipts), bytes=sum(r["bytes"] for r in receipts),
               workers=args.workers, elapsed_seconds=time.monotonic()-starts)
    with args.report.open("x") as f:
        json.dump(out, f, sort_keys=True, indent=2)
    print("COMPLETE", json.dumps({k:v for k,v in out.items() if k!="shards"}), flush=True)


if __name__ == "__main__":
    main()

