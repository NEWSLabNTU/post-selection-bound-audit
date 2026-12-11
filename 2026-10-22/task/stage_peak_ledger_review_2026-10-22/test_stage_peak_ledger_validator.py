import unittest
from stage_peak_ledger_validator import REQUIRED_COMPONENTS, validate_and_compute

E = [{"locator": "synthetic", "sha256": "0" * 64}]

def components():
    return [{"id": c, "class": c, "accounting_key": c, "upper_bound_bytes": i + 1,
             "accounting_scope": "nonwriter_future", "future_action": "create", "evidence": E}
            for i, c in enumerate(sorted(REQUIRED_COMPONENTS))]

def doc(rows, stages=None, required=None):
    stages = stages or [{"id": "a", "active_components": []}]
    return {"schema": "nonwriter-stage-peak-ledger-v1", "components": rows,
            "required_stages": required or [s["id"] for s in stages], "stages": stages}

class LedgerTests(unittest.TestCase):
    def test_peak_and_current_df_and_writer_exclusion(self):
        rows = components()
        rows[0].update(upper_bound_bytes=999, accounting_scope="current_df", future_action="retain",
                       observed_at="2026-10-22T00:00:00Z", filesystem="/mnt/disk1")
        rows[1].update(upper_bound_bytes=888, accounting_scope="writer_budget")
        result = validate_and_compute(doc(rows, [{"id":"a","active_components":[r["id"] for r in rows]}]))
        self.assertEqual(result["nonwriter_remaining_peak_bytes"], sum(r["upper_bound_bytes"] for r in rows[2:]))

    def test_missing_class_fails(self):
        with self.assertRaisesRegex(ValueError, "missing required"):
            validate_and_compute(doc(components()[:-1]))

    def test_negative_bool_and_unknown_fail(self):
        for value in (-1, True, "UNKNOWN"):
            rows = components(); rows[0]["upper_bound_bytes"] = value
            with self.assertRaisesRegex(ValueError, "exact non-negative"):
                validate_and_compute(doc(rows))

    def test_stage_coverage_and_duplicate_active_fail(self):
        rows = components()
        with self.assertRaisesRegex(ValueError, "exactly cover"):
            validate_and_compute(doc(rows, [{"id":"a","active_components":[]}], ["a","b"]))
        with self.assertRaisesRegex(ValueError, "duplicate active"):
            validate_and_compute(doc(rows, [{"id":"a","active_components":[rows[0]["id"]] * 2}]))

    def test_duplicate_accounting_and_unbound_evidence_fail(self):
        rows = components(); rows[1]["accounting_key"] = rows[0]["accounting_key"]
        with self.assertRaisesRegex(ValueError, "duplicate accounting_key"):
            validate_and_compute(doc(rows))
        rows = components(); rows[0]["evidence"] = ["unbound"]
        with self.assertRaisesRegex(ValueError, "bind locator"):
            validate_and_compute(doc(rows))

    def test_current_df_rebuild_requires_future_component(self):
        rows = components(); rows[0].update(accounting_scope="current_df", future_action="rebuild",
            observed_at="now", filesystem="/mnt/disk1")
        with self.assertRaisesRegex(ValueError, "separate nonwriter_future"):
            validate_and_compute(doc(rows))

if __name__ == "__main__": unittest.main()
