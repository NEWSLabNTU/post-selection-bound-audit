"""Passive NDPNet T1 arguments for the existing K31 parent only.
No imports of the reader, IO, scheduling, releases, credentials, or execution.
The original parent must bind the module versions and the two private consumers.
"""
from __future__ import annotations
from dataclasses import dataclass
import re


@dataclass
class Delivery:
    primary_accepted: bool = False
    supplement_called: bool = False
    supplement_returned: bool = False
    supplement_ack: bool | None = None


def arguments(main, paper1309, receive30, cfg, pin, runtime, out,
              primary, supplement, ledger_refs):
    """Return (seven original k31 arguments, local acknowledgment state).
    ledger_refs comes from the independently bound ledger_refs.json fragment.
    This checks shape and identity, never grants permission or creates a runtime.
    """
    def need(ok):
        if not ok:
            raise ValueError("NDPNet T1 input binding incomplete")

    need(cfg["model"] == "NDPNet" and cfg["scope"] == runtime.scope == "T1")
    need(cfg.get("review_only") is False and out is not None)
    need(isinstance(pin, str) and re.fullmatch("[0-9a-f]{64}", pin))
    need(main.identity(cfg) == pin and callable(primary) and callable(supplement))
    seeds = {"20261006", "20261007", "20261008"}
    need(set(cfg["ledgers"]) == set(ledger_refs) == set(cfg["training_status"]) == seeds)
    for seed, ref in ledger_refs.items():
        b = cfg["ledgers"][seed]
        need(set(ref) == {"manifest", "manifest_sha", "payload", "checkpoint",
                          "accepted", "readback_sha", "S0_F0_sha"})
        need("calibration" not in b and all(b[k] == v for k, v in ref.items()))
        need(cfg["training_status"][seed] in ("available", "pending_absent", "pending_invalid"))
    for key in ("native", "cache", "features", "code"):
        need(cfg[key])
    for key in ("roster", "cache_sha", "features_sha", "order_sha", "folds",
                "train_sha", "source", "clearance", "positive_control"):
        need(isinstance(cfg[key], str) and re.fullmatch("[0-9a-f]{64}", cfg[key]))
    sink = runtime.paper_summary
    need(isinstance(sink, paper1309.PaperSummary) and sink.table is None and sink.rows is None)
    need(getattr(sink, "side21", None) is None)
    state = Delivery()

    def first(scope, binding, model, passing, rows):
        need(not state.primary_accepted and rows is sink.rows)
        need(primary(scope, binding, model, passing, rows) is True)
        state.primary_accepted = True
        return True

    def extra(text):
        need(state.primary_accepted and not state.supplement_called)
        state.supplement_called = True
        result = supplement(text)
        state.supplement_returned = True
        # paper29 ignores the return. A void consumer does not certify persistence.
        if type(result) is bool:
            state.supplement_ack = result
        return result

    receive = receive30.bind(runtime, pin, first, extra)
    return (main, paper1309, cfg, pin, runtime, out, receive), state
