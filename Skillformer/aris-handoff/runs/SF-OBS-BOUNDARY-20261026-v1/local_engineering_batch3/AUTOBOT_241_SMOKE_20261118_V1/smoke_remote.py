"""Remote side of the one-shot, in-memory 241 AutoBot-Ego engineering smoke."""
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import sysconfig
from types import ModuleType

MIB = 1024 ** 2


class AdmissionError(ValueError):
    pass


def restrict_python_scratch():
    """Constrain Python's own creates and write opens to the private tmpfs directory."""
    import resource

    scratch = Path(os.environ["TMPDIR"]).resolve(strict=True)
    if (scratch.parent != Path("/dev/shm")
            or not re.fullmatch(r"sf_autobot_241_20261118_[A-Za-z0-9]{8}", scratch.name)
            or stat.S_IMODE(scratch.stat().st_mode) != 0o700 or scratch.stat().st_uid != os.getuid()):
        raise ValueError("unexpected private scratch directory")
    if any(os.environ.get(var) != str(scratch) for var in ("TMPDIR", "TMP", "TEMP", "HOME", "XDG_CACHE_HOME")):
        raise ValueError("temporary environment is not scoped to the private directory")
    _, hard_limit = resource.getrlimit(resource.RLIMIT_FSIZE)
    byte_limit = 2 * MIB if hard_limit == resource.RLIM_INFINITY else min(hard_limit, 2 * MIB)
    resource.setrlimit(resource.RLIMIT_FSIZE, (byte_limit, byte_limit))
    write_flags = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND

    def audit(event, args):
        if event == "os.mkdir" or (event == "open" and args[2] & write_flags):
            if isinstance(args[0], (str, bytes)):
                path = Path(os.fsdecode(args[0])).resolve()
                if not path.is_relative_to(scratch) and not (event == "open" and path == Path("/dev/null")):
                    raise PermissionError("Python write outside private scratch")

    sys.addaudithook(audit)


def smi(uuid, kind, fields):
    try:
        out = subprocess.run(
            ["/usr/bin/nvidia-smi", "-i", uuid, f"--query-{kind}={fields}", "--format=csv,noheader,nounits"],
            check=True, capture_output=True, text=True, timeout=4,
        ).stdout
        if len(out) > 8192:
            raise ValueError("nvidia-smi output exceeds its limit")
        return [[field.strip() for field in line.split(",")] for line in out.splitlines() if line.strip()]
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        raise AdmissionError(f"GPU observation failed: {type(exc).__name__}") from exc


def snapshot(uuid):
    gpu = smi(uuid, "gpu", "uuid,name,memory.total,memory.used,memory.free,utilization.gpu")
    if len(gpu) != 1 or len(gpu[0]) != 6 or gpu[0][0] != uuid or "RTX 5090" not in gpu[0][1]:
        raise AdmissionError("the pinned RTX 5090 could not be identified")
    try:
        total, used, free, utilization = map(int, gpu[0][2:])
        if not (0 < total and 0 <= used <= total and 0 <= free <= total and 0 <= utilization <= 100):
            raise ValueError("GPU metrics are outside their range")
        apps = [(int(pid), int(mib)) for pid, mib in smi(uuid, "compute-apps", "pid,used_memory")]
        if any(pid <= 0 or not 0 <= used_mib <= total for pid, used_mib in apps):
            raise ValueError("GPU process metrics are outside their range")
    except ValueError as exc:
        raise AdmissionError("GPU capacity or process observation could not be parsed") from exc
    return {
        "gpu_uuid": uuid, "gpu_name": gpu[0][1], "total_mib": total, "used_mib": used,
        "available_mib": min(free, total - used), "utilization_pct": utilization,
        "other_compute_processes": sum(pid != os.getpid() for pid, _ in apps),
        "own_process_mib": next((mib for pid, mib in apps if pid == os.getpid()), None),
    }


def require_capacity(info, cap, margin):
    if info["available_mib"] < cap + margin:
        raise AdmissionError(f"available {info['available_mib']} MiB < required {cap + margin} MiB")


