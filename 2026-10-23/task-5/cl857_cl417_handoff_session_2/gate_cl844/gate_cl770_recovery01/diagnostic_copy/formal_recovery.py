"""Review-only recovery from one proven post-score conversion failure."""
from dataclasses import asdict
from pathlib import Path
import re

from amendment01 import evidence, publication
from amendment01.common import load, object_digest, write_once
from amendment01.native_provider import make_runtime, native_identity
from amendment01.same_arm import AccessLedger, convert_and_reconcile
from formal_contract import FIELDS, ROOT, check, digest, pinned, real

PREFIX = ("identity", "f3", "score", "t6")
PERSISTED_FILES = {
    "actions": "score/actions.csv", "windows": "score/windows.csv", "summary": "score/SUMMARY.json",
    "store": "store.npz", "score_receipt": "score.persisted.json", "store_receipt": "store.persisted.json",
}


def exact_files(refs, expected):
    check(isinstance(refs, dict) and refs.keys() == expected.keys(), "recovery file roles differ")
    for role, path in expected.items():
        check(refs[role]["path"] == str(path), "recovery path differs: " + role)
        pinned(refs[role], under=path.parent)


def missing(path):
    return not path.exists() and not path.is_symlink()


def check_failed_conversion(root, arm_root, op, candidate, arm_pins, implementation, inputs):
    recovery = op["recovery_evidence"]
    check(recovery["prefix_receipts"] == arm_pins, "reviewed successful prefix differs")
    failed = real(arm_root / "reconcile", directory=True)
    check(missing(failed / "receipt.json") and missing(arm_root / "seal"), "conversion already has later evidence")
    op_id = recovery["failed_operation_id"]
    check(isinstance(op_id, str) and re.fullmatch(r"[A-Za-z0-9_-]{1,80}", op_id)
          and op_id != op["operation_id"], "failed scoring operation is not independently identified")
    prior = real(root / "operations" / op_id, directory=True)
    paths = {"process": failed / "process.json", "stdout": failed / "process_streams/stdout.txt",
             "stderr": failed / "process_streams/stderr.txt", "closed": prior / "closed.json",
             "operation_stdout": prior / "stdout.txt", "operation_stderr": prior / "stderr.txt"}
    refs = recovery["failure_files"]
    exact_files(refs, paths)
    process, closed = load(paths["process"]), load(paths["closed"])
    t6 = load(root / arm_pins["t6"]["path"])
    score = load(root / arm_pins["score"]["path"])
    raw_score_process = load(root / score["artifacts"]["raw_process"]["path"])
    check(process["stage"] == "reconcile" and process["purpose"] == "scoring" and process["rc"] == 1
          and process["candidate"] == candidate and process["implementation_sha256"] == implementation
          and process["inputs_sha256"] == inputs and process["previous_receipt"] == arm_pins["t6"]
          and process["producer"] == "amendment01.workflow:Producer.stage"
          and process["producer_source_sha256"] == digest(ROOT / "amendment01/workflow.py")
          and process["provider"] == raw_score_process["provider"]
          and process["pid"] == raw_score_process["pid"] == closed["writer_pid"]
          and closed["writers_closed"] is True and closed["status"] == 2,
          "captured failure is not the original post-score conversion")
    check(evidence.check_time(t6["created_at"]) <= evidence.check_time(process["started_at"])
          <= evidence.check_time(process["ended_at"]) <= evidence.check_time(closed["closed_at_utc"]),
          "failed conversion/worker exit is out of order")
    for channel in ("stdout", "stderr"):
        check(process[channel + "_sha256"] == refs[channel]["sha256"]
              and closed[channel + "_sha256"] == refs["operation_" + channel]["sha256"],
              "failed writer stream differs")


