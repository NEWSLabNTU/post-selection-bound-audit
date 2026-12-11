import ctypes
import hashlib
import inspect
import json
import multiprocessing
import os
import random
import selectors
import signal
import stat
import struct
import subprocess
import sys
import time
from contextlib import ExitStack
from datetime import datetime
from pathlib import Path


ROOT = Path("/home/thsxw/cl820")
MOUNT = Path("/home/thsxw/labdrive_home")
ROOTS = {"local": ROOT / "sample1024", "lab": MOUNT / "cl820_sample1024"}
NAMES = ("0.h5", "file_list.pkl")
PHASES = (("local", "sequential", 1), ("local", "shuffle", 1), ("lab", "sequential", 1),
          ("lab", "shuffle", 1), ("lab", "sequential", 2), ("lab", "shuffle", 2))
SEEDS = (820142, 820143)
ROWS, CAPACITY, BATCH, PREFETCH, WORKERS = 1024, 768, 64, 2, 8
DISK_CAP = 15 * 2**30
SHM_BUDGET = 2 * 2 * BATCH * WORKERS * PREFETCH * 1_957_464
RX_BYTES = Path("/sys/class/net/eno1/statistics/rx_bytes")
SHM = Path("/dev/shm")
GAP_S = 600
READY_TIMEOUT_S, RUN_TIMEOUT_S = 120, 600
LOADER_EXPECTED = {"loader_class": "torch.utils.data.dataloader.DataLoader",
                   "dataset_class": "trial_data.ExistingTrainingCache", "dataset_identity": True,
                   "collate_identity": True, "capacity": CAPACITY, "batch": BATCH, "prefetch": PREFETCH,
                   "workers": WORKERS, "persistent": True, "drop_last": False, "cuda_devices": 0, "cpu_threads": 1}


def emit(event, **data):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **data}), flush=True)


def require(label, actual, expected):
    if actual != expected:
        raise RuntimeError(f"{label}: expected={expected!r} observed={actual!r}")


def sha_bytes(value):
    return hashlib.sha256(value).hexdigest()


def row_order(order, slot):
    indices = list(range(ROWS))
    if order == "shuffle":
        random.Random(SEEDS[slot]).shuffle(indices)
        require("shuffle differs from file order", indices != list(range(ROWS)), True)
    return tuple(indices)


def order_proof(indices):
    return {"sha256": sha_bytes(struct.pack(f"!{len(indices)}I", *indices)),
            "ordinals": len(indices), "unique_ordinals": len(set(indices)),
            "min_ordinal": min(indices), "max_ordinal": max(indices)}


def resident_is_cold(snapshot):
    return set(snapshot) == set(NAMES) and all(item["pages"] > 0 and item["resident"] == 0 for item in snapshot.values())


def counts_match(result, order, slot):
    return (result["rows"] == ROWS and result["batches"] == ROWS // BATCH
            and result["order"] == order_proof(row_order(order, slot)))


def identity_match(receipt, expected):
    return (receipt["binding"] == expected
            and receipt["readbacks"] == {str(path): expected for path in ROOTS.values()})


def runtime_guard():
    require("118 host", os.uname().nodename, "newslab-118-server")
    require("118 account", os.geteuid(), ROOT.stat().st_uid)
    require("working directory", Path.cwd(), ROOT)
    require("CUDA visibility", os.environ.get("CUDA_VISIBLE_DEVICES"), "")


def live_mount(expected):
    records = []
    for line in Path("/proc/self/mountinfo").read_text().splitlines():
        before, after = line.split(" - ", 1)
        fields, fs = before.split(), after.split()
        if fields[4] == str(MOUNT) and fs[:2] == ["fuse.sshfs", "thsxw@140.112.28.100:/home"]:
            if f"user_id={os.geteuid()}" in fs[2].split(","):
                records.append(fields[0])
    require("live owned SSHFS mount ID", records, [expected])


def opened_mount(descriptor):
    fields = Path(f"/proc/self/fdinfo/{descriptor}").read_text().splitlines()
    return next(line.split()[1] for line in fields if line.startswith("mnt_id:"))


def available(path):
    info = os.statvfs(path)
    return info.f_bavail * info.f_frsize


