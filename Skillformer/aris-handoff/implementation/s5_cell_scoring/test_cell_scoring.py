import json
import unittest

import numpy as np

from s5_cell_scoring.cell_scoring import (
    ARMS, ScoringError, assemble_cell_actions, evaluate_cell_arms,
    projection_arm_status, to_jsonable_scoring, trajectory_errors,
)

H = 3
STRATIFICATION = {"g_split_quantile": 0.5, "g_split_scope": "global", "v_quantiles": [], "r_quantiles": [], "pooled_stratum_weighting": "records"}


def constant(value):
    return np.full((H, 2), float(value))


def cell(g_offset, *, p_status="valid", source_ids=(), V=1.0, R=0.5):
    """a sits at the origin; p is shifted so G = 2 * g_offset**2."""
    actions = {
        "a": constant(0.0), "b": constant(0.5), "s": constant(0.25),
        "u": constant(0.1), "p": constant(g_offset), "v": constant(0.2),
    }
    status = {arm: "valid" for arm in ARMS}
    status["p"] = p_status
    return {
        "n_c": 4, "actions": actions, "arm_status": status, "V_m2": V, "R_m2": R,
        "b_minus_a": actions["b"] - actions["a"], "u_nonunique_steps": [],
        "source_record_ids": list(source_ids),
    }


def record(record_id, cell_id, target=0.0, parent="log-1"):
    return {"record_id": record_id, "parent_log_id": parent, "cell_id": cell_id, "target": constant(target)}


def evaluate(cells, records, excluded=None, **overrides):
    kwargs = {
        "mode": "engineering", "scoring_role": "SYNTHETIC", "cells": cells,
        "excluded_cells": excluded or {}, "records": records, "stratification": STRATIFICATION,
    }
    kwargs.update(overrides)
    return evaluate_cell_arms(**kwargs)


class MetricTests(unittest.TestCase):
    def test_errors_use_meters_and_divide_squares_by_h_only(self):
        prediction = np.zeros((2, 2))
        target = np.asarray([[3.0, 4.0], [0.0, 1.0]])
        errors = trajectory_errors(prediction, target)
        self.assertAlmostEqual(errors["ade"], 3.0)
        self.assertAlmostEqual(errors["fde"], 1.0)
        self.assertAlmostEqual(errors["sq"], 13.0)

    def test_contrast_sign_is_first_minus_second(self):
        result = evaluate({"c1": cell(1.0), "c2": cell(2.0)}, [record(1, "c1", target=1.0)])
        row = result["per_record"][0]
        # p equals the target exactly, b is 0.5 away in x and y.
        self.assertAlmostEqual(row["contrasts"]["p_minus_b"]["ade"], -np.sqrt(0.5))
        self.assertLess(row["contrasts"]["p_minus_a"]["ade"], 0.0)


class PopulationTests(unittest.TestCase):
    def test_invalid_arm_removes_records_from_all_arms_and_is_counted(self):
        cells = {"ok": cell(1.0), "bad": cell(2.0, p_status="projection_not_converged")}
        records = [record(1, "ok"), record(2, "bad"), record(3, "ok")]
        result = evaluate(cells, records)
        self.assertEqual(result["coverage"]["scored_records"], 2)
        self.assertEqual(result["coverage"]["by_status"]["cell_arm_invalid:p:projection_not_converged"], 1)
        scored = [row for row in result["per_record"] if row["status"] == "scored"]
        self.assertTrue(all(set(row["metrics"]) == set(ARMS) for row in scored))

    def test_every_input_record_is_accounted_for(self):
        records = [record(1, "c1"), record(2, "low"), record(3, "missing"), record(4, "c1")]
        records[3]["target"] = np.full((H, 2), np.nan)
        result = evaluate({"c1": cell(1.0)}, records, excluded={"low": {"n_c": 1, "status": "EXCLUDED_LOW_OCCUPANCY"}})
        coverage = result["coverage"]["by_status"]
        self.assertEqual(sum(coverage.values()), 4)
        self.assertEqual(coverage["cell_excluded_low_occupancy"], 1)
        self.assertEqual(coverage["cell_unknown"], 1)
        self.assertEqual(coverage["invalid_target"], 1)

    def test_scoring_records_must_not_overlap_calibration(self):
        with self.assertRaises(ScoringError):
            evaluate({"c1": cell(1.0, source_ids=["r9"])}, [record("r9", "c1")])
        excluded = {"low": {"n_c": 1, "status": "EXCLUDED_LOW_OCCUPANCY", "source_record_ids": ["A-9"]}}
        with self.assertRaises(ScoringError):
            evaluate({"c1": cell(1.0)}, [record("A-9", "low")], excluded=excluded)

    def test_unapproved_record_fields_are_rejected(self):
        bad = record(1, "c1")
        bad["arm_errors"] = [0.0]
        with self.assertRaises(ScoringError):
            evaluate({"c1": cell(1.0)}, [bad])

    def test_duplicate_scoring_records_are_rejected(self):
        with self.assertRaises(ScoringError):
            evaluate({"c1": cell(1.0)}, [record(1, "c1"), record(1, "c1")])


