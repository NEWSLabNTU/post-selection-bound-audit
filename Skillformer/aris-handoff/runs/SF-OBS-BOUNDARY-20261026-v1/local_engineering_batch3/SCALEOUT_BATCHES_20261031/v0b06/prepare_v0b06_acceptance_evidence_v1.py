"""Prepare pinned local acceptance evidence for completed v0b06.

This batch-specific adapter mechanically derives the evidence assembler from
the previously used v0b01 V0 assembler.  It never connects to the server and
never opens numeric arrays; the reviewed acceptance validator remains the
authority for the result.
"""
from __future__ import annotations

import hashlib
from pathlib import Path


TEMPLATE_SHA256 = "3ae322e944ac3e0fa6b0466977fd9ea3c4b74f75974fe5d60b618ecf31a58fe6"


def replace_once(source: str, old: str, new: str) -> str:
    if source.count(old) != 1:
        raise RuntimeError("expected exactly one template fragment: " + old[:80])
    return source.replace(old, new, 1)


def main() -> None:
    here = Path(__file__).resolve().parent
    template = here.parent / "v0b01" / "prepare_v0b01_partial_acceptance_evidence_v1.py"
    raw = template.read_bytes()
    if hashlib.sha256(raw).hexdigest() != TEMPLATE_SHA256:
        raise RuntimeError("v0b01 acceptance assembler SHA-256 differs")
    source = raw.decode("utf-8")

    replacements = [
        ('BATCH_ID = "v0b01"', 'BATCH_ID = "v0b06"'),
        ('"runtime_plan": "64b824b36f5a38e659109d35b8e9796d383d2e2b4bfa2a4561223a794410d147"',
         '"runtime_plan": "958d195df93dd2299b06ae00f2ca80288f15d55e729a8711de0679094cec81bd"'),
        ('"pre_ledger": "a19669b7cf0664a5e81902d205a4949118f2574683ce21a751314c0f86281821"',
         '"pre_ledger": "bfc7fb8929b2693a181f16e17ce71d067579b83a87e0adb74606278fc94f41d0"'),
        ('"post_ledger": "8169adf659a4b2ed34e426c30b0827bb8deabad6f07932cdb09017d92a743345"',
         '"post_ledger": "91ff19d236346e9bd68af34df22c74fa9010f93acdf9df568467296b2df2dc3e"'),
        ('"clock": "58c013beed06f35d7ff3d8eefdcb84999dfa186e2331fd39b4be782ca509cbf4"',
         '"clock": "31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056"'),
        ('"receipt_tool": "4c226983129fc221c22fd6dc8e882aef47a007ec2ab2455d9a2f379edf70d863"',
         '"receipt_tool": "03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191"'),
        ('"worker": "0d3bed79c2d58ac18e9ccecdee8c457c1ed31122330538a210f07c8b23013ab0"',
         '"worker": "37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911"'),
        ('output_dir = batch / "LOCAL_ACCEPTANCE_PARTIAL_V1"',
         'output_dir = batch / "LOCAL_ACCEPTANCE_V1"'),
        ('require(accepted == planned[:len(accepted)] and 0 < len(accepted) < len(planned),\n'
         '            "accepted parents are not a proper planned prefix")',
         'require(accepted == planned and len(accepted) > 0,\n'
         '            "accepted parents do not equal the complete plan")'),
        ('require(batch_summary["status"] == "STOPPED_AT_START_CUTOFF"\n'
         '            and isinstance(batch_summary.get("reason"), str)\n'
         '            and batch_summary["reason"], "batch is not a clean cutoff stop")',
         'require(batch_summary["status"] == "COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED"\n'
         '            and batch_summary.get("reason") is None,\n'
         '            "batch is not a clean complete run")'),
        ('ledger_dir / "ledger_revision_000006.json"',
         'ledger_dir / "ledger_revision_000136.json"'),
        ('ledger_dir / "ledger_revision_000066.json"',
         'ledger_dir / "ledger_revision_000240.json"'),
        ('handoff / "tools" / "formal_parent_receipt_v4.py"',
         'handoff / "tools" / "formal_parent_receipt_v6.py"'),
        ('"estimated_physical_read_bytes": 175111285674',
         '"estimated_physical_read_bytes": 52163840984'),
        ('"estimated_rchar_bytes": 1059695722496',
         '"estimated_rchar_bytes": 539852899966'),
        ('"estimated_output_bytes": 8974761984',
         '"estimated_output_bytes": 5392826368'),
        ('"estimated_wall_seconds": 12176',
         '"estimated_wall_seconds": 9996'),
        ('"v0b01 reviewed local planning metrics; these are planning values, "',
         '"v0b06 fixed local planning metrics; these are planning values, "'),
        ('"decision_reference": "user-approved v0b01 plan excludes this parent"',
         '"decision_reference": "v0b06 pre-run ledger projection"'),
        ('output_dir / "V0B01_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"',
         'output_dir / "V0B06_ACCEPTANCE_LEDGER_PLAN_SPEC_V1.json"'),
        ('output_dir / "V0B01_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"',
         'output_dir / "V0B06_FULL_BATCH_ACCEPTANCE_SPEC_V1.json"'),
        ('"schema": "skillformer_v0b01_worker_chain_check_v1"',
         '"schema": "skillformer_v0b06_worker_chain_check_v1"'),
        ('output_dir / "V0B01_WORKER_CHAIN_CHECK_V1.json"',
         'output_dir / "V0B06_WORKER_CHAIN_CHECK_V1.json"'),
    ]
    for old, new in replacements:
        source = replace_once(source, old, new)
    completion_marker = '"completion_mode": "PARTIAL_CUTOFF"'
    if source.count(completion_marker) != 2:
        raise RuntimeError("template completion-mode occurrence count differs")
    source = source.replace(completion_marker, '"completion_mode": "COMPLETE"')

    namespace = {"__name__": "__main__", "__file__": str(Path(__file__).resolve())}
    exec(compile(source, str(Path(__file__).resolve()), "exec"), namespace, namespace)


if __name__ == "__main__":
    main()
