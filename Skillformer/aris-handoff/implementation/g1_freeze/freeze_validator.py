"""Fail-closed G1 readiness check over the registered protocol state.

The validator reads the contract, the preregistration and the execution policy
and reports whether every registered item is FROZEN with a value, a basis and
verifiable evidence.  It writes nothing, never creates or signs
``freeze_record.json`` and never unlocks B; signing stays with the user.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence


CONTRACT_ID = "SF-OBS-BOUNDARY-20261026-v1"
FROZEN = "FROZEN"
FREEZE_RECORD_ITEM = "test_freeze_record"
FREEZE_RECORD_OPEN = "OPEN_UNTIL_G1"
REGISTERED_SCOPES = ("unresolved", "registered_additions")


class FreezeValidationError(ValueError):
    """Raised when the validator cannot read its inputs at all."""


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _load_json(path: Path, name: str) -> Mapping[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise FreezeValidationError(f"{name} unreadable: {type(exc).__name__}") from exc
    if not isinstance(payload, Mapping):
        raise FreezeValidationError(f"{name} must be a JSON object")
    return payload


def _check_evidence(name: str, evidence: Any, base: Path) -> list[str]:
    if not isinstance(evidence, list):
        return [f"{name}: evidence must be a list of {{path, sha256}}"]
    blockers = []
    for index, item in enumerate(evidence):
        if not isinstance(item, Mapping) or not isinstance(item.get("path"), str) or not isinstance(item.get("sha256"), str):
            blockers.append(f"{name}: evidence[{index}] needs path and sha256")
            continue
        path = (base / item["path"]).resolve()
        if not path.is_file():
            blockers.append(f"{name}: evidence file missing: {item['path']}")
        elif _sha256(path) != item["sha256"]:
            blockers.append(f"{name}: evidence hash mismatch: {item['path']}")
    return blockers


def _check_entry(name: str, entry: Any, base: Path) -> list[str]:
    if not isinstance(entry, Mapping):
        return [f"{name}: not a registered object"]
    if entry.get("status") != FROZEN:
        return [f"{name}: status {entry.get('status')!r} is not FROZEN"]
    blockers = []
    if entry.get("value") in (None, {}, [], ""):
        blockers.append(f"{name}: FROZEN without a value")
    if not isinstance(entry.get("basis"), str) or not entry["basis"].strip():
        blockers.append(f"{name}: FROZEN without a basis")
    evidence = entry.get("evidence")
    if not isinstance(evidence, list) or not evidence:
        # FROZEN means "with evidence hashes"; a status flag alone is not verifiable.
        blockers.append(f"{name}: FROZEN without evidence")
    else:
        blockers.extend(_check_evidence(name, evidence, base))
    return blockers


def validate_g1_freeze(
    *,
    contract_path: Path,
    expected_contract_sha256: str,
    preregistration_path: Path,
    execution_policy_path: Path,
    b_target_paths: Sequence[Path] = (),
) -> dict[str, Any]:
    """Return a G1 readiness report; ``G1_READY_FOR_USER_SIGNATURE`` only without blockers."""
    contract_path = Path(contract_path)
    preregistration_path = Path(preregistration_path)
    execution_policy_path = Path(execution_policy_path)
    blockers: list[str] = []

    contract_sha = _sha256(contract_path) if contract_path.is_file() else None
    if contract_sha is None:
        blockers.append("contract file missing")
    elif contract_sha != expected_contract_sha256:
        blockers.append("contract hash differs from the sealed core contract")

    preregistration = _load_json(preregistration_path, "preregistration")
    policy = _load_json(execution_policy_path, "execution policy")
    base = preregistration_path.parent

    if preregistration.get("contract_id") != CONTRACT_ID:
        blockers.append("preregistration belongs to another contract")
    frozen, not_frozen = [], []
    for scope in REGISTERED_SCOPES:
        entries = preregistration.get(scope)
        if not isinstance(entries, Mapping):
            blockers.append(f"preregistration has no {scope} mapping")
            continue
        for name in sorted(entries):
            if scope == "unresolved" and name == FREEZE_RECORD_ITEM:
                continue
            item_blockers = _check_entry(f"{scope}.{name}", entries[name], base)
            (not_frozen if item_blockers else frozen).append(f"{scope}.{name}")
            blockers.extend(item_blockers)

    freeze_entry = (preregistration.get("unresolved") or {}).get(FREEZE_RECORD_ITEM)
    freeze_path = None
    if not isinstance(freeze_entry, Mapping) or freeze_entry.get("status") != FREEZE_RECORD_OPEN:
        blockers.append(f"{FREEZE_RECORD_ITEM} must still be {FREEZE_RECORD_OPEN} before validation")
    else:
        relative = (freeze_entry.get("decision") or {}).get("path")
        if not isinstance(relative, str) or not relative:
            blockers.append(f"{FREEZE_RECORD_ITEM} has no planned path")
        else:
            freeze_path = (base / relative).resolve()
            if freeze_path.exists():
                blockers.append("a freeze record already exists; this validator never overwrites or certifies one")

    p0 = policy.get("P0") if isinstance(policy.get("P0"), Mapping) else {}
    if policy.get("formal_test_unlock") is not False:
        blockers.append("formal_test_unlock must be false until the user signs the freeze record")
    if p0.get("formal_B_access_authorized") is not False:
        blockers.append("formal_B_access_authorized must be false until the user signs the freeze record")
    b_targets = []
    if not b_target_paths:
        blockers.append("no B target location was checked; name every planned local Y_B path")
    for path in b_target_paths:
        exists = Path(path).exists()
        b_targets.append({"path": str(path), "exists": exists})
        if exists:
            blockers.append(f"B targets present before freeze (two-phase rule H1): {path}")

    return {
        "schema": "skillformer_g1_freeze_validation_v1",
        "contract_id": CONTRACT_ID,
        "status": "G1_READY_FOR_USER_SIGNATURE" if not blockers else "G1_NOT_READY",
        "blockers": blockers,
        "frozen_items": frozen,
        "not_frozen_items": not_frozen,
        "inputs": {
            "contract_sha256": contract_sha,
            "preregistration_sha256": _sha256(preregistration_path),
            "execution_policy_sha256": _sha256(execution_policy_path),
            "planned_freeze_record": str(freeze_path) if freeze_path else None,
        },
        "b_targets_checked": b_targets,
        "limitations": [
            "only local paths are checked; Y_B locations on the laboratory server must be attested by the separately approved server procedure",
            "run specifications are not compared with frozen values",
        ],
        "writes_files": False,
        "signs_or_unlocks": False,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path, required=True)
    parser.add_argument("--contract-seal", type=Path, required=True, help="CONTRACT_SEAL.json holding the core contract hash")
    parser.add_argument("--contract-seal-entry", default="idea-stage/docs/research_contract.md")
    parser.add_argument("--preregistration", type=Path, required=True)
    parser.add_argument("--execution-policy", type=Path, required=True)
    parser.add_argument("--b-target", type=Path, action="append", required=True, help="planned local Y_B path; repeat for each")
    args = parser.parse_args(argv)
    try:
        seal = _load_json(args.contract_seal, "contract seal")
        matches = [item.get("sha256") for item in seal.get("files", []) if item.get("path") == args.contract_seal_entry]
        if len(matches) != 1:
            raise FreezeValidationError("contract seal has no unique entry for the contract")
        report = validate_g1_freeze(
            contract_path=args.contract,
            expected_contract_sha256=matches[0],
            preregistration_path=args.preregistration,
            execution_policy_path=args.execution_policy,
            b_target_paths=args.b_target,
        )
    except FreezeValidationError as exc:
        print(json.dumps({"status": "VALIDATOR_ERROR", "error": str(exc)}))
        return 1
    print(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True))
    return 0 if report["status"] == "G1_READY_FOR_USER_SIGNATURE" else 3


if __name__ == "__main__":
    sys.exit(main())
