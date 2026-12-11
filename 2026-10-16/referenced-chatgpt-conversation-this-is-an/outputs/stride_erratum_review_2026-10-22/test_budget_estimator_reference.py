from fractions import Fraction

from budget_estimator_reference import (
    BudgetInputError,
    component_stress_estimate,
    h5_estimate,
    h5_rates,
    prepublish_recording_status,
    prewrite_status,
    scenarionet_estimate,
    select_stride,
    validate_pilot_layer_coverage,
    validate_shard_bound,
)


def raises(fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except BudgetInputError:
        return True
    return False


def main():
    proof_hash = "a" * 64
    assert validate_pilot_layer_coverage(
        ["train|A", "dev|A"], ["dev|A", "train|A"]
    ) == "COVERAGE_OK"
    assert raises(validate_pilot_layer_coverage, ["train|A", "dev|A"], ["train|A"])
    assert raises(validate_pilot_layer_coverage, ["train|A"], ["train|A", "dev|A"])
    assert validate_shard_bound(bound_bytes=100, bound_kind="SCHEMA_PROOF", evidence_sha256=proof_hash) == 100
    assert validate_shard_bound(bound_bytes=100, bound_kind="WRITER_HARD_LIMIT", evidence_sha256=proof_hash) == 100
    assert raises(validate_shard_bound, bound_bytes=100, bound_kind="PILOT_OBSERVED_MAX", evidence_sha256=proof_hash)
    assert raises(validate_shard_bound, bound_bytes=100, bound_kind="SCHEMA_PROOF", evidence_sha256="bad")

    sn = scenarionet_estimate(
        {"train|A": 1000, "dev|A": 500},
        {
            "train|A": [
                {"raw_db_bytes": 100, "scenario_bytes": 80},
                {"raw_db_bytes": 200, "scenario_bytes": 180},
            ],
            "dev|A": [{"raw_db_bytes": 100, "scenario_bytes": 95}],
        },
        audit_status="SINGLE_UNIT_APPROVED",
    )
    assert sn["rates"] == {"train|A": Fraction(9, 10), "dev|A": Fraction(19, 20)}
    assert sn["contributions"] == {"train|A": 900, "dev|A": 475}
    assert sn["total"] == 1375
    assert raises(scenarionet_estimate, {"train|A": 1, "dev|A": 1}, {"train|A": [{"raw_db_bytes": 1, "scenario_bytes": 1}]}, audit_status="SINGLE_UNIT_APPROVED")
    assert raises(scenarionet_estimate, {"train|A": 1}, {"train|A": [{"raw_db_bytes": 1, "scenario_bytes": 1}]}, audit_status="UNREVIEWED")

    layers = ["train|A", "dev|A", "train|B"]
    rates = h5_rates(
        layers[:2],
        {
            "train|A": [
                {"bytes": 1000, "charged_units": 10, "stride": 2},
                {"bytes": 840, "charged_units": 7, "stride": 4},
            ],
            "dev|A": [{"bytes": 400, "charged_units": 5, "stride": 15}],
        },
        audit_status="SINGLE_UNIT_APPROVED",
    )
    assert rates["train|A"] == Fraction(120, 1)
    assert rates["dev|A"] == Fraction(80, 1)
    assert raises(h5_rates, layers, {
        "train|A": [{"bytes": 1000, "charged_units": 10}],
        "dev|A": [{"bytes": 400, "charged_units": 5}],
        "train|B": [],
    }, audit_status="SINGLE_UNIT_APPROVED")
    estimate = h5_estimate({"train|A": 100, "dev|A": 20}, rates)
    assert estimate["total"] == 12000 + 1600

    multi = component_stress_estimate(
        {"train|A": {"artifact": 2, "anchor": 10, "target": 100}},
        {"train|A": [
            {
                "charges": {"artifact": 1, "anchor": 2, "target": 20},
                "bytes_by_component": {"artifact": 100, "anchor": 40, "target": 1000},
                "published_bytes": 1140,
            },
            {
                "charges": {"artifact": 1, "anchor": 3, "target": 10},
                "bytes_by_component": {"artifact": 120, "anchor": 45, "target": 600},
                "published_bytes": 765,
            },
        ]},
    )
    assert multi["rates"]["train|A"] == {
        "artifact": Fraction(120, 1),
        "anchor": Fraction(20, 1),
        "target": Fraction(60, 1),
    }
    assert multi["total"] == 240 + 200 + 6000
    assert raises(component_stress_estimate,
        {"train|A": {"target": 10}, "train|B": {"target": 5}},
        {"train|A": [{"charges": {"target": 1}, "bytes_by_component": {"target": 2}, "published_bytes": 2}], "train|B": []},
    )
    assert raises(component_stress_estimate,
        {"train|A": {"target": 10}},
        {"train|A": [{"charges": {"target": 1}, "bytes_by_component": {"target": 2}, "published_bytes": 3}]},
    )
    assert raises(component_stress_estimate,
        {"train|A": {"artifact": 1, "target": 10}},
        {"train|A": [{"charges": {"artifact": 1, "target": 0}, "bytes_by_component": {"artifact": 2, "target": 1}, "published_bytes": 3}]},
    )

    candidates = [2, 4, 6, 8]
    models = {
        "W": {2: 120, 4: 90, 6: 95, 8: 80},
        "A": {2: 80, 4: 71, 6: 65, 8: 60},
    }
    assert select_stride(candidates, models, {"W": 100, "A": 70}) == 6
    assert select_stride(candidates, models, {"W": 50, "A": 50}) is None
    assert raises(select_stride, candidates, {"W": {2: 1}, "A": models["A"]}, {"W": 100, "A": 70})
    assert raises(select_stride, [], {"W": {}, "A": {}}, {"W": 100, "A": 70})

    # Disk state affects only run permission and cannot be an input to select_stride.
    assert prewrite_status(published_bytes=20, staged_bytes=4, next_shard_upper_bytes=5, next_shard_bound_kind="SCHEMA_PROOF", bound_evidence_sha256=proof_hash, fixed_limit=100, free_bytes=50, remaining_peak_bytes=10, reserve_bytes=40) == "CONTINUE"
    assert prewrite_status(published_bytes=20, staged_bytes=4, next_shard_upper_bytes=5, next_shard_bound_kind="WRITER_HARD_LIMIT", bound_evidence_sha256=proof_hash, fixed_limit=100, free_bytes=49, remaining_peak_bytes=10, reserve_bytes=40) == "SPACE_PAUSE"
    assert prewrite_status(published_bytes=90, staged_bytes=8, next_shard_upper_bytes=3, next_shard_bound_kind="SCHEMA_PROOF", bound_evidence_sha256=proof_hash, fixed_limit=100, free_bytes=1000, remaining_peak_bytes=1, reserve_bytes=40) == "BUDGET_BREACH_STOP"
    assert raises(prewrite_status, published_bytes=20, staged_bytes=4, next_shard_upper_bytes=5, next_shard_bound_kind="PILOT_OBSERVED_MAX", bound_evidence_sha256=proof_hash, fixed_limit=100, free_bytes=50, remaining_peak_bytes=10, reserve_bytes=40)
    assert prepublish_recording_status(published_bytes=90, staged_recording_bytes=10, fixed_limit=100) == "PUBLISH"
    assert prepublish_recording_status(published_bytes=91, staged_recording_bytes=10, fixed_limit=100) == "BUDGET_BREACH_STOP"

    # Maximum rate is shared across stride observations and exact counts drive candidates.
    r = h5_rates(["train|A"], {"train|A": [
        {"bytes": 1000, "charged_units": 10, "stride": 2},
        {"bytes": 900, "charged_units": 5, "stride": 20},
    ]}, audit_status="SINGLE_UNIT_APPROVED")
    assert r["train|A"] == Fraction(180, 1)
    assert h5_estimate({"train|A": 500}, r)["total"] == 90000

    print("35 synthetic budget-estimator checks passed")


if __name__ == "__main__":
    main()