def footprint():
    return sum(path.lstat().st_blocks * 512 for path in [ROOT, *ROOT.rglob("*")])


class Residency:
    def __init__(self, paths, binding, filesystem, stack):
        self.fd = {}
        self.binding = binding
        self.page_size = os.sysconf("SC_PAGE_SIZE")
        libc = ctypes.CDLL(None, use_errno=True)
        self.mmap = libc.mmap
        self.mmap.argtypes = (ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_long)
        self.mmap.restype = ctypes.c_void_p
        self.mincore = libc.mincore
        self.mincore.argtypes = (ctypes.c_void_p, ctypes.c_size_t, ctypes.POINTER(ctypes.c_ubyte))
        self.mincore.restype = ctypes.c_int
        self.munmap = libc.munmap
        self.munmap.argtypes = (ctypes.c_void_p, ctypes.c_size_t)
        self.munmap.restype = ctypes.c_int
        for name in NAMES:
            path = paths / name
            require("canonical input path", path.resolve(strict=True), path)
            desc = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
            stack.callback(os.close, desc)
            observed = os.fstat(desc)
            require("owned regular input", (observed.st_uid, stat.S_ISREG(observed.st_mode)), (os.geteuid(), True))
            require("bound input size", observed.st_size, binding[name]["bytes"])
            require("lab filesystem identity", opened_mount(desc) == filesystem, paths == ROOTS["lab"])
            self.fd[name] = desc

    def snapshot(self):
        result = {}
        for name, descriptor in self.fd.items():
            size = self.binding[name]["bytes"]
            pages = (size + self.page_size - 1) // self.page_size
            vector = (ctypes.c_ubyte * pages)()
            address = self.mmap(None, size, 0, 1, descriptor, 0)  # PROT_NONE, MAP_SHARED
            if address == ctypes.c_void_p(-1).value:
                raise OSError(ctypes.get_errno(), f"mmap failed before mincore: {name}")
            try:
                if self.mincore(address, size, vector) != 0:
                    raise OSError(ctypes.get_errno(), f"mincore failed: {name}")
            finally:
                self.munmap(address, size)
            result[name] = {"bytes": size, "pages": pages, "resident": sum(value & 1 for value in vector)}
        return result

    def clear(self):
        for descriptor in self.fd.values():
            os.posix_fadvise(descriptor, 0, 0, os.POSIX_FADV_DONTNEED)
        return self.snapshot()


def qualified(value):
    cls = type(value)
    return cls.__module__ + "." + cls.__qualname__


def worker_cpu(pid):
    fields = Path(f"/proc/{pid}/stat").read_text().rpartition(") ")[2].split()
    return (int(fields[11]) + int(fields[12])) / os.sysconf("SC_CLK_TCK")


def protocol(handle, event, **data):
    print(json.dumps({"event": event, **data}), file=handle, flush=True)


