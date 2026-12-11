"""Derive test_stabilized_chain_v2.py (chain v17, artifacts v2, drafts V2) from v1 with asserted edits."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
text = (HERE / "test_stabilized_chain_v1.py").read_text(encoding="utf-8")


def rep(old, new):
    global text
    assert text.count(old) == 1, (old[:80], text.count(old))
    text = text.replace(old, new)


rep('"""Local stabilized-chain tests with no network:', '"""(v2: chain v17, artifacts v2, drafts V2, review-1 failure schema.)\nLocal stabilized-chain tests with no network:')
for old, new in (("import a4_action_common_v16 as c", "import a4_action_common_v17 as c"),
                 ("import a4_action_gate_v16 as gate", "import a4_action_gate_v17 as gate"),
                 ("import a4_action_runner_v16 as runner", "import a4_action_runner_v17 as runner"),
                 ("import a4_detached_remote_v10 as remote", "import a4_detached_remote_v11 as remote"),
                 ("import a4_detached_supervisor_v9 as sup", "import a4_detached_supervisor_v10 as sup"),
                 ("import stabilization_artifacts_v1 as art", "import stabilization_artifacts_v2 as art"),
                 ("from prepare_stabilized_deploy_v1 import OUT, pin, save", "from prepare_stabilized_deploy_v2 import OUT, pin, save"),
                 ('for name in (b"a4_detached_supervisor_v9.py", b"a4_detached_supervisor_scan_v1.py",\n'
                  '                                 b"stabilization_artifacts_v1.py", b"a4_detached_remote_v10.py"):',
                  'for name in (b"a4_detached_supervisor_v10.py", b"a4_detached_supervisor_scan_v1.py",\n'
                  '                                 b"stabilization_artifacts_v2.py", b"a4_detached_remote_v11.py"):'),
                 ('str(OUT / "bundle/a4_remote_stage_v12.py")', 'str(OUT / "bundle/a4_remote_stage_v13.py")')):
    rep(old, new)
rep('''EVENT_BYTES = canonical(EVENT)
''', '''EVENT_BYTES = canonical(EVENT)
EARLY_EVENT = dict(EVENT, update=100)
EARLY_LOG = canonical(EARLY_EVENT)
''')
rep('''         "other_attempt": "f3", "lag_two": "f4"}''', '''         "other_attempt": "f3", "lag_two": "f4", "future_event": "f5", "no_record": "f6"}''')
rep('''    def open_local(self, *, include_unknown=True, include_log=True, expected=0):''',
    '''    def open_local(self, *, include_unknown=True, include_log=True, include_storage=True, expected=0):''')
rep('''        if include_unknown:
            scopes.append(c.UNKNOWN_SCOPE)''', '''        if include_unknown:
            scopes.append(c.UNKNOWN_SCOPE)
        if include_storage and self.plan["action"] == "task-launch":
            scopes.append(art.storage_scope(self.plan["limits"]["output_bytes"]))''')
start = text.index("def failure_files(")
end = text.index("def failed(")
text = text[:start] + '''def failure_files(launch_case, *, attempt=None, lag=0, future=False):
    """Run v11 failure record (exact schema) whose log reference matches the returned log."""
    spec, request, _ = c.task_config(launch_case.plan)
    identity = worker_identity(request, spec, 19200)
    record_validations = [{"update": step, "V0_ADE": float(9 - index)} for index, step in
                          enumerate(range(960, 4801, 960))]
    curve_validations = record_validations[:len(record_validations) - lag]
    curve, _ = prefix_curve(identity, curve_validations, b"SYNTHETIC PREFIX CHECKPOINT")
    log = EVENT_BYTES if future else EARLY_LOG  # 9560 is beyond the 4801 + 1 updates reached
    record = {"status": "FAILED_RUN_PROGRESS", "identity": dict(identity, attempt_id=attempt or identity["attempt_id"]),
              "error": "nonfinite S6 gradient element", "phase": "training", "last_completed_update": 4801,
              "scheduler_horizon": 19200, "losses": [{"update": step, "loss": 1.0, "learning_rate_used": 3e-4,
                                                      "beta1_used": 0.9} for step in range(1, 4802)],
              "validations": record_validations, "rescaled_count": 1,
              "rescaled_log": {"name": art.LOG, "count": 1, "bytes": len(log), "sha256": digest(log),
                               "events_match_log": True},
              "ordinary_clip_count": 3, "accounting": {}, "training_seconds": 1.0, "job_seconds": 2.0,
              "worker_seconds": 3.0}
    return curve, canonical(record), log


''' + text[end:]
rep('''                ("lag_two", {"lag": 2}, "FAILURE_PREFIX_EVIDENCE_INVALID")):
            curve, rec = failure_files(raw_task, **kwargs)''', '''                ("lag_two", {"lag": 2}, "FAILURE_PREFIX_EVIDENCE_INVALID"),
                ("future_event", {"future": True}, "FAILURE_PREFIX_EVIDENCE_INVALID"),
                ("no_record", {}, "FAILURE_PREFIX_EVIDENCE")):
            curve, rec, log = failure_files(raw_task, **kwargs)
            if label == "no_record":  # killed writer: no failure record, partial last log line
                rec, log = None, log + b'{"update":'
''')
rep('''            row, _ = case.exercise(lambda cs, p, a=curve, b=rec: failed(cs, p, raw_task, curve=a, record=b))''',
    '''            row, _ = case.exercise(lambda cs, p, a=curve, b=rec, g=log: failed(cs, p, raw_task, curve=a, record=b,
                                                                               log=g))''')
rep('''        denied = Case(work / "sc", up.policy.read_bytes(), launches["raw"])
        denied.open_local(include_unknown=False, expected=2)''', '''        denied = Case(work / "sc", up.policy.read_bytes(), launches["raw"])
        denied.open_local(include_unknown=False, expected=2)
        nostore = Case(work / "ns", up.policy.read_bytes(), launches["raw"])
        nostore.open_local(include_storage=False, expected=2)
        results["launch_without_storage_scope_refused"] = True''')
out = HERE / "test_stabilized_chain_v2.py"
assert not out.exists()
compile(text, out.name, "exec")
with open(out, "w", encoding="utf-8", newline="\n") as stream:
    stream.write(text)
print(out.name)
