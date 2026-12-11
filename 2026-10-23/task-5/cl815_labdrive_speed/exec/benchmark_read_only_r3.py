import fcntl
import json
import mmap
import multiprocessing as mp
import os
import pwd
import random
import re
import signal
import stat
import subprocess
import time
from datetime import datetime
from multiprocessing.connection import wait
from pathlib import Path


MOUNT = "/home/thsxw/labdrive_home"
SOURCE = "thsxw@140.112.28.100:/home"
TARGET = "cl815_readtest"
NAS = "140.112.28.100"
NAMES = tuple(f"payload_{i:02d}.bin" for i in range(1, 9))
MIB = 2**20
FILE_BYTES = 4 * 2**30
SEQUENTIAL_BYTES = 4 * MIB
RANDOM_BYTES = 431_518
GAP_NS = 600 * 10**9
DIRECT_RX_MIN = 0.90
BUFFERED_RX_MAX = 0.20
RX_COUNTER = Path("/sys/class/net/eno1/statistics/rx_bytes")
RX_PACKET_COUNTER = Path("/sys/class/net/eno1/statistics/rx_packets")
HZ = os.sysconf("SC_CLK_TCK")
READ_WINDOW_NS = 55 * 10**9
READ_CAP_NS = 60 * 10**9
REPORT_GRACE_NS = 4 * 10**9


def record(event, **details):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **details}, separators=(",", ":")), flush=True)


def require(name, observed, expected):
    record("check", name=name, observed=observed, expected=expected, match=observed == expected)
    if observed != expected:
        raise RuntimeError(name)


def mount_id():
    mounts = []
    for line in Path("/proc/self/mountinfo").read_text().splitlines():
        before, after = (part.split() for part in line.split(" - ", 1))
        if before[4] == MOUNT:
            mounts.append((int(before[0]), after[0], after[1]))
    if len(mounts) != 1 or mounts[0][1:] != ("fuse.sshfs", SOURCE):
        record("mount_mismatch", observed=mounts, expected=["fuse.sshfs", SOURCE])
        raise RuntimeError("Target SSHFS mount is absent or different")
    return mounts[0][0]


def fd_mount(fd):
    lines = Path(f"/proc/self/fdinfo/{fd}").read_text().splitlines()
    return int(next(line.split(":", 1)[1] for line in lines if line.startswith("mnt_id:")))


def telemetry_processes():
    rows = subprocess.run(["ps", "-u", "thsxw", "-o", "pid=,ppid=,comm="], capture_output=True, text=True, check=True)
    processes = [(int(pid), int(parent), name) for pid, parent, name in (line.split() for line in rows.stdout.splitlines() if line.strip())]
    matched = []
    for pid, _, name in processes:
        if name != "sshfs":
            continue
        try:
            arguments = Path(f"/proc/{pid}/cmdline").read_bytes().split(b"\0")
        except FileNotFoundError:
            continue
        if os.fsencode(MOUNT) in arguments and os.fsencode(SOURCE) in arguments:
            matched.append(pid)
    require("one target sshfs process", len(matched), 1)
    sshfs = matched[0]
    targets = {sshfs: "sshfs"}
    targets.update({pid: "ssh_transport_child" for pid, parent, name in processes if name == "ssh" and parent == sshfs})
    record("telemetry_targets", pids=targets, clock_ticks_per_second=HZ, interface="eno1")
    return targets


def snapshot(targets):
    tick_values = {}
    for pid, name in targets.items():
        fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
        tick_values[pid] = {"name": name, "user": int(fields[11]), "system": int(fields[12]), "start": int(fields[19])}
    return {"clock_ns": time.monotonic_ns(), "rx_bytes": int(RX_COUNTER.read_text()),
            "rx_packets": int(RX_PACKET_COUNTER.read_text()), "processes": tick_values}


def deadline_error(signum, frame):
    raise TimeoutError("read deadline")


def open_reader(directory_fd, name, direct):
    mode = os.O_RDONLY | os.O_NOFOLLOW | (os.O_DIRECT if direct else 0)
    fd = os.open(name, mode, dir_fd=directory_fd)
    flags = fcntl.fcntl(fd, fcntl.F_GETFL)
    current = os.fstat(fd)
    if bool(flags & os.O_DIRECT) != direct or not stat.S_ISREG(current.st_mode) or current.st_size != FILE_BYTES:
        os.close(fd)
        raise RuntimeError("Reader flags or generated file identity differs")
    return fd, flags


