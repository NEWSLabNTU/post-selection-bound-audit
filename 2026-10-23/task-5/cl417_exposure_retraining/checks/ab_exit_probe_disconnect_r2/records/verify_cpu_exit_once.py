"""Verify exact, saved receipts of the already completed single CPU witness."""
import datetime as dt
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
ROOT = HERE.parents[2]
EXEC = HERE / "execution_records"
PINS = {
    "one_cpu_dispatch.json": "49cae49328c076d1fae6f29c990057e50c4db36f57a9db5f5b8d4f31e382a038",
    "first_connection.json": "920b664701e7ed3f97261566f1e2c0cb45575fd8c6678f79ec6c850c1342c41c",
    "second_connection.json": "8102d83c4ab114448af9a326895d5d2c9abbbad11118482945671e7440ff825b",
    "disposition.json": "ab080c6ae770dba31c407f74f77b183b7a4a1c190dff26154e35dc56ac01762b",
    "first_stdout.txt": "00b36313476bd9cdc9c51484b8e8b9d822c442df0e84f1cc0cbba9f5c78d06b9",
    "first_stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "second_stdout.txt": "a51214077f0e6d6dfdda29265e1b48d412c9868198404e875fae8e6186b12caa",
    "second_stderr.txt": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
}
CASE = "cl417-ab-exit-cpu-disconnect-r2"
APPROVAL_SHA = "6c938b2ba63504494d5efc4edb5a66347acd7046b002369a4bf729100c0e8203"
MANIFEST_SHA = "c28fe060d9bb4072846794605e92bfaf931f3df146dfb812c6d0b8b52e81546f"
ROLES = {"controller", "first_observer", "init", "job", "leaf", "timeout"}


def emit(label, **fields):
    print(json.dumps({"item": label, **fields}, sort_keys=True), flush=True)


def check(label, actual, expected):
    emit(label, observed=actual, expected=expected)
    if actual != expected:
        raise ValueError(label)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def taipei(epoch_ns):
    seconds, nanos = divmod(epoch_ns, 10**9)
    local = dt.datetime.fromtimestamp(seconds, dt.timezone(dt.timedelta(hours=8)))
    return local.strftime("%Y-%m-%dT%H:%M:%S") + f".{nanos:09d}+08:00"


def seconds(start, finish):
    return (finish["monotonic_ns"] - start["monotonic_ns"]) / 1e9


