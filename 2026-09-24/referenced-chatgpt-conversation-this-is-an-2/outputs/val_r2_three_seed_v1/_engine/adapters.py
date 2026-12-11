"""Frozen, source-isolated adapters for a shared single-trajectory ADE protocol.

Direct Wayformer output layouts are declared after a probe, never inferred in
the formal worker. Each model runs in its own process because the native
projects use the same ``Wayformer`` Python package name.
"""
import importlib
import inspect
import os
from pathlib import Path
import re
import sys

import numpy as np


def _array(value):
    """Convert a tensor/array for validation without importing torch."""
    if hasattr(value, "detach"):
        value = value.detach().cpu().numpy()
    return np.asarray(value)


def at_path(value, path):
    """Select an explicitly declared tuple/list/dict output path."""
    if not isinstance(path, list):
        raise ValueError("Output paths must be JSON lists of indices/keys")
    for part in path:
        if not isinstance(part, (int, str)) or isinstance(part, bool):
            raise ValueError("Output paths accept only integer indices or string keys")
        if isinstance(part, int) and not isinstance(value, (tuple, list)):
            raise ValueError("An integer output path must index a tuple/list")
        if isinstance(part, str) and not isinstance(value, dict):
            raise ValueError("A string output path must index a dictionary")
        try:
            value = value[part]
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError(f"Output path component is absent: {part}") from exc
    return value


def direct_xy(raw, spec, horizon):
    """Return [1,T,2] xy using only the declared output and model scores.

    No ground truth is accepted by this function. Multi-mode predictions select
    the highest native model score; best-of-M error is deliberately not the
    shared objective.
    """
    if "trajectory_path" not in spec:
        raise ValueError("Declare trajectory_path, including [] for a tensor")
    prediction = _array(at_path(raw, spec["trajectory_path"]))
    channels = spec.get("xy_channels")
    if not isinstance(channels, int) or isinstance(channels, bool) or channels < 2:
        raise ValueError("Declare xy_channels=2, or the audited D when slicing [:2]")
    contract = spec.get("output_contract")
    if contract == "single_xy":
        if prediction.shape != (1, int(horizon), channels):
            raise ValueError(f"Expected [1,{horizon},{channels}], got {prediction.shape}")
        selected = prediction[..., :2]
    elif contract == "top_score_singleton_xy":
        # Native predict has already selected the highest-score mode. A
        # singleton axis alone is not evidence of this semantic contract;
        # the worker also requires an explicitly audited native call.
        kwargs = spec.get("predict_kwargs")
        if (not isinstance(kwargs, dict) or set(kwargs) != {"num_query"} or
                type(kwargs["num_query"]) is not int or kwargs["num_query"] != 1):
            raise ValueError("Top-score singleton output requires predict_kwargs={'num_query': 1}")
        if prediction.shape != (1, 1, int(horizon), channels):
            raise ValueError(f"Expected [1,1,{horizon},{channels}], got {prediction.shape}")
        selected = prediction[:, 0, :, :2]
    elif contract == "multimodal_xy":
        if (prediction.ndim != 4 or prediction.shape[0] != 1 or
                prediction.shape[2:] != (int(horizon), channels) or prediction.shape[1] < 1):
            raise ValueError(f"Expected [1,M,{horizon},{channels}], got {prediction.shape}")
        if "score_path" not in spec:
            raise ValueError("A multi-mode output requires an audited score_path")
        scores = _array(at_path(raw, spec["score_path"]))
        if scores.shape != prediction.shape[:2] or not np.isfinite(scores).all():
            raise ValueError(f"Expected finite scores {prediction.shape[:2]}, got {scores.shape}")
        mode = int(np.argmax(scores[0]))
        selected = prediction[:, mode, :, :2]
    else:
        raise ValueError("Declare output_contract as single_xy, top_score_singleton_xy, or multimodal_xy")
    if not np.isfinite(prediction).all() or not np.isfinite(selected).all():
        raise ValueError("Direct prediction contains nonfinite values")
    return np.asarray(selected, dtype=np.float64)