def control_read(fd, flags, offsets, label):
    signal.signal(signal.SIGALRM, deadline_error)
    payload = 0
    with mmap.mmap(-1, SEQUENTIAL_BYTES, flags=mmap.MAP_SHARED) as buffer, memoryview(buffer) as view:
        rx_before = int(RX_COUNTER.read_text())
        started = time.monotonic_ns()
        signal.setitimer(signal.ITIMER_REAL, 59.8)
        try:
            for offset, size in offsets:
                actual = os.preadv(fd, [view[:size]], offset)
                if actual != size:
                    raise OSError(f"Control short read at {offset}: {actual}/{size}")
                payload += actual
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        finished = time.monotonic_ns()
        rx_after = int(RX_COUNTER.read_text())
    event = {"label": label, "flags": flags, "direct": bool(flags & os.O_DIRECT), "requests": len(offsets), "bytes": payload,
             "elapsed_ns": finished - started, "rx_before": rx_before, "rx_after": rx_after}
    record("cache_control", **event)
    return event


def capability(directory_fd):
    fd, flags = open_reader(directory_fd, NAMES[0], True)
    try:
        control_read(fd, flags, [(0, SEQUENTIAL_BYTES), (123, RANDOM_BYTES)], "capability")
    finally:
        os.close(fd)


def cache_controls(directory_fd):
    offsets = [(i * SEQUENTIAL_BYTES, SEQUENTIAL_BYTES) for i in range(16)]
    generator = random.Random(815000)
    offsets.extend((generator.randrange(128 * MIB - RANDOM_BYTES + 1), RANDOM_BYTES) for _ in range(128))
    buffered_fd, buffered_flags = open_reader(directory_fd, NAMES[0], False)
    try:
        control_read(buffered_fd, buffered_flags, offsets, "buffered_prime")
        hot = control_read(buffered_fd, buffered_flags, offsets, "buffered_repeat")
        direct_fd, direct_flags = open_reader(directory_fd, NAMES[0], True)
        try:
            direct = control_read(direct_fd, direct_flags, offsets, "direct_same_offsets")
        finally:
            os.close(direct_fd)
    finally:
        os.close(buffered_fd)
    hot_ratio = (hot["rx_after"] - hot["rx_before"]) / hot["bytes"]
    direct_ratio = (direct["rx_after"] - direct["rx_before"]) / direct["bytes"]
    record("cache_evidence", buffered_rx_ratio=hot_ratio, buffered_max=BUFFERED_RX_MAX,
           direct_rx_ratio=direct_ratio, direct_min=DIRECT_RX_MIN)
    require("warm buffered repeat RX fraction at most 0.20", hot_ratio <= BUFFERED_RX_MAX, True)
    require("direct repeat RX fraction at least 0.90", direct_ratio >= DIRECT_RX_MIN, True)


def run_worker(directory_fd, name, worker, mode, seed, receiver, reporter, parent_ends):
    for connection in parent_ends:
        connection.close()
    size = RANDOM_BYTES if mode == "random" else SEQUENTIAL_BYTES
    generator = random.Random(seed)
    signal.signal(signal.SIGALRM, deadline_error)
    fd = None
    try:
        fd, flags = open_reader(directory_fd, name, True)
        with mmap.mmap(-1, size, flags=mmap.MAP_SHARED) as buffer, memoryview(buffer) as view:
            reporter.send(("ready", {"worker": worker, "file": name, "flags": flags, "direct": True, "seed": seed, "request_bytes": size}))
            start_at, stop_at = receiver.recv()
            samples = []
            offset = 0
            count = 0
            reason = "file_end"
            user_start = time.process_time_ns()
            while mode == "random" or offset < FILE_BYTES:
                if mode == "random":
                    offset = generator.randrange(FILE_BYTES - size + 1)
                start_read = time.monotonic_ns()
                if start_read >= stop_at:
                    reason = "deadline"
                    break
                try:
                    signal.setitimer(signal.ITIMER_REAL, max(0.000001, (stop_at - start_read) / 1e9))
                    actual = os.preadv(fd, [view], offset)
                    end_read = time.monotonic_ns()
                except TimeoutError as problem:
                    if str(problem) != "read deadline":
                        raise
                    reason = "deadline"
                    break
                finally:
                    signal.setitimer(signal.ITIMER_REAL, 0)
                if actual != size:
                    raise OSError(f"Short read at {offset}: {actual}/{size}")
                samples.append([offset, actual, end_read - start_read])
                count += 1
                offset += size
                if len(samples) >= 64:
                    reporter.send(("samples", {"worker": worker, "rows": samples}))
                    samples = []
            ended = time.monotonic_ns()
            reporter.send(("io_stopped", {"worker": worker, "io_stopped_ns": ended, "started_ns": start_at}))
            if samples:
                reporter.send(("samples", {"worker": worker, "rows": samples}))
            reporter.send(("done", {"worker": worker, "count": count, "reason": reason,
                                    "started_ns": start_at, "ended_ns": ended,
                                    "process_cpu_ns": time.process_time_ns() - user_start}))
    except BaseException as problem:
        reporter.send(("error", {"worker": worker, "error": repr(problem)}))
        raise
    finally:
        if fd is not None:
            os.close(fd)
        receiver.close()
        reporter.close()


