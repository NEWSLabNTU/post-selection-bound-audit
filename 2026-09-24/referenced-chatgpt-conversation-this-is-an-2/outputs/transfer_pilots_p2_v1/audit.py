"""Read-only discovery, editable configuration, and direct-output audit gates."""
import ast
from datetime import datetime, timezone
import inspect
from pathlib import Path

try:
    from .common import load_pool, read_json, write_json, sha256, validate_panel
    from .adapters import DirectAdapter, output_description
except ImportError:
    from common import load_pool, read_json, write_json, sha256, validate_panel
    from adapters import DirectAdapter, output_description


def _output_path(output, filename):
    path = Path(output).expanduser().resolve()
    return path if path.suffix.lower() == ".json" else path / filename


def _source_record(root):
    root = Path(root).expanduser().resolve()
    source = root / "Wayformer" / "wayformer.py"
    utilities = root / "Wayformer" / "utils.py"
    if not source.is_file():
        return None
    text = source.read_text(encoding="utf-8", errors="replace")
    util_text = utilities.read_text(encoding="utf-8", errors="replace") if utilities.is_file() else ""
    latent = "predict_skill" in text or "encode_gt_skill" in text or "self.vae" in util_text
    return {"project_root": str(root), "source": str(source), "source_sha256": sha256(source),
            "utils_source": str(utilities) if utilities.is_file() else None,
            "utils_sha256": sha256(utilities) if utilities.is_file() else None,
            "source_family_hint": "latent_skillformer" if latent else "direct_candidate_requires_probe",
            "note": "A source hint is not a checkpoint compatibility or evaluation certificate."}


def inventory(args):
    """List local checkpoint files without importing torch or unpickling weights."""
    project = Path(args.project).expanduser().resolve()
    roots = list(dict.fromkeys([project] + [Path(p).expanduser().resolve() for p in getattr(args, "search_roots", [])]))
    files, projects, failures = {}, {}, []
    for root in roots:
        if not root.is_dir():
            failures.append({"path": str(root), "reason": "not_a_readable_directory"})
            continue
        try:
            source = _source_record(root)
            if source:
                projects[str(root)] = source
            for path in root.rglob("*.ckpt"):
                if not path.is_file():
                    continue
                stat = path.stat()
                record = {"path": str(path.resolve()), "bytes": stat.st_size,
                          "modified_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(),
                          "filename": path.name}
                parent = path.parent
                matching = None
                for ancestor in [parent] + list(parent.parents):
                    if (ancestor / "Wayformer" / "wayformer.py").is_file():
                        matching = ancestor
                        break
                if matching:
                    record["candidate_source_project"] = str(matching.resolve())
                    projects.setdefault(str(matching.resolve()), _source_record(matching))
                else:
                    record["candidate_source_project"] = None
                files[record["path"]] = record
        except (OSError, PermissionError) as exc:
            failures.append({"path": str(root), "reason": str(exc)})
    result = {"schema": 1, "operation": "read_only_checkpoint_inventory", "weights_loaded": False,
              "roots": [str(p) for p in roots], "checkpoints": sorted(files.values(), key=lambda x: x["path"]),
              "source_projects": sorted(projects.values(), key=lambda x: x["project_root"]),
              "failures": failures,
              "note": "No checkpoint config, state dict, GPU inference, or data pipeline has been certified."}
    output = _output_path(args.output, "checkpoint_inventory.json")
    write_json(output, result)
    print(f"Checkpoint files: {len(files)}; candidate source projects: {len(projects)}", flush=True)
    print(f"Read-only inventory saved: {output}", flush=True)
    return result


def configure(args):
    """Prepare specs only for exact paths supported by the prior user inventory."""
    project = Path(args.project).expanduser().resolve()
    specifications = []
    names = {3: "epoch=64-val_loss=0.1399.ckpt", 2: "epoch=52-val_loss=0.0449.ckpt",
             1: "epoce=0-val_loss=0.0618.ckpt"}
    vae = project / "pth" / "trajectory_vae_8d_best.pth"
    stats = project / "z_stats.pt"
    for version in (3, 2, 1):
        checkpoint = project / "output" / "wayformer.skill_only" / f"version_{version}" / "checkpoints" / names[version]
        exists = checkpoint.is_file()
        requirements_exist = exists and vae.is_file() and stats.is_file()
        spec = {"id": f"skillformer_v{version}", "kind": "skillformer",
                "enabled": bool(requirements_exist and version in (3, 2)),
                "project_root": str(project), "checkpoint": str(checkpoint),
                "vae_weights": str(vae), "z_stats": str(stats),
                "checkpoint_exists": exists,
                "note": ("Optional checkpoint; enable after compatibility audit." if version == 1 else
                         "Enabled only when checkpoint, VAE, and z_stats files exist; worker will still perform strict audit.")}
        if version == 3:
            legacy = project / "diagnostic_r1_val_v1"
            spec["reuse_results"] = str(legacy)
            spec["z_stats_source_file"] = str(stats)
            # Old diagnostic commands commonly left z_stats implicit. Keep
            # that distinction: adding an explicit override would fail the
            # legacy manifest check even with identical checkpoint buffers.
            manifest = legacy / "run_manifest.json"
            old = read_json(manifest) if manifest.is_file() else None
            if old is None or old.get("z_stats_sha256") is None:
                spec["z_stats"] = None
            if old is not None and old.get("vae_sha256") is None:
                spec["vae_weights"] = None
        specifications.append(spec)
    specifications.append({"id": "direct_wayformer", "kind": "direct_wayformer", "enabled": False,
                           "project_root": "", "checkpoint": "", "contract_verified": False,
                           "expected_tensor_agents": 19, "predict_method": "model.predict", "call_with_device": True,
                           "output_contract": "", "trajectory_path": [], "xy_channels": 2,
                           "note": "Supply the actual direct source/checkpoint and run probe-direct; do not point this at the latent SkillFormer source."})
    result = {"schema": 1, "models": specifications,
              "common_objective": "single_ego_local_xy_ADE; multimodal direct output selects highest native model score",
              "shared_neighbor_K": 18, "shared_tensor_agents": 19,
              "checkpoint_filename_note": "The known version_1 filename is epoce=0-val_loss=0.0618.ckpt, including its typo."}
    output = _output_path(args.output, "models.json")
    if output.exists():
        raise FileExistsError(f"Configuration already exists; preserve manual edits or choose another path: {output}")
    write_json(output, result)
    print(f"Configured enabled models: {[s['id'] for s in specifications if s['enabled']]}", flush=True)
    print(f"Editable model configuration: {output}", flush=True)
    return result


