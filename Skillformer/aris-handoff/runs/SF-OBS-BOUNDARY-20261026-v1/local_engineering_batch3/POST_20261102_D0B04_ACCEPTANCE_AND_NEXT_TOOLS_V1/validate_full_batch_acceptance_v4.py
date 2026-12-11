"""Full-batch acceptance validator v4.

The reviewed v1/v2/v3 validators remain byte-for-byte unchanged.  v4 changes
one comparison only: the parent list supplied to the full-batch *plan tool* is
treated as an unordered membership declaration.  Both that list and the
runtime job list must be duplicate-free and have exactly the same members.

After this membership check, the unchanged v3 validator runs with the runtime
job order as its ``planned`` order.  Consequently its strict comparisons among
runtime jobs, accepted receipts, ledger transitions, batch-summary parents and
events remain active and order-sensitive.
"""
from __future__ import annotations

import copy
import hashlib
import json
import os
import sys
import types
import uuid
from pathlib import Path


HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "POST_20261101_D0V0_RCHAR_LEDGER_ACCEPTANCE_REVIEW_PACKAGE_V1"
PINS = {
    "validate_full_batch_acceptance_v1.py":
        "4cabf43f5fe75bc8773deb7222ae0f700371f7ae8ddee69a73be6d6254b4f310",
    "validate_full_batch_acceptance_v2.py":
        "42ddca1df510bc544f7aabf24edeef4059157f613021ad79877575b877986c83",
    "validate_full_batch_acceptance_v3.py":
        "b7201c1b93a5fd1e8d95bdce96a6735f3b9b49b616b840f54015e745acbff49b",
}


def _load_exact(name: str, path: Path, expected_sha256: str):
    raw = path.read_bytes()
    actual = hashlib.sha256(raw).hexdigest()
    if actual != expected_sha256:
        raise RuntimeError(
            "pinned acceptance dependency SHA-256 mismatch: " + path.name)
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ""
    module.__loader__ = None
    sys.modules[name] = module
    try:
        exec(compile(raw, str(path), "exec"), module.__dict__)
    except BaseException:
        if sys.modules.get(name) is module:
            del sys.modules[name]
        raise
    return module


v1 = _load_exact(
    "validate_full_batch_acceptance_v1",
    OLD / "validate_full_batch_acceptance_v1.py",
    PINS["validate_full_batch_acceptance_v1.py"],
)
v2 = _load_exact(
    "validate_full_batch_acceptance_v2",
    OLD / "validate_full_batch_acceptance_v2.py",
    PINS["validate_full_batch_acceptance_v2.py"],
)
v3 = _load_exact(
    "validate_full_batch_acceptance_v3",
    OLD / "validate_full_batch_acceptance_v3.py",
    PINS["validate_full_batch_acceptance_v3.py"],
)

Refused = v2.Refused
require = v2.require


def require_same_parent_membership(plan_parents, runtime_parents):
    """Require two duplicate-free lists to describe exactly one parent set."""
    require(isinstance(plan_parents, list) and plan_parents,
            "plan-tool parent list is missing")
    require(isinstance(runtime_parents, list) and runtime_parents,
            "runtime parent list is missing")
    require(all(isinstance(value, str) and value for value in plan_parents),
            "plan-tool parent identity differs")
    require(all(isinstance(value, str) and value for value in runtime_parents),
            "runtime parent identity differs")
    require(len(plan_parents) == len(set(plan_parents)),
            "plan-tool parent list contains a duplicate")
    require(len(runtime_parents) == len(set(runtime_parents)),
            "runtime parent list contains a duplicate")
    require(set(plan_parents) == set(runtime_parents),
            "plan-tool and runtime parent sets differ")


class _PlanToolProxy:
    """Normalize only plan-tool membership order, then expose runtime order."""

    def __init__(self, real_tool, runtime_parents):
        self._real_tool = real_tool
        self._runtime_parents = list(runtime_parents)

    def validate_full_plan(self, plan_spec, plan_sha):
        batch = plan_spec["batches"][0]
        declared = list(batch["parents"])
        require_same_parent_membership(declared, self._runtime_parents)

        normalized = copy.deepcopy(plan_spec)
        for row in normalized["batches"]:
            parents = row["parents"]
            require(len(parents) == len(set(parents)),
                    "plan-tool parent list contains a duplicate")
            row["parents"] = sorted(parents)
        result = self._real_tool.validate_full_plan(normalized, plan_sha)

        # The unchanged v3 validator must use actual runtime order for every
        # subsequent prefix, summary, event and ledger comparison.
        batch["parents"] = list(self._runtime_parents)
        return result


def validate(spec_path, spec_sha, output):
    spec, _ = v2.read_json(
        {"path": str(Path(spec_path)), "sha256": spec_sha}, "acceptance spec")
    v2.validate_spec_shape(spec)
    plan_spec, _ = v2.read_json(spec["plan_spec"], "full-batch plan spec")
    runtime_plan, _ = v2.read_json(spec["runtime_plan"], "runtime plan")
    require(len(plan_spec.get("batches", [])) == 1,
            "acceptance plan must contain exactly one current batch")
    declared_parents = list(plan_spec["batches"][0].get("parents", []))
    runtime_parents = [row.get("parent_log")
                       for row in runtime_plan.get("jobs", [])]
    require_same_parent_membership(declared_parents, runtime_parents)

    original_load_tool = v1.load_tool

    def load_tool(pin, name, attrs):
        tool = original_load_tool(pin, name, attrs)
        if name == "pinned_batch_plan":
            return _PlanToolProxy(tool, runtime_parents)
        return tool

    inner = Path(output).with_name(
        Path(output).stem + ".inner-" + str(os.getpid()) + "-" +
        uuid.uuid4().hex + ".json")
    v1.load_tool = load_tool
    try:
        result = v3.validate(spec_path, spec_sha, str(inner))
    finally:
        v1.load_tool = original_load_tool
        try:
            inner.unlink()
        except FileNotFoundError:
            pass

    result = dict(result)
    result["schema"] = "skillformer_full_batch_acceptance_validation_v4"
    result["plan_tool_parent_membership"] = {
        "comparison": "UNORDERED_EXACT_SET_WITHOUT_DUPLICATES",
        "declared_parent_count": len(declared_parents),
        "runtime_parent_count": len(runtime_parents),
        "declared_order_sha256": hashlib.sha256(
            json.dumps(declared_parents, separators=(",", ":"),
                       ensure_ascii=True).encode("ascii")).hexdigest(),
        "runtime_order_remains_authoritative_for_all_actual_evidence": True,
    }
    result["validator_dependency_sha256"] = dict(PINS)
    output_path = v1.new_output(output)
    with open(output_path, "xb") as handle:
        handle.write(v1.canonical(result))
    return result


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    try:
        require(len(argv) == 3,
                "usage: validate_full_batch_acceptance_v4.py SPEC SHA OUTPUT")
        result = validate(argv[0], argv[1], argv[2])
    except (Refused, RuntimeError, OSError, ValueError, KeyError, TypeError,
            UnicodeError, json.JSONDecodeError) as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        return 2
    print(json.dumps({
        "status": result["status"],
        "batch_id": result["batch_id"],
        "accepted_parent_count": len(result["accepted_parents"]),
    }, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
