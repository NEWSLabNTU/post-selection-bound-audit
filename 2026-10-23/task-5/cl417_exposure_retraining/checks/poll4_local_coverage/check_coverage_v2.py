"""Reconcile the permitted stored evidence without importing or starting monitors."""
import ast
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RUN = ROOT / "cl417_exposure_retraining/checks/20261123_cl534/part5/poll4/frozen/records/poll4_run_02"
DISPATCH = ROOT / "DISPATCH_CL417_POLL4_LOCAL_COVERAGE.md"
WATCH = ROOT / "cl613_cl417_cl612_gate/codex_repair_20261124/watch_241_v5r3.py"
WATCH_SHA = "9b5b5a5a4c3751f9eefc0d03d6dfea362080398f7418a249c090bc683064c3e5"
WATCH_ROOT = "/home/thsxw/cl417_exposure/ctl/watch5"
WATCH_EXEC = WATCH_ROOT + "/watch_241_v5r3.py"
MX_RUN = "cl417-mx-s20261007-v3"
count = 0


def raw(path):
    return path.read_bytes()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def load(path):
    return json.loads(raw(path).decode("utf-8-sig"))


def check(label, observed, expected):
    global count
    print(json.dumps({"check": label, "observed": observed, "expected": expected}, ensure_ascii=False))
    if observed != expected:
        raise SystemExit("FAIL: " + label)
    count += 1


def stdout(number):
    return raw(ROOT / f"cl131_post_seed2_tools/phase_b/ssh_log/{number:04d}_10.4.42.241/stdout.txt")


def mx_observation(data):
    return next(item for line in data.decode().splitlines() if line.startswith("{")
                for item in [json.loads(line)] if item.get("event") == "CL417_FORMAL_MX_PROGRESS")


def has_bound_watcher(row, pid, ticks):
    watcher = row["watcher"]
    return (watcher["argv"][-2:] == [WATCH_EXEC, WATCH_ROOT]
            and (watcher["pid"], watcher["ticks"]) == (pid, ticks))


def has_bound_run(row, native_id):
    return row["mx_state"]["run_id"] == MX_RUN and row["native_run_id"] == native_id


def status_pair(body):
    match = re.search(r"wrapper_rc=(\S+) ssh_rc=([^\s)]+)", body)
    return match.groups() if match else (None, None)


def real_ssh_status(pair):
    return bool(re.fullmatch(r"[0-9]+", pair[1] or ""))


def human_route(record):
    return bool(record.get("channel") and record.get("recipient") and record.get("item_id"))


def paired(tick_name, done_name):
    match = re.fullmatch(r"done_(\d{5})\.txt", done_name or "")
    return bool(match and tick_name == f"tick_{match[1]}.txt")


