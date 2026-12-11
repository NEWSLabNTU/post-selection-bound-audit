# -*- coding: utf-8 -*-
"""Collect the Q1 (and Q1c) results and build the Q lock (package 2b; PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 4.3,
4.4 and 6.2, design PASS CODEX_REVIEW_ATTEMPT20).

- Reads the ledger's CURRENT versions (attempt_ledger_v2, chain verified) of the six Q1 rows and the six Q1c rows, the
  registered tier-B rulings and, when given, the user's Q lock ruling. A row with a pending launch is reported and
  forbids a decided lock (its history does not yet show the launched attempt).
- Runs lock_q_grid_v3.build_lock. A decided lock is verified (verify_lock) and registered with q_lock_registry_v1;
  a pending record is kept with record_pending. If a lock is already registered, the rebuilt lock must equal it byte
  for byte (the ledger refuses Q1 events after registration), else stop and report.
- Writes, exclusively, into a new folder: lock.json or pending.json, results.json (per row: segment, class,
  closeout, stop_reason, history SHA, gate values and the verified V0 points carried by the history's gate_inputs,
  which come from artifacts v8's verified result through C7), REPORT.zh.md, COLLECT_MANIFEST.json.
- Never reads B, A, test splits or snapshots (D7). The U approval is recomputed from local copies of the plan's
  pinned U sources.
config: {schema skillformer_q1_collect_config_v1, ledger_root, plan {path, sha256}, u_local {compute_u, confirmation,
amendment_excerpt: {path, sha256}} (SHA = the plan's pins), rulings {path, sha256}|null ({run_id: {attempt_id:
ruling}}), q_ruling {path, sha256}|null}
usage: python -I -B q1_results_collect_v1.py <config.json> <out folder (must not exist)>
"""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
FORMAL = HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1"
for _path in (str(FORMAL), str(HERE)):
    if _path not in sys.path:
        sys.path.insert(0, _path)

import attempt_ledger_v2 as ledger  # noqa: E402
import e_attempt_schema_v2 as sch  # noqa: E402
import e_roster_v2 as roster  # noqa: E402
import eng_gates_v3 as gates  # noqa: E402
import lock_q_grid_v3 as qlock  # noqa: E402
import q_lock_registry_v1 as registry  # noqa: E402
from formal_data_boundary_v3 import canonical, digest  # noqa: E402
from u_approval_check_v2 import check_u_approval  # noqa: E402

CONFIG_SCHEMA = "skillformer_q1_collect_config_v1"
RESULTS_SCHEMA = "skillformer_q1_results_v1"
MANIFEST_SCHEMA = "skillformer_q1_collect_manifest_v1"
CONFIG_KEYS = frozenset({"schema", "ledger_root", "plan", "u_local", "rulings", "q_ruling"})
SEGMENTS = ("Q1", "Q1c")


class CollectError(ValueError):
    """A refused input or state: nothing is written."""


def require(ok, message):
    if not ok:
        raise CollectError(message)


def _pinned(item, label):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"} and isinstance(item["path"], str),
            label + " reference differs")
    raw = Path(item["path"]).read_bytes()
    require(hashlib.sha256(raw).hexdigest() == item["sha256"], label + " bytes differ from their SHA")
    return raw


def load(config):
    require(isinstance(config, dict) and set(config) == CONFIG_KEYS and config["schema"] == CONFIG_SCHEMA,
            "config keys or schema differ")
    plan_raw = _pinned(config["plan"], "plan")
    plan = sch.strict_loads(plan_raw)
    require(canonical(plan) == plan_raw and plan.get("schema") == roster.PLAN_SCHEMA_E and plan.get("branch") == "Q",
            "not a canonical v3 Q plan")
    plan_sha = digest(plan_raw)
    u_local = config["u_local"]
    require(isinstance(u_local, dict) and set(u_local) == set(plan["u_sources"]), "u_local names differ")
    raws = {}
    for name, item in u_local.items():
        require(item.get("sha256") == plan["u_sources"][name]["sha256"], "local %s is not the plan's pin" % name)
        raws[name] = _pinned(item, name)
    approval = check_u_approval(raws["compute_u"], raws["confirmation"], plan["branch"], plan["U"],
                                raws["amendment_excerpt"])
    rulings = {}
    if config["rulings"] is not None:
        rulings = sch.strict_loads(_pinned(config["rulings"], "tier-B rulings"))
        require(isinstance(rulings, dict), "tier-B rulings are not an object")
    q_ruling = None if config["q_ruling"] is None else _pinned(config["q_ruling"], "Q lock ruling")
    return plan_raw, plan, plan_sha, approval, rulings, q_ruling


