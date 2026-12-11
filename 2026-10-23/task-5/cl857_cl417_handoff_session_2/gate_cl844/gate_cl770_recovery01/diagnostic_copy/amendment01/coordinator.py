"""Enforce historical B3 before consuming a native arm's scoring authorization."""

from contextlib import redirect_stderr, redirect_stdout
from dataclasses import asdict, dataclass
from pathlib import Path

from .common import digest, load, object_digest, require, write_once
from .evidence import ARITHMETIC, PURPOSES, check_time, verify_artifacts, verify_stage
from .same_arm import score_and_store, verify_historical_reference

import numpy as np


@dataclass(frozen=True)
class HistoricalAudit:
    path: Path
    sha256: str
    systems: tuple


@dataclass(frozen=True)
class F3Approval:
    candidate: dict
    receipts_sha256: str
    root: Path
    pins: dict
    implementation_sha256: str
    inputs_sha256: str


def approve_identity(root, pin, candidate, implementation_sha256, inputs_sha256):
    """Reopen the actual label-free result before admitting any F3 access."""
    root = Path(root).resolve(strict=True)
    require(isinstance(pin, dict) and set(pin) == {"path", "sha256"}, "identity receipt not bound")
    path = root / pin["path"]
    require(path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(root)
            and digest(path) == pin["sha256"], "identity evidence changed")
    record = load(path)
    require(record.get("schema") == "cl417-arm-receipt-v1" and record.get("stage") == "identity"
            and record.get("candidate") == candidate and record.get("purpose") == PURPOSES["identity"]
            and record.get("previous_sha256") is None and record.get("status") == "pass"
            and record.get("implementation_sha256") == implementation_sha256
            and record.get("inputs_sha256") == inputs_sha256 and record.get("numpy") == np.__version__
            and record.get("arithmetic") == ARITHMETIC, "label-free premise differs")
    files = verify_artifacts(root, record["artifacts"])
    verify_stage("identity", record, files, candidate["expected_windows"])
    return record


def audit_historical(runtime, entries, receipt_path):
    require(tuple(row["system"] for row in entries) == (20261006, 20261007, 20261008),
            "all three registered historical systems are required")
    checked = []
    for row in entries:
        inputs = {"windows": Path(row["windows"]), "actions": Path(row["actions"]),
                  "slice_header": Path(row["slice"]) / "HEADER.json",
                  "features": Path(row["features"]) / "MANIFEST.json"}
        require(set(row["expected_sources"]) == set(inputs), "historical baseline input pins missing")
        require(all(digest(path) == row["expected_sources"][key] for key, path in inputs.items()),
                "historical baseline bytes changed")
        require(load(inputs["slice_header"])["system"] == row["system"], "historical seed identity differs")
        result = verify_historical_reference(runtime, inputs["windows"], inputs["actions"], row["metadata"],
                                            row["features"], row["slice"])
        require(result["status"] == "pass" and result["windows"] > 0, "historical comparison incomplete")
        checked.append(dict(system=row["system"], result=result, expected_sources=row["expected_sources"]))
    path = Path(receipt_path)
    sha = write_once(path, {"stage": "B3", "status": "pass", "systems": checked})
    return HistoricalAudit(path, sha, (20261006, 20261007, 20261008))


def approve_f3(root, pins, candidate, implementation_sha256, inputs_sha256):
    root = Path(root).resolve(strict=True)
    prior = None
    prior_time = None
    references = {}
    for stage in ("identity", "f3"):
        ref = pins[stage]
        path = root / ref["path"]
        require(path.resolve().is_relative_to(root) and not path.is_symlink() and digest(path) == ref["sha256"],
                "F3 evidence changed")
        receipt = load(path)
        require(receipt["candidate"] == candidate and receipt["purpose"] == PURPOSES[stage]
                and receipt["stage"] == stage and receipt["schema"] == "cl417-arm-receipt-v1"
                and receipt["implementation_sha256"] == implementation_sha256
                and receipt["inputs_sha256"] == inputs_sha256, "F3 implementation or identity differs")
        require(receipt["previous_sha256"] == prior and receipt["arithmetic"] == ARITHMETIC
                and receipt["numpy"] == np.__version__, "F3 chain or arithmetic differs")
        stamp = check_time(receipt["created_at"])
        require(prior_time is None or stamp >= prior_time, "F3 stage order differs")
        files = verify_artifacts(root, receipt["artifacts"])
        require(verify_stage(stage, receipt, files, candidate["expected_windows"]) == "pass", "F3 has not passed")
        require(prior_time is None or check_time(load(files["raw_process"])["started_at"]) >= prior_time,
                "F3 actually started before identity acceptance")
        references[stage] = ref["sha256"]
        prior, prior_time = ref["sha256"], stamp
    return F3Approval(candidate, object_digest(references), root, dict(pins), implementation_sha256, inputs_sha256)


