"""Synthetic P7/P8 acceptance using the bound CL131, CL169 and CL173 code."""
import argparse
from collections import defaultdict
import copy
import csv
import hashlib
import json
import math
from pathlib import Path
import sys
import types

import numpy as np


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from amendment01 import same_arm as S


class SyntheticScorer:
    """Explicit generated provider for metric algebra, never a real scorer identity."""

    @staticmethod
    def multimodal_metrics(traj, probabilities, gt, mask):
        t, g = np.asarray(traj, dtype=np.float64), np.asarray(gt, dtype=np.float64)
        valid = np.asarray(mask, dtype=bool)
        values = [1000 * math.fsum(np.linalg.norm(t[m, :30, :2][valid] - g[:30, :2][valid], axis=1)) / int(valid.sum())
                  for m in range(6)]
        top = int(np.argmax(probabilities))
        return dict(top1_mode=top, top1_ade=values[top], min_ade=min(values), per_mode_ade=values)

    @staticmethod
    def aggregate(rows, field):
        records = defaultdict(list)
        for row in rows:
            records[(row["vehicle_id"], row["date"], row["recording_id"])].append(float(row[field]))
        days = defaultdict(list)
        for (vehicle, date, _), values in records.items():
            days[(vehicle, date)].append(math.fsum(values) / len(values))
        day_means = [math.fsum(values) / len(values) for values in days.values()]
        return dict(total=math.fsum(day_means) / len(day_means), n_days=len(days),
                    n_recordings=len(records), n_windows=len(rows))


class TrackedTruth:
    def __init__(self, table, counter):
        self.table, self.counter = table, counter
        self.gate = {"split": "synthetic", "purpose": "scoring", "unlocked": False}

    def get(self, window):
        self.counter["reads"] += 1
        return self.table[window]

    def close(self):
        self.counter["closes"] += 1


