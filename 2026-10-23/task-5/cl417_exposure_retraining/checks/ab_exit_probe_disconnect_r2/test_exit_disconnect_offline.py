"""Inject process/protocol evidence; never execute SSH, unshare, or the CPU probe."""
import copy
import json
from pathlib import Path

from exit_identity_r2 import inspect_exit, same_owner
from run_ssh_pair_pending import CASE, validate_pair

HERE = Path(__file__).resolve().parent
VIEW = {"boot_id": "owned-boot", "pid_view": "pid:[92]", "unfiltered_proc": True}
ORIGINAL = {"pid": 20110, "ticks": 900, "uid": 1000090, "pidns": "pid:[93]", "boot_id": "owned-boot",
            "argv": ["python", "--role", "leaf"], "nspid": [20110, 3], "parent": 20109, "sid": 20110}


def value(item):
    if item == "ENOENT":
        raise FileNotFoundError("injected exact object disappearance")
    if item == "EACCES":
        raise PermissionError("injected read denial")
    return item


def exit_trial(trial):
    dirs = iter(trial.get("dirs", ["A", "A", "A"]))
    ticks = iter(trial.get("ticks", [900, 900]))
    observed = dict(ORIGINAL)
    if "ownership_field" in trial:
        observed[trial["ownership_field"]] = trial["value"]
    view = dict(VIEW)
    if "view_field" in trial:
        view[trial["view_field"]] = trial["value"]
    pinned_view = view if trial["case"] == "filtered_view" else VIEW

    def directory(pid):
        assert pid == ORIGINAL["pid"]
        sample = value(next(dirs))
        if sample is None:
            raise FileNotFoundError("injected PID directory absence")
        return sample

    def read_stat(pid):
        return pid, value(next(ticks)), ORIGINAL["parent"], pid, pid, trial.get("stat_state", "S")

    answer = inspect_exit(ORIGINAL, pinned_view, read_view=lambda: view, stat_dir=directory, read_stat=read_stat)
    match = same_owner(ORIGINAL, observed)
    if "ownership_field" in trial and match:
        raise AssertionError("changed ownership fingerprint was accepted")
    return answer["state"], {"same_owner": match, "exit": answer}


def transport_trial(trial):
    first = "192.0.2.10 42101 10.4.42.241 22"
    base = {"ready": {"connection": first, "monotonic_ns": 20, "case": CASE},
            "client": {"ssh_rc": 1, "alive_before_close": True, "sent_at": {"monotonic_ns": 1},
                       "ready_received_at": {"monotonic_ns": 2}, "close_requested_at": {"monotonic_ns": 3},
                       "client_disconnected_at": {"monotonic_ns": 4}},
            "result": {"case": CASE, "result": "PASS", "first_connection": first,
                       "independent_connection": "192.0.2.10 42102 10.4.42.241 22",
                       "native_disconnect": {"transport": "ssh_stdout_epipe", "connection": first,
                                             "disconnect_at": {"monotonic_ns": 21}}}}
    sample = copy.deepcopy(base)
    if "field" in trial:
        *parent, key = trial["field"]
        current = sample
        for field in parent:
            current = current[field]
        if trial.get("delete"):
            del current[key]
        else:
            current[key] = trial["value"]
    try:
        validate_pair(**sample)
    except (KeyError, ValueError) as exc:
        return "REFUSED", {"reason": str(exc)}
    return "PASS", {"literal_first_and_second_are_distinct": True}


def main():
    fixture = json.loads((HERE / "offline_cases.json").read_bytes())
    total = 0
    for name, classify in (("identity", exit_trial), ("transport", transport_trial)):
        for trial in fixture[name]:
            got, evidence = classify(trial)
            print(json.dumps({"group": name, "case": trial["case"], "observed": got,
                              "expected": trial["expected"], "detail": evidence}, sort_keys=True), flush=True)
            if got != trial["expected"]:
                raise ValueError(trial["case"])
            total += 1
    print(f"EXIT_DISCONNECT_OFFLINE cases={total} failures=0 ssh_calls=0 cpu_tree_starts=0", flush=True)


if __name__ == "__main__":
    main()
