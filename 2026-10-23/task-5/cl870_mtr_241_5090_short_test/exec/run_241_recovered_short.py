import bisect
import hashlib
import json
import multiprocessing
import os
from pathlib import Path
import re
import sys
import time
import traceback


ROOT = Path("/home/thsxw/cl870_mtr_5090_short")
REFERENCE = Path("/home/thsxw/cl722_supp04_20261129/sample1024")
PRODUCTS = Path("/home/thsxw/cl722_supp06_20261129/products")
CAPACITY = 768
BATCH = 64
WORKERS = 8
WARMUP = 4
TOTAL_ROWS = 128_000


def say(label, evidence):
    print("CL870_" + label, json.dumps(evidence, sort_keys=True), flush=True)


def sha(file):
    with file.open("rb") as stream:
        result = hashlib.sha256()
        for chunk in iter(lambda: stream.read(4 * 2**20), b""):
            result.update(chunk)
    return result.hexdigest()


def ordinary(path):
    if path.resolve(strict=True) != path or not path.is_file():
        raise ValueError("Noncanonical bound input")
    return path


class Joined:
    def __init__(self, caches, count, cycle=False):
        self.caches = caches
        self.ends = []
        for cache in caches:
            self.ends.append(len(cache) + (self.ends[-1] if self.ends else 0))
        self.count = count
        self.cycle = cycle
        self.collate_fn = caches[0].collate_fn
        if not cycle and self.ends[-1] < count:
            raise ValueError("Incomplete continuous dataset")

    def __len__(self):
        return self.count

    def __getitem__(self, index):
        if self.cycle:
            index %= self.ends[-1]
        part = bisect.bisect_right(self.ends, index)
        base = self.ends[part - 1] if part else 0
        return self.caches[part][index - base]

    def close_files(self):
        for cache in self.caches:
            cache.close_files()


def load_prefix(reader, frozen):
    dataset, facts = [], []
    count = 0
    cutoff = time.time() - 86400
    for name in frozen["shards"]:
        if re.fullmatch(r"[0-9]{5}", name) is None:
            raise ValueError("Unbound shard shape")
        shard = PRODUCTS / name
        extracted = json.loads(ordinary(shard / "complete.json").read_bytes())
        if extracted["label"] != name:
            raise ValueError("Shard certificate label differs")
        plan = extracted["pack"]
        base = shard / "lzf"
        files = {}
        for filename in ("0.h5", "file_list.pkl"):
            path = ordinary(base / filename)
            st = path.stat()
            if st.st_size != plan["files"][filename]["bytes"]:
                raise ValueError("CL722 file size differs")
            files[filename] = {"bytes": st.st_size, "atime_ns": st.st_atime_ns,
                               "access_timestamp_within_day": st.st_atime > cutoff,
                               "device": [os.major(st.st_dev), os.minor(st.st_dev)]}
        cache = reader(base, plan["files"]["file_list.pkl"]["sha256"], "0.h5", CAPACITY)
        if len(cache) != plan["records"]:
            raise ValueError("CL722 manifest record count differs")
        dataset.append(cache)
        facts.append({"path": str(base), "start": count, "end": count + len(cache), "files": files})
        count += len(cache)
        if count >= TOTAL_ROWS:
            break
    mounts = [line.strip() for line in Path("/proc/self/mountinfo").read_text().splitlines()
              if line.split()[4] == "/home"]
    meminfo = {line.split(":")[0]: int(line.split()[1]) * 1024
               for line in Path("/proc/meminfo").read_text().splitlines()
               if line.startswith(("MemTotal:", "MemFree:", "MemAvailable:"))}
    say("SUPPLY_INPUTS", {"selected": facts, "meminfo": meminfo, "mount": mounts,
                          "atime_interval_s": 86400, "total_selected_file_bytes": sum(
                              f["bytes"] for item in facts for f in item["files"].values())})
    return Joined(dataset, TOTAL_ROWS)


def train_with_deadline(module, model, data, out, count, grad_clip, seed):
    deadline = float(os.environ["CL870_DEADLINE"])
    previous = module.TrainingObservation
    state = {}

    class DeadlineObservation(previous):
        def on_train_batch_end(self, trainer, model, outputs, batch, batch_idx):
            super().on_train_batch_end(trainer, model, outputs, batch, batch_idx)
            state["observation"] = self
            if self.rows and batch_idx >= self.warmup:
                say("SUPPLY_STEP", self.rows[-1])
            if time.monotonic() >= deadline and batch_idx + 1 < count:
                state["expired"] = True
                trainer.should_stop = True

    module.TrainingObservation = DeadlineObservation
    try:
        actual = module.train(model, data, str(out), BATCH, CAPACITY, WORKERS, count, WARMUP, grad_clip, seed)
    except RuntimeError as problem:
        observed = state.get("observation")
        if not state.get("expired") or observed is None or str(problem) != (
                f"measured steps expected={count-WARMUP} observed={len(observed.rows)}"):
            raise
        actual = {"status": "wall_limit", "rows": observed.rows, "native_calls": sorted(observed.calls)}
    finally:
        module.TrainingObservation = previous
    return actual


