"""Pending 241 CPU substitute. Finite-lived private PID namespace, no training or GPU."""
import argparse
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path("/home/thsxw/cl417_exposure/ab_exit_cpu_closeout")
PROC = Path("/proc")
UID = 1000090


def require(condition, message):
    if not condition:
        raise ValueError(message)


def store(name, value):
    with (ROOT / name).open("x", encoding="utf-8") as stream:
        json.dump(value, stream, sort_keys=True)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())


def read(name):
    return json.loads((ROOT / name).read_bytes())


def boot():
    return (PROC / "sys/kernel/random/boot_id").read_text().strip()


def snapshot(pid):
    base = PROC / str(pid)
    stat = (base / "stat").read_text().rsplit(") ", 1)[1].split()
    status = dict(line.split(":", 1) for line in (base / "status").read_text().splitlines() if ":" in line)
    argv = (base / "cmdline").read_bytes().rstrip(b"\0").decode().split("\0")
    pidns = os.readlink(base / "ns/pid")
    confirmed = (base / "stat").read_text().rsplit(") ", 1)[1].split()[19]
    require(confirmed == stat[19], "process changed during snapshot")
    return dict(pid=pid, parent=int(stat[1]), pgrp=int(stat[2]), sid=int(stat[3]), ticks=int(stat[19]),
                uid=int(status["Uid"].split()[1]), nspid=[int(x) for x in status["NSpid"].split()],
                pidns=pidns, boot_id=boot(), argv=argv)


def exact_identity(a, b):
    return all(a[key] == b[key] for key in ("pid", "ticks", "uid", "pidns", "boot_id", "argv"))


def direct_child(pid):
    child_list = (PROC / str(pid) / "task" / str(pid) / "children").read_text().split()
    require(len(child_list) == 1, f"expected exactly one descendant at PID {pid}")
    return int(child_list[0])


def spawn(role):
    return [sys.executable, "-I", "-B", "-S", str(Path(__file__).resolve()), "--role", role]


def leaf():
    store("leaf_ready.json", {"inner_pid": os.getpid()})
    time.sleep(25)


def job():
    worker = subprocess.Popen(spawn("leaf"), start_new_session=True)
    worker.wait(timeout=26)


def init():
    require(os.getpid() == 1, "only the private namespace's init may run the test")
    child = subprocess.Popen(spawn("job"), start_new_session=True)
    deadline = time.monotonic() + 18
    while time.monotonic() < deadline:
        if (ROOT / "request_exit.json").is_file():
            request = read("request_exit.json")
            if request == {"scope": str(ROOT), "request": "exit-private-namespace"}:
                store("namespace_exit.json", {"own_job_still_live": child.poll() is None, "disposition": "requested"})
                return
        time.sleep(0.05)
    store("namespace_exit.json", {"own_job_still_live": child.poll() is None, "disposition": "deadline"})


def controller():
    start = time.monotonic()
    scope = subprocess.Popen(
        ["/usr/bin/unshare", "--user", "--map-current-user", "--pid", "--fork", "--mount", "--mount-proc",
         "--net", *spawn("init")], stdin=subprocess.DEVNULL,
    )
    try:
        while not (ROOT / "leaf_ready.json").is_file():
            require(time.monotonic() - start < 5 and scope.poll() is None, "private tree did not become ready")
            time.sleep(0.05)
        init_pid = direct_child(scope.pid)
        job_pid = direct_child(init_pid)
        leaf_pid = direct_child(job_pid)
        pids = dict(init=snapshot(init_pid), job=snapshot(job_pid), leaf=snapshot(leaf_pid))
        require(len({entry["pidns"] for entry in pids.values()}) == 1, "private tree namespace mismatch")
        require(pids["init"]["nspid"][-1] == 1, "private PID 1 not identified")
        for role, identity in pids.items():
            require(identity["uid"] == UID and identity["argv"][-2:] == ["--role", role], "substitute role/UID mismatch")
        require(pids["job"]["sid"] == job_pid and pids["leaf"]["sid"] == leaf_pid, "sessions did not detach")
        store("host_owned_tree.json", pids)
        reader = subprocess.run(spawn("observer"), check=False, timeout=3)
        require(reader.returncode == 0, "independent short observer did not finish")
        require(exact_identity(pids["leaf"], snapshot(leaf_pid)), "observer exit did not leave the known leaf alive")
        wrong_tick = dict(pids["leaf"], ticks=pids["leaf"]["ticks"] + 1)
        require(not exact_identity(wrong_tick, snapshot(leaf_pid)), "PID reuse negative case passed")
        store("controller_checks.json", {"observer_rc": reader.returncode, "leaf_survived_observer": True,
                                           "changed_birth_tick_rejected": True})
        # Give the requester a bounded reconnection window while the tree is still live.
        time.sleep(max(0, 8 - (time.monotonic() - start)))
        store("request_exit.json", {"scope": str(ROOT), "request": "exit-private-namespace"})
    finally:
        rc = scope.wait(timeout=max(1, 23 - (time.monotonic() - start)))
        store("namespace_wrapper_exit.json", {"rc": rc, "elapsed_seconds": time.monotonic() - start})


def absent_status(identity):
    try:
        current = snapshot(identity["pid"])
    except FileNotFoundError:
        return "gone"
    return "original_still_present" if exact_identity(identity, current) else "pid_reused"


def observer():
    row = read("host_owned_tree.json")["leaf"]
    require(exact_identity(row, snapshot(row["pid"])), "independent observer sees a different leaf")


def verify():
    row = read("namespace_wrapper_exit.json")
    outcome = read("namespace_exit.json")
    checks = read("controller_checks.json")
    owned = read("host_owned_tree.json")
    require(all(x["boot_id"] == boot() for x in owned.values()), "a new boot cannot close the earlier evidence")
    status = {role: absent_status(identity) for role, identity in owned.items()}
    summary = {"wrapper": row, "namespace_exit": outcome, "controller_checks": checks, "host_disposition": status}
    print(json.dumps(summary, sort_keys=True))
    require(row["rc"] == 0 and row["elapsed_seconds"] < 23, "wrapper did not settle within CPU budget")
    require(outcome == {"own_job_still_live": True, "disposition": "requested"}, "normal namespace exit not triggered as recorded")
    require(all(value in {"gone", "pid_reused"} for value in status.values()), "original private processes remain")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", choices=("controller", "init", "job", "leaf", "observer", "verify"), required=True)
    role = parser.parse_args().role
    require(sys.platform == "linux" and socket.gethostname() == "newslab-server-241" and os.getuid() == UID,
            "this pending probe has a fixed 241 CPU account scope")
    require(ROOT.resolve(strict=True) == ROOT and ROOT.stat().st_uid == UID, "exact owned CPU-only root required")
    require((ROOT.stat().st_mode & 0o777) == 0o700, "private CPU-only root required")
    require(os.environ.get("CUDA_VISIBLE_DEVICES") == "" and os.environ.get("NVIDIA_VISIBLE_DEVICES") == "",
            "GPU environment must be disabled")
    {"controller": controller, "init": init, "job": job, "leaf": leaf, "observer": observer, "verify": verify}[role]()


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(json.dumps({"status": "UNKNOWN_OR_REFUSED", "reason": str(exc)}), flush=True)
        raise SystemExit(2)
