"""Export the three audited frozen predictors and one engineering replay scene.

Run this command in the user's existing Linux wayformer environment. No model,
dataset, checkpoint pickle, or GPU is instantiated while exporting assets.
"""
from datetime import datetime, timezone
import copy
import importlib.metadata
import importlib.util
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys
import tarfile

from .common import digest_json, read_json, require, sha256, signed, write_json


MODEL_IDS = ("skillformer_v3", "skillformer_v2", "direct_wayformer")
DEFAULT_MAP_ROOT = "/home/thsxw/Wayformer-Nuplan-dataset/maps"
EXPECTED_ENVIRONMENT = {"python": "3.9.25", "torch": "2.7.1+cu118",
                        "numpy": "2.0.2", "pytorch-lightning": "2.6.0"}
_IGNORED_DIRS = {".git", "__pycache__", ".pytest_cache", ".mypy_cache", ".venv"}
_GPU_PACKAGES = {"torch", "torchvision", "torchaudio", "triton"}


def _contained(path, root):
    try:
        Path(path).resolve().relative_to(Path(root).resolve())
        return True
    except ValueError:
        return False


def _checked_file(path, expected=None):
    p = Path(path).expanduser().resolve()
    require(p.is_file(), "Missing export input: " + str(p))
    if expected is not None:
        require(sha256(p) == expected, "Input changed since the completed audit: " + str(p))
    return p


def _files(root, python_only=False):
    """Do not follow source symlinks or copy unrelated caches and Git objects."""
    root = Path(root).resolve()
    require(root.is_dir(), "Missing source directory: " + str(root))
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if any(part in _IGNORED_DIRS for part in rel.parts) or p.suffix in {".pyc", ".pyo"}:
            continue
        require(not p.is_symlink(), "Source symlinks must be resolved before exporting: " + str(p))
        if p.is_file() and (not python_only or p.suffix == ".py"):
            yield p


def _copy(src, stage, rel, expected=None):
    src = _checked_file(src, expected)
    destination = stage / rel
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        require(sha256(destination) == sha256(src), "Portable path collision: " + str(rel))
    else:
        shutil.copyfile(src, destination)
    # Re-read both sides to catch files changed while copying.
    require(sha256(src) == sha256(destination), "Input changed during copy: " + str(src))
    if expected is not None:
        require(sha256(destination) == expected, "Audited bytes changed during copy: " + str(src))
    return Path(rel).as_posix()


def _pilot_for(audit, model_id):
    records = [r for r in audit.get("pilot_manifests", [])
               if r.get("status") == "verified" and r.get("model", {}).get("id") == model_id]
    preferred = "diagnostic_transfer_runs_v1" if model_id == "skillformer_v2" else "diagnostic_transfer_p2_runs_v1"
    records = [r for r in records if Path(r["path"]).parent.parent.name == preferred]
    require(len(records) == 1, "Exactly one audited reference run is required for " + model_id)
    record = records[0]
    p = _checked_file(record["path"], record["sha256"])
    manifest = read_json(p)
    unsigned = {k: v for k, v in manifest.items() if k not in {"signature", "adapter"}}
    require(digest_json(unsigned) == manifest.get("signature"), "Reference pilot manifest signature is invalid")
    require(manifest.get("model", {}).get("id") == model_id, "Reference model identity differs")
    return p, manifest