def score_after_audit(runtime, identity, registry, authorization_digest, audit, f3, ledger, cache,
                      scorer_dir, truth_factory, out, *, activation=None, **provider):
    """The normal scoring entry checks both gates before claiming access or constructing truth."""
    require(isinstance(audit, HistoricalAudit) and audit.systems == (20261006, 20261007, 20261008)
            and digest(audit.path) == audit.sha256, "historical B3 audit missing or changed")
    raw = load(audit.path)
    require(raw["status"] == "pass" and tuple(r["system"] for r in raw["systems"]) == audit.systems,
            "historical B3 incomplete")
    require(isinstance(f3, F3Approval) and
            {key: f3.candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")} == asdict(identity),
            "same-arm F3 approval missing")
    checked = approve_f3(f3.root, f3.pins, f3.candidate, f3.implementation_sha256, f3.inputs_sha256)
    require(checked.receipts_sha256 == f3.receipts_sha256, "F3 approval was fabricated or changed")
    require(f3.candidate.get("access_registry") == str(registry.root), "native access registry changed")
    require(f3.candidate.get("authorizations", {}).get("scoring") == authorization_digest,
            "scoring purpose was not preauthorised for this candidate")
    if identity.seed == 20261008:
        from .second_pair import verify_activation

        verify_activation(activation, f3.candidate)
    claim = registry.claim(identity, authorization_digest, purpose="scoring")
    return score_and_store(runtime, identity, claim, ledger, cache, scorer_dir, truth_factory, out, **provider)


def run_f3_after_audit(identity, registry, authorization_digest, audit, candidate, gate_callable, output,
                       *, activation=None, evidence_root=None, identity_pin=None,
                       implementation_sha256=None, inputs_sha256=None, prepare_gate=None):
    """Consume F3's separate purpose after historical and, for seed08, trigger admission."""
    require(isinstance(audit, HistoricalAudit) and digest(audit.path) == audit.sha256,
            "historical B3 audit missing or changed")
    require({key: candidate[key] for key in ("arm", "seed", "native_run_id", "checkpoint_sha256")} == asdict(identity)
            and candidate.get("access_registry") == str(registry.root), "F3 candidate or access registry differs")
    require(evidence_root is not None and identity_pin is not None, "label-free identity premise missing")
    require(candidate.get("authorizations", {}).get("minimum_usability_gate") == authorization_digest,
            "F3 purpose was not preauthorised for this candidate")
    approve_identity(evidence_root, identity_pin, candidate, implementation_sha256, inputs_sha256)
    if identity.seed == 20261008:
        from .second_pair import verify_activation

        verify_activation(activation, candidate)
    from .private_io import private_streams
    with private_streams(Path(output).parent / "native_streams"):
        try:
            # A1 is inside the jointly admitted operation and finishes before A2 consumption.
            registry.require_unused(identity, "minimum_usability_gate")
            prepared = prepare_gate() if prepare_gate is not None else None
            claim = registry.claim(identity, authorization_digest, purpose="minimum_usability_gate")
            write_once(claim.path / "f3_started.json", {"state": "spent", "output": str(Path(output).resolve())})
            result = gate_callable(prepared) if prepare_gate is not None else gate_callable()
            write_once(output, result)
            write_once(claim.path / "f3_completed.json", {"result_sha256": digest(output)})
        except Exception:
            import traceback
            traceback.print_exc()
            raise ValueError("private F3 stage failed; evidence preserved") from None
    return result
