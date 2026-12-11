# -*- coding: utf-8 -*-
"""u_extension_view_v2 (2026-11-15; P2D_CARRY_FORWARD_V1 item 1, code review CODEX_REVIEW_ATTEMPT33 NB5). Derived from
the frozen u_extension_view_v1 (6f2c0b3c...) by P2D_BUILD_PARTS/derive_view_v2.py. Changes: bind also compares the
check record's amendment_excerpt_sha256 with the confirmed v6.2 constant (every check field is now re-derived and
compared or pinned); the check and binding schemas are v2. Nothing else changes.

Predecessor text follows.

The computation view for amendment v6.2 and its binding to the frozen compute_u_v4 (package 2d, 2026-11-15;
PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.6, design PASS CODEX_REVIEW_ATTEMPT32; carry-forward P2D_DESIGN_CARRY_FORWARD_V1
items 1, 3, 4). Local only: no SSH, no policy write.

view <bundle INPUTS.json> <ledger root> <entries root> <out folder (new)>
  1. the bundle (build_u_inputs_v1t) histories must be byte-equal to the ledger's current histories (attempt_ledger_v1t,
     every ruling applied; no pending launch); the authoritative ledger is never changed;
  2. exactly one time-limit extension record exists, for the ORIGINAL attempt of ucal_out_1001, valid under
     e_attempt_schema_v1t (its constants bind plan, attempt, request, stages and the failure record SHA);
  3. the ORIGINAL evidence is re-verified from the entries and the failure record bytes (prepare_step2_v1t
     verify_original_evidence: one implementation for admission and for U);
  4. refused while the ORIGINAL attempt is still the last attempt of ucal_out_1001 (no view and no U before a later
     attempt exists);
  5. writes the view: every history byte-equal except ucal_out_1001 without the ORIGINAL attempt (no renumbering; every
     later attempt and failure stays), the rulings without the extension record (tier-B rulings unchanged), plan, runs
     and schema byte-equal; and U_EXTENSION_CHECK.json.
bind <check> <snapshot> <compute_u output> <report> <out json (new)>
  1. re-validates the check: the view files still have their recorded bytes and steps 1-5 reproduce the same view from
     the recorded bundle, ledger and entries (a changed source refuses);
  2. re-executes the genuine frozen compute_u_v4.compute(snapshot, view) in this process (its file SHA must equal
     u_approval_check_v2.COMPUTE_U_V4_SHA256; it loads its own pinned 2a modules) and requires the raw output and the
     canonical report byte-equal to the given files (round 1 B1);
  3. cross-checks calibration_arm with the view: each row's last_attempt_id is the view's last attempt (never the ORIGINAL
     attempt for ucal_out_1001) and retries_used equals the view's prior INFRA_OOM_EVIDENCE count;
  4. writes U_EXTENSION_BINDING.json. A bound STOPPED_REPORT is still no U; the user's confirmation comes after.
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEP2 = HERE.parent
P1 = STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"

CHECK_SCHEMA = "skillformer_u_extension_check_v2"
BINDING_SCHEMA = "skillformer_u_extension_binding_v2"
CHECK_KEYS = frozenset({"schema", "bundle", "ledger_root", "entries_root", "ledger_histories_sha256", "view",
                        "removed", "extension_record_sha256", "amendment_excerpt_sha256"})


class ViewError(ValueError):
    """Refused: nothing is written."""


def require(ok, message):
    if not ok:
        raise ViewError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def _modules():
    import attempt_ledger_v1t as L
    import e_attempt_schema_v1t as sch
    import e_roster_v1 as roster
    import prepare_step2_v1t as prep
    from formal_data_boundary_v3 import canonical
    return L, sch, roster, prep, canonical


def _pinned(item, label):
    require(isinstance(item, dict) and set(item) == {"path", "sha256"}, label + ": pin fields differ")
    path = Path(item["path"])
    require(path.is_absolute() and path.is_file(), label + ": pinned file missing")
    raw = path.read_bytes()
    require(sha(raw) == item["sha256"], label + ": file differs from its pin")
    return raw


def derive_view(bundle_path, ledger_root, entries_root):
    """Steps 1-4: (bundle, plan, histories, rulings, view histories, view rulings, removed facts, extension SHA)."""
    L, sch, roster, prep, canonical = _modules()
    bundle_raw = Path(bundle_path).read_bytes()
    bundle = sch.strict_loads(bundle_raw)
    require(isinstance(bundle, dict) and canonical(bundle) == bundle_raw
            and set(bundle) == {"schema", "plan", "histories", "rulings", "runs"}
            and bundle["schema"] == "skillformer_u_calibration_inputs_v1", "the bundle is not a canonical inputs bundle")
    plan_raw = _pinned(bundle["plan"], "calibration plan")
    plan = sch.strict_loads(plan_raw)
    plan_sha = sha(plan_raw)
    o = sch.ORIGINAL
    require(plan_sha == o["plan_sha256"], "the bundle's plan is not the original calibration plan")
    rows = {row["run_id"]: row for row in plan["rows"]}
    hist_raw = _pinned(bundle["histories"], "histories")
    histories = sch.strict_loads(hist_raw)
    require(bundle["rulings"] is not None, "the bundle carries no rulings: the extension record is missing")
    rulings = sch.strict_loads(_pinned(bundle["rulings"], "rulings"))
    require(isinstance(histories, dict) and set(histories) == set(rows) and isinstance(rulings, dict)
            and set(rulings) <= set(rows), "histories or rulings do not name the calibration rows")
    led = L.Ledger(ledger_root, roster.PLAN_SCHEMA_UCAL, plan_sha, roster.CALIBRATION_SEGMENT,
                   roster.CALIBRATION_ATTENTION, None)
    for rid, row in rows.items():
        now, pending, _ = led.state(row, rulings.get(rid))
        require(pending is None and canonical(now) == canonical(histories[rid]),
                rid + ": the bundle history is not the ledger's current history (or a launch is pending)")
    extensions = [(rid, aid, rec) for rid, items in rulings.items() for aid, rec in (items or {}).items()
                  if sch.is_extension(rec)]
    require(len(extensions) == 1 and extensions[0][0] == o["run_id"] and extensions[0][1] == o["attempt_id"],
            "exactly one time-limit extension record, for the original attempt, is required")
    _, _, extension = extensions[0]
    attempts = histories[o["run_id"]]["attempts"]
    positions = [i for i, a in enumerate(attempts) if a["attempt_id"] == o["attempt_id"]]
    require(len(positions) == 1, "the original attempt is not in ucal_out_1001's history exactly once")
    original = attempts[positions[0]]
    require(sch.validate_ruling(extension, original) == sch.EXTENSION_VALUE, "the extension does not validate")
    prep.verify_original_evidence(str(entries_root), sch)
    require(positions[0] != len(attempts) - 1,
            "the original attempt is still the last attempt of ucal_out_1001: no view and no U before a later attempt")
    view_histories = copy.deepcopy(histories)
    view_histories[o["run_id"]]["attempts"] = [a for a in attempts if a["attempt_id"] != o["attempt_id"]]
    require(len(view_histories[o["run_id"]]["attempts"]) == len(attempts) - 1, "the view removed more than one attempt")
    view_rulings = copy.deepcopy(rulings)
    del view_rulings[o["run_id"]][o["attempt_id"]]
    if not view_rulings[o["run_id"]]:
        del view_rulings[o["run_id"]]
    for rid in rows:  # every other history and ruling byte-equal (carry-forward item 3)
        if rid != o["run_id"]:
            require(canonical(view_histories[rid]) == canonical(histories[rid])
                    and canonical(view_rulings.get(rid) or {}) == canonical(rulings.get(rid) or {}),
                    rid + ": the view changed a row it must not touch")
    removed = {"run_id": o["run_id"], "attempt_id": o["attempt_id"], "request_sha256": o["request_sha256"],
               "failure_record_sha256": o["failure_record_sha256"], "stage1": o["stage1"], "stage2": o["stage2"],
               "eligibility": {"failure_class": o["failure_class"], "failure_kind": o["failure_kind"],
                               "error": o["error"], "phase": o["failure_file_phase"],
                               "failure_evidence": o["failure_evidence"]}}
    return (bundle, bundle_raw, hist_raw, view_histories, view_rulings, removed, sha(canonical(extension)))


def _view_files(bundle, view_histories, view_rulings, out, canonical):
    """{name: bytes} of the view: histories, rulings (or none) and INPUTS.json with only those two pins replaced."""
    out = Path(out).resolve()
    h_raw = canonical(view_histories)
    files = {"histories.json": h_raw}
    r_pin = None
    if view_rulings:
        r_raw = canonical(view_rulings)
        files["rulings.json"] = r_raw
        r_pin = {"path": str(out / "rulings.json"), "sha256": sha(r_raw)}
    inputs = dict(bundle, histories={"path": str(out / "histories.json"), "sha256": sha(h_raw)}, rulings=r_pin)
    files["INPUTS.json"] = canonical(inputs)
    return files


def view(bundle_path, ledger_root, entries_root, out):
    _, sch, _, _, canonical = _modules()
    out = Path(out)
    require(not out.exists(), "the output folder exists already")
    bundle, bundle_raw, hist_raw, vh, vr, removed, ext_sha = derive_view(bundle_path, ledger_root, entries_root)
    files = _view_files(bundle, vh, vr, out, canonical)
    out.mkdir(parents=True)
    for name, raw in files.items():
        with (out / name).open("xb") as handle:
            handle.write(raw)
    check = {"schema": CHECK_SCHEMA,
             "bundle": {"path": str(Path(bundle_path).resolve()), "sha256": sha(bundle_raw)},
             "ledger_root": str(Path(ledger_root).resolve()), "entries_root": str(Path(entries_root).resolve()),
             "ledger_histories_sha256": sha(hist_raw),
             "view": {name: {"path": str((out / name).resolve()), "sha256": sha(raw)} for name, raw in files.items()},
             "removed": removed, "extension_record_sha256": ext_sha,
             "amendment_excerpt_sha256": sch.V62_EXCERPT_SHA256}
    raw = canonical(check)
    with (out / "U_EXTENSION_CHECK.json").open("xb") as handle:
        handle.write(raw)
    return out / "U_EXTENSION_CHECK.json", sha(raw)


def _frozen_compute_u():
    """The genuine frozen compute_u_v4 (by file SHA against u_approval_check_v2's pin), never a t derivative."""
    import compute_u_v4 as cu
    import u_approval_check_v2 as uac
    require(Path(cu.__file__).resolve() == (STEP2 / "compute_u_v4.py").resolve()
            and sha((STEP2 / "compute_u_v4.py").read_bytes()) == uac.COMPUTE_U_V4_SHA256,
            "compute_u_v4 is not the frozen tool u_approval_check_v2 pins")
    return cu


def bind(check_path, snapshot, output_path, report_path, out):
    _, sch, _, _, canonical = _modules()
    require(not Path(out).exists(), "the binding file exists already")
    check_raw = Path(check_path).read_bytes()
    check = sch.strict_loads(check_raw)
    require(isinstance(check, dict) and set(check) == CHECK_KEYS and check["schema"] == CHECK_SCHEMA
            and canonical(check) == check_raw, "the check record differs")
    for name, item in check["view"].items():
        _pinned(item, "view " + name)
    _pinned(check["bundle"], "bundle")
    bundle, bundle_raw, hist_raw, vh, vr, removed, ext_sha = derive_view(check["bundle"]["path"], check["ledger_root"],
                                                                         check["entries_root"])
    view_dir = Path(check["view"]["INPUTS.json"]["path"]).parent
    again = _view_files(bundle, vh, vr, view_dir, canonical)
    require({k: sha(v) for k, v in again.items()} == {k: v["sha256"] for k, v in check["view"].items()}
            and sha(hist_raw) == check["ledger_histories_sha256"] and removed == check["removed"]
            and ext_sha == check["extension_record_sha256"], "the sources no longer reproduce the checked view")
    require(check["amendment_excerpt_sha256"] == sch.V62_EXCERPT_SHA256,
            "the check record names another amendment text than the confirmed v6.2 V2")  # v2 (ATTEMPT33 NB5)
    cu = _frozen_compute_u()
    output, raw, report = cu.compute(str(snapshot), check["view"]["INPUTS.json"]["path"])
    given_out, given_rep = Path(output_path).read_bytes(), Path(report_path).read_bytes()
    require(raw == given_out and cu.canonical(report) == given_rep,
            "the given compute_u_v4 output or report is not what the frozen tool computes on the checked view")
    import e_attempt_schema_v1 as sch1  # the frozen 2a schema (the view carries no extension record)
    o = sch.ORIGINAL
    for rid, history in vh.items():
        arm = output["calibration_arm"][rid]
        attempts = history["attempts"]
        require(arm["last_attempt_id"] == (attempts[-1]["attempt_id"] if attempts else None),
                rid + ": calibration_arm last_attempt_id differs from the view")
        values = (vr.get(rid) or {})
        prior = sum(1 for a in attempts[:-1] if sch1.attempt_disposition(a, values.get(a["attempt_id"]))
                    == "INFRA_OOM_EVIDENCE")
        require(arm["retries_used"] == prior, rid + ": calibration_arm retries_used differs from the view")
    require(output["calibration_arm"][o["run_id"]]["last_attempt_id"] != o["attempt_id"],
            "the original attempt is the selected attempt")
    binding = {"schema": BINDING_SCHEMA, "check_sha256": sha(check_raw),
               "snapshot": {"path": str(Path(snapshot).resolve()), "sha256": sha(Path(snapshot).read_bytes())},
               "output_sha256": sha(given_out), "report_sha256": sha(given_rep), "status": output["status"],
               "U": output["U"], "recomputed_equal": True, "calibration_arm_matches_view": True,
               "note": "amendment v6.2: the original time-limited attempt of ucal_out_1001 is removed from the "
                       "computation view only (ledger unchanged); a STOPPED_REPORT is no U"}
    raw_binding = canonical(binding)
    with Path(out).open("xb") as handle:
        handle.write(raw_binding)
    return out, sha(raw_binding)


def main(argv):
    if argv[:1] == ["view"] and len(argv) == 5:
        path, digest = view(argv[1], argv[2], argv[3], argv[4])
        print(json.dumps({"check": str(path), "sha256": digest}))
        return 0
    if argv[:1] == ["bind"] and len(argv) == 6:
        path, digest = bind(argv[1], argv[2], argv[3], argv[4], argv[5])
        print(json.dumps({"binding": str(path), "sha256": digest}))
        return 0
    raise SystemExit(__doc__)


if __name__ == "__main__":
    sys.path[:0] = [str(HERE), str(STEP2), str(P1)]
    import s2_paths_v1
    s2_paths_v1.setup()
    try:
        raise SystemExit(main(sys.argv[1:]))
    except ValueError as exc:
        print("REFUSED: " + str(exc), file=sys.stderr)
        raise SystemExit(2)
