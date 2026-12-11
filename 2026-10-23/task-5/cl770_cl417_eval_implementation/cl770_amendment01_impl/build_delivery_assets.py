"""Produce source inventory, additive diffs and a dormant candidate-binding template."""

from difflib import unified_diff
from pathlib import Path
import argparse
import sys


ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[1]
sys.path.insert(0, str(ROOT))
from amendment01.common import digest, load, object_digest, require, write_once
from amendment01.release import AMENDMENT, CONFIRMATION, DISPATCH


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--suffix", default="")
    args = parser.parse_args()
    require(args.suffix in ("", "_r2"), "unknown local asset revision")
    baseline = load(ROOT / "records/input_bindings.json")
    unchanged = []
    for row in baseline["source_inventory"]:
        path = T5 / row["path"]
        actual = digest(path)
        require(actual == row["sha256"], "original source changed: " + str(path))
        unchanged.append({"path": row["path"], "sha256": actual, "status": "MATCH"})
    modules = {path.name: digest(path) for path in sorted((ROOT / "amendment01").glob("*.py"))}
    manifest = {"implementation_sha256": object_digest(modules), "implementation_files": modules,
                "original_sources": unchanged,
                "profile": {"amendment_sha256": AMENDMENT, "confirmation_sha256": CONFIRMATION,
                            "dispatch_sha256": DISPATCH, "s3": True}}
    write_once(ROOT / ("IMPLEMENTATION_LOCK" + args.suffix + ".json"), manifest)
    patches = []
    for path in sorted((ROOT / "amendment01").glob("*.py")):
        name = path.relative_to(ROOT).as_posix()
        patches.extend(unified_diff([], path.read_text(encoding="utf-8").splitlines(keepends=True),
                                    fromfile="/dev/null", tofile="b/" + name))
    with (ROOT / ("IMPLEMENTATION" + args.suffix + ".diff")).open("x", encoding="utf-8", newline="\n") as out:
        out.writelines(patches)
    candidate = {
        "schema": "cl417-candidate-binding-template-v1",
        "state": "DRAFT_REQUIRES_BINDING_AND_APPROVAL",
        "mode": "live",
        "profile": manifest["profile"],
        "implementation_files": modules,
        "first_pair": {
            "seed": 20261007,
            "M_X": {"native_run_id": None, "checkpoint_sha256": "f152b9e28de74018e1db3a1776eba1aa372a335eeaef5ef9d16b4cfe624ce24d",
                    "epoch": 100, "cut_sha256": None, "recipe_sha256": None, "expected_windows": 2915,
                    "access_registry": None},
            "M_Y": {"native_run_id": None, "checkpoint_sha256": "c1a4580d1781a5002ea88ce34504c4a08a479b4c0ba6aecf78e0c61790bfd1e3",
                    "epoch": 100, "cut_sha256": None, "recipe_sha256": None, "expected_windows": 2915,
                    "access_registry": None},
        },
        "second_pair": {
            "seed": 20261008, "candidate_count_per_arm": 1, "epoch": 100,
            "cut_and_recipe_equal_first_pair": True,
            "M_X": {"native_run_id": None, "checkpoint_sha256": None},
            "M_Y": {"native_run_id": None, "checkpoint_sha256": None},
            "recovery_authorization_sha256": None,
            "early_training_approval_sha256": None,
            "queue_and_gpu_evidence_sha256": None,
        },
        "gates": {"b3_baseline_source_pins": None, "f3_registrations": None, "scoring_registrations": None,
                  "source_mount_evidence": None, "restricted_root_evidence": None, "seal_receipts": None},
        "readout": {"metrics": ["J", "H", "Hdel"], "required_placebo_seeds": [20261006, 20261007, 20261008],
                    "authoritative_metadata_sha256": None, "known_city_and_exclusion_masks_sha256": None},
    }
    write_once(ROOT / ("CANDIDATE_CONFIG_TEMPLATE" + args.suffix + ".json"), candidate)
    for stem, extension in (("IMPLEMENTATION_LOCK", ".json"), ("IMPLEMENTATION", ".diff"), ("CANDIDATE_CONFIG_TEMPLATE", ".json")):
        name = stem + args.suffix + extension
        print("DELIVERY_ASSET", name, digest(ROOT / name))
    print("ORIGINAL_SOURCE_MATCH", len(unchanged))
    print("RUNTIME_MODULES", len(modules))


if __name__ == "__main__":
    main()
