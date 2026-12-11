"""Prepare v0b06 acceptance evidence with the reviewed receipt-v4 parser.

The production receipt was emitted by v6, but the reviewed full-batch
validator requires a parser exposing ``load_receipt``.  Receipt v4 is the
unchanged parser used by earlier accepted batches and can read the compatible
receipt payload.  This adapter preserves V1 evidence and writes a new V2 set.
"""
from __future__ import annotations

import hashlib
from pathlib import Path


V1_SHA256 = "7249d856335930ee5e74e9920f10f5e599deed189b8d3f4060385617fe246bf7"


def replace_once(source: str, old: str, new: str) -> str:
    if source.count(old) != 1:
        raise RuntimeError("expected exactly one V1 fragment: " + old[:80])
    return source.replace(old, new, 1)


def main() -> None:
    here = Path(__file__).resolve().parent
    v1 = here / "prepare_v0b06_acceptance_evidence_v1.py"
    raw = v1.read_bytes()
    if hashlib.sha256(raw).hexdigest() != V1_SHA256:
        raise RuntimeError("v0b06 V1 acceptance assembler SHA-256 differs")
    source = raw.decode("utf-8")
    replacements = [
        ('"receipt_tool": "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191"',
         '"receipt_tool": "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863"'),
        ('handoff / "tools" / "formal_parent_receipt_v6.py"',
         'handoff / "tools" / "formal_parent_receipt_v4.py"'),
        ('output_dir = batch / "LOCAL_ACCEPTANCE_V1"',
         'output_dir = batch / "LOCAL_ACCEPTANCE_V2"'),
        ('output_dir / "V0B06_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"',
         'output_dir / "V0B06_ACCEPTANCE_LEDGER_PLAN_SPEC_V2.json"'),
        ('output_dir / "V0B06_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"',
         'output_dir / "V0B06_FULL_BATCH_ACCEPTANCE_SPEC_V2.json"'),
        ('output_dir / "V0B06_WORKER_CHAIN_CHECK_V1.json"',
         'output_dir / "V0B06_WORKER_CHAIN_CHECK_V2.json"'),
    ]
    for old, new in replacements:
        source = replace_once(source, old, new)
    namespace = {"__name__": "__main__", "__file__": str(Path(__file__).resolve())}
    exec(compile(source, str(Path(__file__).resolve()), "exec"), namespace, namespace)


if __name__ == "__main__":
    main()
