"""Derive a4_remote_stage_v19t, prepare_step2_v1t and build_u_inputs_v1t (package 2d; PACKAGE2D_TIMELIMIT_DESIGN_V2.md
sections 3.3, 3.4, 3.6, design PASS CODEX_REVIEW_ATTEMPT32; carry-forward P2D_DESIGN_CARRY_FORWARD_V1 items 2 and 4)
from the frozen 2a files by asserted replacements. The stage closure pins of the two t modules are computed from P2D, so
re-run this after any change to them.
usage: python -I -B derive_stage_prepare_build_v1t.py <POST_20261110_FORMAL_CHAIN_V1> <POST_20261113_STEP2_V1> <P2D>
"""
import hashlib
import sys
from pathlib import Path

P1, STEP2, P2D = (Path(a) for a in sys.argv[1:4])
SRC = {P1 / "a4_remote_stage_v19.py": "6d04f3449188635969c4da7d96dd1b95267dcfe91376f6f66cbdc3193632edc4",
       STEP2 / "prepare_step2_v1.py": "006b357fca406568458f810ac805286a51acd2f0d2d70184344bade7ceb516eb",
       STEP2 / "build_u_inputs_v1.py": "2dcdf6dd766f34a93e649a013e5f0f005c8c3c67d8905737df50471c8e4e234a"}


def load(path):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == SRC[path], "not the frozen " + path.name
    text = raw.decode("utf-8")
    assert "\r\n" not in text
    return text


def swap(text, old, new, count=1):
    assert text.count(old) == count, (text.count(old), old[:100])
    return text.replace(old, new)


def head(text, header):
    assert text.startswith('# -*- coding: utf-8 -*-\n"""')
    return text.replace('# -*- coding: utf-8 -*-\n"""', '# -*- coding: utf-8 -*-\n"""' + header + "\n\nPredecessor text follows.\n\n", 1)


def pin(name):
    return hashlib.sha256((P2D / name).read_bytes()).hexdigest()


out = {}
# ------------------------------------------------------------------------------------------------ stage v19t
t = load(P1 / "a4_remote_stage_v19.py")
t = head(t, """a4_remote_stage_v19t (package 2d, 2026-11-15; PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.3, design PASS
CODEX_REVIEW_ATTEMPT32). Derived from the frozen stage v19 (6d04f344...) by P2D_BUILD_PARTS/derive_stage_prepare_build_v1t.py.
Changes: the REVIEWED closure adds e_attempt_schema_v1t and eng_gates_v2t; check_continuation validates the continuation
record's histories and rulings (which may carry the amendment v6.2 time-limit extension of the original batch-1 attempt
of ucal_out_1001) with them; purpose u_calibration_2h only (batch E uses stage v20). Nothing else changes.""")
t = swap(t, '''    "eng_gates_v2.py": "ec5d9944a9d061d098704bdf9c4a07e7b947ec8f61fd0a639857353da14f7e55",
''', '''    "eng_gates_v2.py": "ec5d9944a9d061d098704bdf9c4a07e7b947ec8f61fd0a639857353da14f7e55",
    "e_attempt_schema_v1t.py": "%s",  # v19t (package 2d)
    "eng_gates_v2t.py": "%s",  # v19t (package 2d)
''' % (pin("e_attempt_schema_v1t.py"), pin("eng_gates_v2t.py")))
t = swap(t, "PURPOSES = (PURPOSE_E, PURPOSE_UCAL)\n", "PURPOSES = (PURPOSE_UCAL,)  # v19t: calibration only\n")
t = swap(t, "    import e_attempt_schema_v1 as sch\n    import eng_gates_v2 as gates\n",
         "    import e_attempt_schema_v1t as sch  # v19t\n    import eng_gates_v2t as gates  # v19t\n")
out["a4_remote_stage_v19t.py"] = t

