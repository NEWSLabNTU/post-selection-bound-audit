set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
L="$R/two_seed_launcher"
mkdir -p "$L"
cat > "$L/train_seed.py" <<'PY'
import json
import os
from pathlib import Path
import sys

import torch
from torch.optim.optimizer import register_optimizer_step_post_hook

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ndpnet/formal"))
from train_womd import main


def verify(out):
    config = json.loads((out / "training_config.json").read_text())
    if config["seed"] != int(out.name):
        raise ValueError("Checkpoint directory does not match the recorded seed")
    accum_batch = config["batch_size"] * config["accumulate"]
    updates = (config["members"] + accum_batch - 1) // accum_batch * config["epochs"]
    memory = json.loads((out / "gpu_memory.jsonl").read_text().splitlines()[-1])
    if (memory["event"], memory["scope"], memory["seed"], memory["formal_epochs_completed"],
            memory["optimizer_updates"]) != ("fit_end", "formal", config["seed"], 32, updates):
        raise ValueError(f"Incomplete training: {memory}")
    files = {}
    for name in ("last.ckpt", "epoch32.ckpt"):
        path = out / name
        state = torch.load(path, map_location="cpu", weights_only=False, mmap=True)
        if state["global_step"] != updates or state["epoch"] != 32:
            raise ValueError(f"Checkpoint progress differs: {name}, {state['global_step']}, {state['epoch']}")
        files[name] = dict(epoch=state["epoch"], global_step=state["global_step"], bytes=path.stat().st_size)
    print("SEED_COMPLETE", json.dumps(dict(seed=config["seed"], checkpoints=files)), flush=True)


if sys.argv[1] == "verify":
    verify(Path(sys.argv[2]))
else:
    seed = int(sys.argv[3])
    delivered = 0

    def report(optimizer, args, kwargs):
        global delivered
        delivered += 1
        if delivered == 1 or delivered % 1000 == 0:
            state = next(iter(optimizer.state.values()))
            print("ADAMW_UPDATED", json.dumps(dict(seed=seed, pid=os.getpid(), updates=delivered,
                  optimizer_state_step=int(state["step"].item()), parameters_with_state=len(optimizer.state))),
                  flush=True)

    hook = register_optimizer_step_post_hook(report)
    main()
PY
cat > "$L/run_serial.sh" <<'SH'
set -eu
R=/home/thsxw/ndpnet_womd_prep_20261202
PY=/home/thsxw/cl820/cl823/venv/bin/python
L="$R/two_seed_launcher"
STORE=/mnt/renegade/thsxw/ndpnet_womd_prep_20261202/store
OUT=$1
C=$2
shift 2
cd "$R"
export TMPDIR="$R/tmp" XDG_CACHE_HOME="$R/cache" TORCH_HOME="$R/cache/torch" MPLCONFIGDIR="$R/cache/mpl" PYTHONPATH="$R/deps" PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export CUDA_VISIBLE_DEVICES=GPU-24d17003-cd42-7adc-fa80-2da689e6f151
for seed do
    echo "BEGIN_SEED $seed $(date --iso-8601=seconds)"
    "$PY" -u "$L/train_seed.py" "$STORE" "$C" "$seed" "$OUT/$seed" --batch-size 8 --accumulate 4 --workers 2 --accelerator gpu >"$OUT/$seed.log" 2>&1 &
    child=$!
    echo "$child" >"$OUT/$seed.pid"
    if wait "$child"; then
        "$PY" -u "$L/train_seed.py" verify "$OUT/$seed"
    else
        code=$?
        echo "FAILED_SEED $seed $code"
        exit "$code"
    fi
done
SH
sha256sum "$L/train_seed.py" "$L/run_serial.sh"
