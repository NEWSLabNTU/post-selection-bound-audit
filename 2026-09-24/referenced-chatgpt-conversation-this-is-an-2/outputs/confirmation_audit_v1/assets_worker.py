"""Isolated CPU checkpoint inspection; does not instantiate a model or dataset."""
import argparse
import dataclasses
import hashlib
import importlib
import inspect
import json
import math
import os
from pathlib import Path
import sys


def primitive(value, depth=0):
    if depth > 8:
        return "<nested value omitted>"
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        return value if math.isfinite(value) else str(value)
    if isinstance(value, dict):
        return {str(k): primitive(v, depth + 1) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [primitive(x, depth + 1) for x in value]
    if dataclasses.is_dataclass(value) or hasattr(value, "__dict__"):
        return {str(k): primitive(v, depth + 1) for k, v in vars(value).items()
                if not str(k).startswith("_")}
    return "<" + type(value).__module__ + "." + type(value).__name__ + ">"


def tensor_hash(value):
    value = value.detach().cpu().contiguous()
    head = json.dumps({"dtype": str(value.dtype), "shape": list(value.shape)},
                      sort_keys=True).encode()
    # uint8 bytes also support bfloat16 without conversion or loss of precision.
    data = value.reshape(-1).view(__import__("torch").uint8).numpy().tobytes()
    return hashlib.sha256(head + data).hexdigest()


def tensor_map(value):
    import torch
    if not isinstance(value, dict):
        raise ValueError("Expected state dictionary")
    for key in ("state_dict", "model_state_dict"):
        if key in value and isinstance(value[key], dict):
            value = value[key]
            break
    return {str(k): tensor_hash(v) for k, v in value.items() if isinstance(v, torch.Tensor)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--spec", required=True)
    p.add_argument("--model", required=True)
    p.add_argument("--output", required=True)
    args = p.parse_args()
    spec = next(x for x in json.loads(Path(args.spec).read_text(encoding="utf-8-sig"))["models"]
                if x["id"] == args.model)
    result = {"id": args.model, "status": "unknown", "model_instantiated": False,
              "dataset_instantiated": False, "model_inference": False,
              "load_device": "cpu", "historical_training_dataset": "unknown"}
    try:
        # Native projects share the same Wayformer namespace, so each header is
        # read in a fresh process. No WayformerPL / LightningModule constructor.
        root = Path(spec["project_root"]).resolve()
        sys.path.insert(0, str(root))
        os.chdir(root)
        os.environ["CUDA_VISIBLE_DEVICES"] = ""
        import torch
        saved = torch.load(spec["checkpoint"], map_location="cpu", weights_only=False)
        if not isinstance(saved, dict):
            raise ValueError("Expected a Lightning checkpoint dictionary")
        result.update(status="read", torch_version=torch.__version__, epoch=primitive(saved.get("epoch")),
                      global_step=primitive(saved.get("global_step")),
                      checkpoint_keys=sorted(map(str, saved)),
                      hyper_parameters=primitive(saved.get("hyper_parameters", {})))
        config = saved.get("hyper_parameters", {}).get("config")
        if config is not None and not isinstance(config, dict):
            module = importlib.import_module(type(config).__module__)
            source = Path(inspect.getfile(type(config))).resolve()
            if root not in source.parents:
                raise ValueError("Saved config class resolved outside its declared native project: " + str(source))
            result["config_class_source"] = {"class": type(config).__name__, "module": module.__name__,
                                              "path": str(source),
                                              "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}
            # Class defaults (e.g. DATA_PATH) were NOT saved in the checkpoint.
            names = ("DATA_PATH", "MAP_PATH", "DATA_ROOT", "MAP_ROOT", "temp_file_dir",
                     "vae_weight_path", "z_stats_path", "USE_HISTORY", "NUM_AGENTS")
            result["current_class_defaults_not_historical_proof"] = {
                name: primitive(getattr(config, name)) for name in names
                if name not in vars(config) and hasattr(config, name)}
        state = saved.get("state_dict", {})
        result["state_dict_tensor_count"] = len(tensor_map(state))
        embedded = {str(k)[len("model.decoder.vae."):]: v for k, v in state.items()
                    if str(k).startswith("model.decoder.vae.")}
        result["embedded_vae_tensor_count"] = len(embedded)
        vae = spec.get("vae_weights")
        if vae and Path(vae).is_file():
            external = torch.load(vae, map_location="cpu", weights_only=True)
            ef, vf = tensor_map(embedded), tensor_map(external)
            result["vae_identity"] = {"comparison": "checkpoint_embedded_vs_current_external_state",
                                      "embedded_keys": sorted(ef), "external_keys": sorted(vf),
                                      "exact_tensor_match": bool(ef) and ef == vf,
                                      "different_keys": sorted(k for k in set(ef) | set(vf)
                                                               if ef.get(k) != vf.get(k)),
                                      "historical_data_provenance_proven": False,
                                      "note": "A pilot external override can intentionally differ from embedded state; compare its recorded asset hash separately."}
        stats_path = spec.get("z_stats_source_file") or spec.get("z_stats")
        buffers = {}
        stats = torch.load(stats_path, map_location="cpu", weights_only=True) if stats_path and Path(stats_path).is_file() else None
        for ck, external_key in (("model.z_mean", "mean"), ("model.z_std", "std")):
            if ck in state:
                v = state[ck].detach().cpu()
                buffers[ck] = {"values": v.tolist(), "tensor_sha256": tensor_hash(v),
                               "matches_current_z_stats": bool(stats is not None and external_key in stats and
                                                               tensor_hash(stats[external_key]) == tensor_hash(v))}
        result["normalization_buffers"] = buffers
        result["interpretation"] = "Weights/header inspected; no historical sample manifest inferred from current paths or tensor equality."
    except Exception as exc:
        result.update(status="inspection_failed", error=type(exc).__name__ + ": " + str(exc))
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2,
                                           allow_nan=False), encoding="utf-8")
    return 0 if result["status"] == "read" else 2


if __name__ == "__main__":
    raise SystemExit(main())
