"""Prepare pinned local acceptance evidence for completed v0b07.

This batch-specific adapter derives the evidence assembler from the preserved
v0b06 assembler.  It never connects to the server and never opens numeric
arrays; the reviewed acceptance validator v5 remains authoritative.
"""
from __future__ import annotations

import hashlib
from pathlib import Path


TEMPLATE_SHA256 = "7249d856335930ee5e74e9920f10f5e599deed189b8d3f4060385617fe246bf7"


def replace_once(source: str, old: str, new: str) -> str:
    if source.count(old) != 1:
        raise RuntimeError("expected exactly one template fragment: " + old[:80])
    return source.replace(old, new, 1)


def main() -> None:
    here = Path(__file__).resolve().parent
    template = here.parent / "v0b06" / "prepare_v0b06_acceptance_evidence_v1.py"
    raw = template.read_bytes()
    if hashlib.sha256(raw).hexdigest() != TEMPLATE_SHA256:
        raise RuntimeError("v0b06 acceptance assembler SHA-256 differs")
    source = raw.decode("utf-8")
    replacements = [
        ('BATCH_ID = "v0b06"', 'BATCH_ID = "v0b07"'),
        ('"runtime_plan": "958d195df93dd2299b06ae00f2ca80288f15d55e729a8711de0679094cec81bd"',
         '"runtime_plan": "638da90595ae4800c8dffd483a5ce2cd363dc2f9141d4cc3b662efa96b346976"'),
        ('"pre_ledger": "bfc7fb8929b2693a181f16e17ce71d067579b83a87e0adb74606278fc94f41d0"',
         '"pre_ledger": "91ff19d236346e9bd68af34df22c74fa9010f93acdf9df568467296b2df2dc3e"'),
        ('"post_ledger": "91ff19d236346e9bd68af34df22c74fa9010f93acdf9df568467296b2df2dc3e"',
         '"post_ledger": "309e9c4cc5652f9d949b9b7c65dbd4462b82d5bb8cac545ffea3977db19855d4"'),
        ('"receipt_tool": "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191"',
         '"receipt_tool": "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863"'),
        ('output_dir = batch / "LOCAL_ACCEPTANCE_V1"',
         'output_dir = batch / "LOCAL_ACCEPTANCE_V1"'),
        ('ledger_dir / "ledger_revision_000240.json"',
         'ledger_dir / "ledger_revision_000266.json"'),
        ('ledger_dir / "ledger_revision_000136.json"',
         'ledger_dir / "ledger_revision_000240.json"'),
        ('handoff / "tools" / "formal_parent_receipt_v6.py"',
         'handoff / "tools" / "formal_parent_receipt_v4.py"'),
        ('"estimated_physical_read_bytes": 52163840984',
         '"estimated_physical_read_bytes": 9447563626'),
        ('"estimated_rchar_bytes": 539852899966',
         '"estimated_rchar_bytes": 103188422661'),
        ('"estimated_output_bytes": 5392826368',
         '"estimated_output_bytes": 1035993088'),
        ('"estimated_wall_seconds": 9996',
         '"estimated_wall_seconds": 2044'),
        ('"v0b06 fixed local planning metrics; these are planning values, "',
         '"v0b07 fixed local planning metrics; these are planning values, "'),
        ('"decision_reference": "v0b06 pre-run ledger projection"',
         '"decision_reference": "v0b07 pre-run ledger projection"'),
        ('output_dir / "V0B06_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"',
         'output_dir / "V0B07_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"'),
        ('output_dir / "V0B06_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"',
         'output_dir / "V0B07_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"'),
        ('"schema": "skillformer_v0b06_worker_chain_check_v1"',
         '"schema": "skillformer_v0b07_worker_chain_check_v1"'),
        ('output_dir / "V0B06_WORKER_CHAIN_CHECK_V1.json"',
         'output_dir / "V0B07_WORKER_CHAIN_CHECK_V1.json"'),
    ]
    # The output-directory replacement is deliberately a no-op assertion: the
    # preserved v0b06 directory name is already the desired v0b07 name.
    replacements.remove(('output_dir = batch / "LOCAL_ACCEPTANCE_V1"',
                         'output_dir = batch / "LOCAL_ACCEPTANCE_V1"'))
    for old, new in replacements:
        source = replace_once(source, old, new)

    namespace = {"__name__": "__main__", "__file__": str(Path(__file__).resolve())}
    exec(compile(source, str(Path(__file__).resolve()), "exec"), namespace, namespace)


if __name__ == "__main__":
    main()