def main():
    dispatch_raw = raw(DISPATCH)
    dispatch = dispatch_raw.decode("utf-8-sig").replace("\r\n", "\n")
    dispatch_sha = digest(dispatch_raw)
    check("dispatch SHA from delegation", dispatch_sha,
          "cc82b9fde52f5054d23f3f9b2782748e9a66f4a199ddb8d6a078d9e54c10e69a")
    receipt = raw(ROOT / "CLAIMS_DISPATCH_CL417_POLL4_LOCAL_COVERAGE.txt").decode("utf-8-sig").splitlines()
    check("dispatch receipt end", receipt[-1], "RESULT: PASS")
    check("receipt binds dispatch SHA", f"draft sha256 after fill: {dispatch_sha}" in receipt, True)
    paths = {}
    for number, path, expected in re.findall(r"^(C[0-9]{2}) \| sha \| (.+?) \| ([0-9a-f]{64})$", dispatch, re.M):
        paths[number] = ROOT / path
        check("dispatch " + number, digest(raw(paths[number])), expected)
    check("bound inputs counted", len(paths), 9)
    launch_report = raw(paths["C07"]).decode("utf-8-sig").replace("\r\n", "\n")
    for claim, number in (("C01", 2926), ("C04", 2936), ("C05", 2937)):
        expected = re.search(rf"^{claim} \| sha \| .*? \| ([0-9a-f]{{64}})$", launch_report, re.M).group(1)
        check("authorized installation/production stdout " + str(number), digest(stdout(number)), expected)
    source = raw(WATCH)
    check("production watcher source named by original install gate in own chat", digest(source), WATCH_SHA)
    install = stdout(2926).decode()
    start = next(json.loads(line) for line in install.splitlines() if line.startswith('{"event": "watch_start"'))
    prior, after = mx_observation(stdout(2936)), mx_observation(stdout(2937))
    check("installed watcher version", start["version"], "v5r3")
    check("recorded watcher agrees across installation and history", [
        has_bound_watcher(row, start["pid"], prior["watcher"]["ticks"]) for row in (prior, after)], [True, True])
    wrong_watcher = dict(after, watcher=dict(after["watcher"], argv=after["watcher"]["argv"][:-2] +
                                            [WATCH_EXEC.replace("/watch5/", "/watch4/"), WATCH_ROOT]))
    check("wrong watcher executable only", has_bound_watcher(wrong_watcher, start["pid"], prior["watcher"]["ticks"]), False)
    native_id = prior["native_run_id"]
    check("production run identity", has_bound_run(after, native_id), True)
    wrong_run = dict(after, mx_state=dict(after["mx_state"], run_id=MX_RUN.replace("-v3", "-v2")))
    check("wrong run name only", has_bound_run(wrong_run, native_id), False)
    check("stored historical progress and terminal/alert snapshot", [
        prior["latest_steps"][-1]["global_step"], after["latest_steps"][-1]["global_step"],
        after["terminal"], after["mx_alert"], after["my_release_present"]], [3, 61, None, None, False])
    check("production owner snapshot and legacy paths", [
        "X=$H/mx_r2" in raw(paths["C04"]).decode(),
        "Y=$H/my_r2" in raw(paths["C04"]).decode(),
        "W=$H/ctl/watch4" in raw(paths["C04"]).decode()], [True, True, True])

    observed = load(HERE / "records/local_snapshot.json")
    check("latest tick and closed mark refer to one attempt", [
        observed["latest_tick_name"], observed["latest_done_name"]], ["tick_00174.txt", "done_00174.txt"])
    check("closed marker has its stored tick", paired(observed["latest_tick_name"], observed["latest_done_name"]), True)
    check("remove only tick name from closed marker", paired(None, observed["latest_done_name"]), False)
    done, tick = observed["latest_closed_pair"]
    check("snapshot closes to the bound done", done["sha256"], digest(raw(paths["C06"])))
    check("bound latest tick is empty", [tick["sha256"], digest(raw(RUN / tick["name"]))], [digest(b"")] * 2)
    events = {item["name"]: item for item in observed["event_and_cursor_files"]
              if re.fullmatch(r"event_\d{5}\.txt", item["name"])}
    check("committed event set recorded in snapshot", sorted(events),
          [f"event_{n:05d}.txt" for n in range(1, 5)])
    for name, row in events.items():
        check("original event SHA " + name, digest(raw(RUN / name)), row["sha256"])
    failed = status_pair(events["event_00003.txt"]["contents"])
    check("recorded connection failure includes wrapper and SSH returns", failed, ("0", "255"))
    check("recorded SSH value is usable", real_ssh_status(failed), True)
    check("same wrapper return with only SSH status removed", real_ssh_status((failed[0], None)), False)
    last_pair = status_pair(done["contents"])
    check("actual latest has wrapper return only", [*last_pair, real_ssh_status(last_pair)],
          ["3221225794", "none", False])
    check("later historical wrapper alert is separate", "ALERT probe_error (wrapper exit 3221225794)" in
          events["event_00004.txt"]["contents"], True)
    check("no later committed recovery in snapshot", any("RECOVERED " in x["contents"] for x in events.values()), False)

    start_values = dict(line.split("=", 1) for line in raw(paths["C05"]).decode().splitlines() if line)
    poll_ast = ast.parse(raw(paths["C03"]).decode())
    assignment = next(node for node in poll_ast.body if isinstance(node, ast.Assign)
                      and isinstance(node.targets[0], ast.Tuple)
                      and getattr(node.targets[0].elts[0], "id", "") == "MAX_FAILED")
    max_failed, outer_timeout, _, _ = ast.literal_eval(assignment.value)
    interval = int(start_values["interval_s"])
    snapshot_time = re.sub(r"(\.\d{6})\d+(?=[+-])", r"\1", observed["observed_taipei"])
    stale_seconds = (datetime.fromisoformat(snapshot_time) -
                     datetime.fromisoformat(done["contents"].split()[0])).total_seconds()
    limit = 3 * interval + outer_timeout
    check("local silence threshold under bound configuration", [interval, max_failed, outer_timeout, limit],
          [300, 4, 180, 1080])
    check("closed mark older than threshold as of local capture", stale_seconds > limit, True)
    print(json.dumps({"closed_mark_age_seconds": int(stale_seconds), "configured_ceiling_per_day": 86400 // interval,
                      "process_identity": observed["process_probe_result"], "status": "local observation only"}))
    watch_ast = ast.parse(source.decode())
    methods = {node.name: ast.get_source_segment(source.decode(), node) for node in watch_ast.body
               if isinstance(node, ast.FunctionDef) and node.name in ("hold", "save", "log", "main", "gate", "wait_release")}
    check("watch5 records its states, holds and events locally", [
        "state.json.tmp" in methods["save"], "ALERT_%s_held" in methods["hold"],
        "watch.log" in methods["log"], "watch_end" in methods["main"]], [True, True, True, True])

    chat = load(HERE / "records/chat_scope.json")
    waiter = chat["historical_waiter_outputs"][-1]
    check("last verified local waiter returned event #2 and cursor", [
        waiter["argument_cursor"], waiter["exit_code"],
        waiter["output"].startswith("event=2 "), waiter["output"].strip().splitlines()[-1]],
        ["poll4_run_02:1", 0, True, "waiter_exit next=poll4_run_02:2"])
    check("completed waiter receipt is no current process identity",
          bool(observed.get("process_candidates")) if observed["process_probe_result"] == "query_succeeded" else None, None)
    alert = chat["current_in_chat_alert"]
    check("stored one-time user-facing route", human_route(alert), True)
    check("same notice with only consumer removed", human_route(dict(alert, recipient=None)), False)
    check("current receipt has no human acknowledgement", alert["acknowledged"], None)
    print(f"RESULT: PASS ({count} checks; historical evidence and local field mutations only)")


if __name__ == "__main__":
    main()
