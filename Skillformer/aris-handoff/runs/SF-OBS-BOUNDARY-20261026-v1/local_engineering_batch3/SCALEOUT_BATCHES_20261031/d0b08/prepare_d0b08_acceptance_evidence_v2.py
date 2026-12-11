"""Prepare d0b08 acceptance evidence against the revision-184 ledger state.

V1 correctly pinned the run but inherited stale deferred states from the d0b05
base plan.  This local-only version additionally projects deferred states from
the pinned pre-run ledger and omits parents already engineering-accepted there.
It never connects to the server or opens numeric arrays.
"""
from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path


def load_v1(path: Path):
    spec = importlib.util.spec_from_file_location("d0b08_acceptance_v1", str(path))
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load pinned V1 adapter")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    here = Path(__file__).resolve().parent
    v1 = load_v1(here / "prepare_d0b08_acceptance_evidence_v1.py")
    template = here.parent / "d0b06" / "prepare_d0b06_acceptance_evidence_v1.py"
    raw = template.read_bytes()
    if hashlib.sha256(raw).hexdigest() != v1.TEMPLATE_SHA256:
        raise RuntimeError("reviewed d0b06 acceptance assembler SHA-256 differs")
    source = raw.decode("utf-8")

    start = source.index("PARENTS = [")
    end = source.index("FIXED = {", start)
    parents_literal = "PARENTS = [\n" + "".join(
        "    " + repr(parent) + ",\n" for parent in v1.PARENTS
    ) + "]\n"
    source = source[:start] + parents_literal + source[end:]

    source = v1.replace_once(
        source,
        '"runtime_plan": "22ab062e9448c037a8283e9555f24bf92a5eae0b3966944e0e80a62b64352c4e"',
        '"runtime_plan": "5b86fc9f973696bea284cb95a1fc0504cfcd7c4b63e0f21d1b125d4cf8732393"',
    )
    source = v1.replace_once(
        source,
        '"pre_ledger": "b2f829357c4efc040696f5bc66340317a47fc872fa024a83c99cfb348739a2e7"',
        '"pre_ledger": "58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64"',
    )
    source = v1.replace_once(
        source,
        '"post_ledger": "58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64"',
        '"post_ledger": "4224a3351c146d8d0ff5b6daddbc8ba501dc90a493c38876233b2f659473310f"',
    )
    source = v1.replace_once(
        source,
        'pre_ledger_pin = pin(ledger_dir / "ledger_revision_000104.json", FIXED["pre_ledger"])\n'
        '    post_ledger_pin = pin(ledger_dir / "ledger_revision_000184.json", FIXED["post_ledger"])',
        'pre_ledger_pin = pin(ledger_dir / "ledger_revision_000184.json", FIXED["pre_ledger"])\n'
        '    post_ledger_pin = pin(ledger_dir / "ledger_revision_000264.json", FIXED["post_ledger"])',
    )
    source = v1.replace_once(source, "26630975477", "26243622819")
    source = v1.replace_once(source, "estimated_wall_seconds\": 6707", "estimated_wall_seconds\": 7366")
    source = v1.replace_once(source, 'output_dir = batch / "LOCAL_ACCEPTANCE_V1"',
                             'output_dir = batch / "LOCAL_ACCEPTANCE_V2"')
    source = v1.replace_once(
        source,
        'parent_set = set(PARENTS)\n'
        '    derived_plan["deferred"] = [row for row in derived_plan["deferred"]\n'
        '                                if row["parent_log"] not in parent_set]',
        'parent_set = set(PARENTS)\n'
        '    pre_ledger_payload, _ = read_json(pre_ledger_pin["path"], pre_ledger_pin["sha256"])\n'
        '    pre_states = {row["parent_log"]: row["state"] for row in pre_ledger_payload["entries"]}\n'
        '    projected_deferred = []\n'
        '    for row in derived_plan["deferred"]:\n'
        '        parent = row["parent_log"]\n'
        '        state = pre_states.get(parent)\n'
        '        if parent in parent_set or state == "ENGINEERING_ACCEPTED":\n'
        '            continue\n'
        '        projected = copy.deepcopy(row)\n'
        '        projected["state"] = state\n'
        '        projected_deferred.append(projected)\n'
        '    derived_plan["deferred"] = projected_deferred',
    )
    for old, new in (
        ("D0B06_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json", "D0B08_ACCEPTANCE_LEDGER_PLAN_SPEC_V2.json"),
        ("D0B06_FULL_BATCH_ACCEPTANCE_SPEC_V1.json", "D0B08_FULL_BATCH_ACCEPTANCE_SPEC_V2.json"),
        ("D0B06_WORKER_CHAIN_CHECK_V1.json", "D0B08_WORKER_CHAIN_CHECK_V2.json"),
        ("PREPARATION_RESULT_V1.json", "PREPARATION_RESULT_V2.json"),
    ):
        source = v1.replace_once(source, old, new)
    if "d0b06" not in source:
        raise RuntimeError("template batch marker missing")
    source = source.replace("d0b06", "d0b08")

    namespace = {"__name__": "__main__", "__file__": str(Path(__file__).resolve())}
    exec(compile(source, str(Path(__file__).resolve()), "exec"), namespace, namespace)


if __name__ == "__main__":
    main()