class RoleTests(unittest.TestCase):
    def test_formal_mode_and_role_b_are_locked(self):
        with self.assertRaises(ScoringError):
            evaluate({"c1": cell(1.0)}, [record(1, "c1")], mode="formal", scoring_role="B")
        with self.assertRaises(ScoringError):
            evaluate({"c1": cell(1.0)}, [record(1, "c1")], scoring_role="B")

    def test_labelled_v0_is_accepted_but_never_formal(self):
        result = evaluate({"c1": cell(1.0)}, [record(1, "c1")], scoring_role="V0")
        self.assertFalse(result["formal_ready"])
        self.assertFalse(result["formal_evidence"])


class StratificationTests(unittest.TestCase):
    def test_g_groups_come_from_A_and_ignore_scoring_targets(self):
        cells = {"low": cell(0.5), "high": cell(2.0)}
        first = evaluate(cells, [record(1, "low", 0.0), record(2, "high", 0.0)])
        second = evaluate(cells, [record(1, "low", 5.0), record(2, "high", -5.0)])
        groups = lambda result: {row["cell_id"]: row["g_group"] for row in result["per_record"]}
        self.assertEqual(groups(first), {"low": "low", "high": "high"})
        self.assertEqual(groups(first), groups(second))
        self.assertEqual(first["stratified"]["strata"]["V0_R0"]["g_threshold_from_A"], second["stratified"]["strata"]["V0_R0"]["g_threshold_from_A"])

    def test_all_tied_g_is_uninformative_without_tie_breaking(self):
        result = evaluate({"c1": cell(1.0), "c2": cell(1.0)}, [record(1, "c1"), record(2, "c2")])
        stratum = result["stratified"]["strata"]["V0_R0"]
        self.assertFalse(stratum["informative"])
        self.assertEqual(stratum["uninformative_reason"], "all_G_tied")
        for item in result["stratified"]["by_contrast"].values():
            self.assertIsNone(item["pooled_high_minus_low"])

    def test_high_minus_low_recovery_sham_and_vu(self):
        cells = {"low": cell(0.0), "high": cell(1.0)}
        result = evaluate(cells, [record(1, "low", 0.0), record(2, "high", 0.0)])
        recovery = result["stratified"]["by_contrast"]["p_minus_b"]
        # Target at origin: ADE(b)=sqrt(0.5); ADE(p)=0 for low and sqrt(2) for high.
        expected = (np.sqrt(2) - np.sqrt(0.5)) - (0.0 - np.sqrt(0.5))
        self.assertAlmostEqual(recovery["strata"]["V0_R0"]["high_minus_low"], expected)
        self.assertAlmostEqual(recovery["pooled_high_minus_low"], expected)
        # s and b sit at fixed offsets, so the sham contrast moves with p exactly like recovery.
        self.assertAlmostEqual(result["stratified"]["by_contrast"]["p_minus_s"]["pooled_high_minus_low"], np.sqrt(2))
        # v and u are identical across cells, so the same-target control shows no G split.
        self.assertAlmostEqual(result["stratified"]["by_contrast"]["v_minus_u"]["pooled_high_minus_low"], 0.0)

    def test_equal_stratum_weighting(self):
        config = dict(STRATIFICATION, v_quantiles=[0.5], g_split_scope="within_vr_stratum", pooled_stratum_weighting="equal")
        cells = {"a": cell(0.0, V=1.0), "b": cell(1.0, V=1.0), "c": cell(0.0, V=3.0), "d": cell(2.0, V=3.0)}
        records = [record(1, "a"), record(2, "b"), record(3, "b"), record(4, "b"), record(5, "c"), record(6, "d")]
        result = evaluate(cells, records, stratification=config)
        recovery = result["stratified"]["by_contrast"]["p_minus_b"]
        differences = [item["high_minus_low"] for item in recovery["strata"].values()]
        self.assertAlmostEqual(recovery["pooled_high_minus_low"], float(np.mean(differences)))

    def test_v_strata_edges_use_A_cells(self):
        config = dict(STRATIFICATION, v_quantiles=[0.5], g_split_scope="within_vr_stratum")
        cells = {"a": cell(0.1, V=1.0), "b": cell(0.2, V=1.0), "c": cell(0.1, V=3.0), "d": cell(0.3, V=3.0)}
        records = [record(index, cell_id) for index, cell_id in enumerate("abcd")]
        result = evaluate(cells, records, stratification=config)
        self.assertEqual(result["stratification"]["v_edges_from_A"], [2.0])
        self.assertEqual({row["stratum"] for row in result["per_record"]}, {"V0_R0", "V1_R0"})
        self.assertTrue(all(item["informative"] for item in result["stratified"]["strata"].values()))

    def test_unknown_stratification_field_is_rejected(self):
        with self.assertRaises(ScoringError):
            evaluate({"c1": cell(1.0)}, [record(1, "c1")], stratification=dict(STRATIFICATION, tie_break="B"))