def main():
    records = {}
    for name, expected in PINS.items():
        raw = (EXEC / name).read_bytes()
        check(name + " exact bytes", sha(raw), expected)
        records[name] = raw
    for name, pinned in (("approval_cpu_exit_once.json", APPROVAL_SHA), ("FROZEN_REQUESTS.json", MANIFEST_SHA)):
        check("post-run " + name, sha((HERE / name).read_bytes()), pinned)
    manifest = json.loads((HERE / "FROZEN_REQUESTS.json").read_bytes())
    for label in ("run_ssh_pair_pending.py", "request_01_frozen.sh", "request_02_frozen.sh", "cpu_exit_probe_r2.py", "exit_identity_r2.py"):
        check("unchanged bound " + label, sha((HERE / label).read_bytes()), manifest["files"][label])
    dispatch = json.loads(records["one_cpu_dispatch.json"])
    first = json.loads(records["first_connection.json"])
    second = json.loads(records["second_connection.json"])
    disposition = json.loads(records["disposition.json"])
    check("single recorded approval and exact transport",
          [dispatch["case"], dispatch["approval_sha"], dispatch["manifest_sha"], dispatch["ssh"]],
          [CASE, APPROVAL_SHA, MANIFEST_SHA, manifest["ssh_argv"]])
    check("saved disposition label", [disposition["case"], disposition["result"]], [CASE, "PASS"])
    out = records["second_stdout.txt"].decode().splitlines()
    native = [json.loads(line) for line in out if line.startswith("{")]
    check("independent raw JSON count", len(native), 1)
    result = native[0]
    check("raw independent evidence vs disposition", result == disposition["evidence"], True)
    ready = [json.loads(line.removeprefix("CL417_READY ")) for line in records["first_stdout.txt"].decode().splitlines()
             if line.startswith("CL417_READY ")]
    check("original READY marker", ready, [first["ready"]])
    client_keys = ("sent_at", "ready_received_at", "close_requested_at", "client_disconnected_at")
    client_events = [first[key]["monotonic_ns"] for key in client_keys] + [
        second["started_at"]["monotonic_ns"], second["finished_at"]["monotonic_ns"]]
    check("client closed before independent SSH", client_events, sorted(client_events))
    check("active client and independent rc", [first["alive_before_close"], first["ssh_rc"], second["ssh_rc"]],
          [True, 1, 0])
    loss = result["native_disconnect"]
    conn_1, conn_2 = result["first_connection"], result["independent_connection"]
    check("first connection bound twice", [first["ready"]["connection"], loss["connection"]], [conn_1] * 2)
    check("independent SSH connection distinct", conn_1 != conn_2, True)
    check("server transport loss", loss["transport"], "ssh_stdout_epipe")
    terminal, wrapper = result["namespace_exit"], result["namespace_wrapper"]
    remote_events = [first["ready"]["monotonic_ns"], loss["disconnect_at"]["monotonic_ns"],
                     loss["live_after"]["monotonic_ns"], terminal["monotonic_ns"],
                     wrapper["monotonic_ns"], result["monotonic_ns"]]
    check("server monotonic order", remote_events, sorted(remote_events))
    tree, gone = loss["tree"], result["host_disposition"]
    check("private tree roles", set(tree) == {"init", "job", "leaf"}, True)
    check("known process roles covered", set(gone) == ROLES, True)
    for role in ("init", "job", "leaf"):
        live, final = tree[role], gone[role]
        check(role + " PID/start ticks/boot at disconnect and later",
              [live["pid"], live["ticks"], live["boot_id"], live["uid"], live["state"] not in {"Z", "X"}],
              [final["pid"], final["expected_ticks"], final["view"]["boot_id"], 1000090, True])
    for role, final in sorted(gone.items()):
        check(role + " two raw directory absences", [final["state"], final["pid_directory_observations"], final["view"]],
              ["gone", [None, None], loss["view"]])
    check("controlled namespace exit", [terminal["disposition"], terminal["own_job_still_live"], wrapper["rc"]],
          ["requested", True, 0])
    readback = seconds(second["started_at"], second["finished_at"])
    check("bounded controller/readback", [wrapper["elapsed_seconds"] < 23, readback <= 7], [True, True])
    emit("timeline as observed, Asia/Taipei", sent=taipei(first["sent_at"]["utc_ns"]),
         local_client_exit=taipei(first["client_disconnected_at"]["utc_ns"]),
         server_epipe=taipei(loss["disconnect_at"]["utc_ns"]), server_same_live_tree=taipei(loss["live_after"]["utc_ns"]),
         namespace_exit=taipei(terminal["utc_ns"]), server_verifier=taipei(result["utc_ns"]),
         second_ssh_exit=taipei(second["finished_at"]["utc_ns"]),
         remote_controller_seconds=wrapper["elapsed_seconds"], readback_seconds=readback)
    for name in ("request_01_frozen.sh", "request_02_frozen.sh"):
        raw = (HERE / name).read_text(encoding="utf-8")
        emit("frozen request scope", path=name, lines=len(raw.splitlines()),
             destructive_command_matches=re.findall(
                 r"\b(?:sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|rm|rmdir|mv)\s+-?[\w/\"]", raw))
    print("SCOPE_FROM_CODEX_CALLS: exact named preflight, one frozen --execute call, saved receipt verification")
    print("NO_REPLAY: receipts show one controller and one independent readback; no additional remote request was sent")
    print("GAPS: no independent remote byte-count or GPU process audit; no other sessions or monitoring interrogated")


if __name__ == "__main__":
    main()
