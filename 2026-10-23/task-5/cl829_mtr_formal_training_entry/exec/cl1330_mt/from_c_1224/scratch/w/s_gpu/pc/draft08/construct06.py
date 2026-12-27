"""Original 06 constructor excerpt through highest adapter, no request or producer."""
import argparse
import io
import json
import os
from pathlib import Path

import sys
sys.path.insert(0, "C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/h/mtr_formal_241/throughput06_20261206/code/derived")
import womd_throughput_gpu0 as b

WINDOWS = 32
ACTIONS = 584
GPU = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f"
RUN_SHA = "efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548"
CKPT_SHA = "37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9"
RUNTIME = Path("C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/s_gpu/h/mtr_formal_241/evo_nas_cuda_recovery16")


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


def build():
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
    if os.getenv('TORCH_ALLOW_TF32_CUBLAS_OVERRIDE')=='1':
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
    return adapter,ident,entry_code,run_record
