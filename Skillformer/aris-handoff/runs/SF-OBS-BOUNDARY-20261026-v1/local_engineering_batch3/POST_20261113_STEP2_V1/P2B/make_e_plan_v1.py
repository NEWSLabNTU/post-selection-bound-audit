# -*- coding: utf-8 -*-
"""Generate the whole-branch batch-E plan (package 2b; PACKAGE2B_DESIGN_ADDENDUM_V3.md section 6.1, design PASS
CODEX_REVIEW_ATTEMPT20).

- Input: a config naming the three U approval sources (compute_u_v4 output, the user's U confirmation, the amendment
  v6.1 excerpt), each with its server path (what the plan pins and the server entry reads), its SHA-256 and a local
  copy (what this tool verifies). u_approval_check_v2 runs on the local bytes; the plan's branch and U are the
  approval's.
- Output: skillformer_e_plan_v3 (e_roster_v2), branch Q, attention qk_rms, every row of every Q segment from
  e_roster_v2.expected_rows (Q1, Q1c, both stage-2 lists, both E-det segments), never hand-filled. Run ids
  ^[a-z0-9_]{1,24}$: <seg>_<h>_<q>_<lr>_<seed>[_lo|_lr]; E-det rows <seg>_pa / _pb / _so. The plan passes
  e_roster_v2.check_plan_roster before it is written.
- `register`: registers every row of every segment once with attempt_ledger_v2.register_plan (explicit empty
  histories, including the path not taken).
usage: python -I -B make_e_plan_v1.py <config.json> <out folder (must not exist)>
       python -I -B make_e_plan_v1.py register <out folder> <ledger root>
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

import e_attempt_schema_v2 as sch  # noqa: E402
import e_roster_v2 as roster  # noqa: E402
from formal_data_boundary_v3 import canonical, digest  # noqa: E402
from u_approval_check_v2 import check_u_approval  # noqa: E402

CONFIG_SCHEMA = "skillformer_make_e_plan_config_v1"
MANIFEST_SCHEMA = "skillformer_make_e_plan_manifest_v1"
CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"
PURPOSE_E = "engineering_coverage_E"
SOURCE_NAMES = ("compute_u", "confirmation", "amendment_excerpt")
SOURCE_KEYS = frozenset({"server_path", "sha256", "local_path"})
SEG_TAG = {"Q1": "q1", "Q1c": "q1c", "Q2a": "q2a", "Q2b": "q2b", "Edet_Qa": "edqa", "Edet_Qb": "edqb"}
HEAD_TAG = {roster.R: "r", roster.O: "o", roster.J: "j"}
Q_TAG = {"full": "f", "ego_only": "eo", "ego_map": "em"}
LR_TAG = {1e-3: "1e3", 3e-4: "3e4", 1e-4: "1e4", 3e-5: "3e5"}
ROLE_SUFFIX = {"low_end": "_lo", "low_end_reference": "_lr"}
EDET_TAG = {"edet_pair_a": "pa", "edet_pair_b": "pb", "edet_solo": "so"}


class MakePlanError(ValueError):
    """A refused input: nothing is written."""


def require(ok, message):
    if not ok:
        raise MakePlanError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def run_id(segment, row):
    seg = SEG_TAG[segment]
    if row["role"] in EDET_TAG:
        return "%s_%s" % (seg, EDET_TAG[row["role"]])
    return "%s_%s_%s_%s_%d%s" % (seg, HEAD_TAG[row["head"]], Q_TAG[row["q"]], LR_TAG[row["learning_rate"]],
                                 row["seed"], ROLE_SUFFIX.get(row["role"], ""))


def _five(row):
    return (row["q"], row["head"], row["learning_rate"], row["seed"], row["updates"])


def segment_rows(segment, U):
    """Plan rows of one segment (exact ROW_KEYS), with low-end references resolved to run ids."""
    expected = roster.expected_rows("Q", segment, U)
    ids = [run_id(segment, row) for row in expected]
    require(len(set(ids)) == len(ids), "run ids collide in segment " + segment)
    by_five = {}
    for rid, row in zip(ids, expected):
        if row["role"] in ("main", "low_end_reference"):
            by_five.setdefault(_five(row), []).append(rid)
    rows = []
    for rid, row in zip(ids, expected):
        ref = None
        if row["role"] == "low_end":
            ref_five = (row["reference"]["q"], row["reference"]["head"], row["reference"]["learning_rate"],
                        row["reference"]["seed"], row["reference"]["updates"])
            require(len(by_five.get(ref_five, [])) == 1, "the low-end reference is missing or ambiguous")
            ref = by_five[ref_five][0]
        rows.append({"run_id": rid, "q": row["q"], "head": row["head"], "learning_rate": row["learning_rate"],
                     "seed": row["seed"], "updates": row["updates"], "role": row["role"], "reference_run_id": ref})
    return sorted(rows, key=lambda item: item["run_id"])


def build(config):
    require(isinstance(config, dict) and set(config) == {"schema", "branch", "u_sources"}
            and config["schema"] == CONFIG_SCHEMA and config["branch"] == "Q", "config keys, schema or branch differ")
    sources = config["u_sources"]
    require(isinstance(sources, dict) and set(sources) == set(SOURCE_NAMES), "u_sources differ")
    local = {}
    for name in SOURCE_NAMES:
        item = sources[name]
        require(isinstance(item, dict) and set(item) == SOURCE_KEYS and isinstance(item["server_path"], str)
                and item["server_path"].startswith("/") and isinstance(item["local_path"], str),
                "u_sources.%s differs" % name)
        raw = Path(item["local_path"]).read_bytes()
        require(sha(raw) == item["sha256"], "the local copy of %s differs from its SHA" % name)
        local[name] = raw
    u = sch.strict_loads(local["compute_u"])
    U = u.get("U") if isinstance(u, dict) else None
    approval = check_u_approval(local["compute_u"], local["confirmation"], "Q", U, local["amendment_excerpt"])
    require(approval["selected_candidate"] == "Q", "the approved candidate is not Q")
    plan = {"schema": roster.PLAN_SCHEMA_E, "contract_id": CONTRACT, "purpose": PURPOSE_E, "branch": "Q",
            "attention": roster.ATTENTION["Q"], "U": approval["U"],
            "roster_tool_sha256": sha((HERE / "e_roster_v2.py").read_bytes()),
            "u_sources": {name: {"path": sources[name]["server_path"], "sha256": sources[name]["sha256"]}
                          for name in SOURCE_NAMES},
            "segments": {segment: {"rows": segment_rows(segment, approval["U"])} for segment in roster.SEGMENTS["Q"]}}
    roster.check_plan_roster(plan, approval)
    for segment in roster.SEGMENTS["Q"]:
        for row in plan["segments"][segment]["rows"]:
            require(roster.RUN_ID_RE.fullmatch(row["run_id"]) is not None, "run id too long: " + row["run_id"])
    raw = canonical(plan)
    return raw, approval


def write(config_raw, out):
    out = Path(out)
    require(not out.exists(), "the out folder exists")
    config = json.loads(config_raw)
    plan_raw, approval = build(config)
    out.mkdir(parents=True)
    with (out / "e_plan.json").open("xb") as handle:
        handle.write(plan_raw)
    manifest = {"schema": MANIFEST_SCHEMA, "config_sha256": sha(config_raw), "e_plan_sha256": digest(plan_raw),
                "U": approval["U"], "tool_sha256": sha(Path(__file__).read_bytes())}
    with (out / "MAKE_E_PLAN_MANIFEST.json").open("xb") as handle:
        handle.write(canonical(manifest))
    return manifest


def register(out, ledger_root):
    import attempt_ledger_v2 as ledger  # noqa: E402
    plan_raw = (Path(out) / "e_plan.json").read_bytes()
    plan = sch.strict_loads(plan_raw)
    require(canonical(plan) == plan_raw and plan.get("schema") == roster.PLAN_SCHEMA_E, "not a v3 E plan")
    plan_sha = digest(plan_raw)
    count = 0
    for segment in roster.SEGMENTS[plan["branch"]]:
        led = ledger.Ledger(ledger_root, roster.PLAN_SCHEMA_E, plan_sha, segment, plan["attention"])
        for row in plan["segments"][segment]["rows"]:
            led.register_plan(row)
            count += 1
    return {"e_plan_sha256": plan_sha, "rows_registered": count}


def main(argv):
    if len(argv) == 3 and argv[0] == "register":
        print(json.dumps(register(argv[1], argv[2]), indent=1))
        return 0
    if len(argv) != 2:
        raise SystemExit(__doc__)
    print(json.dumps(write(Path(argv[0]).read_bytes(), argv[1]), indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