def message(connection):
    event, data = connection.recv()
    if event == "error":
        record("reader_error", **data)
        raise RuntimeError(data["error"])
    return event, data


def phase(directory_fd, mount, targets, round_number, mode, workers):
    if mount_id() != mount or fd_mount(directory_fd) != mount:
        raise RuntimeError("Benchmark mount ID changed")
    context = mp.get_context("fork")
    children = []
    parent_ends = []
    commands = []
    reports = []
    effects = {"round": round_number, "mode": mode, "workers": workers}
    pinger = None
    try:
        for index in range(workers):
            command_rx, command_tx = context.Pipe(duplex=False)
            reports_rx, reports_tx = context.Pipe(duplex=False)
            seed = 815000 + 1000 * round_number + 100 * workers + index
            close_in_child = (*parent_ends, command_tx, reports_rx)
            child = context.Process(target=run_worker, args=(directory_fd, NAMES[index % len(NAMES)], index, mode, seed,
                                                              command_rx, reports_tx, close_in_child))
            child.start()
            children.append(child)
            command_rx.close()
            reports_tx.close()
            commands.append(command_tx)
            reports.append(reports_rx)
            parent_ends.extend((command_tx, reports_rx))

        pending = set(reports)
        ready_end = time.monotonic() + 10
        while pending:
            readable = wait(pending, timeout=max(0, ready_end - time.monotonic()))
            if not readable:
                raise TimeoutError("Readers did not become ready")
            for connection in readable:
                event, data = message(connection)
                if event != "ready":
                    raise RuntimeError("Unexpected reader readiness protocol")
                record("reader_ready", **effects, **data)
                pending.remove(connection)

        before = snapshot(targets)
        ping_command = ["ping", "-n", "-q", "-c", "10", "-i", "0.2", "-W", "1", NAS]
        pinger = subprocess.Popen(ping_command,
                                  stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        started = time.monotonic_ns()
        stop_at = started + READ_WINDOW_NS
        hard_cap = started + READ_CAP_NS
        record("phase_start", **effects, started_ns=started, deadline_ns=stop_at, hard_cap_ns=hard_cap, read_seconds_cap=60)
        for command in commands:
            command.send((started, stop_at))
            command.close()

        pending = set(reports)
        done = []
        io_stops = {}
        io_bytes = 0
        while pending:
            parent_end = hard_cap if len(io_stops) < workers else hard_cap + REPORT_GRACE_NS
            remaining_seconds = (parent_end - time.monotonic_ns()) / 1e9
            readable = wait(pending, timeout=max(0, remaining_seconds))
            if not readable:
                raise TimeoutError(f"Missing reader stop evidence at the deadline: I/O stopped {len(io_stops)}/{workers}")
            for connection in readable:
                event, data = message(connection)
                if event == "samples":
                    io_bytes += sum(row[1] for row in data["rows"])
                    record("sample_batch", **effects, **data)
                elif event == "io_stopped":
                    if data["worker"] in io_stops or not started < data["io_stopped_ns"] <= hard_cap:
                        raise TimeoutError(f"Reader I/O exceeded its physical limit: {data}")
                    io_stops[data["worker"]] = data["io_stopped_ns"]
                    record("reader_io_stopped", **effects, **data)
                elif event == "done":
                    if io_stops[data["worker"]] != data["ended_ns"]:
                        raise RuntimeError("Reader stop evidence differs from the final record")
                    done.append(data)
                    record("reader_done", **effects, **data)
                    pending.remove(connection)
                else:
                    raise RuntimeError("Unexpected reader protocol")
        after = snapshot(targets)
        output, errors = pinger.communicate(timeout=9)
        packets = re.search(r"(\d+) packets transmitted", output)
        transmitted = int(packets[1]) if packets else None
        record("phase_ping", **effects, command=ping_command, address=NAS, count=10, transmitted=transmitted,
               exit=pinger.returncode, stdout=output, stderr=errors)
        if pinger.returncode not in (0, 1) or transmitted != 10:
            raise RuntimeError(f"Ping count or exit differs: count={transmitted}, exit={pinger.returncode}")
        for child in children:
            child.join(timeout=2)
            if child.exitcode != 0:
                raise RuntimeError(f"Reader PID {child.pid} exited {child.exitcode}")
        for pid in targets:
            if before["processes"][pid]["start"] != after["processes"][pid]["start"]:
                raise RuntimeError("Telemetry PID identity changed")
        if io_bytes <= 0 or mount_id() != mount:
            raise RuntimeError("Read phase produced no bytes or the mount changed")
        end_ns = max(item["ended_ns"] for item in done)
        rx_ratio = (after["rx_bytes"] - before["rx_bytes"]) / io_bytes
        record("phase_end", **effects, bytes=io_bytes, started_ns=started, ended_ns=end_ns,
               elapsed_ns=end_ns - started, rx_ratio=rx_ratio, meter_before=before, meter_after=after)
        require(f"round {round_number} {mode} {workers} RX/payload >= 0.90", rx_ratio >= DIRECT_RX_MIN, True)
    finally:
        if pinger is not None and pinger.poll() is None:
            pinger.terminate()
            pinger.communicate()
        for child in children:
            if child.is_alive():
                child.terminate()
            child.join(timeout=3)
            if child.is_alive():
                child.kill()
                child.join(timeout=3)
        for connection in parent_ends:
            connection.close()


def main():
    require("account", pwd.getpwuid(os.geteuid()).pw_name, "thsxw")
    record("benchmark_constants", direct_flag=os.O_DIRECT, file_bytes=FILE_BYTES, sequential_bytes=SEQUENTIAL_BYTES,
           random_bytes=RANDOM_BYTES, gap_ns=GAP_NS, hostname=os.uname().nodename,
           read_window_ns=READ_WINDOW_NS, hard_cap_ns=READ_CAP_NS, report_grace_ns=REPORT_GRACE_NS)
    mount = mount_id()
    targets = telemetry_processes()
    dir_flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    parent_fd = os.open(MOUNT, dir_flags)
    try:
        require("parent mount ID", fd_mount(parent_fd), mount)
        directory_fd = os.open(TARGET, dir_flags, dir_fd=parent_fd)
        try:
            require("test directory mount ID", fd_mount(directory_fd), mount)
            require("read-only retry directory names", sorted(os.listdir(directory_fd)), list(NAMES))
            for name in NAMES:
                info = os.stat(name, dir_fd=directory_fd, follow_symlinks=False)
                require(f"reopen regular file and bytes {name}", (stat.S_ISREG(info.st_mode), info.st_size), (True, FILE_BYTES))
                record("retry_file", path=f"{MOUNT}/{TARGET}/{name}", bytes=info.st_size, inode=info.st_ino)
            capability(directory_fd)
            cache_controls(directory_fd)
            for round_number in (1, 2):
                record("round_start", round=round_number, monotonic_ns=time.monotonic_ns())
                for mode, workers in (("sequential", 1), ("sequential", 8), ("random", 8), ("random", 16)):
                    phase(directory_fd, mount, targets, round_number, mode, workers)
                finished = time.monotonic_ns()
                record("round_end", round=round_number, monotonic_ns=finished)
                if round_number == 1:
                    until = finished + GAP_NS
                    while time.monotonic_ns() < until:
                        remaining = (until - time.monotonic_ns()) / 1e9
                        record("round_gap", remaining_seconds=max(0, remaining))
                        if remaining > 0:
                            time.sleep(min(60, remaining))
            for name in NAMES:
                info = os.stat(name, dir_fd=directory_fd, follow_symlinks=False)
                require(f"retained length {name}", info.st_size, FILE_BYTES)
                record("retained_file", path=f"{MOUNT}/{TARGET}/{name}", bytes=info.st_size)
        finally:
            os.close(directory_fd)
    finally:
        os.close(parent_fd)
    record("benchmark_complete", status="PASS")


if __name__ == "__main__":
    main()
