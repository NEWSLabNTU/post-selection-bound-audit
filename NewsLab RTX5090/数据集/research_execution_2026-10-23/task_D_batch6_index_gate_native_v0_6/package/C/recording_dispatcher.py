"""Serial recording dispatcher. All budget mutation is through existing RPC.

No batch-level reserve is accepted: one reserve/commit per recording and one
for the final index. D owns batch admission, approvals and all outer receipts.
"""
from __future__ import annotations

import argparse
import json
import os
import pickle
import sys
from pathlib import Path

import production_entry as converter
from anchor_81_adapter import load_anchor_rows
from cross_stage_ledger import LedgerConfig
from ledger_client import LedgerClient, LedgerClientError
from native_h5_ledger_adapter import LedgerBackedWriterSession, tree_allocated_bytes
from reservation_semantics_v1 import reservation_for_logical_limit
from index_payloads import read_recording_inputs, aggregate_index_payloads, index_reservation
from index_publisher import check_index_policy, write_reserved_index, index_validation_record
from recording_lifecycle import run_recording
from readonly_maps import validate as validate_maps
from runtime_contract import tree_snapshot, require_linux
from batch6_external_approval import select_fixed_branch, authorize_fixed_conversion


class DispatchRejected(RuntimeError):
    pass


class DispatchFailed(RuntimeError):
    def __init__(self, report):
        super().__init__(report["error"])
        self.report = report


def read_bound(spec):
    path = Path(spec["path"])
    if path.is_symlink() or not path.is_file():
        raise DispatchRejected(f"missing or symlink bound file: {path}")
    if converter.sha256_file(path) != spec["sha256"]:
        raise DispatchRejected(f"file hash mismatch: {path}")
    return path.resolve()


def under(root, path):
    raw = Path(path).absolute()
    if any(p.is_symlink() for p in (raw, *raw.parents)):
        raise DispatchRejected(f"symlink path: {raw}")
    resolved = raw.resolve()
    if root.resolve() not in resolved.parents:
        raise DispatchRejected(f"path outside root: {resolved}")
    return resolved


def identity(row):
    return str(row["recording_id"]), int(row["actual_anchor_timestamp_us"])


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def process_identity():
    path = Path(f"/proc/{os.getpid()}/stat")
    ticks = None
    if path.is_file():
        raw = path.read_text()
        ticks = int(raw[raw.rfind(")") + 2:].split()[19])
    return {"pid": os.getpid(), "start_ticks": ticks,
            "start_ticks_source": "/proc/self/stat field 22" if ticks is not None else "UNAVAILABLE_ON_THIS_HOST",
            "converter_execution": "SERIAL_SYNCHRONOUS_CHILD_PER_RECORDING"}


class BoundedRPC:
    """One explicit extension on typed EXTENSION_REQUIRED, within bound ceiling.

    Never retries transport errors or reserve/commit. No reservation amount is
    reused as logical bytes and no additional allocation margin is stacked.
    """
    def __init__(self, client, reservation, ceiling_bytes):
        self.client = client
        self.token = reservation["token"]
        self.reserved = int(reservation["reserved_bytes"])
        self.ceiling = ceiling_bytes
        self.extensions = []

    def authorize_write(self, **payload):
        if payload["token"] != self.token:
            raise DispatchRejected("token differs from current recording")
        try:
            return self.client.authorize_write(**payload)
        except LedgerClientError as exc:
            if exc.code != "EXTENSION_REQUIRED":
                raise
            required = int(payload["actual_written_bytes"]) + int(payload["next_write_bytes"])
            if required > self.ceiling or required <= self.reserved:
                raise DispatchRejected("write would exceed bound reservation ceiling") from exc
            extension = self.client.extend(token=self.token, additional_bytes=required-self.reserved)
            self.extensions.append(extension)
            self.reserved = int(extension["reserved_bytes"])
            return self.client.authorize_write(**payload)

    def commit(self, **payload):
        return self.client.commit(**payload)

    def hold(self, **payload):
        return self.client.hold(**payload)


