"""Claude walk: real D0 aggregate plan (limits filled on a copy) through real gate v2 / runner v2 to SSH Popen."""
import copy, json, lzma, sys, tempfile, base64, hashlib
from pathlib import Path

HERE = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(HERE))
import a4_action_common_v2 as c
import a4_action_remote_v2 as remote
import a4_action_runner_v2 as runner
from a4_action_wire_v2 import canonical, digest, timeouts
import test_a4_action_chain_v2 as t

plan = json.loads((HERE / "G3_B1_DRAFTS_V2" / "AGGREGATE_D0_PLAN_V2_DRAFT.json").read_bytes())
plan = copy.deepcopy(plan)
ACTION, RETURN, OUTPUT = int(sys.argv[2]), int(sys.argv[3]), None
plan["limits"].update(action_seconds=ACTION, return_bytes=RETURN, output_bytes=OUTPUT); plan["status"] = "READY_FOR_SEPARATE_USER_APPROVAL"
live = c.LIVE_POLICY.read_bytes()
out = {}
with tempfile.TemporaryDirectory(prefix="cw_", dir=str(HERE / "test-evidence")) as td:
    root = Path(td)
    case = t.ChainCase(root, live, plan)
    case.open()
    captured = {}

    def stdout():
        return case.envelope("FAILED_NO_RETRY", code=None)

    rc = case.execute(stdout, 2)
    argv, kw = case.calls[0]
    config = t.config_from_payload(case.script)
    files = remote.package(config)
    out.update(
        open_ok=True, runner_exit=rc, ssh_popen_calls=len(case.calls), shell=kw["shell"],
        remote_command=argv[-1], remote_root=config["remote_root"], action=config["action"],
        role=config.get("role"), timeouts=config["timeouts"], timeouts_match=config["timeouts"] == timeouts(plan["limits"]),
        package_files=len(files), package_matches_plan=all(digest(v) == config["files"][k] for k, v in files.items()),
        expected_manifests=config["expected_manifests"], payload_bytes=len(case.script),
        finalizer_in_package="formal_extraction_finalizer_v2.py" in files,
    )
    try:
        entry, summary, _ = case.close()
        out.update(close_entry_status=entry.get("status"), summary_status=summary.get("status"))
    except AssertionError as exc:
        out.update(close_error=str(exc))
    out["policy_copy_locked_after_close"] = json.loads((root / "policy-copy.json").read_bytes())[plan["entry"]].get("execution_forbidden")
out["live_policy_unchanged"] = c.LIVE_POLICY.read_bytes() == live
out["live_policy_sha256"] = digest(live)
print(json.dumps(out, indent=1, sort_keys=True))