def output_description(value):
    """Describe native prediction structure; this does not approve a contract."""
    if isinstance(value, dict):
        return {str(k): output_description(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return {"type": type(value).__name__, "items": [output_description(v) for v in value]}
    try:
        array = _array(value)
        return {"type": type(value).__name__, "shape": list(array.shape),
                "dtype": str(array.dtype), "finite": bool(np.isfinite(array).all())}
    except (TypeError, ValueError):
        return {"type": type(value).__name__, "representable": False}


def prediction_call(predict, mappings, device, spec):
    """Bind the exact native signature before calling it without GT labels."""
    kwargs = spec.get("predict_kwargs", {})
    if not isinstance(kwargs, dict) or any(
            not isinstance(k, str) or not k.isidentifier() for k in kwargs):
        raise ValueError("predict_kwargs must be a JSON object with argument names")
    args = (mappings, device) if spec.get("call_with_device", True) else (mappings,)
    try:
        inspect.signature(predict).bind(*args, **kwargs)
    except TypeError as exc:
        raise ValueError(f"Declared prediction call does not match native signature: {exc}") from exc
    return predict(*args, **kwargs)


def _inside(path, root):
    try:
        Path(path).resolve().relative_to(root)
        return True
    except ValueError:
        return False


def _project(spec):
    root = Path(spec["project_root"]).expanduser().resolve()
    if not (root / "Wayformer" / "wayformer.py").is_file():
        raise FileNotFoundError(f"Native Wayformer source is absent: {root}")
    for name in ("Wayformer", "Wayformer.wayformer", "Wayformer.utils", "diagnostics.model"):
        module = sys.modules.get(name)
        if module is not None and getattr(module, "__file__", None) and not _inside(module.__file__, root):
            raise RuntimeError("Native package already imported from another project; run one model per process")
    sys.path.insert(0, str(root))
    return root


def _torch(seed):
    os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
    import torch
    torch.manual_seed(int(seed))
    np.random.seed(int(seed))
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(int(seed))
    torch.backends.cudnn.benchmark = False
    torch.use_deterministic_algorithms(True)
    return torch


def _config_fields(config):
    names = ("NUM_AGENTS", "DIM_T", "pred_horizon", "USE_HISTORY", "use_z_norm",
             "vae_latent_dim", "vae_weight_path", "z_stats_path", "DROPOUT", "NUM_MODES",
             "k_components", "NUM_HEADS", "HIDDEN_SIZE", "FUTURE_TIME_HORIZON", "NUM_FUTURE_POSES")
    fields = {}
    for name in names:
        if hasattr(config, name):
            value = getattr(config, name)
            fields[name] = value if isinstance(value, (str, int, float, bool, type(None))) else repr(value)
    return fields


def _native_flags(config, root):
    """Check the module-level history flag used by the audited native encoder."""
    native = importlib.import_module("Wayformer.utils")
    active = getattr(native, "config", None)
    source = inspect.getsource(native)
    uses_global_history = bool(re.search(r"(?<![\w.])config\.USE_HISTORY", source))
    declared = getattr(config, "USE_HISTORY", None)
    actual = getattr(active, "USE_HISTORY", None)
    if uses_global_history and (declared is None or actual is None or bool(declared) != bool(actual)):
        raise ValueError("Checkpoint USE_HISTORY differs from module-level config.USE_HISTORY; audit native source")
    return {"uses_module_config_history": uses_global_history,
            "checkpoint_USE_HISTORY": declared, "active_global_USE_HISTORY": actual,
            "utils_source": str(Path(native.__file__).resolve())}


def _assert_frozen(pl):
    if pl.training or any(p.requires_grad for p in pl.parameters()):
        raise RuntimeError("Inference requires eval() and all parameters frozen")


def _check_pool(arrays, metadata, config):
    if metadata.get("pipeline_variant") != "local_token_aware_ego_in_NUM_AGENTS":
        raise ValueError("This pilot requires the audited local pool convention")
    if (metadata.get("K") != 18 or metadata.get("ego_slots") != 1 or
            metadata.get("pipeline_config_NUM_AGENTS") != 19 or metadata.get("N", 0) <= 18):
        raise ValueError("Shared panel requires K=18 neighbors + 1 ego and N>K")
    if arrays["pool"].ndim != 3 or arrays["pool"].shape[1:] != (20, 9):
        raise ValueError("Shared panel expects [N,20,9] eligible history")
    if arrays["ego"].shape != (20, 9):
        raise ValueError("Shared panel ego feature shape differs")
    labels = np.asarray(arrays["labels"])
    if labels.ndim != 2 or labels.shape[0] != 30 or labels.shape[1] < 2:
        raise ValueError("Shared panel expects 30-frame ego-local ground truth")
    if int(getattr(config, "DIM_T", -1)) != 20 or int(getattr(config, "pred_horizon", -1)) != 30:
        raise ValueError("Checkpoint history/prediction horizon differs from shared panel")


class SkillAdapter:
    def __init__(self, spec, device, seed):
        self.spec = dict(spec)
        self.root = _project(spec)
        self.torch = _torch(seed)
        native = importlib.import_module("diagnostics.model")
        if not _inside(native.__file__, self.root):
            raise RuntimeError("diagnostics.model came from a different project")
        original_cwd = Path.cwd()
        try:
            # Native saved configs contain relative z_stats/VAE paths. Retain
            # their semantics during construction without introducing a new
            # external override into old-cache provenance.
            os.chdir(self.root)
            self.model = native.FrozenSkillFormer(spec["checkpoint"], device,
                                                 spec.get("vae_weights"), spec.get("z_stats"), seed)
        finally:
            os.chdir(original_cwd)
        self.pl = self.model.pl
        if int(self.pl.config.NUM_AGENTS) != 19:
            raise ValueError("SkillFormer checkpoint budget must be 19 including ego")
        self.flags = _native_flags(self.pl.config, self.root)
        _assert_frozen(self.pl)
        self.identity_info = {"kind": "skillformer", "source_root": str(self.root),
                              "config": _config_fields(self.pl.config), "native_flags": self.flags,
                              "prediction_protocol": "single_ego_local_xy_ADE", "modes": 1,
                              "torch_version": self.torch.__version__}

    def bind(self, arrays, metadata):
        _check_pool(arrays, metadata, self.pl.config)
        self.model.bind(arrays, metadata)
        self.metadata = metadata
        return self

    def __call__(self, order):
        _assert_frozen(self.pl)
        order = tuple(int(i) for i in order)
        if (len(order) != 18 or len(set(order)) != 18 or order != tuple(sorted(order)) or
                min(order) < 0 or max(order) >= self.metadata["N"]):
            raise ValueError("Expected 18 distinct eligible ranks in canonical order")
        result = self.model(order)
        if not np.isfinite(float(result["J"])):
            raise ValueError("Nonfinite SkillFormer ADE")
        return result


class DirectAdapter:
    def __init__(self, spec, device, seed, probe=False):
        self.spec = dict(spec)
        if not probe and spec.get("contract_verified") is not True:
            raise ValueError("Direct output contract is unverified; run probe-direct and declare the audited contract")
        if not probe and spec.get("expected_tensor_agents") != 19:
            raise ValueError("Declare expected_tensor_agents=19 (18 neighbors plus ego)")
        self.root = _project(spec)
        self.torch = _torch(seed)
        native = importlib.import_module("Wayformer.wayformer")
        if not _inside(native.__file__, self.root):
            raise RuntimeError("Wayformer source came from a different project")
        saved = self.torch.load(spec["checkpoint"], map_location="cpu", weights_only=False)
        if "config" not in saved.get("hyper_parameters", {}):
            raise ValueError("Checkpoint has no native hyper_parameters.config")
        config = saved["hyper_parameters"]["config"]
        self.pl = native.WayformerPL.load_from_checkpoint(spec["checkpoint"], config=config,
                                                         map_location="cpu", weights_only=False, strict=True)
        self.pl.to(device).eval().requires_grad_(False)
        self.device = self.torch.device(device)
        if hasattr(self.pl.model, "predict_skill") or hasattr(getattr(self.pl.model, "decoder", None), "vae"):
            raise ValueError("This source/checkpoint is a latent VAE SkillFormer, not direct Wayformer")
        self.flags = _native_flags(self.pl.config, self.root)
        _assert_frozen(self.pl)
        method = spec.get("predict_method", "model.predict")
        if not isinstance(method, str) or any(not p.isidentifier() for p in method.split(".")):
            raise ValueError("predict_method must be a dotted native attribute path")
        self.predict = self.pl
        for part in method.split("."):
            self.predict = getattr(self.predict, part)
        if not callable(self.predict):
            raise ValueError("Declared native predict_method is not callable")
        self.identity_info = {"kind": "direct_wayformer", "source_root": str(self.root),
                              "config": _config_fields(self.pl.config), "native_flags": self.flags,
                              "prediction_method": method, "prediction_signature": str(inspect.signature(self.predict)),
                              "predict_kwargs": spec.get("predict_kwargs", {}),
                              "prediction_protocol": "top_score_single_ego_local_xy_ADE",
                              "expected_tensor_agents": spec.get("expected_tensor_agents"),
                              "native_NUM_AGENTS": getattr(self.pl.config, "NUM_AGENTS", None),
                              "native_budget_note": "Native NUM_AGENTS meaning must be read from that source's collect_agents; shared input has 19 total rows.",
                              "torch_version": self.torch.__version__}

    def bind(self, arrays, metadata):
        _check_pool(arrays, metadata, self.pl.config)
        self.arrays, self.metadata = arrays, metadata
        return self

    def mapping(self, order):
        order = tuple(int(i) for i in order)
        if len(order) != 18 or len(set(order)) != 18 or order != tuple(sorted(order)):
            raise ValueError("A formal subset must contain 18 distinct ranks in canonical order")
        if min(order) < 0 or max(order) >= self.metadata["N"]:
            raise ValueError("Subset index is outside the persisted eligible pool")
        a = self.arrays
        return {"agents": np.concatenate([a["ego"][None], a["pool"][list(order)]]),
                "matrix": a["matrix"], "labels": a["labels"], "token": self.metadata["scenario_token"]}

    def raw(self, order):
        _assert_frozen(self.pl)
        mapping = self.mapping(order)
        # An inference method that needs future labels must fail this pilot;
        # labels are introduced only after mode selection for scoring.
        mapping.pop("labels")
        with self.torch.inference_mode():
            return prediction_call(self.predict, [mapping], self.device, self.spec)

    def __call__(self, order):
        prediction = direct_xy(self.raw(order), self.spec, 30)
        gt = np.asarray(self.arrays["labels"], dtype=np.float64)[None, ..., :2]
        distances = np.linalg.norm(prediction - gt, axis=-1)
        ade, fde = float(distances.mean()), float(distances[0, -1])
        if not np.isfinite([ade, fde]).all():
            raise ValueError("Nonfinite direct trajectory ADE/FDE")
        return {"J": ade, "minADE": ade, "minFDE": fde, "miss": float(fde > 2.0)}


def create_adapter(spec, device="cpu", seed=42):
    """Create one native frozen model inside its isolated worker process."""
    if spec.get("kind") == "skillformer":
        return SkillAdapter(spec, device, seed)
    if spec.get("kind") == "direct_wayformer":
        return DirectAdapter(spec, device, seed)
    raise ValueError(f"Unknown model kind: {spec.get('kind')}")
