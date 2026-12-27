"""Time the actual NDPNet loader and foreground training steps on paired storage."""
import argparse
import hashlib
import json
import os
import shutil
import time
from pathlib import Path

import torch
from torch_geometric.loader import DataLoader
from womd_data import OrderedTrainingDataset
from train_womd import build_model


def advise(file):
    try:
        with file.open("rb") as stream:
            os.posix_fadvise(stream.fileno(), 0, 0, os.POSIX_FADV_DONTNEED)
        return "issued for this file only; remote/device caches unobserved"
    except OSError as exc:
        return f"unsupported: {exc}"


def loader(path, order, gpu):
    return DataLoader(OrderedTrainingDataset(path, order), batch_size=8, num_workers=2,
                      shuffle=False, pin_memory=gpu)


def measure(path, order, run_training):
    advice = advise(path / "training-00008.sqlite")
    batches = loader(path, order, run_training)
    torch.manual_seed(20261006)
    if run_training:
        model = build_model().cuda().train()
        optimizer = model.configure_optimizers()[0][0]
        torch.cuda.synchronize()
        torch.cuda.reset_peak_memory_stats()
    start = time.perf_counter()
    before = start
    count = 0
    digest = hashlib.sha256()
    for batch in batches:
        center = batch["agent"].id[batch["agent"].target_mask].tolist()
        for scene, track in zip(batch.scenario_id, center):
            digest.update(f"{scene}/{track}\n".encode())
        count += batch.num_graphs
        if run_training:
            batch = batch.to("cuda", non_blocking=True)
            optimizer.zero_grad(set_to_none=True)
            parts = model.center_losses(batch, model(batch))
            loss = sum(parts.values())
            loss.backward()
            optimizer.step()
            torch.cuda.synchronize()
            if not torch.isfinite(loss).item():
                raise ValueError("Non-finite training measurement")
        if count == batch.num_graphs:
            before = time.perf_counter()
            first_count = count
    stop = time.perf_counter()
    return dict(store=str(path), training=run_training, rows=count, batch=8, workers=2,
                cache_advice=advice, seconds=stop-start, rows_per_second=count/(stop-start),
                first_batch_seconds=before-start, post_first_rows_per_second=(count-first_count)/(stop-before),
                member_digest=digest.hexdigest(), peak_allocated=torch.cuda.max_memory_allocated() if run_training else None)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("source_store", "local_store", "seed_order", "subset", "output"):
        p.add_argument(name, type=Path)
    p.add_argument("--count", type=int, default=128)
    p.add_argument("--reuse-copy", action="store_true",
                   help="Reuse the local pilot after file-digest verification and reverse the previous drive order")
    args = p.parse_args()
    args.output.mkdir(exist_ok=False)
    targets = set(map(tuple, json.loads(args.subset.read_text())["selected_ids"]))
    order_path = args.output / "order_seed20261006_shard00008.jsonl"
    chosen = 0
    with args.seed_order.open("rb") as source, order_path.open("xb") as order:
        for line in source:
            row = json.loads(line)
            pair = (row["scenario_id"], row["center_objects_id"])
            if row["root_id"] == "training-00008" and pair in targets:
                order.write(line)
                chosen += 1
                if chosen == args.count:
                    break
    if chosen != args.count:
        raise ValueError("Insufficient matching seed-order rows")
    shard = "training-00008.sqlite"
    args.local_store.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    if args.reuse_copy:
        checksum = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        if checksum(args.source_store/shard) != checksum(args.local_store/shard):
            raise ValueError("The previously copied pilot bytes differ")
        copy_seconds = None
    else:
        with (args.source_store/shard).open("rb") as source, (args.local_store/shard).open("xb") as target:
            shutil.copyfileobj(source, target, length=4 << 20)
            target.flush()
            os.fsync(target.fileno())
        copy_seconds = time.perf_counter()-start
    print(json.dumps(dict(copy_seconds=copy_seconds, bytes=(args.local_store/shard).stat().st_size,
                          order_sha256=hashlib.sha256(order_path.read_bytes()).hexdigest(),
                          seed_order=str(args.seed_order))), flush=True)
    rows = []
    # Opposite orders for loader-only and end-to-end to separate the cold process
    # start from the storage ranking. File-level advice precedes each pass.
    a, b = (args.local_store, args.source_store) if args.reuse_copy else (args.source_store, args.local_store)
    for path, train in ((a, False), (b, False), (b, True), (a, True)):
        result = measure(path, order_path, train)
        print(json.dumps(result), flush=True)
        rows.append(result)
    if len({r["member_digest"] for r in rows}) != 1:
        raise ValueError("The storage runs did not visit identical physical centers")


if __name__ == "__main__":
    main()

