"""Static source extracts. Construction stops before S4b and precision switch."""
from pathlib import Path
import os,json

def build07(prod):
    b,RUNTIME,RUN_SHA,CKPT_SHA=prod.b,prod.RUNTIME,prod.RUN_SHA,prod.CKPT_SHA
    cfg = RUNTIME / "config_s07_a0008.json"
    _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
    expected = {k:v for k,v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
    if {k:os.environ.get(k) for k in expected} != expected:
        raise b.Refused("production environment differs")
    shared = RUNTIME / "shared"
    old = Path(values["unitraj_root"])
    values["unitraj_root"] = str(shared / "src")
    for name in ("upstream_config_yaml", "method_yaml"):
        x = values[name]
        x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
    values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
    if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
        raise b.Refused("anchor digest differs")
    if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
        raise b.Refused("production Torch or CUDA differs")
    mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
    path = RUNTIME / "epoch=040-bc707b8aed7014791.ckpt.replica"
    receipt_path = path.with_name(path.name + ".tensor_digests.json")
    receipt = json.loads(receipt_path.read_bytes())
    if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
        raise b.Refused("checkpoint digest or seed identity differs")
    ckpt = {"checkpoint_path": str(path)}
    run_record = {"terminal_native_seed": b.SEED, "completed_epochs": 40, "global_step": 76040,
                  "source_receipt": "241 SSH #6681/#6697", "tensor_receipt_sha256": b.sha256_file(str(receipt_path))}
    model, nms, info = b.build_route_model(mods, values, str(path), receipt)
    b.torch.cuda.set_device("cuda:0")
    ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
             "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
             "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
             "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
             "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
             "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
             "run_config_sha256": RUN_SHA}
    adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    return adapter,ident,entry_code,run_record

def build08(prod):
    b,RUNTIME,RUN_SHA,CKPT_SHA=prod.b,prod.RUNTIME,prod.RUN_SHA,prod.CKPT_SHA
    S07=prod.S07
    cfg = RUNTIME / "config_s08_a0004.json"
    _, values, _ = b.load_run_config(str(cfg), RUN_SHA)
    expected = {k:v for k,v in values["required_process_env"].items() if k != "CUDA_VISIBLE_DEVICES"}
    if {k:os.environ.get(k) for k in expected} != expected:
        raise b.Refused("production environment differs")
    shared = S07 / "shared"
    old = Path(values["unitraj_root"])
    values["unitraj_root"] = str(shared / "src")
    for name in ("upstream_config_yaml", "method_yaml"):
        x = values[name]
        x["path"] = str(shared / "src" / Path(x["path"]).relative_to(old))
    values["mtr"]["anchors"]["path"] = str(shared / "intention_A.pkl")
    if b.sha256_file(values["mtr"]["anchors"]["path"]) != values["mtr"]["anchors"]["sha256"]:
        raise b.Refused("anchor digest differs")
    if (b.torch.__version__, b.torch.version.cuda) != ("2.11.0+cu128", "12.8"):
        raise b.Refused("production Torch or CUDA differs")
    mods, entry_code = b.import_entry_package(str(shared / "entry_evo"), values)
    path = RUNTIME / "epoch=040-bc75ecbce4eb34e50.ckpt.replica"
    receipt_path = path.with_name(path.name + ".tensor_digests.json")
    receipt = json.loads(receipt_path.read_bytes())
    if b.sha256_file(str(path)) != CKPT_SHA or receipt["identity"] != b.REGISTERED_IDENTITY:
        raise b.Refused("checkpoint digest or seed identity differs")
    ckpt = {"checkpoint_path": str(path)}
    run_record = {"terminal_native_seed": b.SEED, "completed_epochs": 40, "global_step": 76040,
                  "source_receipt": "NAS replica epoch=040-bc75ecbce4eb34e50.ckpt.replica sha256 372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6, tensor receipt sha256 96dccc6b15c56b5b2808817e44e2b6bd71ca0cff3e1715be5e54d5b413e4dba7; terminal judged from the NAS replica and receipt (CL1017-17)", "tensor_receipt_sha256": b.sha256_file(str(receipt_path))}
    model, nms, info = b.build_route_model(mods, values, str(path), receipt)
    b.torch.cuda.set_device("cuda:0")
    ident = {"seed": b.SEED, "mode": "real", "device": "cuda:0", "torch": b.torch.__version__,
             "matmul_precision": b.torch.get_float32_matmul_precision(), "prediction_entry": "trial_eval.mtr_predictions",
             "entry_sha256": b.sha256_file(str(b.CODE / "cl722_mtr_trial_dispatch/trial_eval.py")),
             "checkpoint_sha256": CKPT_SHA, "checkpoint": ckpt["checkpoint_path"], "epoch": 40,
             "run_identity": b.RUN_IDENTITY, "mtr_source_sha256": info["mtr_source_sha256"],
             "nms_source_sha256": info["nms_source_sha256"], "anchors_sha256": values["mtr"]["anchors"]["sha256"],
             "run_config_sha256": RUN_SHA}
    adapter = b.mtr_adapter.Adapter(model, nms, b.mtr_predictions, ident, "cuda:0")
    return adapter,ident,entry_code,run_record