def _panel_scene_ids(panel):
    if isinstance(panel, list):
        values = panel
    elif isinstance(panel, dict) and "scene_ids" in panel:
        values = panel["scene_ids"]
    elif isinstance(panel, dict) and "scenes" in panel:
        values = panel["scenes"]
    elif isinstance(panel, dict) and "entries" in panel:
        values = panel["entries"]
    else:
        raise ValueError("Panel has no declared scene list")
    ids = [v if isinstance(v, str) else v["scene_id"] for v in values]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError("Panel must contain a nonempty unique scene list")
    return ids


def _preprocessing_sources(dataset):
    if not dataset.is_file():
        return None
    source = dataset.read_text(encoding="utf-8", errors="replace")
    try:
        tree = ast.parse(source)
    except SyntaxError:
        return {"source_parse_failed": True}
    return {node.name: ast.get_source_segment(source, node) for node in ast.walk(tree)
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and
            node.name in ("collect_agents", "sort_agents_hist_by_distance", "collect_future")}


def probe_direct(args):
    """One frozen native forward to describe and verify an external contract.

    The output is an audit record. It never changes ``contract_verified`` and
    never computes an oracle, selects scenes by gains, or certifies causality.
    """
    spec = read_json(args.spec)
    if not isinstance(spec, dict) or spec.get("kind") != "direct_wayformer" or "models" in spec:
        raise ValueError("--spec must contain one direct_wayformer model specification")
    for key in ("project_root", "checkpoint"):
        if not spec.get(key):
            raise ValueError(f"Direct spec has no actual {key}")
    panel = validate_panel(args.panel, args.pools)
    ids = _panel_scene_ids(panel)
    arrays, metadata = load_pool(Path(args.pools) / f"{ids[0]}.npz")
    model = DirectAdapter(spec, getattr(args, "device", "cpu"), getattr(args, "seed", 42), probe=True)
    model.bind(arrays, metadata)
    baseline = tuple(range(18))
    raw = model.raw(baseline)
    utilities = model.root / "Wayformer" / "utils.py"
    dataset = model.root / "Wayformer" / "wf_dataset.py"
    evaluate = getattr(model.pl, "evaluate_model", None)
    try:
        native_evaluate_source = inspect.getsource(evaluate) if evaluate is not None else None
    except (TypeError, OSError):
        native_evaluate_source = None
    try:
        native_predict_source = inspect.getsource(model.predict)
    except (TypeError, OSError):
        native_predict_source = None
    raw_record = output_description(raw)
    result = {"schema": 1, "operation": "direct_native_output_probe", "formal_contract_verified": False,
              "scene_id": ids[0], "pool_sha256": metadata["npz_sha256"], "panel_sha256": sha256(args.panel),
              "checkpoint_sha256": sha256(spec["checkpoint"]), "identity": model.identity_info,
              "declared_predict_kwargs": spec.get("predict_kwargs", {}),
              "input_agent_shape": [19, 20, 9], "labels_provided_to_predict": False,
              "native_output": raw_record, "native_predict_source": native_predict_source,
              "native_decoder_source": inspect.getsource(type(model.pl.model.decoder)),
              "native_evaluate_model_source": native_evaluate_source,
              "native_preprocessing_source": _preprocessing_sources(dataset),
              "source_files": {str(path): sha256(path) for path in (utilities, dataset) if path.is_file()},
              "required_review": ["Source is direct trajectory head, no latent VAE.",
                                  "Predicted x/y use the persisted ego-local frame and 30-frame horizon.",
                                  "Declare trajectory_path, xy_channels, output_contract; scores are model scores and mode rule is highest score.",
                                  "Read native collect_agents to record whether NUM_AGENTS counts neighbors or total rows.",
                                  "Acknowledge shared 18-neighbor budget if original direct pipeline used 19 neighbors."]}
    output = _output_path(args.output, "direct_probe.json")
    write_json(output, result)
    print(f"Direct native output: {raw_record}", flush=True)
    print(f"Audit saved: {output}; contract_verified remains false", flush=True)
    return result
