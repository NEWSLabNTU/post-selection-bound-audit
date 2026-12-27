set -euC
umask 077
D=/home/thsxw/cl1284_mtr06_gpu0
test "$(hostname)" = newslab-server-241
free0(){
 date -Is
 nvidia-smi -i 0 --query-gpu=uuid,driver_version,name,memory.free,utilization.gpu --format=csv
 test "$(nvidia-smi -i 0 --query-gpu=uuid --format=csv,noheader)" = GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
 pids=$(nvidia-smi -i 0 --query-compute-apps=pid --format=csv,noheader)
 echo "GPU0 compute PIDs $pids"
 test -z "$pids"
 test "$(nvidia-smi -i 0 --query-gpu=memory.free --format=csv,noheader,nounits)" -ge 24000
}
free0
test "$(nvidia-smi -i 0 --query-gpu=driver_version --format=csv,noheader)" = 610.57.04
test "$(df -B1 --output=avail /home/thsxw | tail -1)" -gt 200000000000
test ! -e "$D"
echo "ABSENT $D"
mkdir -m 700 "$D"
cd "$D"
cat > produce84.py <<'PY84'
"""CL829 seed 06 WOMD formal and single-action certificate; no labels or scoring."""
import argparse
import io
import json
import os
from pathlib import Path

import sys
sys.path.insert(0, "/home/thsxw/mtr_formal_241/throughput06_20261206/code/derived")
import womd_throughput_gpu0 as b

WINDOWS = 5858
ACTIONS = 3150786
GPU = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
RUN_SHA = "efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548"
CKPT_SHA = "37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9"
RUNTIME = Path("/home/thsxw/mtr_formal_241/evo_nas_cuda_recovery16")


