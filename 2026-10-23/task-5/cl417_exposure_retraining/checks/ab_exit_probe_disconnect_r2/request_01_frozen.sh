#!/bin/bash
set -eu
umask 077
nvidia-smi --query-gpu=index,pci.bus_id --format=csv,noheader -i 1
H=/home/thsxw/cl417_exposure
R="$H/ab_exit_cpu_disconnect_r2"
P=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
C=${SSH_CONNECTION:?first dedicated SSH connection required}
test "$(hostname -s)" = newslab-server-241
test "$(id -un)" = thsxw
test "$(id -u)" = 1000090
test -O "$H"
test "$(realpath -e "$H")" = "$H"
test -x "$P"
test ! -e "$R"
test ! -L "$R"
mkdir -m 700 -- "$R"
test "$(realpath -e "$R")" = "$R"
test -O "$R"
mkdir -m 700 -- "$R/home" "$R/tmp"
cd "$R"
cat > cpu_exit_probe_r2.py <<'CL417_FROZEN'
"""Bound CPU-only controller, dedicated SSH witness, and independent readback."""
import argparse
import ipaddress
import json
import os
import signal
import socket
import subprocess
import sys
import time
from pathlib import Path

# The approved interpreter stays isolated; add only the confirmed private script directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from exit_identity_r2 import PROC, boot_id, host_view, inspect_exit, same_owner, task_stat


ROOT = Path("/home/thsxw/cl417_exposure/ab_exit_cpu_disconnect_r2")
HOST = "newslab-server-241"
UID = 1000090
CASE = "cl417-ab-exit-cpu-disconnect-r2"
MAX_RECORD_BYTES = 8192


def require(condition, message):
    if not condition:
        raise ValueError(message)


