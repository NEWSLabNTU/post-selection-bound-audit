"""Instantiate the reviewed d0b06 acceptance assembler for completed d0b08.

This local-only adapter pins the reviewed d0b06 assembler, changes only the
batch-specific identities and planning values, and then executes it with this
file as ``__file__``.  It never connects to the server or opens numeric arrays.
"""
from __future__ import annotations

import hashlib
from pathlib import Path


TEMPLATE_SHA256 = "3da872d8a2924ca23ace3ae8ebe43a31312eb024fc3e2d793574169b3bee8c96"
PARENTS = [
    "2021.09.10.07.02.31_veh-51",
    "2021.09.10.07.07.06_veh-49",
    "2021.09.10.07.30.47_veh-52",
    "2021.09.10.08.00.27_veh-51",
    "2021.09.10.14.26.51_veh-45",
    "2021.09.13.14.24.27_veh-45",
    "2021.09.13.18.55.23_veh-45",
    "2021.09.13.19.54.06_veh-45",
    "2021.09.15.13.26.07_veh-45",
    "2021.09.15.14.18.26_veh-45",
    "2021.09.15.14.57.57_veh-45",
    "2021.09.15.17.01.41_veh-45",
    "2021.09.15.17.41.38_veh-45",
    "2021.09.15.18.28.05_veh-45",
    "2021.09.24.02.09.56_veh-51",
    "2021.09.24.03.34.47_veh-51",
    "2021.09.24.05.44.10_veh-51",
    "2021.09.24.07.27.21_veh-51",
    "2021.09.24.08.02.36_veh-51",
    "2021.09.27.14.45.42_veh-44",
    "2021.09.27.17.06.43_veh-44",
    "2021.09.27.17.52.47_veh-44",
    "2021.09.27.18.51.35_veh-44",
    "2021.09.27.19.43.19_veh-44",
    "2021.09.28.00.37.22_veh-53",
    "2021.09.28.00.58.30_veh-50",
    "2021.09.28.01.14.43_veh-53",
    "2021.09.28.01.36.44_veh-50",
    "2021.09.28.01.50.04_veh-53",
    "2021.09.28.02.16.28_veh-50",
    "2021.09.28.02.47.24_veh-53",
    "2021.09.28.02.54.23_veh-50",
    "2021.09.28.03.23.36_veh-53",
    "2021.09.28.03.58.38_veh-53",
    "2021.09.28.04.07.40_veh-50",
    "2021.09.28.05.46.14_veh-50",
    "2021.09.28.06.03.45_veh-53",
    "2021.09.28.06.24.06_veh-50",
    "2021.09.28.06.53.26_veh-53",
    "2021.09.28.06.59.11_veh-50",
]


def replace_once(source: str, old: str, new: str) -> str:
    if source.count(old) != 1:
        raise RuntimeError("template fragment count differs: " + old[:80])
    return source.replace(old, new, 1)


def main() -> None:
    here = Path(__file__).resolve().parent
    template = here.parent / "d0b06" / "prepare_d0b06_acceptance_evidence_v1.py"
    raw = template.read_bytes()
    if hashlib.sha256(raw).hexdigest() != TEMPLATE_SHA256:
        raise RuntimeError("reviewed d0b06 acceptance assembler SHA-256 differs")
    source = raw.decode("utf-8")

    start = source.index("PARENTS = [")
    end = source.index("FIXED = {", start)
    parents_literal = "PARENTS = [\n" + "".join(
        "    " + repr(parent) + ",\n" for parent in PARENTS
    ) + "]\n"
    source = source[:start] + parents_literal + source[end:]

    source = replace_once(
        source,
        '"runtime_plan": "22ab062e9448c037a8283e9555f24bf92a5eae0b3966944e0e80a62b64352c4e"',
        '"runtime_plan": "5b86fc9f973696bea284cb95a1fc0504cfcd7c4b63e0f21d1b125d4cf8732393"',
    )
    source = replace_once(
        source,
        '"pre_ledger": "b2f829357c4efc040696f5bc66340317a47fc872fa024a83c99cfb348739a2e7"',
        '"pre_ledger": "58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64"',
    )
    source = replace_once(
        source,
        '"post_ledger": "58395a29f5adff25804565e476dbe252d8b5c503f566a65732f95b6220bb9f64"',
        '"post_ledger": "4224a3351c146d8d0ff5b6daddbc8ba501dc90a493c38876233b2f659473310f"',
    )
    source = replace_once(
        source,
        'pre_ledger_pin = pin(ledger_dir / "ledger_revision_000104.json", FIXED["pre_ledger"])\n'
        '    post_ledger_pin = pin(ledger_dir / "ledger_revision_000184.json", FIXED["post_ledger"])',
        'pre_ledger_pin = pin(ledger_dir / "ledger_revision_000184.json", FIXED["pre_ledger"])\n'
        '    post_ledger_pin = pin(ledger_dir / "ledger_revision_000264.json", FIXED["post_ledger"])',
    )
    source = replace_once(source, "26630975477", "26243622819")
    source = replace_once(source, "estimated_wall_seconds\": 6707", "estimated_wall_seconds\": 7366")
    if "d0b06" not in source or "D0B06" not in source:
        raise RuntimeError("template batch markers missing")
    source = source.replace("d0b06", "d0b08").replace("D0B06", "D0B08")

    namespace = {"__name__": "__main__", "__file__": str(Path(__file__).resolve())}
    exec(compile(source, str(Path(__file__).resolve()), "exec"), namespace, namespace)


if __name__ == "__main__":
    main()