def load_inputs(root):
    receipt = json.loads((root / "BUILD_RECEIPT.json").read_text())
    if (receipt["windows_matched"], receipt["windows_failed"], receipt["prefix_windows"],
        receipt["prefix_actions"], receipt["mtr_actions_formula_all_windows"]) != (WINDOWS, 0, WINDOWS, ACTIONS, ACTIONS):
        raise b.Refused("full input population or action total does not match registration")
    files = root / "INPUT.json", root / "SELECTION.json"
    digests = [b.sha256_file(str(f)) for f in files]
    if digests != [receipt["input_manifest_sha256"], receipt["selection_sha256"]]:
        raise b.Refused("input digest differs from full build receipt")
    manifest, selection = [json.loads(f.read_text()) for f in files]
    items = manifest["windows"]
    windows = selection["windows"]
    pairs = [(i["meta"]["window_id"], i["sha256"]) for i in items]
    if len(pairs) != WINDOWS or len({v[0] for v in pairs}) != WINDOWS or pairs != [
        (w["window_id"], w["npz_sha256"]) for w in windows]:
        raise b.Refused("ordered windows or shard digests differ")
    return manifest, windows, digests


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("step", choices=("formal", "certificate", "verify_formal", "verify_certificate"))
    ap.add_argument("inputs", type=Path)
    ap.add_argument("root", type=Path)
    args = ap.parse_args()
    verification = args.step.startswith("verify_")
    packing = args.step[7:] if verification else args.step
    size = 128 if packing == "formal" else 1
    folder = args.root / packing
    manifest, chosen, digests = load_inputs(args.inputs)
    if verification:
        result = b.entry.readback(folder)
        if result["labels_read"] or len(result["windows"]) != WINDOWS or sum(w["actions"] for w in result["windows"]) != ACTIONS:
            raise b.Refused("full ledger readback denominator differs")
        b.atomic_write_json(str(folder / "READBACK.json"), result)
        print(f"READBACK_PASS {packing} {WINDOWS} {ACTIONS}", flush=True)
        return
    if packing == "certificate" and not (args.root / "formal/READBACK.json").is_file():
        raise b.Refused("formal must pass the existing readback before certificate")
    cfg = str(RUNTIME / "MTR_WOMD_S20261006_NAS.json")
    document, values, _ = b.load_run_config(cfg, RUN_SHA)
    expected = dict(values["required_process_env"], CUDA_VISIBLE_DEVICES=GPU)
    if {k: os.environ.get(k) for k in expected} != expected:
        raise b.Refused("production environment or GPU0 UUID differs")
    mods, entry_code = b.import_entry_package(str(RUNTIME / "entry_evo"), values)
    ckpt, receipt = b.resolve_checkpoint(mods, document, values, 40, require_terminal=True)
    if ckpt["checkpoint_sha256"] != CKPT_SHA:
        raise b.Refused("checkpoint digest differs")
    run_record = b.check_run_record(ckpt["run_dir"], values, RUN_SHA)
    model, nms, info = b.build_route_model(mods, values, ckpt["checkpoint_path"], receipt)
    b.torch.cuda.set_device("cuda:0")
    ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
             "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
             "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
             "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
             "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
             "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
             "run_config_sha256": RUN_SHA}
    source = Path('/home/thsxw/mtr_formal_241/throughput06_20261206/production_s06_gpu0_20261209/formal/RUN_IDENTITY.json')
    orig = json.loads(source.read_bytes())
    if (orig['model'] != ident or entry_code != orig['training_entry'] or run_record != orig['training_record']
        or os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE') == '1'):
        raise b.Refused('identity mismatch before precision intervention')
    t = b.torch
    t.backends.cuda.matmul.allow_tf32 = False
    t.backends.cudnn.allow_tf32 = False
    t.set_float32_matmul_precision('highest')
    modes = [t.get_float32_matmul_precision(), t.backends.cuda.matmul.allow_tf32, t.backends.cudnn.allow_tf32,
             t.are_deterministic_algorithms_enabled(), t.backends.cudnn.benchmark]
    if modes != ['highest', False, False, True, False]:
        raise b.Refused('precision or determinism mismatch')
    ident['matmul_precision'] = modes[0]
    print('HIGH', b.utc(), t.__version__, t.version.cuda, t.backends.cudnn.version(), b.np.__version__, modes, flush=True)
    adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    m, a, _, _ = b.load_window(args.inputs, manifest["windows"][0])
    s4b = b.s4b_check(adapter, m, a)
    if s4b['verdict'] != 'pass':
        raise b.Refused('existing S4b equivalence check did not pass')
    folder.mkdir()
    (folder / "w").mkdir()
    code = {p.name: b.sha256_file(str(p)) for p in
            (Path(__file__), Path(b.__file__), b.WORK / "entry.py", b.WORK / "editor.py", b.WORK / "mtr_adapter.py")}
    b.atomic_write_json(str(folder / "RUN_IDENTITY.json"),
        {"model": ident, "launch_code": code, "input_sha256": digests[0], "selection_sha256": digests[1],
         "training_entry": entry_code, "training_record": run_record, "s4b": s4b, "started_utc": b.utc()})
    b.atomic_write_json(str(folder / "HEADER.json"),
        {"version": "mtr-query-ledger-1", "packing": packing, "batch_size": size, "cache_header_sha256": digests[0],
         "model": ident, "frame": b.entry.FRAME, "window_order": [w["window_id"] for w in chosen],
         "code": code, "input_producer": manifest["producer"], "scientific_ledger": False})
    rows = []
    for item, w in zip(manifest["windows"], chosen):
        meta, arrays, digest, _ = b.load_window(args.inputs, item)
        out, side = b.entry.run_window(adapter, meta, arrays, size)
        n = len(out["a_type"])
        if n != w["n_actions"] or side["batches"] != (w["formal_batches"] if size == 128 else [1] * n):
            raise b.Refused("registered window count or batch order differs")
        side.update(input_sha256=digest, seed=b.SEED, packing=packing, checkpoint_sha256=CKPT_SHA)
        payload = io.BytesIO()
        b.np.savez(payload, side_json=b.np.frombuffer(b.canonical_json(side).encode(), dtype=b.np.uint8), **out)
        rel = "w/" + b.shard_key(meta["window_id"]) + ".npz"
        sha = b.atomic_write_bytes(str(folder / rel), payload.getvalue())
        rows.append({"window_id": meta["window_id"], "file": rel, "sha256": sha, "n_actions": n})
        if len(rows) == 1 or len(rows) % 100 == 0:
            print(f"LEDGER_PROGRESS {packing} {len(rows)}/{WINDOWS}", sum(r['n_actions'] for r in rows), ACTIONS, b.utc(), flush=True)
    if sum(r["n_actions"] for r in rows) != ACTIONS:
        raise b.Refused("full ledger action total differs")
    b.atomic_write_bytes(str(folder / "LEDGER.jsonl"), "".join(b.canonical_json(r) + "\n" for r in rows).encode())
    print(f"LEDGER_SAVED {packing} {len(rows)} {ACTIONS}", flush=True)


if __name__ == "__main__":
    main()
PY84
cat > run84.sh <<'SH84'
set -eu
umask 077
D=/home/thsxw/cl1284_mtr06_gpu0
trap 'code=$?; echo "EXIT $code $(date -Is)" > "$D/EXIT.txt"' EXIT
cd /home/thsxw/mtr_formal_241/throughput06_20261206
export CUDA_VISIBLE_DEVICES=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
echo "START $(date -Is) GPU0 $CUDA_VISIBLE_DEVICES"
PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
I="$PWD/inputs_full_s06_20261209"
"$PY" -B -u "$D/produce84.py" formal "$I" "$D"
echo "F_END $(date -Is)"
CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 "$PY" -B -u "$D/produce84.py" verify_formal "$I" "$D"
sha256sum "$D/formal/"{RUN_IDENTITY.json,HEADER.json,LEDGER.jsonl,READBACK.json}
echo "F_VERIFIED $(date -Is)"
SH84
sha256sum -c - <<'PINS84'
8289da8cbabb0eeb109626ecaba59f35ca877e2a3879ee5791d1a0aa0cb085da  produce84.py
64194b34e9d601cc7e98f087036b199c23d04bd2b130f451d89bcedb524bd323  run84.sh
PINS84
sha256sum produce84.py run84.sh
free0
tmux new-session -d -s cl1284_mtr06_gpu0 -c "$D" "/bin/bash '$D/run84.sh' > '$D/run.log' 2>&1"
date -Is
tmux list-panes -t cl1284_mtr06_gpu0 -F '#{pane_pid} #{pane_current_command}'
