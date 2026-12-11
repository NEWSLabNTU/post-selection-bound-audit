"""Prepare d0b09 acceptance evidence against the revision-264 ledger state.

This local-only adapter reuses the reviewed d0b06 assembler, pins the actual
d0b09 run and ledgers, and projects deferred states from the pinned pre-run
ledger.  It never connects to the server or opens numeric arrays.
"""
from __future__ import annotations

import hashlib
import importlib.util
from pathlib import Path


PARENTS = [
    "2021.09.28.08.53.05_veh-53",
    "2021.09.28.13.06.14_veh-28",
    "2021.09.28.17.23.06_veh-28",
    "2021.09.30.13.04.47_veh-28",
    "2021.09.30.13.08.26_veh-44",
    "2021.09.30.13.38.22_veh-28",
    "2021.09.30.13.54.09_veh-44",
    "2021.09.30.14.12.46_veh-28",
    "2021.09.30.14.47.42_veh-28",
    "2021.09.30.15.05.51_veh-44",
    "2021.09.30.17.20.14_veh-44",
    "2021.09.30.18.01.05_veh-44",
    "2021.09.30.18.30.00_veh-28",
    "2021.09.30.19.04.00_veh-28",
    "2021.09.30.19.11.40_veh-44",
    "2021.09.30.19.58.06_veh-44",
    "2021.10.01.12.54.53_veh-44",
    "2021.10.01.14.16.29_veh-44",
    "2021.10.01.14.49.24_veh-44",
    "2021.10.01.16.53.37_veh-44",
    "2021.10.01.17.28.18_veh-44",
    "2021.10.01.18.57.27_veh-44",
    "2021.10.05.07.31.14_veh-53",
    "2021.10.05.08.05.31_veh-53",
    "2021.10.05.08.44.14_veh-53",
    "2021.10.08.02.06.16_veh-50",
    "2021.10.08.02.40.29_veh-50",
    "2021.10.08.03.22.59_veh-50",
    "2021.10.08.03.56.25_veh-50",
    "2021.10.08.05.41.56_veh-50",
    "2021.10.08.06.38.01_veh-50",
    "2021.10.08.07.31.13_veh-50",
    "2021.10.08.08.24.52_veh-50",
    "2021.10.08.08.58.44_veh-50",
    "2021.10.12.13.17.59_veh-28",
    "2021.10.12.13.49.33_veh-28",
    "2021.10.12.14.34.49_veh-28",
    "2021.10.12.17.43.00_veh-28",
    "2021.10.12.18.48.46_veh-28",
    "2021.10.12.19.20.46_veh-28",
    "2021.10.12.19.52.52_veh-28",
]


def load_adapter(path: Path):
    spec = importlib.util.spec_from_file_location("d0b08_acceptance_v1", str(path))
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load pinned d0b08 adapter")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    here = Path(__file__).resolve().parent
    adapter = load_adapter(here.parent / "d0b08" / "prepare_d0b08_acceptance_evidence_v1.py")
    template = here.parent / "d0b06" / "prepare_d0b06_acceptance_evidence_v1.py"
    raw = template.read_bytes()
    if hashlib.sha256(raw).hexdigest() != adapter.TEMPLATE_SHA256:
        raise RuntimeError("reviewed d0b06 acceptance assembler SHA-256 differs")
    source = raw.decode("utf-8")

    start = source.index("PARENTS = [")
    end = source.index("FIXED = {", start)
    parents_literal = "PARENTS = [\n" + "".join(
        "    " + repr(parent) + ",\n" for parent in PARENTS
    ) + "]\n"
    source = source[:start] + parents_literal + source[end:]

    source = adapter.replace_once(
        source,
        '"runtime_plan": "22ab062e9448c037a8283e9555f24bf92a5eae0b3966944e0e80a62b64352c4e"',
        '"runtime_plan": "e8b027f376da00b091bd2ac81a059e2f0ac6e44e854a1b03708311ca7a5ba898"',
    )
    source = adapter.replace_once(
        source,
        '"pre_ledger": "b2f829357c4efc040696f5bc66340317a47fc872fa024a83c99cfb348739a2e7"',
        '"pre_ledger": "4224a3351c146d8d0ff5b6daddbc8ba501dc90a493c38876233b2f659473310f"',
    )
    source = adapter.replace_once(
        source,
        '"post_ledger": "58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64"',
        '"post_ledger": "006e2b7ce396db3a60eeba3b1d27bfa3081ccfe1b455475e06ec3d107b1dee49"',
    )
    source = adapter.replace_once(
        source,
        'pre_ledger_pin = pin(ledger_dir / "ledger_revision_000104.json", FIXED["pre_ledger"])\n'
        '    post_ledger_pin = pin(ledger_dir / "ledger_revision_000184.json", FIXED["post_ledger"])',
        'pre_ledger_pin = pin(ledger_dir / "ledger_revision_000264.json", FIXED["pre_ledger"])\n'
        '    post_ledger_pin = pin(ledger_dir / "ledger_revision_000346.json", FIXED["post_ledger"])',
    )
    source = adapter.replace_once(source, "26630975477", "27912156523")
    source = adapter.replace_once(source, 'estimated_wall_seconds": 6707',
                                  'estimated_wall_seconds": 7126')
    source = adapter.replace_once(source, 'output_dir = batch / "LOCAL_ACCEPTANCE_V1"',
                                  'output_dir = batch / "LOCAL_ACCEPTANCE_V1"')
    source = adapter.replace_once(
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
        ("D0B06_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json", "D0B09_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"),
        ("D0B06_FULL_BATCH_ACCEPTANCE_SPEC_V1.json", "D0B09_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"),
        ("D0B06_WORKER_CHAIN_CHECK_V1.json", "D0B09_WORKER_CHAIN_CHECK_V1.json"),
        ("PREPARATION_RESULT_V1.json", "PREPARATION_RESULT_V1.json"),
    ):
        source = adapter.replace_once(source, old, new)
    if "d0b06" not in source:
        raise RuntimeError("template batch marker missing")
    source = source.replace("d0b06", "d0b09")

    namespace = {"__name__": "__main__", "__file__": str(Path(__file__).resolve())}
    exec(compile(source, str(Path(__file__).resolve()), "exec"), namespace, namespace)


if __name__ == "__main__":
    main()