def loader(kind, order, slot):
    # Keep the control pipe separate from native stdio. Real samples never reach diagnostic output.
    control = os.fdopen(os.dup(1), "w", buffering=1)
    name = "import"
    iterator = None
    pids = []
    with open(os.devnull, "wb") as sink:
        os.dup2(sink.fileno(), 1)
        os.dup2(sink.fileno(), 2)
    try:
        runtime_guard()
        sys.path.insert(0, str(ROOT / "tools"))
        from trial_import_route_r4 import install_route_packages
        install_route_packages(ROOT / "src")
        from trial_data import ExistingTrainingCache
        from unitraj.datasets.base_dataset import BaseDataset
        import h5py
        import torch
        from torch.utils.data import DataLoader

        versions = json.loads((ROOT / "setup_complete.json").read_text())
        observed = {"python": sys.version.split()[0], "torch": torch.__version__, "h5py": h5py.__version__}
        require("exact environment", observed, {key: versions[key] for key in observed})
        require("CUDA unavailable", torch.cuda.is_available(), False)
        torch.set_num_threads(1)
        multiprocessing.current_process()._config["semprefix"] = f"/cl820-{os.getpid()}"
        torch.multiprocessing.set_sharing_strategy("file_descriptor")

        name = "dataset construction"
        binding = json.loads((ROOT / "input_bindings.json").read_text())["binding"]
        dataset = ExistingTrainingCache(ROOTS[kind], binding["file_list.pkl"]["sha256"], NAMES[0], CAPACITY)
        require("dataset length", len(dataset), ROWS)
        require("row slicing", dataset.slice_to, None)
        sampler = row_order(order, slot) if order == "shuffle" else None
        data = DataLoader(dataset, batch_size=BATCH, num_workers=WORKERS, prefetch_factor=PREFETCH,
                          shuffle=False, sampler=sampler, drop_last=False, persistent_workers=True,
                          collate_fn=dataset.collate_fn, pin_memory=False)
        config = {"loader_class": qualified(data), "dataset_class": qualified(data.dataset),
                  "dataset_identity": type(data.dataset) is ExistingTrainingCache,
                  "collate_identity": data.collate_fn.__func__ is BaseDataset.collate_fn,
                  "capacity": data.dataset.capacity, "batch": data.batch_size, "prefetch": data.prefetch_factor,
                  "workers": data.num_workers, "persistent": data.persistent_workers, "drop_last": data.drop_last,
                  "cuda_devices": torch.cuda.device_count(), "cpu_threads": torch.get_num_threads()}
        source = {"dataset": inspect.getsourcefile(type(dataset)), "collate": inspect.getsourcefile(data.collate_fn)}
        scheduled = order_proof(tuple(data.sampler))
        require("actual loader configuration", config, LOADER_EXPECTED)
        protocol(control, "ready", slot=slot, pid=os.getpid(), config=config, sources=source, order=scheduled,
                 seed=SEEDS[slot] if order == "shuffle" else None)

        while True:
            request = json.loads(sys.stdin.readline())
            name = request["command"]
            if name == "close":
                if iterator is not None:
                    iterator._shutdown_workers()
                protocol(control, "closed", slot=slot, pid=os.getpid(), worker_pids=pids)
                break
            if name not in ("cold", "warm"):
                raise ValueError("Unexpected loader command")
            cpu_before = {str(pid): worker_cpu(pid) for pid in pids}
            wait = (request["start_ns"] - time.monotonic_ns()) / 1e9
            if wait > 0:
                time.sleep(wait)
            start = time.monotonic_ns()
            iterator = iter(data)
            pids = [worker.pid for worker in iterator._workers]
            rows = batches = 0
            for batch in iterator:
                rows += int(batch["input_dict"]["map_polylines"].shape[0])
                batches += 1
                del batch
            end = time.monotonic_ns()
            cpu = {str(pid): round(worker_cpu(pid) - cpu_before.get(str(pid), 0.0), 6) for pid in pids}
            protocol(control, "drained", slot=slot, rows=rows, batches=batches, worker_pids=pids,
                     worker_cpu_seconds=cpu, start_ns=start, end_ns=end, order=scheduled)
    except BaseException as error:
        protocol(control, "loader_error", slot=slot, phase=name, error_type=type(error).__name__, worker_pids=pids)
        if iterator is not None:
            iterator._shutdown_workers()
        return 1
    finally:
        control.close()
    return 0


def send(processes, **message):
    data = json.dumps(message) + "\n"
    for process in processes:
        process.stdin.write(data)
        process.stdin.flush()


def collect(processes, event, timeout, task_pids):
    result = []
    expires = time.monotonic() + timeout
    with selectors.DefaultSelector() as waiter:
        for process in processes:
            waiter.register(process.stdout, selectors.EVENT_READ)
        while waiter.get_map():
            active = waiter.select(max(0, expires - time.monotonic()))
            if not active:
                raise TimeoutError(f"Worker protocol timed out waiting for {event}")
            for key, _ in active:
                waiter.unregister(key.fileobj)
                line = key.fileobj.readline()
                if not line:
                    raise RuntimeError(f"Worker protocol ended before {event}")
                message = json.loads(line)
                task_pids.update(message.get("worker_pids", []))
                if message["event"] != event:
                    emit("loader_protocol_failure", observed=message, expected=event)
                    raise RuntimeError("Loader protocol rejection")
                result.append(message)
    return sorted(result, key=lambda item: item["slot"])


