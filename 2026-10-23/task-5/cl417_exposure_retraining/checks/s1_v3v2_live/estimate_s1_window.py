"""Estimate the next publication window using only already stored comparison output."""
import argparse
from datetime import datetime, timedelta
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
START = datetime.fromisoformat("2026-11-25T04:15:28+08:00")  # This chat's receipt #2936.
FIRST_STEP = 3


def load_comparison(invocation):
    path = HERE / "records" / f"invocation_{invocation:04d}" / "coverage.json"
    sample = json.loads(path.read_text(encoding="utf-8"))
    if sample["status"] != "ALL_HOLD":
        raise ValueError("Only an all-hold receipt can schedule a follow-up")
    at = datetime.fromisoformat(re.search(r"\bdate=(\S+)", sample["comparer_start"])[1])
    return path, sample, at


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("invocation", type=int)
    args = parser.parse_args()
    path, sample, at = load_comparison(args.invocation)
    cursor = sample["verified_through_epoch"]
    if cursor >= 100:
        return
    row = next(e for e in sample["epochs"] if e["epoch"] == cursor)
    previous, previous_steps = START, FIRST_STEP
    if args.invocation > 1:
        _, previous_doc, previous = load_comparison(args.invocation - 1)
        previous_steps = previous_doc["row_checks"]["E3"]["count"]
    step_rows = sample["row_checks"]["E3"]["count"]
    observed_delta = step_rows - previous_steps
    seconds_per_step = ((at - previous).total_seconds() / observed_delta if observed_delta > 0
                        else (at - START).total_seconds() / (step_rows - FIRST_STEP))
    known_last_step = row["published_v3"][0]["global_step"]
    next_target_step = known_last_step + known_last_step // cursor
    eta = at + timedelta(seconds=seconds_per_step * max(next_target_step - step_rows, 0))
    scheduled = max(eta + timedelta(seconds=120),
                    datetime.fromisoformat(sample["actual_wrapper_end"]) + timedelta(seconds=300))
    decision = {
        "based_on_invocation": args.invocation, "verified_through": cursor, "next_epoch": cursor + 1,
        "step_rows": step_rows, "known_last_published_step": known_last_step, "target_step_estimate": next_target_step,
        "observed_begin": at.isoformat(), "previous_sample": previous.isoformat(),
        "previous_sample_steps": previous_steps, "seconds_per_step_estimate": seconds_per_step,
        "predicted_publication_boundary": eta.isoformat(), "next_earliest_compare_taipei": scheduled.isoformat(),
        "basis": "Step-row growth between stored snapshots. Timestamp is a scheduling estimate, not publication evidence.",
    }
    with path.with_name("next_observation.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(decision, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps(decision, sort_keys=True))


if __name__ == "__main__":
    main()
