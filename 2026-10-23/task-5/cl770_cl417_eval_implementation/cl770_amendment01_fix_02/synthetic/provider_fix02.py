"""Synthetic F3 edge cases through the inherited native CL149 truth join."""
import json
from pathlib import Path
from types import FunctionType

import numpy as np

from amendment01.common import digest, require, write_once
from synthetic import provider as inherited


require(digest(inherited.__file__) == "0026911d57d23f8c78ac1ff0bf89df6822ce3551e4d9a6e04db8c78078691a27",
        "inherited synthetic provider differs")
label_free, truth, SCORER = inherited.label_free, inherited.truth, inherited.SCORER


class F3Scorer:
    """Model shared comparison support explicitly in the synthetic environment."""

    @staticmethod
    def score(rows, h5_records, authority, model_outputs):
        comparable = []
        for row in rows:
            key = (str(row["recording_id"]), int(row["actual_anchor_timestamp_us"]), str(row["model_timestamps_sha256"]))
            record = h5_records.get(key)
            if record is not None and np.any(record["center_gt_trajs_mask"][:30]):
                comparable.append(row)
        if comparable:
            return SCORER.score(comparable, h5_records, authority, model_outputs)
        return dict(minimum_usability_gate=dict(passed=False, comparisons={
            name: dict(computable=False, mean_mm=None, upper_mm=None, n_windows=0, reason="no_common_scoring_frames")
            for name in ("top1_vs_cv", "minade6_vs_k6")
        }), provider="explicit-synthetic-scorer-not-live-CL100", windows=len(rows))


def damage_test_identity(candidate, source_path):
    """Preserve a single deliberately damaged artifact in a newly created test case."""
    require(candidate["seed"] == 20261008 and candidate["arm"] == "M_Y", "test fault on unexpected arm")
    source_path = Path(source_path).resolve(strict=True)
    root = source_path.parents[2]
    allowed = Path(__file__).resolve().parents[1] / "records"
    require(root.is_relative_to(allowed) and source_path.parent == root / "inputs/second_M_Y",
            "test damage outside generated acceptance data")
    identity = root / "second/M_Y/identity/identity.json"
    require(identity.resolve(strict=True) == identity and not identity.is_symlink(), "test artifact escaped")
    before = identity.read_bytes()
    fault_root = root / "injected_fixture_fault"
    fault_root.mkdir()
    with (fault_root / "identity.before.json").open("xb") as handle:
        handle.write(before)
    changed = json.loads(before)
    require(changed["candidate"] == candidate and changed["epoch"] == 100, "wrong test identity")
    changed["epoch"] = 99
    write_once(fault_root / "identity.after.json", changed)
    identity.write_bytes((fault_root / "identity.after.json").read_bytes())


def f3(runtime, candidate, files):
    sources = []

    def tracked_truth(*args):
        source = truth(*args)
        sources.append(source)
        return source

    namespace = dict(inherited.f3.__globals__, SCORER=F3Scorer(), truth=tracked_truth, __file__=__file__)
    run_f3 = FunctionType(inherited.f3.__code__, namespace, inherited.f3.__name__)
    result = run_f3(runtime, candidate, files)
    require(len(sources) == 1 and sources[0].closed, "unexpected synthetic F3 source lifecycle")
    if sources[0].targets.get("fixture_fault") == "damage_own_identity_after_f3":
        damage_test_identity(candidate, files["truth"])
    return result