def load_sources(sources, hashes):
    """Load the locally SHA-bound Python source only. The bundle never reaches the remote filesystem."""
    sys.path.insert(0, sysconfig.get_path("purelib"))
    for name, source in sources:
        raw = source.encode("utf-8")
        if hashlib.sha256(raw).hexdigest() != hashes[name]:
            raise ValueError(f"stdin source digest differs: {name}")
        module = ModuleType(name)
        module.__file__ = f"<autobot_smoke:{name}>"
        sys.modules[name] = module
        exec(compile(source, module.__file__, "exec"), module.__dict__)


def run_remote(action, action_sha, sources):
    stage = "initial_admission"
    cell = None
    count = 0

    def emit(kind, **values):
        print(json.dumps(dict(event=kind, action_sha256=action_sha, **values),
                         sort_keys=True, allow_nan=False), flush=True)

    try:
        config = action["config"]
        uuid = config["gpu_uuid"]
        cap = config["allocator_cap_mib"]
        margin = config["startup_margin_mib"]
        ssh = os.environ.get("SSH_CONNECTION", "").split()
        if len(ssh) != 4 or ssh[2:] != ["10.4.42.241", "22"]:
            raise AdmissionError("unexpected server address")
        if os.environ.get("CUDA_VISIBLE_DEVICES") != uuid:
            raise AdmissionError("CUDA visibility is not pinned to the approved UUID")
        restrict_python_scratch()
        initial = snapshot(uuid)
        emit("admission", phase="startup", observation=initial)
        require_capacity(initial, cap, margin)

        stage = "fixture_setup"
        load_sources(sources, action["bundle_sha256"])
        import torch
        from autobot_model import HEADS
        from scene_converter import OBSERVATIONS
        from smoke_measure import prepare_fixture, measure_synthetic_cell

        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        if (list(HEADS) != config["heads"] or list(OBSERVATIONS) != config["observations"]
                or torch.__version__ != config["torch_version"] or torch.version.cuda != "12.8"):
            raise ValueError("fixed model roster or CUDA/PyTorch version differs")
        seed, batch = config["seed"], config["batch_size"]
        fixtures = {q: prepare_fixture(q, seed, batch) for q in OBSERVATIONS}

        stage = "post_load_admission"
        post = snapshot(uuid)
        emit("admission", phase="post_load", observation=post)
        require_capacity(post, cap, margin)
        if torch.cuda.device_count() != 1 or torch.cuda.get_device_capability(0) != (12, 0):
            raise AdmissionError("expected exactly one visible sm_120 GPU")
        device = torch.device("cuda:0")
        total = torch.cuda.get_device_properties(device).total_memory
        if total <= cap * MIB or torch.cuda.get_allocator_backend() != "native":
            raise AdmissionError("the native CUDA allocator cap cannot be set")
        torch.cuda.set_per_process_memory_fraction(cap * MIB / total, device)
        torch.backends.cuda.matmul.allow_tf32 = False
        torch.backends.cudnn.allow_tf32 = False
        emit("runtime", device="cuda:0", torch=torch.__version__, cuda=torch.version.cuda,
             capability=[12, 0], allocator="native", allocator_cap_mib=cap, tf32=False)

        stage = "update"
        for q in OBSERVATIONS:
            for head in HEADS:
                cell = [q, head]
                emit("cell_start", cell=cell)
                measurement = measure_synthetic_cell(
                    q, head, device, seed=seed, batch_size=batch,
                    warmup=config["warmup_updates"], timed_steps=config["timed_updates"], fixture=fixtures[q],
                )
                observation = snapshot(uuid)
                if measurement["peak_reserved_bytes"] > cap * MIB:
                    raise RuntimeError("measured PyTorch peak reservation exceeds the approved allocator cap")
                emit("cell_pass", cell=cell, observation=observation, measurement=measurement)
                count += 1

        emit("complete", cells=count, updates=count * (config["warmup_updates"] + config["timed_updates"]))
    except Exception as exc:
        detail = str(exc).splitlines()[0][:500] if str(exc).splitlines() else ""
        emit("stopped", stage=stage, cell=cell, cells=count, error_type=type(exc).__name__, detail=detail)
        raise SystemExit(20 if isinstance(exc, AdmissionError) else 1)
