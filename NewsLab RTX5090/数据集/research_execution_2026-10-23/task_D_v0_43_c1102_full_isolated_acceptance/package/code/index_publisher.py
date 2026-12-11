"""Shared five-file writer and strict path+hash-only downstream locator."""
import json
import pickle
from pathlib import Path

import production_entry as converter
from native_h5_ledger_adapter import LedgerBackedWriterSession
from index_payloads import INDEX_FILES, INDEX_POLICY, IndexRejected, index_reservation, ordered_names_sha256


def check_index_policy(item):
    if item.get("allocation_policy") != INDEX_POLICY:
        raise IndexRejected("explicit five-file allocation policy required; old index limits rejected")
    if "initial_logical_bytes" in item or "maximum_logical_bytes" in item:
        raise IndexRejected("index uses actual payload sizing and reservation-domain maximum only")
    limit = item.get("maximum_reservation_bytes")
    if type(limit) is not int or limit <= 0:
        raise IndexRejected("explicit positive maximum_reservation_bytes required")
    return limit


def write_reserved_index(client, reservation, root, payloads, sizing, config):
    """Reject a deficient grant before mkdir/authorization/payload writes."""
    expected = index_reservation(payloads, maximum_reservation_bytes=sizing["maximum_reservation_bytes"],
        allocation_quantum=config.allocation_quantum_bytes, artifact_margin=config.per_artifact_allocation_margin_bytes)
    if sizing != expected or reservation["reserved_bytes"] < expected["required_reservation_bytes"]:
        raise IndexRejected("INDEX_GRANT_TOO_SMALL_BEFORE_WRITE")
    root = Path(root)
    if root.exists() or root.is_symlink() or not root.parent.is_dir():
        raise IndexRejected("new index leaf and existing parent required")
    session = LedgerBackedWriterSession(client, reservation["token"], root,
        config.allocation_quantum_bytes, config.per_artifact_allocation_margin_bytes)
    try:
        session.before_chunk(0)  # one margin for directory creation; not margin-as-logical
        root.mkdir()
        session.checkpoint()
        for name in INDEX_FILES:
            converter._write_guarded(session, root / name, payloads[name])
        return session.commit()
    except BaseException as exc:
        try:
            exc.ledger_hold = session.hold(f"{type(exc).__name__}: {exc}"[:1000])
        except Exception as hold_exc:
            exc.ledger_hold_error = str(hold_exc)
        raise


def index_validation_record(*, batch_id, root, payloads, commit, plan_sha256, spec_sha256, forbidden_roots):
    root = Path(root).resolve()
    summary = pickle.loads(payloads["dataset_summary.pkl"])
    mapping = pickle.loads(payloads["dataset_mapping.pkl"])
    if list(summary) != list(mapping):
        raise IndexRejected("summary/mapping key order changed")
    return {"schema": "task-c-validated-index-v1", "status": "INDEX_COMMITTED",
        "batch_id": batch_id, "plan_sha256": plan_sha256, "dispatch_spec_sha256": spec_sha256,
        "index_root": str(root), "index_commit": commit,
        "ordered_export_names_sha256": ordered_names_sha256(summary),
        "forbidden_index_roots": [str(Path(p).resolve()) for p in forbidden_roots],
        "products": {name: {"path": str(root / name), "sha256": converter.sha256_file(root / name)} for name in INDEX_FILES},
        "sample_gate": "NOT_RUN", "grants_production_authority": False}


def resolve_validated_index(binding, *, batch_id, plan_sha256, requested_root=None):
    """No default path or directory search. D must save/bind the returned record."""
    path = Path(binding["path"])
    if path.is_symlink() or not path.is_file() or converter.sha256_file(path) != binding["sha256"]:
        raise IndexRejected("index validation-record path/hash mismatch")
    record = json.loads(path.read_text(encoding="utf-8"))
    if record.get("schema") != "task-c-validated-index-v1" or record.get("status") != "INDEX_COMMITTED":
        raise IndexRejected("new committed index validation record required")
    if record["batch_id"] != batch_id or record["plan_sha256"] != plan_sha256:
        raise IndexRejected("validated index batch/plan mismatch")
    root = Path(record["index_root"]).resolve()
    if requested_root is not None and Path(requested_root).resolve() != root:
        raise IndexRejected("requested index is not the newly validated path")
    for blocked in record["forbidden_index_roots"]:
        p = Path(blocked).resolve()
        if root == p or p in root.parents:
            raise IndexRejected("old partial index is forbidden")
    if Path(record["index_commit"]["path"]).resolve() != root or record["index_commit"]["committed_bytes"] <= 0:
        raise IndexRejected("index commit path/amount mismatch")
    if set(record["products"]) != set(INDEX_FILES):
        raise IndexRejected("validated record lacks exact five products")
    for name in INDEX_FILES:
        product = record["products"][name]
        p = Path(product["path"])
        if p != root / name or any(x.is_symlink() for x in (p, *p.parents)):
            raise IndexRejected("validated product path mismatch/symlink")
        if converter.sha256_file(p) != product["sha256"]:
            raise IndexRejected("validated product hash mismatch")
    with (root / "dataset_summary.pkl").open("rb") as handle:
        summary = pickle.load(handle)
    with (root / "dataset_mapping.pkl").open("rb") as handle:
        mapping = pickle.load(handle)
    if list(summary) != list(mapping) or ordered_names_sha256(summary) != record["ordered_export_names_sha256"]:
        raise IndexRejected("validated summary/mapping key order mismatch")
    return record