def task_objects(task_pids):
    prefix = tuple(f"sem.cl820-{pid}-" for pid in task_pids)
    tensor = tuple(f"torch_{pid}_" for pid in task_pids)
    return sorted(name for name in os.listdir(SHM) if name.startswith(prefix + tensor))


def check_ipc(label, task_pids, original_objects):
    existing = task_objects(task_pids)
    emit("ipc_check", phase=label, observed=existing, expected=[], task_pids=sorted(task_pids),
         initial_matching_objects=sorted(name for name in existing if name in original_objects))
    require("task-specific IPC leftovers", existing, [])


def set_environment():
    for name in ("TMPDIR", "TMP", "TEMP"):
        os.environ[name] = str(ROOT / "tmp")
    for name in ("XDG_CACHE_HOME", "XDG_DATA_HOME", "MPLCONFIGDIR", "TORCH_HOME", "CUDA_CACHE_PATH"):
        os.environ[name] = str(ROOT / "cache")
    os.environ["XDG_CONFIG_HOME"] = str(ROOT / "config")
    os.environ.update(MPLBACKEND="Agg", SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")


def timing(round_number, kind, order, mode, processes, residency, keep_pids, cold):
    if cold:
        pre_clear = residency.snapshot()
        active = residency.clear()
    else:
        pre_clear = None
        active = residency.snapshot()
    expected = "both files zero resident" if cold else "HDF5 has resident pages"
    accept = resident_is_cold(active) if cold else active[NAMES[0]]["resident"] > 0
    if not accept:
        emit("mincore_rejected", round=round_number, location=kind, order=order, loaders=mode, is_cold=cold,
             before_advice=pre_clear, before_start=active, expected=expected)
        raise RuntimeError("Client page-residency guard rejected phase")
    rx_before = int(RX_BYTES.read_text())
    target = time.monotonic_ns() + 25_000_000
    send(processes, command="cold" if cold else "warm", start_ns=target)
    emit("mincore", round=round_number, location=kind, order=order, loaders=mode, is_cold=cold,
         before_advice=pre_clear, before_start=active, expected=expected, scheduled_start_ns=target)
    finished = collect(processes, "drained", RUN_TIMEOUT_S, keep_pids)
    rx_after = int(RX_BYTES.read_text())
    post = residency.snapshot()
    for slot, result in enumerate(finished):
        require("worker slots", len(result["worker_pids"]), WORKERS)
        require("full row count and scheduled order", counts_match(result, order, slot), True)
        rate = result["rows"] * 1e9 / (result["end_ns"] - result["start_ns"])
        result.update(samples_s=rate, ms_per_sample=1000 / rate)
    first = min(item["start_ns"] for item in finished)
    last = max(item["end_ns"] for item in finished)
    require("actual overlapping loader reads", max(item["start_ns"] for item in finished)
            < min(item["end_ns"] for item in finished), True)
    require("monotonic NIC counter", rx_after >= rx_before, True)
    total = sum(item["rows"] for item in finished)
    rate = total * 1e9 / (last - first)
    emit("phase_result", round=round_number, location=kind, order=order, loaders=mode,
         official=cold, rows=total, samples_s=rate, ms_per_sample=1000 / rate, elapsed_s=(last - first) / 1e9,
         start_skew_ms=(max(item["start_ns"] for item in finished) - first) / 1e6,
         rx_before=rx_before, rx_after=rx_after, eno1_rx_bytes=rx_after - rx_before,
         results=finished, post_mincore=post)


def phase(round_number, kind, order, mode, receipt, original_objects, overall_pids):
    live_mount(receipt["lab_mount_id"])
    require("reference shared memory availability", available(SHM) >= SHM_BUDGET, True)
    phase_pids = set()
    processes = []
    try:
        with ExitStack() as managed:
            residency = Residency(ROOTS[kind], receipt["binding"], receipt["lab_mount_id"], managed)
            for slot in range(mode):
                command = [sys.executable, "-I", "-B", str(Path(__file__)), "--loader", kind, order, str(slot)]
                process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True,
                                           start_new_session=True, cwd=ROOT)
                processes.append(process)
                managed.callback(process.stdout.close)
                managed.callback(process.stdin.close)
                phase_pids.add(process.pid)
                emit("loader_started", round=round_number, location=kind, order=order, loaders=mode,
                     slot=slot, pid=process.pid, command=command)
            ready = collect(processes, "ready", READY_TIMEOUT_S, phase_pids)
            for slot, result in enumerate(ready):
                require("expected slot", result["slot"], slot)
                require("actual sampler", result["order"], order_proof(row_order(order, slot)))
                require("actual loader configuration", result["config"], LOADER_EXPECTED)
                emit("loader_ready", round=round_number, location=kind, order=order, loaders=mode, data=result)
            live_mount(receipt["lab_mount_id"])
            timing(round_number, kind, order, mode, processes, residency, phase_pids, cold=True)
            if (round_number, kind, order, mode) == (1, "lab", "sequential", 1):
                timing(round_number, kind, order, mode, processes, residency, phase_pids, cold=False)
            send(processes, command="close")
            collect(processes, "closed", 30, phase_pids)
            for process in processes:
                require("loader exit", process.wait(timeout=30), 0)
    finally:
        for process in processes:
            if process.poll() is None:
                # Its dedicated session contains this phase's loader and workers only.
                os.killpg(process.pid, signal.SIGTERM)
                process.wait(timeout=30)
        overall_pids.update(phase_pids)
        check_ipc(f"round {round_number} {kind} {order} x{mode}", phase_pids, original_objects)
    live_mount(receipt["lab_mount_id"])