def collect(config):
    plan_raw, plan, plan_sha, approval, rulings, q_ruling = load(config)
    root = config["ledger_root"]
    histories, pendings, segs = {}, {}, {}
    for segment in SEGMENTS:
        led = ledger.Ledger(root, roster.PLAN_SCHEMA_E, plan_sha, segment, plan["attention"])
        for row in plan["segments"][segment]["rows"]:
            history, pending, _ = led.state(row, rulings.get(row["run_id"]))
            histories.setdefault(segment, {})[row["run_id"]] = history
            if pending is not None:
                pendings[row["run_id"]] = pending["attempt_id"]
            segs[row["run_id"]] = segment
    q1_rulings = {rid: value for rid, value in rulings.items() if rid in histories["Q1"]}
    q1c_rulings = {rid: value for rid, value in rulings.items() if rid in histories["Q1c"]}
    require(set(rulings) == set(q1_rulings) | set(q1c_rulings), "rulings name a run outside Q1 and Q1c")
    lock_raw, record = qlock.build_lock(plan_raw, plan_sha, approval, histories["Q1"], q1_rulings or None, q_ruling)
    decided = record["schema"] == qlock.SCHEMA_LOCK
    q1_pending = sorted(rid for rid in pendings if segs[rid] == "Q1")
    require(not (decided and q1_pending), "a Q1 row has a pending launch: no decided lock (report): %s" % q1_pending)
    if decided:
        qlock.verify_lock(plan_raw, plan_sha, approval, lock_raw, histories["Q1"], q1_rulings or None, q_ruling)
        existing = registry.registered(root, plan_sha)
        require(existing is None or existing[0] == lock_raw,
                "the registered lock differs from the lock rebuilt now: stop and report")
    q1c = gates.classify_segment(plan_raw, plan_sha, approval, "Q1c", histories["Q1c"], q1c_rulings or None)
    q1 = gates.classify_segment(plan_raw, plan_sha, approval, "Q1", histories["Q1"], q1_rulings or None)
    rows = {}
    for segment, result in (("Q1", q1), ("Q1c", q1c)):
        for rid, out in result["runs"].items():
            attempts = histories[segment][rid]["attempts"]
            gate_inputs = attempts[-1].get("gate_inputs") if attempts else None
            rows[rid] = {"segment": segment, "class": out["class"], "closeout": out["closeout"],
                         "stop_reason": out["stop_reason"], "gates": out["gates"], "gate_inputs": gate_inputs,
                         "pending_launch": pendings.get(rid),
                         "history_sha256": digest(canonical(histories[segment][rid]))}
    results = {"schema": RESULTS_SCHEMA, "e_plan_sha256": plan_sha, "U": plan["U"], "lock_schema": record["schema"],
               "lock_sha256": digest(lock_raw), "decision": record["decision"], "rows": rows,
               "q1c_stop_or_pending": sorted(rid for rid, row in rows.items()
                                              if row["segment"] == "Q1c" and row["closeout"] != "PASS")}
    return lock_raw, record, canonical(results), results


def _report(record, results):
    lines = ["# Q1 / Q1c 结果汇总（只含 V0 证据）", "",
             "- 计划 SHA：`%s`；U = %d" % (results["e_plan_sha256"], results["U"]),
             "- 锁定结果：**%s**（%s）" % (record["decision"],
                                         "已决定的锁" if record["schema"] == qlock.SCHEMA_LOCK else "未决记录，任何闸门都不接受"), ""]
    if record["schema"] == qlock.SCHEMA_PENDING:
        lines.append("- 停止原因：`%s`" % json.dumps(record["reasons"], ensure_ascii=False))
        lines.append("- 未决的行：`%s`" % json.dumps(record["unresolved"], ensure_ascii=False))
        lines.append("")
    lines += ["| run | 段 | 类别 | 收尾 | 停止原因 | 第 0 步 V0 | 末尾 5 点中位数 |", "|---|---|---|---|---|---|---|"]
    for rid, row in sorted(results["rows"].items()):
        gates_ = row["gates"] or {}
        lines.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            rid, row["segment"], row["class"], row["closeout"], row["stop_reason"] or "",
            gates_.get("step0_V0", ""), gates_.get("median_last5_V0", "")))
    if results["q1c_stop_or_pending"]:
        lines += ["", "- Q1c 未通过或未决的行：%s。第二段要等它们收尾，或等你逐行给出书面的放行决定。"
                  % ", ".join(results["q1c_stop_or_pending"])]
    return ("\n".join(lines) + "\n").encode("utf-8")


def write(config_raw, out):
    out = Path(out)
    require(not out.exists(), "the out folder exists")
    config = json.loads(config_raw)
    lock_raw, record, results_raw, results = collect(config)
    root, plan_sha = config["ledger_root"], results["e_plan_sha256"]
    out.mkdir(parents=True)
    name = "lock.json" if record["schema"] == qlock.SCHEMA_LOCK else "pending.json"
    files = {name: lock_raw, "results.json": results_raw, "REPORT.zh.md": _report(record, results)}
    for fname, raw in files.items():
        with (out / fname).open("xb") as handle:
            handle.write(raw)
    q_ruling = None if config["q_ruling"] is None else _pinned(config["q_ruling"], "Q lock ruling")
    if record["schema"] == qlock.SCHEMA_LOCK:
        registered = registry.register_lock(root, plan_sha, lock_raw, q_ruling)
    else:
        registered = registry.record_pending(root, plan_sha, lock_raw)[0]
    manifest = {"schema": MANIFEST_SCHEMA, "config_sha256": hashlib.sha256(config_raw).hexdigest(),
                "files": {fname: digest(raw) for fname, raw in files.items()}, "registry": registered,
                "tool_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    with (out / "COLLECT_MANIFEST.json").open("xb") as handle:
        handle.write(canonical(manifest))
    return manifest


def main(argv):
    if len(argv) != 2:
        raise SystemExit(__doc__)
    print(json.dumps(write(Path(argv[0]).read_bytes(), argv[1]), indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
