"""D adapter for unchanged C v1.7 registry and v1.2 budget implementation.

No df override, fake budget PASS, production socket, or C source mutation.
Historical snapshot paths remain unchanged and may reject on this host.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sqlite3
import sys
import time
from pathlib import Path

from frozen_sample_expectations import file_sha256
from run_continuation import canonical_hash


C_HASHES = {
    "thin_batch_control.py": "283826a676d8227379df2ed4c5d1d5916484def6cedd72914aa9135cdce2e318",
    "main_controller_held_exception.py": "c3d503b49f34e57f286cbcef574e6ed7b3e155d7641cffc52faaedfacd6b0a49",
    "reservation_semantics_v1.py": "7c6935403f60cc34eec04b7536b8b7b90cb5a7f7b0ff918a6945e56d29c12cfe",
}
LEDGER_SHA = "81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f"


class C17Services:
    def __init__(self, *, c_code: Path, budget_code: Path, plan_sha256: str, completed_batch_id: str):
        self.plan_sha256, self.completed = plan_sha256, completed_batch_id
        self.calls = []
        self.registry = self.budget = None
        for name, expected in C_HASHES.items():
            if file_sha256(c_code / name) != expected:
                raise ValueError("C v1.7 code hash mismatch: " + name)
        if file_sha256(budget_code / "cross_stage_ledger.py") != LEDGER_SHA:
            raise ValueError("C budget code hash mismatch")
        sys.path.insert(0, str(c_code))
        import thin_batch_control
        import main_controller_held_exception
        import reservation_semantics_v1
        for module in (thin_batch_control, main_controller_held_exception, reservation_semantics_v1):
            if Path(module.__file__).resolve().parent != c_code.resolve():
                raise ValueError("unexpected imported C module path")
        sys.path.insert(0, str(budget_code))
        import cross_stage_ledger
        if Path(cross_stage_ledger.__file__).resolve().parent != budget_code.resolve():
            raise ValueError("unexpected imported budget module path")
        self.c, self.bridge, self.semantics, self.ledger = (
            thin_batch_control, main_controller_held_exception, reservation_semantics_v1, cross_stage_ledger)

    def verify_isolation(self, plan):
        self.calls.append("verify_isolation")
        self.plan = plan
        self.root = Path(plan["isolation_root"]).resolve(strict=True)
        for name in ("budget_database", "batch_database", "output_root", "endpoint", "work_directory"):
            if self.root not in Path(plan[name]).resolve().parents:
                raise ValueError("isolation path mismatch")
        self.boundary = {name: str(Path(plan[name]).resolve()) for name in
                         ("budget_database", "batch_database", "output_root", "endpoint", "work_directory")}
        production_root = Path('/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1')
        if any(production_root == Path(value) or production_root in Path(value).parents
               for value in self.boundary.values()):
            raise ValueError('test objects overlap production scheduler directory')
        self.boundary['endpoint_bound'] = False
        self.boundary['transport'] = 'direct unchanged C method calls; no RPC listener'
        for row in plan["batches"]:
            if self.root not in Path(row["output_root"]).resolve().parents:
                raise ValueError("batch output escapes isolation")
        held = None
        if plan["budget_fixture_kind"] == "HISTORICAL_COPY":
            hb = plan["held_binding"]
            held = self.bridge.ExactHeldExceptionValidator.approved_d_v0_12(
                database=Path(plan["budget_database"]), binding_path=Path(hb["binding_path"]),
                checker_module_path=Path(hb["checker_path"]),
            )
        self.registry = self.c.BatchRegistry(Path(plan["batch_database"]), self.root, held_exception=held)
        # The synthetic test owns only this fresh batch registry. It registers
        # its explicit fixtures; this is not restoration of production state.
        for row in plan["batches"]:
            self.registry.register(binding=self.binding(row))
        previous = next(row for row in plan["batches"] if row["batch_id"] == self.completed)
        self.registry.db.execute("UPDATE batches SET state='RUNNING' WHERE batch_id=?", (self.completed,))
        self.registry.commit(
            batch_id=self.completed, artifact_manifest_sha256=previous["scene_manifest"]["sha256"],
            committed_bytes={"scenes": previous["synthetic_committed_bytes"], "autobot_h5": 0, "wayformer_h5": 0},
            in_flight_bytes=0, remaining_list_sha256=plan["remaining_list_sha256"],
            estimate_config_sha256=plan["estimate_config_sha256"],
        )
        if plan["budget_fixture_kind"] == "SYNTHETIC":
            budgets = {name: self.ledger.Budget(name, cap, 4294967296) for name, cap in
                       {"scenes": 900000000000, "autobot_h5": 1100000000000, "wayformer_h5": 2250000000000}.items()}
            legacy = ()
            if plan["synthetic_stage_exhausted"]:
                legacy = ({"artifact_id": "synthetic-budget-load", "task_id": "synthetic-budget-load",
                           "stage": "scenes", "component": "SYNTHETIC_NO_FILE",
                           "path": str(self.root / "synthetic-cost-only"),
                           "actual_allocated_bytes": 900000000000, "sha256": None,
                           "verify_existing_at_start": False},)
            config = self.ledger.LedgerConfig(
                self.root, Path(plan["budget_database"]), 4000000000000, budgets, legacy,
                {"kind": "tcp", "host": "127.0.0.1", "port": 0}, 4096, 65536,
            )
            self.budget = self.ledger.LedgerScheduler(config)
        else:
            # Preserve the complete historical config identity. Only the live
            # connection destination and unused endpoint point at the new copy.
            # Both fields are excluded from C's config identity by its code.
            connection = sqlite3.connect(Path(plan['budget_database']).as_uri() + '?mode=ro', uri=True)
            raw = json.loads(connection.execute("SELECT value FROM metadata WHERE key='config_json'").fetchone()[0])
            connection.close()
            if raw['project_root'] != '/mnt/disk1/thsxw/unitraj_av2_v1':
                raise ValueError('unexpected historical project root')
            if raw['reserve_free_bytes'] != 4000000000000:
                raise ValueError('historical disk floor mismatch')
            config = self.ledger.LedgerConfig(
                Path(raw['project_root']), Path(plan['budget_database']), raw['reserve_free_bytes'],
                {name: self.ledger.Budget(name, values['cap_bytes'], values['fixed_overhead_bytes'])
                 for name, values in raw['budgets'].items()}, tuple(raw['legacy_committed']),
                {'kind': 'unix', 'path': plan['endpoint']}, 4096, 65536,
            )
            self.budget = self.ledger.LedgerScheduler(config)
        self.boundary['opened_budget_database'] = self.budget.db.execute('PRAGMA database_list').fetchall()[0][2]
        if Path(self.boundary['opened_budget_database']).resolve() != Path(plan['budget_database']).resolve():
            raise ValueError('actual SQLite destination differs from isolated copy')
        self.boundary['historical_config_identity_unchanged'] = plan['budget_fixture_kind'] == 'HISTORICAL_COPY'

    def binding(self, row):
        return {
            "binding_contract_version": self.c.BINDING_CONTRACT_VERSION,
            "batch_id": row["batch_id"], "ordinal": row["ordinal"], "stage": "scenes",
            "output_root": row["output_root"], "requested_workers": 1,
            "plan_sha256": self.plan_sha256, "list_sha256": row["identities"]["sha256"],
            "conversion_config_sha256": self.plan["conversion_config_sha256"],
            "read_config_sha256": row["read_config_sha256"],
            "code_version_sha256": self.plan["c_code_bundle_sha256"],
            "sample_plan_sha256": row["sample"]["sha256"],
            "estimate_config_sha256": self.plan["estimate_config_sha256"],
            "target_checker_sha256": self.plan["checker"]["sha256"],
        }

    def record_gate(self, *, previous, result, checker_sha256, plan_sha256):
        self.calls.append("record_gate")
        if plan_sha256 != self.plan_sha256:
            raise ValueError("plan binding changed")
        row = self.registry.row(previous["batch_id"])
        table = result["identity_count_table"]
        expected = [[*r["identity"], r["expected"]] for r in table if r["expected"]]
        observed = [[*r["identity"], r["actual"]] for r in table if r["actual"]]
        preprocess = {
            "schema": self.c.PREPROCESS_CONTRACT_VERSION, "status": result["status"],
            "timed_out": False, "exit_code": 0, "checker_sha256": checker_sha256,
            "sample_manifest_sha256": result["sample_sha256"],
            "expected_target_ids_sha256": canonical_hash(expected),
            "observed_target_ids_sha256": canonical_hash(observed),
            "expected_target_count": result["targets_expected"], "actual_target_count": result["targets_actual"],
            "mismatch_count": sum(r["expected"] != r["actual"] for r in table),
            **{name: result[name] for name in ("missing_count", "unexpected_count", "duplicate_identity_count", "unmapped_count")},
            "sample_anchor_count": result["scene_sdc_mappings_expected"],
            "expected_ego_training_targets": result["expected_ego_training_targets"],
            "actual_ego_training_targets_present": result["expected_ego_training_targets_present"],
            "scene_sdc_check": {"status": result["scene_sdc_status"],
                                "expected_count": result["scene_sdc_mappings_expected"],
                                "passed_count": result["scene_sdc_mappings_passed"]},
        }
        self.last_checker_result = result
        return self.registry.evaluate_gate(batch_id=previous["batch_id"], evidence={
            "batch_id": previous["batch_id"], "gate_version": self.c.GATE_VERSION,
            **{name: row[name] for name in ("artifact_manifest_sha256", "commit_record_version",
               "commit_record_sha256", "remaining_list_sha256", "estimate_config_sha256")},
            "committed_bytes": json.loads(row["committed_bytes_json"]), "in_flight_bytes": 0,
            "cheap_identity_check": result["cheap_identity_check"],
            "preprocess_target_check": preprocess, "decision": result["status"],
        })

    def reservation_for_logical_limit(self, **kwargs):
        self.calls.append("shared_reservation_sizing")
        return self.semantics.reservation_for_logical_limit(**kwargs)

    def check_stage_budget(self, *, nxt, sizing):
        self.calls.append("check_stage_budget")
        return self.budget._check_project_gate("scenes", sizing.reservation_bytes)

    def admit(self, *, previous, nxt, gate_receipt, sizing, plan_sha256):
        self.calls.append("admit")
        connection = sqlite3.connect(f"file:{Path(self.plan['budget_database']).as_posix()}?mode=ro", uri=True)
        connection.row_factory = sqlite3.Row
        reservations = [dict(row) for row in connection.execute("SELECT * FROM reservations ORDER BY rowid")]
        artifacts = [dict(row) for row in connection.execute("SELECT * FROM artifacts ORDER BY rowid")]
        connection.close()
        unsettled = [r for r in reservations if r["state"] in ("ACTIVE", "HELD")]
        live = {
            "evidence_version": "task-c-live-space-evidence-v1", "observed_unix_seconds": time.time(),
            "df_free_bytes": shutil.disk_usage(self.root).free,
            "ledger_committed_bytes": sum(r["actual_allocated_bytes"] for r in artifacts),
            "ledger_in_flight_bytes": sum(max(r["reserved_bytes"]-r["actual_written_bytes"], 0) for r in unsettled),
            "ledger_summary_sha256": canonical_hash({"reservations": reservations, "artifacts": artifacts}),
            "next_logical_limit_bytes": sizing.logical_limit_bytes,
            "next_reservation_bytes": sizing.reservation_bytes,
            "reservation_sizing_version": sizing.version,
            "allocation_quantum_bytes": sizing.allocation_quantum_bytes,
            "artifact_margin_bytes": sizing.artifact_margin_bytes,
            "reserve_free_bytes": 4000000000000,
        }
        self.live_space = live
        return self.registry.admit_next(previous_batch_id=previous["batch_id"], next_batch_id=nxt["batch_id"],
                                        pass_receipt_sha256=gate_receipt["pass_receipt_sha256"], live_space_evidence=live)

    def reserve(self, **kwargs):
        self.calls.append("reserve")
        output = Path(kwargs['output_root']).resolve()
        if self.root not in output.parents or output.exists():
            raise ValueError('reserve requires an absent output in this isolation case')
        self.reserve_receipt = self.budget.reserve(**kwargs)
        self.reservation_row = dict(self.budget.db.execute(
            'SELECT * FROM reservations WHERE token=?', (self.reserve_receipt['token'],)).fetchone())
        return self.reserve_receipt

    def close(self):
        if self.registry is not None:
            self.registry.close()
        if self.budget is not None:
            self.budget.close()