def main(expected_plan, expected_binding):
    runtime_guard()
    set_environment()
    plan = (ROOT / "tools/ACCEPTANCE_PLAN.md").read_bytes()
    require("frozen plan sha256", sha_bytes(plan), expected_plan)
    captured = (ROOT / "tools/sample1024_bindings.json").read_bytes()
    require("CL722 binding sha256", sha_bytes(captured), expected_binding)
    receipt = json.loads((ROOT / "input_bindings.json").read_text())
    expected = json.loads(captured)
    require("both independent copy readback digests", identity_match(receipt, expected), True)
    live_mount(receipt["lab_mount_id"])
    disk = footprint()
    require("local whole-directory disk cap", disk <= DISK_CAP, True)
    original_objects = set(os.listdir(SHM))
    all_pids = set()
    emit("benchmark_start", plan_sha256=expected_plan, binding_sha256=expected_binding, local_allocated_bytes=disk,
         disk_cap_bytes=DISK_CAP, shm_available_bytes=available(SHM), shm_budget_bytes=SHM_BUDGET,
         cuda_visible=os.environ["CUDA_VISIBLE_DEVICES"], preexisting_task_prefix=sorted(
             name for name in original_objects if name.startswith("sem.cl820-")))
    require("preexisting CL820 semaphores", any(name.startswith("sem.cl820-") for name in original_objects), False)
    end_r1 = None
    try:
        for round_number in (1, 2):
            if end_r1 is not None:
                while (remaining := GAP_S - (time.monotonic_ns() - end_r1) / 1e9) > 0:
                    time.sleep(min(remaining, 30))
                    live_mount(receipt["lab_mount_id"])
            start = time.monotonic_ns()
            emit("round_start", round=round_number, start_ns=start,
                 observed_gap_s=(start - end_r1) / 1e9 if end_r1 is not None else None, required_gap_s=GAP_S)
            for kind, order, mode in PHASES:
                phase(round_number, kind, order, mode, receipt, original_objects, all_pids)
            end = time.monotonic_ns()
            emit("round_end", round=round_number, end_ns=end)
            if round_number == 1:
                end_r1 = end
    finally:
        check_ipc("entire benchmark", all_pids, original_objects)
    disk = footprint()
    require("final local whole-directory disk cap", disk <= DISK_CAP, True)
    emit("benchmark_complete", local_allocated_bytes=disk, disk_cap_bytes=DISK_CAP, phases_per_round=len(PHASES))


if __name__ == "__main__":
    if sys.argv[1] == "--loader":
        sys.exit(loader(sys.argv[2], sys.argv[3], int(sys.argv[4])))
    main(*sys.argv[1:])