def put(name, value):
    raw = (json.dumps(value, sort_keys=True) + "\n").encode()
    require(len(raw) <= MAX_RECORD_BYTES, "record too large")
    draft = ROOT / (name + ".pending")
    with draft.open("xb") as stream:
        stream.write(raw)
        stream.flush()
        os.fsync(stream.fileno())
    os.link(draft, ROOT / name)
    directory = os.open(ROOT, os.O_DIRECTORY | os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def get(name):
    path = ROOT / name
    require(path.resolve(strict=True) == path and path.is_file(), "invalid evidence path")
    with path.open("rb") as stream:
        raw = stream.read(MAX_RECORD_BYTES + 1)
    require(len(raw) <= MAX_RECORD_BYTES, "oversize evidence")
    return json.loads(raw)


def clock():
    return {"utc_ns": time.time_ns(), "monotonic_ns": time.monotonic_ns()}


def ssh_tuple():
    value = os.environ["CL417_PROBE_SSH_CONNECTION"].split()
    require(len(value) == 4, "OpenSSH connection identity missing")
    ipaddress.ip_address(value[0])
    ipaddress.ip_address(value[2])
    require(all(field.isdigit() and 0 < int(field) <= 65535 for field in value[1::2]), "invalid SSH port")
    return " ".join(value)


def snapshot(pid):
    base = PROC / str(pid)
    before = task_stat(pid)
    now_boot = boot_id()
    values = dict(line.split(":", 1) for line in (base / "status").read_text().splitlines() if ":" in line)
    cmd = (base / "cmdline").read_bytes().rstrip(b"\0").decode().split("\0")
    ns = os.readlink(base / "ns/pid")
    after = task_stat(pid)
    require(before[:5] == after[:5] and now_boot == boot_id(), "unstable ownership snapshot")
    return {"pid": pid, "ticks": before[1], "parent": before[2], "sid": before[4], "state": after[5],
            "uid": int(values["Uid"].split()[1]), "nspid": [int(v) for v in values["NSpid"].split()],
            "pidns": ns, "boot_id": now_boot, "argv": cmd}


def direct_child(pid):
    children = (PROC / str(pid) / "task" / str(pid) / "children").read_text().split()
    require(len(children) == 1, "expected one owned direct descendant")
    return int(children[0])


def spawn(role):
    return [sys.executable, "-I", "-B", "-S", str(Path(__file__).resolve()), "--role", role]


def wait_file(name, deadline, process=None):
    while time.monotonic() < deadline:
        if (ROOT / name).is_file():
            return get(name)
        if process is not None:
            require(process.poll() is None, "CPU tree exited before ready")
        time.sleep(0.05)
    raise ValueError(f"deadline before {name}")


def leaf():
    put("leaf_ready.json", {"inner_pid": os.getpid()})
    time.sleep(20)


def job():
    worker = subprocess.Popen(spawn("leaf"), start_new_session=True)
    worker.wait(timeout=21)


def init():
    require(os.getpid() == 1, "substitute init is outside the private PID namespace")
    child = subprocess.Popen(spawn("job"), start_new_session=True)
    deadline = time.monotonic() + 17
    expected = {"case": CASE, "scope": str(ROOT), "request": "exit-private-namespace"}
    disposition = "deadline"
    while time.monotonic() < deadline:
        if (ROOT / "request_exit.json").is_file():
            if get("request_exit.json") == expected:
                disposition = "requested"
            else:
                disposition = "refused"
            break
        time.sleep(0.05)
    put("namespace_exit.json", {"case": CASE, "own_job_still_live": child.poll() is None,
                               "disposition": disposition, **clock()})


def take_tree(owned):
    observed = {role: snapshot(identity["pid"]) for role, identity in owned.items()}
    require(all(same_owner(owned[role], row) and row["state"] not in {"Z", "X"}
                for role, row in observed.items()), "same live private tree is no longer visible")
    return observed


def controller():
    started = time.monotonic()
    view = host_view()
    require(view["unfiltered_proc"], "filtered host /proc cannot provide exit disposition")
    supervisor = snapshot(os.getpid())
    require(supervisor["sid"] == supervisor["parent"],
            "controller is outside the dedicated timeout session")
    limiter = snapshot(supervisor["parent"])
    require(limiter["uid"] == UID and limiter["argv"][:2] == ["/usr/bin/timeout", "23s"]
            and limiter["argv"][-2:] == ["--role", "controller"], "unbound timeout process")
    conn = ssh_tuple()
    scope = subprocess.Popen(
        ["/usr/bin/unshare", "--user", "--map-current-user", "--pid", "--fork", "--mount", "--mount-proc",
         "--net", *spawn("init")], stdin=subprocess.DEVNULL,
    )
    try:
        location = wait_file("leaf_ready.json", started + 5, scope)
        init_pid = direct_child(scope.pid)
        job_pid = direct_child(init_pid)
        leaf_pid = direct_child(job_pid)
        owned = dict(init=snapshot(init_pid), job=snapshot(job_pid), leaf=snapshot(leaf_pid))
        require(len({x["pidns"] for x in owned.values()}) == 1, "private tree namespace mismatch")
        require(owned["init"]["nspid"][-1] == 1 and owned["leaf"]["nspid"][-1] == location["inner_pid"],
                "inner PID mapping differs")
        require(owned["init"]["pidns"] != view["pid_view"], "namespace is not private")
        for role, row in owned.items():
            require(row["uid"] == UID and row["argv"] == spawn(role), "unbound substitute role/UID")
        require(owned["job"]["sid"] == job_pid and owned["leaf"]["sid"] == leaf_pid, "sessions did not detach")
        put("host_owned_tree.json", {"case": CASE, "first_connection": conn, "view": view, "tree": owned,
                                    "supervision": {"controller": supervisor, "timeout": limiter}, **clock()})
        witness = wait_file("disconnect_live.json", started + 13, scope)
        require(witness["case"] == CASE and witness["connection"] == conn
                and witness["view"] == view and witness["transport"] == "ssh_stdout_epipe", "unbound disconnect witness")
        require(all(same_owner(owned[role], witness["tree"][role]) for role in owned), "witness tree identity changed")
        take_tree(owned)
        put("request_exit.json", {"case": CASE, "scope": str(ROOT), "request": "exit-private-namespace"})
    finally:
        rc = scope.wait(timeout=max(0.1, 22 - (time.monotonic() - started)))
        put("namespace_wrapper_exit.json", {"case": CASE, "rc": rc,
                                           "elapsed_seconds": time.monotonic() - started, **clock()})


def transport_line(text):
    raw = (text + "\n").encode()
    require(os.write(1, raw) == len(raw), "partial SSH pipe write")


def witness():
    signal.signal(signal.SIGHUP, signal.SIG_IGN)
    signal.signal(signal.SIGPIPE, signal.SIG_IGN)
    relation = wait_file("host_owned_tree.json", time.monotonic() + 6)
    connection = ssh_tuple()
    require(relation["first_connection"] == connection and host_view() == relation["view"], "wrong observation connection")
    channel = os.readlink("/proc/self/fd/1")
    require(channel.startswith(("pipe:[", "socket:[")), "SSH witness stdout is not a pipe or socket")
    take_tree(relation["tree"])
    transport_line("CL417_READY " + json.dumps({"case": CASE, "connection": connection, **clock()}, sort_keys=True))
    deadline = time.monotonic() + 8
    while time.monotonic() < deadline:
        time.sleep(0.1)
        try:
            transport_line("CL417_HEARTBEAT")
        except BrokenPipeError:
            broken = clock()
            require(host_view() == relation["view"], "host view changed after transport loss")
            live = take_tree(relation["tree"])
            put("disconnect_live.json", {"case": CASE, "connection": connection, "view": relation["view"],
                                         "transport": "ssh_stdout_epipe", "ssh_stdout": channel, "tree": live,
                                         "observer": snapshot(os.getpid()),
                                         "disconnect_at": broken, "live_after": clock()})
            return
    raise ValueError("SSH observation pipe did not disconnect before its deadline")


def verify():
    started = time.monotonic()
    second = ssh_tuple()
    relation = get("host_owned_tree.json")
    require(second != relation["first_connection"], "readback used the first SSH transport")
    require(host_view() == relation["view"], "independent host PID view cannot be confirmed")
    witness_data = wait_file("disconnect_live.json", started + 5)
    wrapper = wait_file("namespace_wrapper_exit.json", started + 5)
    outcome = get("namespace_exit.json")
    require(all(record["case"] == CASE for record in (relation, witness_data, wrapper, outcome)),
            "mixed CPU substitute evidence")
    require(witness_data["transport"] == "ssh_stdout_epipe"
            and witness_data["connection"] == relation["first_connection"]
            and witness_data["view"] == relation["view"], "unbound transport loss")
    require(all(same_owner(row, witness_data["tree"][role]) and witness_data["tree"][role]["state"] not in {"Z", "X"}
                for role, row in relation["tree"].items()), "no same-live-tree observation after transport loss")
    ordered = (relation["monotonic_ns"], witness_data["disconnect_at"]["monotonic_ns"],
               witness_data["live_after"]["monotonic_ns"], outcome["monotonic_ns"], wrapper["monotonic_ns"])
    require(all(a <= b for a, b in zip(ordered, ordered[1:])), "disconnect, live observation and exit are out of order")
    known = {**relation["tree"], **relation["supervision"], "first_observer": witness_data["observer"]}
    require(set(known) == {"init", "job", "leaf", "controller", "timeout", "first_observer"},
            "known CPU process references incomplete")
    while True:
        disposition = {role: inspect_exit(row, relation["view"]) for role, row in known.items()}
        settled = all(row["state"] in {"gone", "pid_reused"} for row in disposition.values())
        if settled or time.monotonic() - started >= 5.5:
            break
        time.sleep(0.05)
    valid = (wrapper["rc"] == 0 and wrapper["elapsed_seconds"] < 23 and outcome["disposition"] == "requested"
             and outcome["own_job_still_live"] and settled and time.monotonic() - started <= 7)
    result = {"case": CASE, "result": "PASS" if valid else "UNKNOWN", "independent_connection": second,
              "first_connection": relation["first_connection"], "native_disconnect": witness_data,
              "namespace_exit": outcome, "namespace_wrapper": wrapper, "host_disposition": disposition, **clock()}
    print(json.dumps(result, sort_keys=True), flush=True)
    return 0 if valid else 2


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--role", choices=("controller", "init", "job", "leaf", "witness", "verify"), required=True)
    role = parser.parse_args().role
    require(sys.platform == "linux" and socket.gethostname() == HOST and os.getuid() == UID, "unbound test account")
    require(ROOT.resolve(strict=True) == ROOT and ROOT.stat().st_uid == UID
            and ROOT.stat().st_mode & 0o777 == 0o700, "canonical private CPU root required")
    require(all(os.environ.get(name) == "" for name in ("CUDA_VISIBLE_DEVICES", "NVIDIA_VISIBLE_DEVICES")),
            "GPU environment must be disabled")
    return globals()[role]()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(json.dumps({"case": CASE, "result": "UNKNOWN", "reason": str(exc)}), flush=True)
        sys.exit(2)
CL417_FROZEN
cat > exit_identity_r2.py <<'CL417_FROZEN'
"""Separate process ownership from evidence that a specific birth has disappeared."""
import os
import re
from pathlib import Path


PROC = Path("/proc")
PID_VIEW = re.compile(r"pid:\[\d+\]\Z")


def boot_id():
    return (PROC / "sys/kernel/random/boot_id").read_text(encoding="ascii").strip()


def host_view():
    view = (PROC / "self/ns/pid").readlink().as_posix()
    mounts = (PROC / "self/mountinfo").read_text(encoding="utf-8").splitlines()
    matching = [row.split(" - ", 1) for row in mounts if row.split()[4] == "/proc"]
    visible = False
    if len(matching) == 1:
        left, right = matching[0]
        fs_type, _, super_options = right.split()
        options = left.split()[5].split(",") + super_options.split(",")
        visible = (fs_type == "proc" and left.split()[3] == "/" and os.readlink(PROC / "self") == str(os.getpid())
                   and all(option in {"hidepid=0", "hidepid=off"}
                           for option in options if option.startswith("hidepid=")))
    return {"boot_id": boot_id(), "pid_view": view, "unfiltered_proc": visible and PID_VIEW.fullmatch(view) is not None}


def dir_stamp(pid):
    info = (PROC / str(pid)).stat()
    return info.st_dev, info.st_ino


def task_stat(pid):
    raw = (PROC / str(pid) / "stat").read_text(encoding="ascii")
    prefix, tail = raw.rsplit(") ", 1)
    number = int(prefix.split(" ", 1)[0])
    fields = tail.split()
    return number, int(fields[19]), int(fields[1]), int(fields[2]), int(fields[3]), fields[0]


def same_owner(original, observed):
    """A more restrictive predicate for actively claiming this exact substitute."""
    keys = ("pid", "ticks", "uid", "pidns", "boot_id", "argv", "nspid", "parent", "sid")
    return all(key in original and key in observed and original[key] == observed[key] for key in keys)


def visible_dir(pid, stat_dir):
    try:
        return stat_dir(pid)
    except FileNotFoundError:
        # Absence of the PID directory is distinct from absence of any child field.
        return None


def inspect_exit(original, expected_view, *, read_view=host_view, stat_dir=dir_stamp, read_stat=task_stat):
    """Return positive exit evidence only from a stable, same-boot host /proc view."""
    pid = original["pid"]
    result = {"pid": pid, "expected_ticks": original["ticks"], "state": "UNKNOWN"}
    try:
        if type(pid) is not int or pid <= 1 or type(original["ticks"]) is not int or original["ticks"] <= 0:
            return {**result, "reason": "unbound original birth identity"}
        before = read_view()
        result["view"] = before
        if (before != expected_view or original["boot_id"] != before["boot_id"]
                or before.get("unfiltered_proc") is not True):
            return {**result, "reason": "unbound boot or PID view"}
        first_dir = visible_dir(pid, stat_dir)
        if first_dir is None:
            second_dir = visible_dir(pid, stat_dir)
            if second_dir is None and read_view() == before:
                return {**result, "state": "gone", "pid_directory_observations": [None, None]}
            return {**result, "reason": "PID directory or view changed"}
        first = read_stat(pid)
        middle_dir = visible_dir(pid, stat_dir)
        last = read_stat(pid)
        final_dir = visible_dir(pid, stat_dir)
        end = read_view()
        result["observed_ticks"] = [first[1], last[1]]
        if first_dir != middle_dir or middle_dir != final_dir or end != before:
            return {**result, "reason": "PID directory or view changed"}
        if first[0] != pid or last[0] != pid or first[1] != last[1]:
            return {**result, "reason": "unstable PID birth sample"}
        state = "original_still_present" if first[1] == original["ticks"] else "pid_reused"
        return {**result, "state": state, "pid_directory_stamp": first_dir,
                "task_state": last[5]}
    except (OSError, ValueError, IndexError, TypeError) as exc:
        return {**result, "reason": type(exc).__name__}
CL417_FROZEN
sha256sum -c - <<'CL417_FROZEN'
698df6e5534b5b3262439ec9d135a133c33eabecc1ebb896a340a62ad477d20b  cpu_exit_probe_r2.py
0857f2c7be3b1e4b472483885e26cfe564ce74eb0b083effb08b32f91313f7e4  exit_identity_r2.py
CL417_FROZEN
ulimit -f 128
test ! -e "$R/controller.log"
env -i PATH=/usr/bin:/bin HOME="$R/home" TMPDIR="$R/tmp" CUDA_VISIBLE_DEVICES= NVIDIA_VISIBLE_DEVICES= \
  CL417_PROBE_SSH_CONNECTION="$C" /usr/bin/nohup /usr/bin/setsid /usr/bin/timeout 23s \
  "$P" -I -B -S -u "$R/cpu_exit_probe_r2.py" --role controller \
  </dev/null >"$R/controller.log" 2>&1 &
printf 'CL417_PRIVATE_CONTROLLER_REQUEST %s\n' "$!"
exec env -i PATH=/usr/bin:/bin HOME="$R/home" TMPDIR="$R/tmp" CUDA_VISIBLE_DEVICES= NVIDIA_VISIBLE_DEVICES= \
  CL417_PROBE_SSH_CONNECTION="$C" "$P" -I -B -S -u "$R/cpu_exit_probe_r2.py" --role witness
