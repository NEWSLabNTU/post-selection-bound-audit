import json
import unittest

import numpy as np

from s7_native_projection.native_projection import freeze_prediction_set, score_frozen_prediction_set
from s8_report.report_interface_boundary import (
    ReportError, build_report, cluster_bootstrap_mean, joint_cluster_bootstrap_mean, to_jsonable_report,
)

CONFIG = {
    "interval_method": "percentile", "level": 0.95, "replicates": 200, "bootstrap_seed": 11,
    "seed_codec_aggregation": "mean_over_units_joint_parent_resample",
    "reduced_q_contrasts": ["ego_map", "ego_only"], "multiplicity": "bonferroni",
}
PARENTS = {0: "log-a", 1: "log-a", 2: "log-a", 3: "log-b", 4: "log-c"}


def identity(q, head, seed=7, codec="codec-1"):
    codec = "NO_PHYSICAL_CODEC" if head == "raw_waypoint" else codec
    return {"run_id": f"{q}-{head}-{seed}-{codec}", "q": q, "head": head, "seed": seed, "codec_id": codec, "trial": "T", "scene_encoder_sha256": "0" * 64}


def scored_unit(q, head, offset, seed=7, codec="codec-1", drop=()):
    records = [
        {"record_id": record_id, "parent_log_id": parent, "prediction": np.full((2, 2), offset + 0.1 * record_id)}
        for record_id, parent in PARENTS.items() if record_id not in drop
    ]
    artifact = freeze_prediction_set(mode="engineering", run_identity=identity(q, head, seed, codec), records=records)
    targets = {record_id: np.zeros((2, 2)) for record_id in PARENTS}
    return score_frozen_prediction_set(artifact=artifact, targets=targets, expected_digest=artifact["frozen_digest"], scoring_role="SYNTHETIC")


def all_units():
    scores = []
    for q in ("full", "ego_map", "ego_only"):
        scores.append(scored_unit(q, "raw_waypoint", 1.0))
        scores.append(scored_unit(q, "output_only_frozen_D", 0.5 if q == "full" else 2.0))
        scores.append(scored_unit(q, "joint_original", 1.5))
    return scores


def expected(scores):
    return [score["run_identity"] for score in scores]


class BootstrapTests(unittest.TestCase):
    def test_estimate_is_record_weighted_not_parent_equal(self):
        values = [1.0, 1.0, 1.0, 10.0]
        parents = ["big", "big", "big", "small"]
        result = cluster_bootstrap_mean(values, parents, replicates=50, level=0.9, seed=1)
        self.assertAlmostEqual(result["estimate"], 13.0 / 4.0)
        self.assertNotAlmostEqual(result["estimate"], 5.5)
        self.assertEqual(result["n_parents"], 2)
        lower, upper = result["interval"]
        self.assertGreaterEqual(lower, 1.0)
        self.assertLessEqual(upper, 10.0)

    def test_single_parent_interval_is_uninformative(self):
        result = cluster_bootstrap_mean([1.0, 2.0], ["only", "only"], replicates=10, level=0.9, seed=1)
        self.assertIsNone(result["interval"])
        self.assertEqual(result["interval_status"], "uninformative_fewer_than_two_parents")

    def test_bootstrap_is_seed_deterministic(self):
        values = np.arange(10, dtype=float)
        parents = [f"p{index % 4}" for index in range(10)]
        first = cluster_bootstrap_mean(values, parents, replicates=100, level=0.9, seed=3)
        second = cluster_bootstrap_mean(values, parents, replicates=100, level=0.9, seed=3)
        self.assertEqual(first["interval"], second["interval"])

    def test_joint_resample_of_identical_units_matches_single_unit(self):
        values = np.asarray([0.0, 1.0, 2.0, 5.0])
        parents = ["a", "a", "b", "c"]
        single = cluster_bootstrap_mean(values, parents, replicates=100, level=0.9, seed=4)
        joint = joint_cluster_bootstrap_mean([(values, parents), (values, parents)], replicates=100, level=0.9, seed=4)
        self.assertAlmostEqual(single["estimate"], joint["estimate"])
        np.testing.assert_allclose(single["interval"], joint["interval"])


