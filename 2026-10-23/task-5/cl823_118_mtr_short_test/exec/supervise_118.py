import hashlib
import io
import json
import multiprocessing
import os
import runpy
import signal
import subprocess
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path


ROOT = Path("/home/thsxw/cl820/cl823")
DATA = Path("/home/thsxw/labdrive_home/cl820_sample1024")
SHM = Path("/dev/shm")
ENTRY = ROOT / "supp04_train_118.py"
REQUEST = ROOT / "run_request.json"
MAX_SECONDS = 1800


def emit(event, **values):
    print(json.dumps({"event": event, "time": datetime.now().astimezone().isoformat(), **values},
                     sort_keys=True), flush=True)


def check(label, actual, expected):
    emit("check", name=label, observed=actual, expected=expected, match=actual == expected)
    if actual != expected:
        raise ValueError(label)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def nv(query):
    result = subprocess.run(["nvidia-smi", query, "--format=csv,noheader,nounits"], check=True, capture_output=True,
                            text=True, timeout=12)
    if result.stderr.strip():
        raise ValueError("nvidia-smi diagnostics before or during bounded run")
    return [tuple(cell.strip() for cell in row.split(",")) for row in result.stdout.splitlines() if row.strip()]


def cards():
    names = ("index", "uuid", "name", "compute_cap", "total_mib", "used_mib", "bus")
    return [dict(zip(names, row)) for row in nv("--query-gpu=index,uuid,name,compute_cap,memory.total,memory.used,pci.bus_id")]


def compute():
    return nv("--query-compute-apps=gpu_uuid,pid")


def mount_id():
    active = []
    for line in Path("/proc/self/mountinfo").read_text().splitlines():
        before, after = line.split(" - ", 1)
        fields, fs = before.split(), after.split()
        if fields[4] == str(DATA.parent) and fs[:2] == ["fuse.sshfs", "thsxw@140.112.28.100:/home"]:
            if f"user_id={os.geteuid()}" in fs[2].split(","):
                active.append(fields[0])
    return active


def matching_shm(pids):
    prefixes = tuple(prefix for pid in pids for prefix in (f"sem.cl823-{pid}-", f"torch_{pid}_"))
    return sorted(name for name in os.listdir(SHM) if name.startswith(prefixes))


def process_children(pid):
    path = Path(f"/proc/{pid}/task/{pid}/children")
    try:
        return {int(value) for value in path.read_text().split()}
    except FileNotFoundError:
        return set()


def in_child_session(pid, expected_group):
    try:
        return os.getpgid(pid) == expected_group
    except ProcessLookupError:
        return False