def _environment():
    value = {"python": platform.python_version(), "executable": sys.executable,
             "platform": platform.platform()}
    for name in ("torch", "numpy", "pytorch-lightning"):
        try:
            value[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError as exc:
            raise ValueError("Export must run in the existing wayformer environment; missing " + name) from exc
    for name, expected in EXPECTED_ENVIRONMENT.items():
        require(value[name] == expected, "Export environment differs from the audited environment: " + name +
                "=" + value[name] + " (expected " + expected + ")")
    result = subprocess.run([sys.executable, "-m", "pip", "freeze"],
                            check=True, capture_output=True, text=True)
    freeze = result.stdout.strip().splitlines()
    others, omitted = [], []
    for line in freeze:
        package = line.split("==", 1)[0].lower().replace("_", "-")
        if (line.startswith("-e ") or " @ " in line or package.startswith("nvidia-") or
                package in _GPU_PACKAGES or package == "nuplan-devkit"):
            omitted.append(line)
        elif line.strip() and not line.startswith("#"):
            require("==" in line, "Unpinned requirement in existing environment: " + line)
            others.append(line)
    value["omitted_requirements"] = omitted
    value["sdk_installation"] = "Install the bundled nuplan-devkit with --no-deps; no git network clone."
    value["no_model_import_performed"] = True
    return value, freeze, others


def _sdk_root(override=None):
    if override:
        root = Path(override).expanduser().resolve()
    else:
        spec = importlib.util.find_spec("nuplan")
        require(spec is not None and spec.submodule_search_locations,
                "The active nuplan source kit could not be located; specify --sdk-root")
        paths = list(spec.submodule_search_locations)
        require(len(paths) == 1, "Ambiguous nuplan namespace; specify --sdk-root")
        root = Path(paths[0]).resolve().parent
    require((root / "nuplan").is_dir() and (root / "setup.py").is_file(),
            "Expected the editable nuplan-devkit root containing nuplan/ and setup.py")
    return root


def _replay(stage, models, pool_root):
    completed = []
    for item in models:
        root = item["_pilot_path"].parent
        ids = {p.parent.name for p in root.glob("*/result.json")
               if read_json(p).get("status") == "complete"}
        completed.append(ids)
    common = set.intersection(*completed)
    require(common, "No common completed old scene exists for the three engineering replay checks")
    sid = sorted(common)[0]
    pool = _checked_file(Path(pool_root) / (sid + ".npz"))
    metadata = _checked_file(pool.with_suffix(".json"))
    meta = read_json(metadata)
    require(meta.get("scene_id") == sid and meta.get("K") == 18 and meta.get("N", 0) > 18,
            "Old engineering replay pool is not a compatible exact r=1 scene")
    pool_rel = _copy(pool, stage, "replay/pools/" + pool.name)
    metadata_rel = _copy(metadata, stage, "replay/pools/" + metadata.name)
    references = {}
    for item in models:
        model_id = item["spec"]["id"]
        root = item["_pilot_path"].parent
        result_path = root / sid / "result.json"
        result = read_json(result_path)
        require(result.get("status") == "complete" and result.get("scene_id") == sid and
                result.get("model") == model_id, "Old replay result identity is invalid")
        require(result.get("signature") == item["expected"]["signature"], "Old replay result run signature differs")
        require(result.get("pool_sha256") == sha256(pool), "Old replay candidate-pool bytes differ")
        require(result.get("metadata_sha256") == sha256(metadata), "Old replay metadata bytes differ")
        require(result.get("r1_subsets") == 18 * (meta["N"] - 18), "Old replay is not complete exact r=1")
        gains_path = _checked_file(root / sid / "gains.npz", result["gains_sha256"])
        references[model_id] = {
            "result_rel": _copy(result_path, stage, "replay/" + model_id + "/result.json"),
            "gains_rel": _copy(gains_path, stage, "replay/" + model_id + "/gains.npz"),
            "manifest_rel": item["reference_manifest_rel"]}
    return {"scene_id": sid, "pool_rel": pool_rel, "metadata_rel": metadata_rel,
            "references": references, "purpose": "old-scene engineering replay only; excluded from the new confirmation panel"}


def export_assets(args):
    """Produce a fresh output folder and portable.tar.gz; all inputs are read-only."""
    audit_path = _checked_file(args.audit)
    audit = read_json(audit_path)
    require(not audit.get("summary", {}).get("inspection_issues", 0), "Resolve audit inspection issues before exporting")
    specs = audit.get("config", {}).get("models", [])
    require(len(specs) == 3 and {m["id"] for m in specs} == set(MODEL_IDS), "The confirmation requires the three frozen audited models")
    require(all(m.get("enabled") for m in specs), "All three audited models must remain enabled")
    assets = {a["id"]: a for a in audit.get("model_assets", [])}
    require(set(assets) == set(MODEL_IDS), "Incomplete audited asset inventory")
    source_roots = {Path(m["project_root"]).expanduser().resolve() for m in specs}
    map_root = Path(getattr(args, "map_root", None) or DEFAULT_MAP_ROOT).expanduser().resolve()
    require(map_root.is_dir(), "Existing map root is missing: " + str(map_root))
    sdk_root = _sdk_root(getattr(args, "sdk_root", None))
    out = Path(args.output).expanduser().resolve()
    require(not out.exists(), "Output already exists; choose a new directory: " + str(out))
    protected = source_roots | {map_root, sdk_root}
    require(not any(root == out or out in root.parents for root in protected), "Output cannot replace or contain an input root")
    require(not _contained(out, map_root) and not _contained(out, sdk_root), "Output cannot be inside copied map/SDK directories")
    for source_root in source_roots:
        for sub in ("Wayformer", "diagnostics", "utils"):
            require(not _contained(out, source_root / sub), "Output cannot be inside copied native source")
    environment, freeze, requirements = _environment()
    # All cheap path/environment checks precede output creation. A failed export
    # leaves its staging files for inspection and never publishes the archive.
    out.mkdir(parents=True)
    stage = out / "portable"
    stage.mkdir()
    model_records = []
    for model_id in MODEL_IDS:
        spec = copy.deepcopy(next(s for s in specs if s["id"] == model_id))
        require(spec.get("user_reported_training_scope") == "nuplan-mini", "The user-reported training scope changed")
        native = Path(spec["project_root"]).expanduser().resolve()
        project_rel = "projects/direct_wayformer" if model_id == "direct_wayformer" else "projects/skillformer"
        record = assets[model_id]
        cp = _checked_file(spec["checkpoint"], record["checkpoint"]["sha256"])
        require(_contained(cp, native), "Checkpoint lies outside the audited project")
        pilot_path, pilot = _pilot_for(audit, model_id)
        require(pilot.get("checkpoint_sha256") == record["checkpoint"]["sha256"], "Checkpoint is not the frozen pilot predictor")
        expected_code = {k.replace("\\", "/"): v for k, v in pilot["code_sha256"].items()}
        audited_modules = list((native / "Wayformer").glob("*.py"))
        if spec["kind"] == "skillformer":
            audited_modules.extend((native / "diagnostics").glob("*.py"))
        require({p.relative_to(native).as_posix() for p in audited_modules} == set(expected_code),
                "Complete native source inventory differs from the frozen pilot: " + model_id)
        for rel, digest in expected_code.items():
            path = Path(rel)
            require(not path.is_absolute() and ".." not in path.parts, "Unexpected audited code path")
            _checked_file(native / path, digest)
        source_paths = list(_files(native / "Wayformer", python_only=True))
        root_modules = [p for p in sorted(native.glob("*.py")) if p.is_file()]
        require(not any(p.is_symlink() for p in root_modules), "Native root modules must not be symlinks")
        source_paths.extend(root_modules)
        for sub in ("diagnostics", "utils"):
            if (native / sub).is_dir():
                source_paths.extend(_files(native / sub, python_only=True))
        require(source_paths, "No native Python modules found")
        for p in source_paths:
            _copy(p, stage, project_rel + "/" + p.relative_to(native).as_posix(),
                  expected_code.get(p.relative_to(native).as_posix()))
        item = {"spec": spec, "expected": pilot, "project_rel": project_rel,
                "checkpoint_rel": _copy(cp, stage, project_rel + "/" + cp.relative_to(native).as_posix(), record["checkpoint"]["sha256"]),
                "vae_rel": None, "z_stats_rel": None, "z_stats_source_rel": None,
                "sourcefingerprints": expected_code,
                "reference_manifest_rel": _copy(pilot_path, stage, "evidence/" + model_id + "_pilot_manifest.json", sha256(pilot_path)),
                "_pilot_path": pilot_path}
        for field, dest_key, audit_key in (("vae_weights", "vae_rel", "vae_weights"),
                                          ("z_stats", "z_stats_rel", "z_stats_override"),
                                          ("z_stats_source_file", "z_stats_source_rel", "z_stats_source_file")):
            if spec.get(field):
                detail = record.get(audit_key)
                require(isinstance(detail, dict) and detail.get("exists"), "Missing audited asset record: " + field)
                path = _checked_file(spec[field], detail["sha256"])
                require(_contained(path, native), "Native asset lies outside the audited project: " + field)
                item[dest_key] = _copy(path, stage, project_rel + "/" + path.relative_to(native).as_posix(), detail["sha256"])
        require(pilot.get("vae_sha256") == (sha256(stage / item["vae_rel"]) if item["vae_rel"] else None), "Frozen VAE identity differs")
        require(pilot.get("z_stats_sha256") == (sha256(stage / item["z_stats_rel"]) if item["z_stats_rel"] else None), "Frozen explicit z-stats identity differs")
        if model_id == "direct_wayformer":
            require(spec.get("contract_verified") is True, "The direct prediction contract must remain verified")
            require(spec.get("contract_review", {}).get("checkpoint_sha256") == record["checkpoint"]["sha256"], "Direct contract checkpoint binding differs")
        model_records.append(item)
        print("Frozen export:", model_id, "| checkpoint and reference source match", flush=True)
    skill_root = Path(next(s for s in specs if s["id"] == "skillformer_v3")["project_root"]).resolve()
    pool_root = Path(getattr(args, "pools", None) or skill_root / "diagnostic_pools_val_v1").resolve()
    replay = _replay(stage, model_records, pool_root)
    for p in _files(sdk_root):
        _copy(p, stage, "nuplan-devkit/" + p.relative_to(sdk_root).as_posix())
    for p in _files(map_root):
        _copy(p, stage, "maps/" + p.relative_to(map_root).as_posix())
    require(any((stage / "maps").rglob("*.json")), "Map package contains no metadata JSON")
    audit_rel = _copy(audit_path, stage, "evidence/audit.json", sha256(audit_path))
    write_json(stage / "environment.json", environment)
    (stage / "requirements_freeze.txt").write_text("\n".join(freeze) + "\n", encoding="utf-8")
    (stage / "requirements_other.txt").write_text("\n".join(requirements) + "\n", encoding="utf-8")
    for item in model_records:
        item.pop("_pilot_path")
    files = {p.relative_to(stage).as_posix(): sha256(p) for p in sorted(stage.rglob("*")) if p.is_file()}
    manifest = signed({"version": "1.0", "created_utc": datetime.now(timezone.utc).isoformat(),
        "models": model_records, "filehashes": files, "audit_rel": audit_rel,
        "map_root_rel": "maps", "sdkroot_rel": "nuplan-devkit", "environmentfile_rel": "environment.json",
        "replay": replay, "no_training_or_model_inference_performed": True,
        "training_provenance": "User reported mini-only; no historical sample manifest has been recovered."})
    write_json(stage / "asset_manifest.json", manifest)
    archive_path = out / "portable.tar.gz"
    temporary = out / "portable.tar.gz.tmp"
    with tarfile.open(temporary, "w:gz") as archive:
        for p in sorted(stage.rglob("*")):
            if p.is_file():
                archive.add(p, arcname=p.relative_to(stage).as_posix(), recursive=False)
    temporary.replace(archive_path)
    summary = {"archive": str(archive_path), "archive_sha256": sha256(archive_path),
               "archive_bytes": archive_path.stat().st_size, "manifest_signature": manifest["signature"],
               "models": list(MODEL_IDS), "copied_files": len(files), "replay_scene": replay["scene_id"],
               "map_bytes": sum(p.stat().st_size for p in (stage / "maps").rglob("*") if p.is_file()),
               "no_raw_mini_or_training_cache_exported": True,
               "no_training_or_model_inference_performed": True}
    write_json(out / "export_summary.json", summary)
    print("Portable archive:", archive_path, flush=True)
    print("SHA256:", summary["archive_sha256"], flush=True)
    return summary
