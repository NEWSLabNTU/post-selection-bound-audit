# -*- coding: utf-8 -*-
"""finish_proven_withdraw_v1j (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, design PASS CODEX_REVIEW_ATTEMPT64).
Derived from the frozen finish_proven_withdraw_v1i (fb7cef10...) by P2J_BUILD_PARTS/derive_chain_s2ej.py.
Changes: the chain path CHAIN_S2EI -> CHAIN_S2EJ and the common/runner v26i -> v26j imports; the docstring below still names the modules it was written for; nothing else.
Predecessor text follows.

finish_proven_withdraw_v1i (chain s2ei: watchdog receipt budget; package 2i, 2026-11-17; PACKAGE2I_RECEIPT_BUDGET_DESIGN_V2.md section 2, design PASS CODEX_REVIEW_ATTEMPT57).
Derived from the frozen finish_proven_withdraw_v1 (4d0f2f51...) by P2I_BUILD_PARTS/derive_chain_s2ei.py.
Changes: the chain path CHAIN_S2EF -> CHAIN_S2EI and the common/runner v26f -> v26i imports (design V2 B1, 2.2); the docstring below still names the s2ef modules it was written for; nothing else.
Predecessor text follows.

finish_proven_withdraw_v1 (package 2f, 2026-11-16; PACKAGE2F_LAUNCH_FIX_DESIGN_V3.md section 3A, design PASS
CODEX_REVIEW_ATTEMPT42).

Local entry point that finishes the ledger withdrawals of an already-recorded, proof-bearing chain-s2ef launch result
after gate v26f stopped between its policy write and the end of its ledger step (record-result cannot be repeated:
gate lines 196-197). It is separate from the legacy recovery tool recover_nonstart_v1: no error-string list, no
readback, no probe, no policy write, no SSH.

Checks (any failure refuses; nothing is written before all pass):
- chain: the launch plan loads through common v26f (validate_plan: chain_sha256 equals chain s2ef's chain_pins);
- policy entry (the recorded released and locked state): schema, entry, plan pin and chain equal the plan's; status
  LAUNCH_REFUSED, completed_action task-launch, remote_occupancy RELEASED_NEVER_STARTED, execution_forbidden true, no
  true switch, no active action; launch_result.never_started is the accepted proof; result_summary_sha256 equals
  SHA(SUMMARY.json);
- record: runner v26f record_result reproduces the entry's recorded evidence exactly (the proof included); summary
  status LAUNCH_REFUSED, ledger_launch_registered true, transport_started true;
- ledger rows: common v26f proven_withdraw classifies every row before writing (pending for this launch -> withdraw;
  already withdrawn by this same summary SHA -> done; anything else refuses).
Writes: only the still-pending rows, through common v26f proven_withdraw (the function gate v26f uses).
usage: python -I -B finish_proven_withdraw_v1.py <bindings folder with LAUNCH_FINAL.json> [--policy P]
       [--ledger-root L]   (a policy copy needs its own ledger root; the live policy uses the project ledger)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "CHAIN_S2EJ"))
import a4_action_common_v26j as c  # noqa: E402
from a4_action_wire_v3 import require  # noqa: E402

NEVER_STARTED = {"schema": "skillformer_a4_detached_never_started_v1", "phase": "PIDFD_PREFLIGHT",
                 "task_root_absent": True, "marker_child_spawned": False}


def _exact_proof(proof):
    return (isinstance(proof, dict) and set(proof) == set(NEVER_STARTED) and proof["schema"] == NEVER_STARTED["schema"]
            and proof["phase"] == "PIDFD_PREFLIGHT" and proof["task_root_absent"] is True
            and proof["marker_child_spawned"] is False)


def finish(bindings, policy_path, ledger_root=None):
    policy_path = Path(policy_path).resolve()
    if policy_path == c.LIVE_POLICY.resolve():
        require(ledger_root is None, "the live policy uses the project ledger")
        ledger_root = c.LEDGER_ROOT
    else:
        require(ledger_root is not None, "a policy copy needs its own ledger root")
        ledger_root = Path(ledger_root).resolve()
    launch_path = (Path(bindings) / "LAUNCH_FINAL.json").resolve()
    plan_pin = {"path": str(launch_path), "sha256": c.sha(launch_path)}
    plan = c.load_plan(plan_pin)  # validate_plan: chain s2ef only
    require(plan["action"] == "task-launch", "the finisher takes a task-launch plan")
    name = c.entry_name(plan["entry"])
    all_policy, _ = c.read_policy(policy_path)
    entry = all_policy.get(name)
    require(isinstance(entry, dict) and entry.get("schema") == c.ENTRY_SCHEMA and entry.get("entry") == name
            and entry.get("plan") == plan_pin and entry.get("chain_sha256") == plan["chain_sha256"],
            "policy entry/plan/chain binding differs")
    require(entry.get("status") == "LAUNCH_REFUSED" and entry.get("completed_action") == "task-launch"
            and entry.get("remote_occupancy") == "RELEASED_NEVER_STARTED" and entry.get("execution_forbidden") is True
            and entry.get("active_action") is None and entry.get("active_approval") is None
            and not any(value is True for key, value in entry.items() if key.endswith("_authorized")),
            "the launch entry is not the recorded released and locked LAUNCH_REFUSED result")
    proof = (entry.get("launch_result") or {}).get("never_started")
    require(_exact_proof(proof), "the recorded launch result carries no accepted never-started proof")
    record = c.record_path(plan, plan_pin, policy_path)
    summary_path = record / "SUMMARY.json"
    require(summary_path.is_file(), "the launch record has no SUMMARY.json")
    summary_pin = {"path": str(summary_path.resolve()), "sha256": c.sha(summary_path)}
    require(summary_pin["sha256"] == entry.get("result_summary_sha256"), "the summary differs from the recorded one")
    summary = c.json_pin(summary_pin)
    require(summary.get("status") == "LAUNCH_REFUSED" and summary.get("ledger_launch_registered") is True
            and summary.get("transport_started") is True,
            "the summary is not a registered, transported LAUNCH_REFUSED launch")
    import a4_action_runner_v26j as runner
    target, marker = runner.target_and_marker(all_policy, plan)
    evidence = runner.record_result(record, plan, plan_pin, summary, target_plan=target, marker=marker,
                                    launch_sha=None)
    require(evidence and all(entry.get(key) == value for key, value in evidence.items()),
            "the re-verified launch record differs from the recorded result")
    require(evidence.get("launch_result", {}).get("never_started") == proof, "the re-verified proof differs")
    result = c.proven_withdraw(plan, name, summary_pin["sha256"], proof, ledger_root)
    return {"schema": "skillformer_s2_finish_proven_withdraw_v1", "entry": name, "plan_sha256": plan_pin["sha256"],
            "summary_sha256": summary_pin["sha256"], "policy": str(policy_path), "ledger_root": str(ledger_root),
            "withdrawn": result["withdrawn"], "already_done": result["already_done"]}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bindings", type=Path)
    parser.add_argument("--policy", type=Path, default=c.LIVE_POLICY)
    parser.add_argument("--ledger-root", type=Path)
    args = parser.parse_args(argv)
    try:
        out = finish(args.bindings, args.policy, args.ledger_root)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"refused": str(exc) or type(exc).__name__}, sort_keys=True))
        return 2
    print(c.canonical(out).decode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