class AssemblyTests(unittest.TestCase):
    def projection(self, stop="GRADIENT_TOLERANCE", failures=0, kind="a"):
        return {
            "role": "A", "target_kind": kind, "best_trajectory": constant(1.0), "failure_count": failures,
            "best_unique_index": 0, "start_results": [{"unique_index": 0, "status": stop}],
        }

    def test_projection_status_mapping(self):
        self.assertEqual(projection_arm_status(self.projection()), "valid")
        self.assertEqual(projection_arm_status(self.projection("MAX_ITER")), "projection_not_converged")
        self.assertEqual(projection_arm_status(self.projection(failures=1)), "projection_start_failures")
        self.assertEqual(projection_arm_status(None), "projection_missing")
        self.assertEqual(projection_arm_status({"best_trajectory": None}), "projection_failed")

    def test_assembly_requires_role_A_and_flags_median_failure(self):
        s3 = {
            "role": "A",
            "cells": {"c1": {
                "n_c": 3, "a": constant(0), "b": constant(0), "s": constant(0), "u": constant(0),
                "b_minus_a": constant(0), "V_m2": 1.0, "R_m2": 1.0, "source_record_ids": [1, 2, 3],
                "geometric_median": {"statuses": ["converged", "not_converged", "converged"], "nonunique_steps": []},
            }},
            "excluded_cells": {},
        }
        joined = assemble_cell_actions(s3, p_results={"c1": self.projection()}, v_results={"c1": self.projection(kind="A_samples_for_v")})
        self.assertEqual(joined["cells"]["c1"]["arm_status"]["u"], "geometric_median_not_converged")
        with self.assertRaises(ScoringError):
            assemble_cell_actions(dict(s3, role="B"), p_results={}, v_results={})
        with self.assertRaises(ScoringError):
            assemble_cell_actions(s3, p_results={"c1": self.projection(kind="A_samples_for_v")}, v_results={})
        other_pool = dict(self.projection(kind="A_samples_for_v"), start_pool_metadata={"gaussian_seed": 99})
        with self.assertRaises(ScoringError):
            assemble_cell_actions(s3, p_results={"c1": self.projection()}, v_results={"c1": other_pool})


class ExportTests(unittest.TestCase):
    def test_strict_json_and_continuous_relation(self):
        rng = np.random.default_rng(3)
        cells = {f"c{i}": cell(float(g), V=float(v), R=float(r)) for i, (g, v, r) in enumerate(rng.uniform(0.1, 2.0, size=(6, 3)))}
        records = [record(index, f"c{index % 6}", float(target), parent=f"log-{index % 3}") for index, target in enumerate(rng.normal(size=12))]
        result = evaluate(cells, records)
        exported = to_jsonable_scoring(result)
        json.dumps(exported, allow_nan=False)
        self.assertTrue(result["continuous"]["informative"])
        self.assertEqual(exported["coverage"]["scored_parents"], 3)


if __name__ == "__main__":
    unittest.main()