# ------------------------------------------------------------------------------------------------ prepare_step2_v1t
t = load(STEP2 / "prepare_step2_v1.py")
t = head(t, """prepare_step2_v1t (package 2d, 2026-11-15; PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.4, design PASS
CODEX_REVIEW_ATTEMPT32; carry-forward items 2 and 4). Derived from the frozen prepare_step2_v1 (006b357f...) by
P2D_BUILD_PARTS/derive_stage_prepare_build_v1t.py. Changes:
- closure: stage v19t, attempt_ledger_v1t, e_attempt_schema_v1t, eng_gates_v2t;
- config keys `v62` (null or the pin of the amendment v6.2 V2 text, SHA 1a44d42b...) and `entries_root` (null or the
  local ENTRIES_S2 root);
- the cap rule (both directions): a batch with any row in V62_ROWS = {ucal_out_1001, ucal_out_1002, ucal_out_1003}
  must consist only of those rows, pin `v62` and use limits.seconds exactly 36,000; any other batch uses at most 21,600
  seconds and no `v62`;
- the time-limit extension may appear in the continuation rulings only for ucal_out_1001; then, in both the live and
  the frozen (validation) path, the ORIGINAL evidence is re-verified from the entries before any file is generated:
  the r1 stage-1 and e1 evidence summaries by their SHA constants, the evidence row of the original attempt, and the
  returned failure record file by the ORIGINAL failure SHA with its phase, error, class, kind and failure_evidence
  fields equal to the eligible values (round 1 B2: the top-level phase is checked here, before admission).""")
t = swap(t, '''                         "poll_seconds", "max_admissions", "max_parallel", "continuation", "excerpt"})''',
         '''                         "poll_seconds", "max_admissions", "max_parallel", "continuation", "excerpt",
                         "v62", "entries_root"})  # v1t
V62_ROWS = frozenset({"ucal_out_1001", "ucal_out_1002", "ucal_out_1003"})  # v1t: amendment v6.2 section 2 item 1
V62_SECONDS = 36000  # v1t: T_out (amendment v6.2 section 2 item 2)
GENERAL_SECONDS_MAX = 6 * 3600  # v1t: the user's general per-run cap (common v25 RUN_SECONDS_MAX)
EXTENSION_ROWS = ("ucal_out_1001",)  # v1t: amendment v6.2 section 2 item 3''')
t = swap(t, '''    import a4_remote_stage_v19 as stage
    import attempt_ledger_v1 as ledger
    import e_attempt_schema_v1 as sch''', '''    import a4_remote_stage_v19t as stage
    import attempt_ledger_v1t as ledger
    import e_attempt_schema_v1t as sch''')