class ReportTests(unittest.TestCase):
    def test_delta_sign_pairing_and_raw_reuse(self):
        scores = all_units() + [scored_unit("full", "output_only_frozen_D", 0.5, codec="codec-2")]
        report = build_report(mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores)
        full = report["delta_q"]["full"]
        self.assertLess(full["aggregate"]["estimate"], 0.0)
        self.assertGreater(report["delta_q"]["ego_only"]["aggregate"]["estimate"], 0.0)
        self.assertEqual(full["independent_raw_runs"], 1)
        self.assertEqual(list(full["raw_reuse_declared"].values()), [2])
        self.assertEqual(report["claim_decision"], "not_made_by_S8_deferred_to_S9")

    def test_common_records_only(self):
        scores = all_units()
        scores[1] = scored_unit("full", "output_only_frozen_D", 0.5, drop=(4,))
        report = build_report(mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores)
        pair = next(iter(report["delta_q"]["full"]["pairs"].values()))
        self.assertEqual(pair["common_records"], 4)
        self.assertEqual(pair["raw_only_records"], 1)

    def test_missing_units_and_failed_jobs_make_evidence_incomplete(self):
        scores = all_units()
        report = build_report(
            mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores[1:],
            job_ledger=[{"run_id": "x", "status": "FAILED", "error": "boom"}],
        )
        completeness = report["completeness"]
        self.assertFalse(completeness["evidence_complete"])
        self.assertEqual(len(completeness["missing_units"]), 1)
        self.assertEqual(len(completeness["missing_pairs"]), 1)
        self.assertEqual(completeness["failed_jobs"][0]["run_id"], "x")
        self.assertEqual(report["status"], "ENGINEERING_EVIDENCE_INCOMPLETE")

    def test_bonferroni_adjusts_reduced_q_level(self):
        scores = all_units()
        report = build_report(mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores)
        self.assertAlmostEqual(report["reduced_q_confirmatory"]["interval_level_used"], 0.975)
        single = dict(CONFIG, multiplicity="intersection_union")
        report = build_report(mode="engineering", config=single, expected_units=expected(scores), head_scores=scores)
        self.assertAlmostEqual(report["reduced_q_confirmatory"]["interval_level_used"], 0.95)

    def test_invalid_configs_and_formal_mode_fail_closed(self):
        scores = all_units()
        for bad in (
            dict(CONFIG, multiplicity="single_prespecified"),
            dict(CONFIG, reduced_q_contrasts=["full"]),
            dict(CONFIG, level=95),
            {key: value for key, value in CONFIG.items() if key != "bootstrap_seed"},
        ):
            with self.assertRaises(ReportError):
                build_report(mode="engineering", config=bad, expected_units=expected(scores), head_scores=scores)
        with self.assertRaises(ReportError):
            build_report(mode="formal", config=CONFIG, expected_units=expected(scores), head_scores=scores)

    def test_conflicting_parent_for_same_record_is_rejected(self):
        scores = all_units()
        scores[0]["per_record"][0]["parent_log_id"] = "log-z"
        with self.assertRaises(ReportError):
            build_report(mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores)

    def test_cell_section_matches_s5_point_estimates(self):
        from s5_cell_scoring.cell_scoring import ARMS, evaluate_cell_arms

        def cell(offset):
            actions = {arm: np.full((2, 2), value) for arm, value in zip(ARMS, (0.0, 0.5, offset, 0.25, 0.1, 0.2))}
            return {"n_c": 3, "actions": actions, "arm_status": {arm: "valid" for arm in ARMS}, "V_m2": 1.0, "R_m2": 1.0,
                    "b_minus_a": actions["b"] - actions["a"], "u_nonunique_steps": [], "source_record_ids": []}

        records = [
            {"record_id": record_id, "parent_log_id": parent, "cell_id": "low" if record_id % 2 else "high", "target": np.full((2, 2), 0.1 * record_id)}
            for record_id, parent in PARENTS.items()
        ]
        cell_scoring = evaluate_cell_arms(
            mode="engineering", scoring_role="SYNTHETIC", cells={"low": cell(0.0), "high": cell(1.0)}, excluded_cells={}, records=records,
            stratification={"g_split_quantile": 0.5, "g_split_scope": "global", "v_quantiles": [], "r_quantiles": [], "pooled_stratum_weighting": "records"},
        )
        scores = all_units()
        report = build_report(mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores, cell_scoring=cell_scoring)
        section = report["cell_actions"]
        self.assertAlmostEqual(section["contrasts_ade"]["p_minus_b"]["estimate"], cell_scoring["contrasts"]["p_minus_b"]["ade"])
        pooled = section["pooled_high_minus_low_by_contrast"]["p_minus_b"]
        self.assertAlmostEqual(pooled["estimate"], cell_scoring["stratified"]["by_contrast"]["p_minus_b"]["pooled_high_minus_low"])
        self.assertIn(pooled["interval_status"], {"ok", "ok_conditional_on_defined_replicates", "all_replicates_skipped"})
        self.assertEqual(set(section["pooled_high_minus_low_by_contrast"]), {"p_minus_b", "p_minus_s", "v_minus_u"})
        self.assertEqual(pooled["replicates_used"] + pooled["replicates_skipped"], CONFIG["replicates"])

    def native_scores(self, scores, codecs=("codec-1",), identity_override=None):
        import torch
        from s7_native_projection.native_projection import run_native_projection, score_native_pairs

        class FullRange(torch.nn.Module):
            def __init__(self):
                super().__init__()
                self.scale = torch.nn.Parameter(torch.ones(1))

            def forward(self, z):
                return (self.scale * z).reshape(2, 2)

        results = []
        targets = {record_id: np.zeros((2, 2)) for record_id in PARENTS}
        for score in scores:
            if score["run_identity"]["head"] != "raw_waypoint":
                continue
            records = [
                {"record_id": record_id, "parent_log_id": parent, "prediction": np.full((2, 2), 0.1 * record_id)}
                for record_id, parent in PARENTS.items()
            ]
            for codec in codecs:
                artifact = run_native_projection(
                    mode="engineering", run_identity=identity_override or score["run_identity"], projection_codec_id=codec,
                    records=records, decoder=FullRange(), encode_raw_prediction=lambda raw: np.zeros(4),
                    global_posterior_mean=np.zeros(4), gaussian_count=1, gaussian_seed=3, gaussian_mean=0.0, gaussian_std=1.0,
                    dedup_tolerance=1e-8, method="lbfgs", learning_rate=1.0, max_iter=30, objective_tolerance=1e-12, gradient_tolerance=1e-8,
                )
                results.append(score_native_pairs(artifact=artifact, targets=targets, expected_digest=artifact["frozen_digest"], scoring_role="SYNTHETIC"))
        return results

    def cell_scoring(self):
        from s5_cell_scoring.cell_scoring import ARMS, evaluate_cell_arms

        def cell(offset):
            actions = {arm: np.full((2, 2), value) for arm, value in zip(ARMS, (0.0, 0.5, offset, 0.25, 0.1, 0.2))}
            return {"n_c": 3, "actions": actions, "arm_status": {arm: "valid" for arm in ARMS}, "V_m2": 1.0, "R_m2": 1.0,
                    "b_minus_a": actions["b"] - actions["a"], "u_nonunique_steps": [], "source_record_ids": []}

        records = [
            {"record_id": record_id, "parent_log_id": parent, "cell_id": "low" if record_id % 2 else "high", "target": np.zeros((2, 2))}
            for record_id, parent in PARENTS.items()
        ]
        return evaluate_cell_arms(
            mode="engineering", scoring_role="SYNTHETIC", cells={"low": cell(0.0), "high": cell(1.0)}, excluded_cells={}, records=records,
            stratification={"g_split_quantile": 0.5, "g_split_scope": "global", "v_quantiles": [], "r_quantiles": [], "pooled_stratum_weighting": "records"},
        )

    def test_complete_report_with_native_and_cells(self):
        scores = all_units()
        report = build_report(
            mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores,
            cell_scoring=self.cell_scoring(), native_scores=self.native_scores(scores),
        )
        self.assertTrue(report["completeness"]["evidence_complete"], report["completeness"])
        self.assertEqual(report["status"], "ENGINEERING_COMPLETE")

    def test_all_nan_raw_unit_makes_pair_empty_and_report_incomplete(self):
        scores = all_units()
        records = [{"record_id": record_id, "parent_log_id": parent, "prediction": np.full((2, 2), np.nan)} for record_id, parent in PARENTS.items()]
        artifact = freeze_prediction_set(mode="engineering", run_identity=identity("full", "raw_waypoint"), records=records)
        scores[0] = score_frozen_prediction_set(
            artifact=artifact, targets={record_id: np.zeros((2, 2)) for record_id in PARENTS},
            expected_digest=artifact["frozen_digest"], scoring_role="SYNTHETIC",
        )
        report = build_report(
            mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores,
            cell_scoring=self.cell_scoring(), native_scores=self.native_scores(all_units()),
        )
        completeness = report["completeness"]
        self.assertEqual(report["status"], "ENGINEERING_EVIDENCE_INCOMPLETE")
        self.assertEqual(len(completeness["empty_pairs"]), 1)
        self.assertEqual(len(completeness["empty_units"]), 1)
        self.assertIsNone(report["delta_q"]["full"]["aggregate"])

    def test_blocked_cell_scoring_and_unexpected_units_are_incomplete(self):
        scores = all_units()
        blocked = dict(self.cell_scoring(), status="PRECONDITION_BLOCKED")
        report = build_report(
            mode="engineering", config=CONFIG, expected_units=expected(scores)[1:], head_scores=scores,
            cell_scoring=blocked, native_scores=self.native_scores(scores),
        )
        self.assertTrue(report["completeness"]["cell_scoring_blocked"])
        self.assertEqual(len(report["completeness"]["unexpected_units"]), 1)
        self.assertFalse(report["completeness"]["evidence_complete"])

    def test_native_units_are_per_projection_codec_and_same_raw_run(self):
        scores = all_units() + [scored_unit(q, "output_only_frozen_D", 2.0, codec="codec-2") for q in ("full", "ego_map", "ego_only")]
        one_codec = build_report(
            mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores,
            cell_scoring=self.cell_scoring(), native_scores=self.native_scores(scores),
        )
        self.assertEqual(len(one_codec["completeness"]["missing_native_projection_units"]), 3)
        two_codecs = build_report(
            mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores,
            cell_scoring=self.cell_scoring(), native_scores=self.native_scores(scores, codecs=("codec-1", "codec-2")),
        )
        self.assertEqual(two_codecs["completeness"]["missing_native_projection_units"], [])
        self.assertTrue(two_codecs["completeness"]["evidence_complete"])
        foreign = dict(identity("full", "raw_waypoint"), run_id="another-raw-run")
        with self.assertRaises(ReportError):
            build_report(
                mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores,
                native_scores=self.native_scores(scores[:1], identity_override=foreign),
            )
        unregistered = build_report(
            mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores,
            cell_scoring=self.cell_scoring(), native_scores=self.native_scores(scores, codecs=("codec-1", "codec-2", "codec-9")),
        )
        self.assertEqual(len(unregistered["completeness"]["unexpected_native_projection_units"]), 3)
        self.assertFalse(unregistered["completeness"]["evidence_complete"])
        without_raw = [score for score in scores if score["run_identity"]["head"] != "raw_waypoint"]
        with self.assertRaises(ReportError):
            build_report(
                mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=without_raw,
                native_scores=self.native_scores(scores[:1]),
            )

    def test_duplicate_unit_is_rejected_and_json_is_strict(self):
        scores = all_units()
        with self.assertRaises(ReportError):
            build_report(mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores + [scores[0]])
        report = build_report(mode="engineering", config=CONFIG, expected_units=expected(scores), head_scores=scores)
        json.dumps(to_jsonable_report(report), allow_nan=False)


if __name__ == "__main__":
    unittest.main()