def main(mode):
    if Path.cwd() != ROOT or mode not in ("compute", "supply") or os.environ.get("PYTORCH_CUDA_ALLOC_CONF") != "expandable_segments:True":
        raise ValueError("Run scope or allocator differs")
    multiprocessing.current_process()._config["semprefix"] = f"/cl870-{os.getpid()}"
    frozen = json.loads((ROOT / "frozen.json").read_text())
    proof = json.loads((ROOT / "build.json").read_text())
    for rel, expected in {**proof["source"], **proof["compiled"], **frozen["native"]}.items():
        if sha(ordinary(ROOT / rel)) != expected:
            raise ValueError(f"Native file digest differs: {rel}")
    sys.path.insert(0, str(ROOT))
    from trial_import_route_r4 import install_route_packages
    install_route_packages(ROOT / "src")
    import pytorch_lightning as pl
    import torch
    import trial_train_r5 as measure
    from omegaconf import OmegaConf
    from trial_data import ExistingTrainingCache
    from unitraj.models.mtr.MTR import MotionTransformer

    if torch.cuda.device_count() != 1 or torch.cuda.get_device_capability() != (12, 0):
        raise ValueError("Selected CUDA visibility differs")
    cfg = OmegaConf.to_container(OmegaConf.merge(*(OmegaConf.load(ROOT / rel) for rel in frozen["yaml"])), resolve=True)
    settings = json.loads((ROOT / "mtr_read_config.json").read_bytes())
    for key in ("past_len", "future_len", "max_num_agents", "max_num_roads", "object_type", "center_offset_of_map"):
        cfg[key] = settings[key]
    if any(cfg.get(key) for key in ("eval_nuscenes", "eval_waymo", "eval_argoverse2")):
        raise ValueError("Evaluation would be enabled")
    anchor = ordinary(ROOT / "src/unitraj" / cfg["MOTION_DECODER"]["INTENTION_POINTS_FILE"])
    if ROOT / "src" not in anchor.parents:
        raise ValueError("Model anchor outside task source")
    cfg["MOTION_DECODER"]["INTENTION_POINTS_FILE"] = str(anchor)
    seed = int(cfg["seed"])
    pl.seed_everything(seed, workers=False)
    torch.set_float32_matmul_precision(cfg.get("float32_matmul_precision", "medium"))
    out = ROOT / "recovery_short" / mode
    out.mkdir(mode=0o700)
    if mode == "compute":
        for name, expected in frozen["subset"].items():
            path = ordinary(REFERENCE / name)
            if path.stat().st_size != expected["bytes"] or sha(path) != expected["sha256"]:
                raise ValueError("CL823 comparable subset differs")
        cache = ExistingTrainingCache(REFERENCE, frozen["subset"]["file_list.pkl"]["sha256"],
                                      "0.h5", CAPACITY, slice_to=None)
        if len(cache) != 1024:
            raise ValueError("Original subset count differs")
        data = Joined([cache], 24 * BATCH, cycle=True)
        result = measure.train(MotionTransformer(cfg), data, str(out), BATCH, CAPACITY, WORKERS, 24, WARMUP,
                               cfg["grad_clip_norm"], seed)
    else:
        data = load_prefix(ExistingTrainingCache, frozen)
        result = train_with_deadline(measure, MotionTransformer(cfg), data, out, TOTAL_ROWS // BATCH,
                                     cfg["grad_clip_norm"], seed)
    result["gpu_total_bytes"] = torch.cuda.get_device_properties(0).total_memory
    result["measurement_label"] = "与他人共卡时的实测"
    with (out / "result.json").open("x", encoding="utf-8") as stream:
        json.dump(result, stream, sort_keys=True)
    say(mode.upper() + "_RESULT", result)
    if result["status"] not in ("complete", "wall_limit"):
        raise ValueError("Native train did not complete")


if __name__ == "__main__":
    try:
        main(sys.argv[1])
    except Exception as problem:
        say("RUN_ERROR", {"type": type(problem).__name__, "stack": [
            (row.filename, row.lineno, row.name) for row in traceback.extract_tb(problem.__traceback__)]})
        sys.exit(1)