class RecordingDispatcher:
    def __init__(self, *, held_exception_validator=None):
        self.held_exception_validator = held_exception_validator

    def _quiescent(self, client):
        proof = None
        if self.held_exception_validator is not None:
            proof = self.held_exception_validator.validate(require_baseline=False)
        status = client.status()
        pending = [r for r in status["reservations"] if r["state"] in ("ACTIVE", "HELD")]
        if proof is None:
            if pending:
                raise DispatchRejected("unsettled reservation before recording/index dispatch")
        else:
            if proof.get("status") != "PASS" or len(pending) != 1:
                raise DispatchRejected("exact HELD proof or sole-unsettled condition failed")
            for key in ("token", "task_id", "output_root", "state", "reserved_bytes", "actual_written_bytes"):
                if pending[0][key] != proof[key]:
                    raise DispatchRejected(f"RPC HELD binding differs: {key}")
        return status

    def dispatch(self, *, batch_id, plan_path, plan_sha256, dispatch_spec_path,
                 dispatch_spec_sha256, config_path, endpoint, output_root, admission):
        """Run complete recording sublists, then publish one readable batch index.

        The sidecar binds the plan and configuration; no frozen plan schema is
        changed. All validation occurs before the first RPC reserve.
        """
        plan = json.loads(read_bound({"path": str(plan_path), "sha256": plan_sha256}).read_text(encoding="utf-8"))
        require_linux()
        spec = json.loads(read_bound({"path": str(dispatch_spec_path), "sha256": dispatch_spec_sha256}).read_text(encoding="utf-8"))
        if spec.get("schema") != "task-c-recording-dispatch-v1" or spec.get("batch_id") != batch_id:
            raise DispatchRejected("dispatch sidecar schema/batch mismatch")
        if spec.get("plan_sha256") != plan_sha256 or spec.get("split") not in ("train", "dev"):
            raise DispatchRejected("plan binding/split mismatch")
        if spec.get("execution") != {"workers": 1, "internal_threads": 1, "gpu": False}:
            raise DispatchRejected("serial CPU execution required")
        if spec.get("lifecycle") != "separate-runtime-preexit-held-postexit-close-v1":
            raise DispatchRejected("v1.10 separate-runtime lifecycle binding required")
        mode = spec.get("mode")
        external_proof = None
        if select_fixed_branch(spec, plan):
            authority = {**spec, "plan": {"path": str(Path(plan_path).resolve()), "sha256": plan_sha256},
                "endpoint": dict(endpoint), "admission": admission}
            # No different plan or authority projection: these are the actual API arguments.
            if "plan" in spec and spec["plan"] != authority["plan"]:
                raise DispatchRejected("sidecar plan differs from actual final D plan argument")
            authority["held_exception"] = spec.get("held_exception", plan.get("held_exception", {}))
            external_proof = authorize_fixed_conversion(authority, plan)
        map_policy = spec.get("readonly_maps")
        if not isinstance(map_policy, dict):
            raise DispatchRejected("explicit readonly_maps binding required")
        validate_maps(map_policy, spec["map_root"], full_hash=True)  # before any RPC reserve
        font_policy=spec.get("sync_font_discovery")
        if font_policy is not None:
            from sync_font_discovery import validate_policy
            validate_policy(font_policy)  # readonly exact source/binary check before any reserve.
        if mode == "PRODUCTION":
            if font_policy is None:
                raise DispatchRejected("production SDK requires explicit verified font helper policy")
            if external_proof is None and (plan.get("authorization", {}).get("production") is not True or plan["authorization"].get("continuation") is not True):
                raise DispatchRejected("production and continuation authorization absent")
        elif mode != "ISOLATION":
            raise DispatchRejected("unknown execution mode")
        if admission.get("state") != "ADMITTED" or admission.get("next_batch_id") != batch_id or admission.get("plan_sha256") != plan_sha256:
            raise DispatchRejected("D admission envelope must bind batch and plan")
        config_path = Path(config_path).resolve()
        if read_bound(spec["ledger_config"]) != config_path:
            raise DispatchRejected("ledger config path mismatch")
        raw = json.loads(config_path.read_text(encoding="utf-8"))
        config = LedgerConfig.load(config_path)  # validates configuration; opens no ledger
        if dict(endpoint) != raw["endpoint"]:
            raise DispatchRejected("explicit endpoint differs from hash-bound config")
        output = under(config.project_root, output_root)
        if output != Path(spec["output_root"]).resolve() or output.exists():
            raise DispatchRejected("output differs from sidecar or already exists; no resume")
        if not output.parent.is_dir() or config.budgets["scenes"].fixed_overhead_bytes < 65536:
            raise DispatchRejected("existing output parent and grouping-directory fixed overhead required")
        if mode == "ISOLATION":
            isolation = Path(spec["isolation_root"]).resolve(strict=True)
            under(isolation, output)
            under(isolation, config.ledger_path)
            if endpoint["kind"] == "unix":
                under(isolation, endpoint["path"])
            elif endpoint.get("host") != "127.0.0.1":
                raise DispatchRejected("isolation TCP must use explicit loopback endpoint")
        required_code = sorted(p.name for p in Path(__file__).parent.glob("*.py"))
        if set(spec["code_sha256"]) != set(required_code):
            raise DispatchRejected("sidecar must bind every delivered code file")
        for name in required_code:
            path = Path(__file__).parent / name
            if converter.sha256_file(path) != spec["code_sha256"][name]:
                raise DispatchRejected(f"dispatcher code hash mismatch: {name}")
            loaded = sys.modules.get(Path(name).stem)
            if loaded is not None and converter.sha256_file(Path(loaded.__file__)) != spec["code_sha256"][name]:
                raise DispatchRejected(f"loaded code differs from package: {name}")
        batch_matches = [b for b in plan["batches"] if b["batch_id"] == batch_id]
        if len(batch_matches) != 1:
            raise DispatchRejected("plan batch missing/duplicated")
        batch = batch_matches[0]
        expected_ids = json.loads(read_bound(batch["identities"]).read_text(encoding="utf-8"))
        batch_rows = load_anchor_rows(read_bound(spec["batch_list"]), spec["batch_list"]["sha256"])
        if [list(identity(r)) for r in batch_rows] != expected_ids:
            raise DispatchRejected("batch list identities/order differ from frozen plan")
        for row in batch_rows:
            if "eligible_vehicle_track_ids_json" not in row:
                raise DispatchRejected("runtime bound rows must retain A target IDs for D's later checker")
        groups = {}
        for row in batch_rows:
            groups.setdefault(str(row["recording_id"]), []).append(row)
        if [x["recording_id"] for x in spec["recordings"]] != list(groups):
            raise DispatchRejected("recording order/completeness differs from batch list")
        prepared = []
        task_ids = set()
        check_index_policy(spec["index"])
        for item in spec["recordings"]:
            if item["initial_logical_bytes"] != item["maximum_logical_bytes"]:
                raise DispatchRejected("v1.9 recording initial/max must remain equal; no new extension path")
            if item["task_id"] in task_ids:
                raise DispatchRejected("duplicate task ID")
            task_ids.add(item["task_id"])
            runtime = item["runtime"]
            if (runtime["initial_logical_bytes"] != runtime["maximum_logical_bytes"]
                or type(runtime["initial_logical_bytes"]) is not int or runtime["initial_logical_bytes"] <= 0
                or runtime["task_id"] in task_ids):
                raise DispatchRejected("runtime needs unique task and positive integer initial=max")
            task_ids.add(runtime["task_id"])
            runtime_size = reservation_for_logical_limit(logical_limit_bytes=runtime["initial_logical_bytes"],
                allocation_quantum_bytes=config.allocation_quantum_bytes,
                artifact_margin_bytes=config.per_artifact_allocation_margin_bytes)
            initial = reservation_for_logical_limit(logical_limit_bytes=item["initial_logical_bytes"],
                allocation_quantum_bytes=config.allocation_quantum_bytes, artifact_margin_bytes=config.per_artifact_allocation_margin_bytes)
            ceiling = reservation_for_logical_limit(logical_limit_bytes=item["maximum_logical_bytes"],
                allocation_quantum_bytes=config.allocation_quantum_bytes, artifact_margin_bytes=config.per_artifact_allocation_margin_bytes)
            if ceiling.reservation_bytes < initial.reservation_bytes:
                raise DispatchRejected("initial amount exceeds maximum")
            if "recording_id" in item:
                path = read_bound(item["list"])
                rows = load_anchor_rows(path, item["list"]["sha256"])
                if rows != groups[item["recording_id"]]:
                    raise DispatchRejected("recording sublist is incomplete, altered or reordered")
                prepared.append((item, path, initial, ceiling, runtime_size))
        if spec["index"]["task_id"] in task_ids:
            raise DispatchRejected("duplicate index task ID")
        dbroot, map_root = Path(spec["dbroot"]).resolve(strict=True), Path(spec["map_root"]).resolve(strict=True)
        # Real paths are provided by D. Never enumerate or choose dataset membership.
        client = LedgerClient(endpoint)
        completed = []
        current = None
        index_session = None
        saved_env = dict(os.environ)
        try:
            for position, (item, path, initial, ceiling, runtime_size) in enumerate(prepared):
                self._quiescent(client)
                root = output / "recordings" / f"{position:06d}"
                runtime_root = output / "runtimes" / f"{position:06d}"
                current = {"task_id": item["task_id"], "output_root": str(root), "phase": "RESERVING"}
                reservation = client.reserve(task_id=item["task_id"], stage="scenes", component=item["component"],
                                             output_root=str(root), bytes_requested=initial.reservation_bytes)
                reservation = {**reservation, "output_root": str(root)}
                current.update(reservation=reservation, phase="RESERVING_RUNTIME")
                runtime = client.reserve(task_id=item["runtime"]["task_id"], stage="scenes",
                    component=item["runtime"]["component"], output_root=str(runtime_root),
                    bytes_requested=runtime_size.reservation_bytes)
                runtime = {**runtime, "output_root": str(runtime_root)}
                current["runtime_reservation"] = runtime
                # Three batch grouping directories only, explicitly charged to
                # existing fixed overhead. Per-rec roots are measured in tokens.
                if config.budgets["scenes"].fixed_overhead_bytes < 65536:
                    raise DispatchRejected("fixed-overhead allowance for grouping directories missing")
                if position == 0:
                    output.mkdir(exist_ok=False)
                    (output / "recordings").mkdir()
                    (output / "runtimes").mkdir()
                result = run_recording(client=client, publish=reservation, runtime=runtime, item=item,
                    config_path=config_path, config=config, code_sha256=spec["code_sha256"],
                    dbroot=dbroot, map_root=map_root, context={"batch_id": batch_id,
                    "recording_id": item["recording_id"], "plan_sha256": plan_sha256,
                    "dispatch_spec_sha256": dispatch_spec_sha256}, current=current,sync_font_discovery=font_policy,
                    readonly_maps=map_policy)
                completed.append(result)
                current = None
            self._quiescent(client)
            index_root = output / "index"
            item = spec["index"]
            # Assemble all five actual byte strings before reserving the index.
            # Recording commits are already final; exceeding max creates no index HELD.
            outputs = self._aggregate(batch_id, batch_rows, completed, index_root, plan_sha256, dispatch_spec_sha256)
            index_sizing = index_reservation(outputs, maximum_reservation_bytes=check_index_policy(item),
                allocation_quantum=config.allocation_quantum_bytes,
                artifact_margin=config.per_artifact_allocation_margin_bytes)
            self._quiescent(client)  # fresh check after potentially long read/assembly
            current = {"task_id": item["task_id"], "output_root": str(index_root), "phase": "RESERVING_INDEX"}
            reservation = client.reserve(task_id=item["task_id"], stage="scenes", component=item["component"],
                                         output_root=str(index_root), bytes_requested=index_sizing["required_reservation_bytes"])
            current.update(reservation=reservation, phase="AGGREGATING_INDEX")
            index_commit = write_reserved_index(client, reservation, index_root, outputs, index_sizing, config)
            current = None
            validated = index_validation_record(batch_id=batch_id, root=index_root, payloads=outputs,
                commit=index_commit, plan_sha256=plan_sha256, spec_sha256=dispatch_spec_sha256, forbidden_roots=[])
            result = {"status": "COMMITTED", "batch_id": batch_id, "plan_sha256": plan_sha256,
                    "dispatch_spec_sha256": dispatch_spec_sha256, "scene_root": str(index_root),
                    "recordings": completed, "index_commit": index_commit,
                    "committed_bytes": sum(c["commit"]["committed_bytes"] + c["runtime_close"]["committed_residual_bytes"] for c in completed) + index_commit["committed_bytes"],
                    "runtime_committed_bytes": sum(c["runtime_close"]["committed_residual_bytes"] for c in completed),
                    "publication_post_children_validation": self._verify_committed_publications(completed),
                    "products": {name: {"path": str(index_root / name), "sha256": converter.sha256_file(index_root / name)} for name in outputs},
                    "index_sizing": index_sizing, "index_validation_record": validated,
                    "process": process_identity(), "retry_count": 0}
            if external_proof is not None:
                result["external_approval_proof"] = external_proof
            return result
        except BaseException as exc:
            report = {"status": "FAILED_NO_CONTINUATION", "error": f"{type(exc).__name__}: {exc}",
                      "batch_id": batch_id, "plan_sha256": plan_sha256, "completed_recordings": completed,
                      "current": current, "process": process_identity(), "retry_count": 0,
                      "hold": getattr(exc, "ledger_hold", None), "hold_error": getattr(exc, "ledger_hold_error", None)}
            if index_session is not None and current is not None:
                try:
                    report["hold"] = index_session.hold(report["error"][:1000])
                except Exception as hold_exc:
                    report["hold_error"] = str(hold_exc)
            try:
                report["ledger_status_after_failure"] = client.status()
                # A converter preflight error can occur after reserve but before
                # its session try-block. Close no reservation here: retain it as
                # HELD only if a fresh RPC proves it is still ACTIVE. Never retry
                # an uncertain hold, and never overwrite a successful commit.
                token = (current or {}).get("reservation", {}).get("token")
                if token and report["hold"] is None and report["hold_error"] is None and "child_pid" not in (current or {}):
                    rows = [r for r in report["ledger_status_after_failure"]["reservations"] if r["token"] == token]
                    if len(rows) == 1 and rows[0]["state"] == "ACTIVE":
                        try:
                            report["hold"] = client.hold(token=token,
                                actual_written_bytes=tree_allocated_bytes(Path(current["output_root"])),
                                reason=report["error"][:1000])
                        except Exception as hold_exc:
                            report["hold_error"] = str(hold_exc)
            except Exception as status_exc:
                report["ledger_status_uncertain"] = str(status_exc)
            raise DispatchFailed(report) from exc
        finally:
            os.environ.clear()
            os.environ.update(saved_env)

    @staticmethod
    def _verify_committed_publications(completed):
        for record in completed:
            if tree_snapshot(Path(record["output_root"])) != record["publish_commit_snapshot"]:
                raise DispatchRejected("previous committed publication changed after later child exit")
        return {"status": "PASS", "recordings": len(completed), "entry_differences": 0,
                "scope": "parent before return; D independently snapshots after dispatcher exit"}

    @staticmethod
    def _aggregate(batch_id, batch_rows, completed, index_root, plan_sha256, spec_sha256):
        return aggregate_index_payloads(batch_id, batch_rows, read_recording_inputs(completed),
                                        index_root, plan_sha256, spec_sha256)