def write_csv(path, rows):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def fixture(runtime, root, identity, shift=0.0):
    root.mkdir()
    cache, ledger, features = (root / name for name in ("cache", "ledger", "features"))
    cache.mkdir()
    ledger.mkdir()
    (ledger / "w").mkdir()
    features.mkdir()
    meta, cache_rows, ledger_rows, target = {}, [], [], {}
    eval_rows, index_rows, indices = [], [], []
    offset = 0
    for k, count in enumerate((0, 3, 14, 15, 16)):
        wid = f"synthetic_day{1 + k % 2}_veh-{1 + k % 2}|{k:02d}|ego"
        recording = f"synthetic_record_{k // 2}"
        day = f"synthetic_day{1 + k % 2}_veh-{1 + k % 2}"
        occupied, candidates = min(count, 14), max(count - 14, 0)
        slots = ["ego"] + [f"slot-{j}" for j in range(1, occupied + 1)] + [None] * (14 - occupied)
        cand_ids = [f"candidate-{j}" for j in range(candidates)]
        row = dict(window_id=wid, vehicle_day=day, recording_id=recording, N_w=count,
                   slot_ids=slots, cand_ids=cand_ids)
        meta[wid] = row
        path = cache / f"meta_{k}.json"
        S.write_once(path, row)
        cache_rows.append(dict(window_id=wid, meta_file=path.name, meta_sha256=S.digest(path)))
        acts = runtime.ledger.actions_for(row)
        trajectory = np.zeros((len(acts), 6, 60, 2), dtype=np.float64)
        probabilities = np.zeros((len(acts), 6), dtype=np.float64)
        for action, (kind, slot, candidate) in enumerate(acts):
            for mode in range(6):
                distance = 0.030 + shift + k * .0001 + mode * .0005
                if kind == 1:
                    distance -= .001 + slot * .00001
                if kind == 2:
                    distance -= .002 + slot * .00002 + candidate * .0001
                trajectory[action, mode, :, 0] = distance
            top = 1 if kind == 2 and candidate == 0 else 2
            probabilities[action] = .05
            probabilities[action, top] = .75
        arrays = dict(traj=trajectory, probs=probabilities, top1=np.argmax(probabilities, axis=1),
                      a_type=np.asarray([a[0] for a in acts]), o_slot=np.asarray([a[1] for a in acts]),
                      i_index=np.asarray([a[2] for a in acts]))
        side = dict(window_id=wid, slot_ids=slots, cand_ids=cand_ids)
        shard = ledger / "w" / f"{k}.npz"
        with shard.open("xb") as stream:
            np.savez(stream, **arrays, side_json=np.frombuffer(json.dumps(side).encode(), dtype=np.uint8))
        ledger_rows.append(dict(window_id=wid, file=f"w/{k}.npz", sha256=S.digest(shard), n_actions=len(acts)))
        target[wid] = (np.zeros((60, 4), dtype=np.float64), np.ones(60, dtype=bool))
        widx = len(index_rows) if candidates else -1
        eval_rows.append(dict(window_id=wid, widx=widx, L_w=candidates))
        if candidates:
            index_rows.append(dict(window_id=wid, widx=widx, L_w=candidates, n_rows=14 * candidates, row_offset=offset))
            indices.extend((widx, slot, candidate, 0) for slot in range(1, 15) for candidate in range(candidates))
            offset += 14 * candidates
    # Both CSV and CL169 use UTF-8 order, independent of the generator order.
    eval_rows.sort(key=lambda r: r["window_id"].encode("utf-8"))
    with (cache / "WINDOWS.jsonl").open("x", encoding="utf-8") as stream:
        for row in cache_rows:
            stream.write(S.canonical(row) + "\n")
    with (ledger / "LEDGER.jsonl").open("x", encoding="utf-8") as stream:
        for row in sorted(ledger_rows, key=lambda r: r["window_id"].encode("utf-8")):
            stream.write(S.canonical(row) + "\n")
    S.write_once(cache / "HEADER.json", {"split": "synthetic"})
    S.write_once(ledger / "HEADER.json", dict(split="synthetic", arm=identity.arm, seed=identity.seed,
        model=dict(run_id=identity.native_run_id, checkpoint_sha256=identity.checkpoint_sha256, epoch_completed=100)))
    write_csv(features / "eval_windows.csv", eval_rows)
    write_csv(features / "windows_index.csv", index_rows)
    for name, values in (("index_oi.npy", np.asarray(indices, dtype=np.int64)),
                         ("x_oi.npy", np.zeros((offset, 1))), ("x_o.npy", np.zeros((14 * len(index_rows), 1)))):
        with (features / name).open("xb") as stream:
            np.save(stream, values, allow_pickle=False)
    S.write_once(features / "MANIFEST.json", {name: dict(sha256=S.digest(features / name))
                                               for name in runtime.converter_common.BINDING_FILES})
    return ledger, cache, features, meta, target