def check_persisted(root, arm_root, registry, op, candidate, arm_pins):
    ident = native_identity(candidate)
    native = real(arm_root / "score/native", directory=True)
    paths = {role: native / file for role, file in PERSISTED_FILES.items()}
    persisted = op["persisted"]
    exact_files(persisted, paths)
    score = load(paths["score_receipt"])
    store = load(paths["store_receipt"])
    active_key = object_digest(AccessLedger.native_key(ident, "scoring"))
    claim = real(registry / active_key, directory=True)
    events = {"claim": claim / "claim.json", "started": claim / "execution_started.json",
              "completed": claim / "score_store_completed.json"}
    exact_files(op["recovery_evidence"]["registry_files"], events)
    identity = asdict(ident)
    check(load(events["claim"]) == {"identity": identity, "purpose": "scoring",
              "authorization_sha256": candidate["authorizations"]["scoring"], "state": "claimed_consumption_unknown"}
          and load(events["started"]) == {"output": str(native), "state": "spent"}
          and load(events["completed"]) == store, "original scoring consumption differs")
    recorded_scores = {Path(PERSISTED_FILES[role]).name: persisted[role]["sha256"]
                       for role in ("actions", "windows", "summary")}
    check(score["identity"] == store["identity"] == identity and score["access_key"] == store["access_key"] == active_key
          and store["status"] == "score_store_persisted" and recorded_scores == score["sha256"] == store["score_sha256"]
          and store["store_sha256"] == persisted["store"]["sha256"]
          and score["scorer_binding"] == store["scorer_binding"]
          and store["scorer_binding"]["mode"] == "original_cl100", "persisted score/store proof differs")
    artifacts = load(root / arm_pins["score"]["path"])["artifacts"]
    role_map = {"score_actions": "actions", "score_windows": "windows", "score_summary": "summary",
                "store_persisted": "store_receipt"}
    for role, file in role_map.items():
        check(root / artifacts[role]["path"] == paths[file]
              and artifacts[role]["sha256"] == persisted[file]["sha256"], "score receipt does not bind " + role)
    check(root / artifacts["truth_closed"]["path"] == arm_root / "score/truth_closed.json", "original read close path differs")
    read_close = load(root / artifacts["truth_closed"]["path"])
    check(read_close["stage"] == "native_h5_closed" and read_close["purpose"] == "scoring"
          and read_close["fields"] == FIELDS and read_close["opened_handles"] == 1
          and read_close["reads"] == read_close["unique_windows"] == store["label_window_reads"],
          "original scoring read closure differs")
    return ident, native


def recover(root, pair, registry, op, candidates, pins, implementation, inputs, view, out):
    arm = op["arm"]
    candidate = candidates[arm]
    arm_pins = pins[arm]
    check(tuple(arm_pins) == PREFIX and all("f3" in pins[name] for name in evidence.ARMS),
          "successful prerequisites or final recovery state differ")
    prior = evidence.verify_pair(root, candidates, pins, implementation, inputs, expected_seed=candidate["seed"])
    check(prior.state == "pending" and not prior.f3_failures, "existing stage evidence is damaged or inconsistent")
    arm_root = real(root / pair / arm, directory=True)
    check_failed_conversion(root, arm_root, op, candidate, arm_pins, implementation, inputs)
    ident, native = check_persisted(root, arm_root, registry, op, candidate, arm_pins)
    runtime, _ = make_runtime()
    feature_dir = view.directory("features")
    for name in ("MANIFEST.json", *runtime.converter_common.BINDING_FILES):
        view.file("features/" + name)
    view.verify_cache()
    cache = view.directory("cache")
    metadata = load(view.file("metadata.json"))
    destination = out / "offline_slice"
    result = convert_and_reconcile(runtime, ident, native, cache, feature_dir, metadata, destination)
    check(result["status"] == "pass" and result["windows"] == candidate["expected_windows"],
          "offline reconciliation is incomplete")
    write_once(out / "recovery_review.json", {
        "schema": "cl417-recovery-review-v1", "status": "review_pending", "formal_consumable": False,
        "publishable": False, "pair": pair, "identity": asdict(ident), "original_operation_id":
        op["recovery_evidence"]["failed_operation_id"], "source": op["persisted"],
        "failure_and_consumption_evidence": op["recovery_evidence"],
        "offline_result": {"path": "offline_slice/reconciliation.json", "sha256": digest(destination / "reconciliation.json")},
    })
    return publication.status("pass")