t = swap(t, '''    require(isinstance(config["excerpt"], dict) and set(config["excerpt"]) == {"path", "sha256"},
            "excerpt pin differs")
''', '''    require(isinstance(config["excerpt"], dict) and set(config["excerpt"]) == {"path", "sha256"},
            "excerpt pin differs")
    require(config["v62"] is None or (isinstance(config["v62"], dict) and set(config["v62"]) == {"path", "sha256"}),
            "v62 pin differs")
    require(config["entries_root"] is None or isinstance(config["entries_root"], str), "entries_root differs")


def verify_original_evidence(entries_root, sch):
    """v1t (round 1 B2): the ORIGINAL attempt's accepted evidence, re-verified from the write-once entries and the
    returned failure record bytes before admission; refuses on a missing entry, another SHA or a contradictory field."""
    import step2_entries_v1 as E
    import stabilization_artifacts_v8 as art
    o = sch.ORIGINAL
    require(isinstance(entries_root, str) and entries_root, "the time-limit extension needs entries_root")
    try:
        _, s1_sha, _ = E.load_stage1(entries_root, o["stage1"]["readback_entry"])
        evidence, ev_sha, folder = E.load_evidence(entries_root, o["stage2"]["evidence_entry"])
        require(s1_sha == o["stage1"]["summary_sha256"] and ev_sha == o["stage2"]["summary_sha256"],
                "the original stage-1 or evidence summary differs from its constant")
        run = evidence["runs"].get(o["run_id"])
        require(isinstance(run, dict) and run["attempt_id"] == o["attempt_id"]
                and run["request_sha256"] == o["request_sha256"] and run["status"] == "FAILED_ACCEPTED"
                and run["returned"].get(art.FAILURE_PATH) == o["failure_record_sha256"],
                "the original evidence row differs")
        path = E.returned_path(folder, o["run_id"], art.FAILURE_PATH)
        E.pinned_file(path, o["failure_record_sha256"], E.RETURNED_CAP)
        record = json.loads(path.read_bytes())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise PrepareError("the original time-limit evidence cannot be re-verified: %s" % exc) from exc
    evidence_fields = record.get("failure_evidence") if isinstance(record, dict) else None
    require(isinstance(record, dict) and record.get("phase") == o["failure_file_phase"]
            and record.get("error") == o["error"] and record.get("failure_class") == o["failure_class"]
            and record.get("failure_kind") == o["failure_kind"] and isinstance(evidence_fields, dict)
            and all(evidence_fields.get(k) == v for k, v in o["failure_evidence"].items()),
            "the original failure record is not the eligible time-limit failure")
''')
t = swap(t, "        import eng_gates_v2 as gates\n", "        import eng_gates_v2t as gates  # v1t\n")
t = swap(t, '''    require(batch_rows, "no row to launch")
''', '''    require(batch_rows, "no row to launch")
    batch_ids = {row["run_id"] for row in batch_rows}  # v1t: the cap rule and the extension (design V2 section 3.4)
    seconds = config["limits"]["seconds"]
    if batch_ids & V62_ROWS:
        require(batch_ids <= V62_ROWS and config["v62"] is not None and seconds == V62_SECONDS,
                "the output_only rows of amendment v6.2 run alone, with the v6.2 pin and exactly 36,000 s")
        require(sha(_read_pinned(config["v62"], "amendment v6.2")) == sch.V62_EXCERPT_SHA256,
                "the v62 pin is not the confirmed amendment v6.2 V2 text")
    else:
        require(config["v62"] is None and seconds <= GENERAL_SECONDS_MAX,
                "a batch without the v6.2 rows uses at most 21,600 s and no v62 pin")
    extended = sorted(rid for rid in batch_ids
                      if any(sch.is_extension(v) for v in (rulings_all.get(rid) or {}).values()))
    require(set(extended) <= set(EXTENSION_ROWS), "a time-limit extension is allowed only for ucal_out_1001")
    if extended:
        verify_original_evidence(config["entries_root"], sch)
''')
t = swap(t, '''    sys.path[:0] = [str(HERE), str(HERE.parent / "POST_20261110_FORMAL_CHAIN_V1")]
    raise SystemExit(main(sys.argv[1:]))''', '''    sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1")]
    import s2_paths_v1  # v1t: the verified closure path (the 2026-11-15 rehearsal gap)
    s2_paths_v1.setup()
    raise SystemExit(main(sys.argv[1:]))''')
out["prepare_step2_v1t.py"] = t

# ------------------------------------------------------------------------------------------------ build_u_inputs_v1t
t = load(STEP2 / "build_u_inputs_v1.py")
t = head(t, """build_u_inputs_v1t (package 2d, 2026-11-15; PACKAGE2D_TIMELIMIT_DESIGN_V2.md section 3.6, design PASS
CODEX_REVIEW_ATTEMPT32). Derived from the frozen build_u_inputs_v1 (2dcdf6dd...) by
P2D_BUILD_PARTS/derive_stage_prepare_build_v1t.py. Changes: the ledger is attempt_ledger_v1t (the full histories and
every ruling, the amendment v6.2 extension record included, go into the bundle unchanged; u_extension_view_v1 then
derives the computation view); the command line sets up the verified closure path. Nothing else changes.""")
t = swap(t, "    import attempt_ledger_v1 as L\n", "    import attempt_ledger_v1t as L  # v1t\n")
t = swap(t, '''    sys.path[:0] = [str(HERE), str(HERE.parent / "POST_20261110_FORMAL_CHAIN_V1")]
    raise SystemExit(main(sys.argv[1:]))''', '''    sys.path[:0] = [str(HERE), str(HERE.parent), str(HERE.parent.parent / "POST_20261110_FORMAL_CHAIN_V1")]
    import s2_paths_v1  # v1t: the verified closure path (the 2026-11-15 rehearsal gap)
    s2_paths_v1.setup()
    raise SystemExit(main(sys.argv[1:]))''')
out["build_u_inputs_v1t.py"] = t

for name, text in out.items():
    (P2D / name).write_bytes(text.encode("utf-8"))
    print(name, hashlib.sha256(text.encode("utf-8")).hexdigest())
