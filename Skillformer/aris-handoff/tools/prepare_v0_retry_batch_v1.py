"""Prepare exactly one explicitly approved V0 preserved-failure retry.

This is a fail-closed adapter around preparer v6.  It does not turn a failed
ledger row back into NOT_STARTED.  It builds the ordinary immutable bundle,
then adds one local canonical retry approval sidecar that driver v15 validates
before the real ledger may transition FAILED_PRESERVED -> RUNNING.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREPARER_V6_SHA256 = "12c36442884616a87515e43065f4de195d7fb0eb78f8dfe9bfc7c7779489d1be"
DRIVER_V15_SHA256 = "a405af20b62c2595b06a57c53cb6a808643d8ac0cc3590058388c66e9cce5e51"
WORKER_V14_SHA256 = "37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911"
AUTH_KEYS = frozenset({"schema", "contract_id", "role", "parent_log", "decision",
                       "user_decision_verbatim", "approved_at_utc"})


def load_exact(name, path, expected):
    raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise RuntimeError("pinned retry-preparer dependency differs: " + Path(path).name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    sys.modules[name] = module
    exec(compile(raw, str(path), "exec"), module.__dict__)
    return module


preparer = load_exact("_skillformer_preparer_v6_for_retry_v1",
                      HERE / "prepare_scaleout_batch_v6.py", PREPARER_V6_SHA256)
driver = load_exact("_skillformer_driver_v15_for_retry_v1",
                    HERE / "formal_scaleout_driver_v15.py", DRIVER_V15_SHA256)
worker = load_exact("_skillformer_worker_v14_for_retry_v1",
                    HERE / "formal_scaleout_remote_worker_v14.py", WORKER_V14_SHA256)
core = preparer._v5._v4._v1
builder5 = preparer._v5._v4.builder
builder2 = builder5._v4._v2
ledger_v2 = builder2.ledger_v2
Refused = core.Refused
require = core.require


def canonical(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def sha256_file(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _authorization(value):
    require(isinstance(value, dict) and set(value) == AUTH_KEYS
            and value["schema"] == "skillformer_v0_preserved_failure_retry_authorization_v1"
            and value["contract_id"] == driver.CONTRACT and value["role"] == "V0"
            and value["decision"] == "AUTHORIZE_ONE_RETRY"
            and isinstance(value["parent_log"], str) and value["parent_log"]
            and isinstance(value["user_decision_verbatim"], str)
            and value["user_decision_verbatim"]
            and isinstance(value["approved_at_utc"], str) and value["approved_at_utc"],
            "retry authorization fields differ")
    return value


def prepare_retry(sources, spec, authorization, root=core.BATCHES_ROOT, work=driver._core.transport.WORK):
    auth = _authorization(authorization)
    require(spec.get("role") == "V0" and spec.get("parents") == [auth["parent_log"]],
            "retry batch must contain exactly its approved V0 parent")

    # Load the real pinned ledger before creating any batch directory.
    ledger_pin = core.latest_ledger(sources, "V0", Path(root) / "ledgers",
                                    spec.get("created_at_utc") or auth["approved_at_utc"])
    real_ledger = ledger_v2.validate_ledger_chain(ledger_pin["path"], ledger_pin["sha256"])
    rows = [row for row in real_ledger["entries"] if row["parent_log"] == auth["parent_log"]]
    require(len(rows) == 1 and rows[0]["state"] == "FAILED_PRESERVED"
            and rows[0]["attempt_history"]
            and rows[0]["attempt_history"][-1]["terminal_record"]["kind"] == "failure_record",
            "retry parent is not the latest preserved failure")
    previous_attempt = rows[0]["attempt_history"][-1]["attempt_id"]

    original_validate = builder2.validate_batch

    def allow_one_retry(batch, frozen, ledger):
        shadow = copy.deepcopy(ledger)
        found = [row for row in shadow["entries"] if row["parent_log"] == auth["parent_log"]]
        require(len(found) == 1 and found[0]["state"] == "FAILED_PRESERVED",
                "builder retry parent state differs")
        found[0]["state"] = "NOT_STARTED"
        return original_validate(batch, frozen, shadow)

    old_validate = builder2.validate_batch
    old_driver = (core.driver, builder5._v4.driver, builder2.driver)
    builder2.validate_batch = allow_one_retry
    core.driver = builder5._v4.driver = builder2.driver = driver
    builder5._v4.worker = builder2.worker = worker
    try:
        result = core.prepare(spec, sources, root=root, work=work,
                              created_at=auth["approved_at_utc"])
    finally:
        builder2.validate_batch = old_validate
        core.driver, builder5._v4.driver, builder2.driver = old_driver

    plan = json.loads(Path(result["plan"]["path"]).read_bytes())
    require(len(plan["jobs"]) == 1 and plan["jobs"][0]["parent_log"] == auth["parent_log"],
            "built retry plan differs")
    job = plan["jobs"][0]
    sidecar_dir = Path(plan["role_ledger"]["path"]).parent / "retry_approvals"
    sidecar_dir.mkdir(mode=0o700, exist_ok=True)
    sidecar = sidecar_dir / (job["attempt_id"] + ".json")
    require(not sidecar.exists(), "retry approval sidecar already exists")
    approval = {
        "schema": "skillformer_parent_retry_approval_v1",
        "contract_id": driver.CONTRACT,
        "role": "V0",
        "parent_log": auth["parent_log"],
        "previous_attempt_id": previous_attempt,
        "new_attempt_id": job["attempt_id"],
        "decision": "AUTHORIZE_ONE_RETRY",
        "request_sha256": job["request_sha256"],
        "policy_sha256": job["policy_sha256"],
        "user_decision_reference": "verbatim-sha256:" + hashlib.sha256(
            auth["user_decision_verbatim"].encode("utf-8")).hexdigest(),
        "approved_at_utc": auth["approved_at_utc"],
    }
    sidecar.write_bytes(canonical(approval))
    pin = {"path": str(sidecar), "sha256": sha256_file(sidecar)}
    entry = rows[0]
    change = driver._original_make_transition(
        "V0", auth["parent_log"], "FAILED_PRESERVED", "RUNNING", job,
        auth["approved_at_utc"])
    change["retry_approval"] = pin
    ledger_v2.validate_retry_approval(pin, real_ledger, entry, change)
    result["retry_approval"] = pin
    result["driver_sha256"] = DRIVER_V15_SHA256
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: prepare_v0_retry_batch_v1.py SOURCES SPEC RETRY_AUTHORIZATION")
        sources = json.loads(Path(argv[0]).read_bytes())
        spec = json.loads(Path(argv[1]).read_bytes())
        authorization = json.loads(Path(argv[2]).read_bytes())
        print(json.dumps(prepare_retry(sources, spec, authorization), indent=1, sort_keys=True))
        return 0
    except Exception as exc:
        print("REFUSED: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