def apply_paths(env):
    env.update(CUDA_VISIBLE_DEVICES="", PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True",
               CUDA_CACHE_DISABLE="1", MPLBACKEND="Agg", WANDB_MODE="disabled", WANDB_SILENT="true",
               PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    for key in ("TMPDIR", "TMP", "TEMP"):
        env[key] = str(ROOT / "tmp")
    for key in ("XDG_CACHE_HOME", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "MPLCONFIGDIR", "CUDA_CACHE_PATH",
                "TORCH_EXTENSIONS_DIR", "WANDB_DIR", "WANDB_CACHE_DIR", "WANDB_CONFIG_DIR"):
        env[key] = str(ROOT / "cache")


class TrainingOutput(io.TextIOBase):
    prefixes = ("CL823_GPU_BEFORE ", "CL823_TRAIN_RESULT ")

    def __init__(self, output):
        self.output = output
        self.buffered = ""

    def write(self, text):
        self.buffered += text
        while "\n" in self.buffered:
            line, self.buffered = self.buffered.split("\n", 1)
            if line.startswith(self.prefixes):
                self.output.write(line + "\n")
        return len(text)

    def flush(self):
        self.output.flush()


def child():
    # Preserve the native timing/VRAM records and scope metadata. Keep sample-bearing diagnostics in memory.
    with os.fdopen(os.dup(1), "w", buffering=1) as control, open(os.devnull, "wb") as sink:
        os.dup2(sink.fileno(), 1)
        os.dup2(sink.fileno(), 2)
        sys.stdout = TrainingOutput(control)
        multiprocessing.current_process()._config["semprefix"] = f"/cl823-{os.getpid()}"
        request = json.loads(REQUEST.read_text())
        sys.path.insert(0, str(ROOT))
        sys.argv = [str(ENTRY), "768", json.dumps(request["dataset"], sort_keys=True)]
        try:
            runpy.run_path(str(ENTRY), run_name="__main__")
        except Exception as problem:
            stack = [{"file": item.filename, "line": item.lineno, "function": item.name}
                     for item in traceback.extract_tb(problem.__traceback__)]
            control.write("CL823_CHILD_ERROR " + json.dumps({"type": type(problem).__name__, "stack": stack}) + "\n")
            return 1
        finally:
            sys.stdout = sys.__stdout__
    return 0


def guarded():
    if (os.uname().nodename != "newslab-118-server" or Path.cwd() != ROOT or ROOT.resolve() != ROOT
            or ROOT.stat().st_uid != os.geteuid()):
        raise ValueError("118 launcher identity or task root differs")
    request = json.loads(REQUEST.read_text())
    check("accepted and staged plan digest", sha(ROOT / "ACCEPTANCE_PLAN.md"), request["plan_sha256"])
    check("staged input proof", sha(ROOT / "frozen_run.json"), request["frozen_sha256"])
    buildpath = ROOT / "build_complete.json"
    check("build receipt digest", sha(buildpath), request["build_sha256"])
    build = json.loads(buildpath.read_text())
    check("bound data filenames", sorted(request["dataset"]), ["0.h5", "file_list.pkl"])
    check("bound data hashes", request["dataset"], build["dataset"])
    pinned = {**build["helpers"], "mtr_read_config.json": build["read_settings_sha256"],
              "supp04_train_118.py": request["entry_sha256"]}
    pinned.update({f"src/{item}": h for item, h in
                   {**build["python_files"], **build["new_files"], **build["extensions"]}.items()})
    observed = {name: sha(ROOT / name) for name in pinned}
    check("all bound code, config and operators", observed == pinned, True)
    check("bound build architecture", build["arch"], "8.9")
    check("owned lab mount before launch", mount_id(), [request["mount_id"]])

    before_cards = cards()
    fields = ("index", "uuid", "name", "compute_cap", "total_mib", "bus")
    expected = [{key: str(row[key]) for key in fields} for row in request["cards"]]
    check("known 118 cards", [{key: row[key] for key in fields} for row in before_cards], expected)
    before_apps = compute()
    active = {uuid for uuid, _ in before_apps}
    available = [row for row in before_cards if row["uuid"] not in active]
    emit("occupancy", cards=before_cards, apps=before_apps, free_cards=[row["index"] for row in available])
    if not available:
        raise RuntimeError("Both 4090s have compute applications")
    selected = min(available, key=lambda row: (int(row["used_mib"]), int(row["index"])))
    env = os.environ.copy()
    apply_paths(env)
    for key in ("index", "uuid", "total_mib", "bus"):
        env["CL823_GPU_" + key.upper()] = selected[key]

    baseline = set(os.listdir(SHM))
    check("pre-existing CL823 IPC", sorted(name for name in baseline if name.startswith("sem.cl823-")), [])
    command = [sys.executable, "-I", "-B", str(ROOT / "supervise_118.py"), "--child"]
    emit("launch", command=command, chosen=selected, before_apps=before_apps, plan_sha256=request["plan_sha256"],
         batch=64, polylines=768, steps=24, warmup=4, workers=8, mode="768", cwd=str(ROOT),
         allocator=env["PYTORCH_CUDA_ALLOC_CONF"], train_sha256=pinned["trial_train_r5.py"],
         loader_sha256=pinned["trial_data.py"], entry_sha256=pinned["supp04_train_118.py"])
    process = subprocess.Popen(command, env=env, cwd=ROOT, stdin=subprocess.DEVNULL, start_new_session=True)
    pid = process.pid
    tracked = {pid}
    compute_verified = False
    start = time.monotonic()
    try:
        while process.poll() is None:
            tracked.update(child_pid for child_pid in process_children(pid) if in_child_session(child_pid, pid))
            apps = compute()
            for uuid, process_id in apps:
                app_pid = int(process_id)
                if app_pid == pid:
                    if uuid != selected["uuid"]:
                        raise RuntimeError("CL823 reported on a GPU outside its binding")
                    compute_verified = True
                if uuid == selected["uuid"] and app_pid not in tracked:
                    raise RuntimeError("Another compute process arrived on the selected card")
            check("owned lab mount during bounded run", mount_id(), [request["mount_id"]])
            if time.monotonic() - start > MAX_SECONDS:
                raise TimeoutError("CL823 reached its foreground time bound")
            time.sleep(0.9)
    finally:
        if process.poll() is None and in_child_session(pid, pid):
            os.killpg(pid, signal.SIGTERM)
            try:
                process.wait(10)
            except subprocess.TimeoutExpired:
                os.killpg(pid, signal.SIGKILL)
                process.wait(10)
        exit_code = process.wait()
        final_apps = compute()
        retained_pids = sorted(p for p in tracked if in_child_session(p, pid))
        retained_names = matching_shm(tracked)
        proof = {"selected": selected, "pid": pid, "task_pids": sorted(tracked), "child_exit": exit_code,
                 "before_apps": before_apps, "after_apps": final_apps, "compute_verified": compute_verified,
                 "remaining_pids": retained_pids, "shm_residual": retained_names,
                 "shm_initial_matching": sorted(name for name in retained_names if name in baseline),
                 "plan_sha256": request["plan_sha256"]}
        with (ROOT / "run_closeout.json").open("x", encoding="utf-8") as out:
            json.dump(proof, out, sort_keys=True)
        emit("closeout", **proof)
    check("task PID no longer in GPU compute applications",
          [int(app_pid) for _, app_pid in final_apps if int(app_pid) in tracked], [])
    check("task processes remaining", retained_pids, [])
    check("task IPC names remaining", retained_names, [])
    check("CUDA use observed on selected card", compute_verified, True)
    check("bounded train exit", exit_code, 0)
    result_path = ROOT / "train_768/trial_result.json"
    actual = json.loads(result_path.read_text())
    emit("result_file", path=str(result_path), sha256=sha(result_path), result=actual)
    check("original training status", actual["status"], "complete")
    emit("short_test_complete")


if __name__ == "__main__":
    if sys.argv[1:] == ["--child"]:
        sys.exit(child())
    guarded()
