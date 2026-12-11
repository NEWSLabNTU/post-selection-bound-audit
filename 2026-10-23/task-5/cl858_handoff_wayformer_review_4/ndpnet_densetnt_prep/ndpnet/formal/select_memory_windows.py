"""Find the heaviest real microbatch per seed by total compressed scene bytes."""
import argparse
from itertools import islice
import json
import sqlite3
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("stores", "cohort", "out"):
        p.add_argument(name, type=Path)
    p.add_argument("--batch-size", type=int, default=8)
    p.add_argument("--accumulate", type=int, default=4)
    args = p.parse_args()
    sizes = {}
    for path in sorted(args.stores.glob("training-*.sqlite")):
        db = sqlite3.connect(path.resolve().as_uri()+"?mode=ro&immutable=1", uri=True)
        try:
            sizes[path.stem] = dict(db.execute("SELECT id, length(payload) FROM scenes"))
        finally:
            db.close()
    results = {}
    for seed in (20261006, 20261007, 20261008):
        chosen = []
        best = -1
        batches = 0
        with (args.cohort / f"order_{seed}.jsonl").open() as lines:
            rows = map(json.loads, lines)
            while batch := list(islice(rows, args.batch_size)):
                total = sum(sizes[row["root_id"]][row["scenario_id"]] for row in batch)
                if total > best:
                    best, highest = total, batches
                    chosen = [(r["root_id"], r["scenario_id"], r["center_objects_id"]) for r in batch]
                batches += 1
        blocks = 4 * args.accumulate
        latest = (batches - blocks) // args.accumulate * args.accumulate
        start = min(highest // args.accumulate * args.accumulate, latest)
        if not start <= highest < start + blocks:
            # The partial terminal update needs its aligned four-update suffix.
            start += args.accumulate
        results[seed] = dict(microbatches=batches, peak_batch_zero_based=highest, peak_bytes=best,
                             peak_members=chosen, first_batch_zero_based=start, first_row=start * args.batch_size,
                             batch_size=args.batch_size, accumulate=args.accumulate)
    with args.out.open("x") as output:
        json.dump(results, output, sort_keys=True, indent=2)
    print("HEAVY_WINDOWS", json.dumps(results), flush=True)


if __name__ == "__main__":
    main()