def expect_refusal(name, function, text=None):
    try:
        function()
    except (S.SameArmError, ValueError, FileExistsError, FileNotFoundError, KeyError) as error:
        if text is not None and text not in str(error):
            raise AssertionError(f"{name}: wrong refusal {error}") from error
        print("P7P8_REFUSAL", json.dumps(dict(name=name, observed=str(error), expected=text or "rejected")), flush=True)
        return
    raise AssertionError(f"{name}: expected refusal")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    args.out.mkdir()
    runtime = S.Runtime.from_sources(ROOT.parents[1])
    registry = S.AccessLedger(args.out / "global_registry")
    scorer = SyntheticScorer()
    provider = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    records = []
    for arm in ("M_X", "M_Y"):
        identity = S.ArmIdentity(arm, 20261007, "generated_" + arm, "a" * 64 if arm == "M_X" else "b" * 64)
        ledger, cache, features, metadata, targets = fixture(runtime, args.out / (arm + "_fixture"), identity)
        counter = dict(factories=0, reads=0, closes=0)
        def factory():
            counter["factories"] += 1
            return TrackedTruth(targets, counter)
        claim = registry.claim(identity, "c" * 64)
        score_dir = args.out / (arm + "_score")
        receipt = S.score_and_store(runtime, identity, claim, ledger, cache, "synthetic-provider", factory, score_dir,
                                    synthetic_scorer=scorer, synthetic_scorer_identity=provider)
        assert counter == dict(factories=1, reads=5, closes=1)
        assert receipt["windows"] == 5 and receipt["label_window_reads"] == 5
        print("P8_TRUTH_READS", json.dumps(dict(arm=arm, observed=counter, expected=dict(factories=1, reads=5, closes=1))))
        stored_shas = {name: S.digest(score_dir / name) for name in ("score/actions.csv", "score/windows.csv", "store.npz")}
        expect_refusal("conversion_bad_features", lambda: S.convert_and_reconcile(runtime, identity, score_dir, cache,
            features / "absent", metadata, args.out / (arm + "_bad_slice")), "No such file")
        # Conversion resumes from the same persisted score and store, without the factory.
        reconciled = S.convert_and_reconcile(runtime, identity, score_dir, cache, features, metadata,
                                            args.out / (arm + "_slice"))
        assert stored_shas == {name: S.digest(score_dir / name) for name in stored_shas}
        assert counter == dict(factories=1, reads=5, closes=1)
        assert reconciled["slice"]["header_sha256"] and reconciled["status"] == "pass"
        assert runtime.converter.SYSTEMS == (20261006, 20261007, 20261008)
        print("P7_NEW_ARM_PASS", json.dumps(dict(arm=arm, identity=identity.token, statistics=reconciled["statistics"],
                                                  original_systems=runtime.converter.SYSTEMS, offline_reads=0)))
        expect_refusal("new_root_cannot_reclaim", lambda: registry.claim(identity, "d" * 64), "already claimed")
        changed_checkpoint = S.ArmIdentity(identity.arm, identity.seed, identity.native_run_id, "9" * 64)
        expect_refusal("checkpoint_cannot_refund_native_run", lambda: registry.claim(changed_checkpoint, "d" * 64), "already claimed")
        wrong = S.ArmIdentity("M_Y" if arm == "M_X" else "M_X", identity.seed, identity.native_run_id, identity.checkpoint_sha256)
        expect_refusal("wrong_native_slice_identity", lambda: S.convert_and_reconcile(runtime, wrong, score_dir,
            cache, features, metadata, args.out / (arm + "_wrong_identity")), "identity differs")
        assert reconciled["score"]["scorer_binding"] == dict(mode="synthetic_provider", sha256=provider)
        reversed_csv = args.out / (arm + "_reversed_windows.csv")
        lines = (score_dir / "score/windows.csv").read_bytes().splitlines(keepends=True)
        with reversed_csv.open("xb") as stream:
            stream.write(b"".join(lines[:1] + list(reversed(lines[1:]))))
        expect_refusal("window_order_is_bound", lambda: runtime.metrics.same_arm_extract(reversed_csv,
            score_dir / "score/actions.csv", metadata))
        expect_refusal("same_claim_cannot_score_twice", lambda: S.score_and_store(runtime, identity, claim, ledger, cache,
            "synthetic-provider", factory, args.out / (arm + "_alternate_score"), synthetic_scorer=scorer,
            synthetic_scorer_identity=provider), "already started")
        observed = runtime.metrics.same_arm_extract(score_dir / "score/windows.csv", score_dir / "score/actions.csv", metadata)
        reference, eligible = S.slice_reference(runtime, args.out / (arm + "_slice"), features, metadata, identity)
        changed = copy.deepcopy(reference)
        changed[next(iter(changed))]["J"] += 1e-6
        expect_refusal("single_J_over_tolerance", lambda: S.compare_strict(runtime, observed, changed, eligible), "exceeded tolerance")
        changed = copy.deepcopy(reference)
        structural = next(wid for wid in reference if not eligible[wid])
        changed[structural]["Hdel"] = 1e-12
        expect_refusal("structural_zero_is_exact", lambda: S.compare_strict(runtime, observed, changed, eligible), "structural zero")
        changed = dict(reference)
        del changed[next(iter(changed))]
        expect_refusal("reference_key_missing", lambda: S.compare_strict(runtime, observed, changed, eligible), "keys differ")
        # This separate synthetic historical-seed slice exercises the legacy path.
        # It has no native-arm claim and never supplies a system identity to the new-arm path.
        arrays, info = runtime.converter.build_slice(20261007, str(score_dir / "score/actions.csv"),
            str(score_dir / "score/windows.csv"), str(score_dir / "store.npz"), str(cache), str(features))
        historical = args.out / (arm + "_historical_contract_fixture")
        runtime.converter.write_slice(str(historical), 20261007, "synthetic", arrays, {}, str(features), info)
        b3 = S.verify_historical_reference(runtime, score_dir / "score/windows.csv", score_dir / "score/actions.csv",
                                            metadata, features, historical)
        assert b3["status"] == "pass" and b3["windows"] == 5
        print("P7_B3_PASS", json.dumps(b3, sort_keys=True))
        records.append(dict(arm=arm, score_store=receipt, reconciliation=reconciled, b3=b3))
    # A claim survives an ambiguous interruption before any output exists.
    interrupted = S.ArmIdentity("M_X", 20261008, "interrupted", "e" * 64)
    claim = registry.claim(interrupted, "f" * 64)
    claim.start(args.out / "incomplete")
    expect_refusal("unknown_consumption_preserved", lambda: registry.claim(interrupted, "0" * 64), "already claimed")
    different = registry.claim(interrupted, "f" * 64, purpose="minimum_usability_gate")
    expect_refusal("F3_purpose_cannot_score", lambda: different.start(args.out / "wrong_purpose"), "wrong-purpose")
    # A failure in store collection leaves score files persisted and the attempt spent.
    fail_id = S.ArmIdentity("M_Y", 20261008, "store_failure", "1" * 64)
    ledger, cache, _, _, targets = fixture(runtime, args.out / "store_failure_fixture", fail_id)
    failed_runtime = copy.copy(runtime)
    def failed_collect(*_args, **_kwargs):
        raise S.SameArmError("injected store collection failure")
    failed_runtime.store = types.SimpleNamespace(collect=failed_collect)
    failed = registry.claim(fail_id, "2" * 64)
    score_dir = args.out / "store_failure_score"
    count = dict(reads=0, closes=0)
    expect_refusal("store_failure_keeps_scoring", lambda: S.score_and_store(failed_runtime, fail_id, failed, ledger,
        cache, "synthetic-provider", lambda: TrackedTruth(targets, count), score_dir, synthetic_scorer=scorer,
        synthetic_scorer_identity=provider), "injected store collection failure")
    assert (score_dir / "score.persisted.json").is_file() and not (score_dir / "store.persisted.json").exists()
    expect_refusal("store_failure_does_not_refund", lambda: registry.claim(fail_id, "3" * 64), "already claimed")
    for path, expected in S.SOURCE_PINS.items():
        assert S.digest(runtime.root / path) == expected
    S.write_once(args.out / "RESULTS.json", dict(status="PASS", arms=records, source_pins=S.SOURCE_PINS,
        scientific_limit="Synthetic scorer provider covers local metric algebra. Original CL100 provider and real native entry remain production prerequisites."))
    print("P7_P8_PASS", json.dumps(dict(arms=2, windows_per_arm=5, structural_counts=[0, 3, 14], candidate_counts=[1, 2],
                                          new_identity=True, offline_resume=True, originals_unchanged=True), sort_keys=True))


if __name__ == "__main__":
    main()
