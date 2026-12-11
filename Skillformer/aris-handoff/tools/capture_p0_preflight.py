#!/usr/bin/env python3
"""Capture a read-only, evidence-labelled P0 snapshot for SkillFormer.

The script never writes inside the inspected project or dataset.  It hashes all
Git tracked and non-ignored untracked files, inventories known experiment assets,
records local runtime facts, and merges already documented exclusion ledgers.
It intentionally does not infer provenance from filenames.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import platform
import re
import stat
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path


SCHEMA_VERSION = 1
sys.dont_write_bytecode = True


def sha256_file(path: Path) -> str:
    before = path.stat()
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    after = path.stat()
    before_identity = (before.st_size, before.st_mtime_ns, before.st_ino)
    after_identity = (after.st_size, after.st_mtime_ns, after.st_ino)
    if before_identity != after_identity:
        raise RuntimeError(f"File changed while it was being hashed: {path}")
    return digest.hexdigest()


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def run_bytes(args: list[str], cwd: Path, check: bool = True) -> bytes:
    environment = os.environ.copy()
    # Prevent nominally read-only Git commands from taking optional locks or
    # refreshing the index in the inspected working tree.
    environment["GIT_OPTIONAL_LOCKS"] = "0"
    result = subprocess.run(
        args,
        cwd=cwd,
        env=environment,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if check and result.returncode != 0:
        raise RuntimeError(
            f"Command failed ({result.returncode}): {' '.join(args)}\n"
            + result.stderr.decode("utf-8", "replace")
        )
    return result.stdout


def git_paths(project: Path, args: list[str]) -> list[str]:
    raw = run_bytes(["git", *args, "-z"], cwd=project)
    return [
        item.decode("utf-8", "surrogateescape")
        for item in raw.split(b"\0")
        if item
    ]


def safe_project_path(project: Path, relative: str) -> Path:
    candidate = project / relative
    resolved_parent = candidate.parent.resolve()
    if project != resolved_parent and project not in resolved_parent.parents:
        raise RuntimeError(f"Git path escapes project root: {relative!r}")
    return candidate


def stat_identity(info: os.stat_result) -> dict:
    return {
        "device": info.st_dev,
        "inode": info.st_ino,
        "mode_bits": stat.S_IMODE(info.st_mode),
        "size_bytes": info.st_size,
        "mtime_ns": info.st_mtime_ns,
        "ctime_ns": info.st_ctime_ns,
    }


def file_record(project: Path, relative: str, classification: str) -> dict:
    path = safe_project_path(project, relative)
    record = {"path": relative, "classification": classification}
    try:
        info = path.lstat()
    except FileNotFoundError:
        return {
            **record,
            "type": "missing",
            "size_bytes": None,
            "sha256": None,
            "capture_identity": None,
        }
    record["mode"] = stat.filemode(info.st_mode)
    record["capture_identity"] = stat_identity(info)
    if path.is_symlink():
        target = os.readlink(path)
        return {
            **record,
            "type": "symlink",
            "size_bytes": len(target.encode("utf-8", "surrogateescape")),
            "sha256": sha256_bytes(target.encode("utf-8", "surrogateescape")),
            "target": target,
        }
    if path.is_file():
        return {
            **record,
            "type": "file",
            "size_bytes": info.st_size,
            "sha256": sha256_file(path),
        }
    return {**record, "type": "other", "size_bytes": info.st_size, "sha256": None}


def revalidate_source_entries(project: Path, entries: list[dict]) -> None:
    """Reject a mixed-time snapshot if any path changed after its own hash."""
    for entry in entries:
        path = safe_project_path(project, entry["path"])
        try:
            current = stat_identity(path.lstat())
        except FileNotFoundError:
            current = None
        if current != entry.get("capture_identity"):
            raise RuntimeError(
                f"Project entry changed before capture completed: {entry['path']}"
            )


def write_json(path: Path, value: dict) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(value, indent=2, sort_keys=True, ensure_ascii=True) + "\n",
        encoding="utf-8",
    )
    os.replace(temporary, path)


def capture_source(project: Path, captured_at: str) -> tuple[dict, dict[str, dict]]:
    unmerged = run_bytes(["git", "ls-files", "--unmerged", "-z"], cwd=project)
    if unmerged:
        raise RuntimeError("Unmerged index entries are unsupported for a P0 snapshot")
    staged_entries = run_bytes(["git", "ls-files", "--stage", "-z"], cwd=project)
    if any(record.startswith(b"160000 ") for record in staged_entries.split(b"\0") if record):
        raise RuntimeError("Git submodules/gitlinks require a separate pinned manifest")
    start_head = run_bytes(["git", "rev-parse", "HEAD"], cwd=project)
    start_status = run_bytes(
        ["git", "status", "--porcelain=v1", "-z", "--untracked-files=all"],
        cwd=project,
    )
    start_worktree_diff = run_bytes(
        ["git", "diff", "--binary", "--no-ext-diff", "--no-textconv", "--no-color"],
        cwd=project,
    )
    start_index_diff = run_bytes(
        [
            "git", "diff", "--cached", "--binary", "--no-ext-diff",
            "--no-textconv", "--no-color",
        ],
        cwd=project,
    )
    tracked = sorted(set(git_paths(project, ["ls-files"])))
    untracked = sorted(set(git_paths(project, ["ls-files", "--others", "--exclude-standard"])))
    overlap = set(tracked) & set(untracked)
    if overlap:
        raise RuntimeError(f"Git returned paths as both tracked and untracked: {sorted(overlap)[:3]}")

    entries = [file_record(project, path, "tracked") for path in tracked]
    entries.extend(file_record(project, path, "untracked_nonignored") for path in untracked)
    entries.sort(key=lambda item: item["path"])
    by_path = {entry["path"]: entry for entry in entries}

    digest_payload = [
        [
            entry["path"],
            entry["classification"],
            entry["type"],
            entry["size_bytes"],
            entry["sha256"],
            (entry.get("capture_identity") or {}).get("mode_bits"),
        ]
        for entry in entries
    ]
    worktree_diff = run_bytes(
        ["git", "diff", "--binary", "--no-ext-diff", "--no-textconv", "--no-color"],
        cwd=project,
    )
    index_diff = run_bytes(
        [
            "git", "diff", "--cached", "--binary", "--no-ext-diff",
            "--no-textconv", "--no-color",
        ],
        cwd=project,
    )
    status = run_bytes(
        ["git", "status", "--short", "--untracked-files=normal"], cwd=project
    ).decode("utf-8", "surrogateescape").splitlines()
    head = run_bytes(["git", "rev-parse", "HEAD"], cwd=project).decode().strip()
    end_status = run_bytes(
        ["git", "status", "--porcelain=v1", "-z", "--untracked-files=all"],
        cwd=project,
    )
    end_tracked = sorted(set(git_paths(project, ["ls-files"])))
    end_untracked = sorted(
        set(git_paths(project, ["ls-files", "--others", "--exclude-standard"]))
    )
    revalidate_source_entries(project, entries)
    if (
        start_head != (head + "\n").encode()
        or start_status != end_status
        or tracked != end_tracked
        or untracked != end_untracked
        or start_worktree_diff != worktree_diff
        or start_index_diff != index_diff
    ):
        raise RuntimeError("Git working tree changed during P0 capture; discard and retry")

    manifest = {
        "schema": "skillformer_p0_source_manifest_v1",
        "schema_version": SCHEMA_VERSION,
        "captured_at_utc": captured_at,
        "project_root": str(project),
        "git_head": head,
        "git_status_short": status,
        "tracked_file_count": len(tracked),
        "untracked_nonignored_file_count": len(untracked),
        "entry_count": len(entries),
        "total_hashed_bytes": sum(entry.get("size_bytes") or 0 for entry in entries),
        "tree_digest_sha256": sha256_bytes(
            json.dumps(digest_payload, separators=(",", ":"), ensure_ascii=True).encode("utf-8")
        ),
        "unstaged_binary_diff": {
            "bytes": len(worktree_diff),
            "sha256": sha256_bytes(worktree_diff),
        },
        "staged_binary_diff": {
            "bytes": len(index_diff),
            "sha256": sha256_bytes(index_diff),
        },
        "coverage": {
            "included": "all Git tracked files and all non-ignored untracked files",
            "excluded": "Git ignored files, .git object database, and files outside project_root",
            "content_copied": False,
        },
        "files": entries,
    }
    return manifest, by_path


def hash_or_reuse(path: Path, project: Path, source_entries: dict[str, dict]) -> dict:
    relative = path.relative_to(project).as_posix()
    source = source_entries.get(relative)
    if source and source.get("sha256"):
        return {
            "path": relative,
            "size_bytes": source["size_bytes"],
            "sha256": source["sha256"],
        }
    return {"path": relative, "size_bytes": path.stat().st_size, "sha256": sha256_file(path)}


def capture_assets(
    project: Path, data_root: Path, captured_at: str, source_entries: dict[str, dict]
) -> dict:
    patterns = [
        "pth/*.pth",
        "pth/*.csv",
        "z_stats.pt",
        "temp_config/*.pkl",
        "config/*.json",
        "config/*.yaml",
        "config/*.yml",
        "output/**/*.ckpt",
        "mini_training_assets_v1/reference.json",
        "mini_training_assets_v1/exclusions.json",
        "mini_training_assets_v1/VALIDATION.json",
    ]
    seen: set[Path] = set()
    assets = []
    for pattern in patterns:
        for path in sorted(project.glob(pattern)):
            if not path.is_file() or path in seen:
                continue
            seen.add(path)
            record = hash_or_reuse(path, project, source_entries)
            relative = record["path"]
            if relative.startswith("output/") and relative.endswith(".ckpt"):
                kind = "historical_scene_checkpoint"
                provenance = "unknown_historical_training_manifest"
            elif relative.startswith("pth/") and relative.endswith(".pth"):
                kind = "trajectory_codec_checkpoint"
                provenance = "unknown_historical_training_manifest"
            elif relative == "z_stats.pt":
                kind = "latent_normalization_statistics"
                provenance = "unknown_estimation_role"
            elif relative.startswith("temp_config/"):
                kind = "serialized_scene_cache"
                provenance = "filename_does_not_establish_data_role"
            elif relative.startswith("mini_training_assets_v1/"):
                kind = "historical_provenance_record"
                provenance = "self_described_historical_evidence"
            else:
                kind = "configuration_or_training_record"
                provenance = "local_snapshot_only"
            assets.append({**record, "kind": kind, "provenance_status": provenance})

    db_files = sorted(path for path in data_root.rglob("*.db") if path.is_file())
    db_metadata = []
    parents = set()
    for path in db_files:
        info = path.stat()
        relative = path.relative_to(data_root).as_posix()
        # nuPlan split DB names end in two numeric range fields, e.g.
        # <parent>_01133_01535.db.  This remains a filename candidate until
        # metadata identity is checked; it is not itself a formal role key.
        parent = re.sub(r"(?:_\d+){1,2}$", "", path.stem)
        parents.add(parent)
        db_metadata.append(
            {
                "path": relative,
                "size_bytes": info.st_size,
                "mtime_ns": info.st_mtime_ns,
                "filename_parent_candidate_unverified": parent,
            }
        )
    metadata_payload = json.dumps(
        db_metadata, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")

    return {
        "schema": "skillformer_p0_asset_ledger_v1",
        "captured_at_utc": captured_at,
        "project_root": str(project),
        "assets": assets,
        "provenance_summary": {
            "codec_training_and_selection": "unknown",
            "scene_checkpoint_training_and_selection": "unknown",
            "normalization_estimation_role": "unknown",
            "cache_historical_checkpoint_binding": "unknown",
            "formal_use": "blocked_until_role_and_provenance_resolution_or_clean_D0_V0_retraining",
        },
        "nuplan_mini": {
            "root": str(data_root),
            "exists": data_root.is_dir(),
            "db_file_count": len(db_metadata),
            "filename_parent_candidate_count_unverified": len(parents),
            "content_hash_strength": "metadata_only_not_file_content",
            "metadata_manifest_sha256": sha256_bytes(metadata_payload),
            "db_files": db_metadata,
        },
        "formal_full_nuplan": {
            "availability": "user_reported",
            "path": None,
            "verified": False,
            "manifest": None,
        },
    }


def capture_history(
    project: Path,
    exclusions_path: Path,
    pilot_reports: list[Path],
    captured_at: str,
    source_entries: dict[str, dict],
) -> dict:
    exclusions = json.loads(exclusions_path.read_text(encoding="utf-8"))
    historical_excluded = set(exclusions.get("excluded_parents", []))
    pilot_parents: set[str] = set()
    reports = []
    cache_exposures: dict[str, dict] = {}
    for report_path in pilot_reports:
        report = json.loads(report_path.read_text(encoding="utf-8"))
        selected = set(report.get("data_identity", {}).get("selected_parents", []))
        pilot_parents.update(selected)
        cache = report.get("cache", {})
        inputs = report.get("inputs", {})
        cache_key = inputs.get("cache_sha256") or inputs.get("cache") or str(report_path)
        cache_exposures[cache_key] = {
            "path": inputs.get("cache"),
            "sha256": inputs.get("cache_sha256"),
            "rows_in_container": cache.get("rows_in_container"),
            "selected_records": cache.get("selected_records"),
            "exposure_policy": cache.get("exposure_policy"),
            "whole_cache_deserialized": True,
            "eligible_as_unseen_B": False,
            "known_selected_parents": sorted(selected),
            "limitation": "Parent identities for unselected cache rows were not established by this pilot report.",
        }
        reports.append(
            {
                "path": str(report_path),
                "sha256": sha256_file(report_path),
                "status": report.get("status"),
                "confirmation_eligible": report.get("confirmation_eligible"),
                "selected_parent_count": len(selected),
                "selected_parents": sorted(selected),
            }
        )

    roots: dict[str, dict] = defaultdict(lambda: {"file_count": 0, "bytes": 0})
    for entry in source_entries.values():
        if entry["classification"] != "untracked_nonignored":
            continue
        root = entry["path"].split("/", 1)[0]
        roots[root]["file_count"] += 1
        roots[root]["bytes"] += entry.get("size_bytes") or 0
    historical_markers = (
        "diagnostic", "confirmation", "candidate", "selector", "transfer",
        "level3e", "adapter_video", "mini_training",
    )
    historical_roots = [
        {"path": root, **stats, "eligibility": "not_assumed_unseen"}
        for root, stats in sorted(roots.items())
        if root.startswith(historical_markers)
    ]

    combined = historical_excluded | pilot_parents
    return {
        "schema": "skillformer_p0_history_exposure_v1",
        "captured_at_utc": captured_at,
        "historical_exclusion_source": {
            "path": str(exclusions_path),
            "sha256": sha256_file(exclusions_path),
            "declared_signature": exclusions.get("signature"),
            "panel_signature": exclusions.get("panel_signature"),
            "exclusion_scope": exclusions.get("exclusion_scope"),
            "known_mini_parent_count": len(exclusions.get("known_mini_parents", [])),
            "known_mini_parents": exclusions.get("known_mini_parents", []),
            "excluded_parent_count": len(historical_excluded),
            "excluded_parents": sorted(historical_excluded),
            "observed_outcomes_note": exclusions.get("observed_outcomes_note"),
        },
        "engineering_pilot_reports": reports,
        "engineering_pilot_parent_count": len(pilot_parents),
        "engineering_pilot_parents": sorted(pilot_parents),
        "engineering_cache_exposures": [
            cache_exposures[key] for key in sorted(cache_exposures)
        ],
        "formal_role_exclusions": {
            "all_roles_D0_V0_A_B": {
                "parent_count": len(historical_excluded),
                "parents": sorted(historical_excluded),
                "basis": "historical panel exclusion contract",
            },
            "B_only_from_engineering_exposure": {
                "parent_count": len(pilot_parents),
                "parents": sorted(pilot_parents),
                "basis": "future outcomes were decoded during engineering pilot; other roles still require the full role/provenance audit",
            },
            "B_union": {
                "parent_count": len(combined),
                "parents": sorted(combined),
            },
        },
        "historical_artifact_roots": historical_roots,
        "limitations": [
            "Historical artifact names prove prior local activity, not an exhaustive record of every viewed outcome.",
            "The historical panel parents are excluded from D0/V0/A/B according to their original exclusion scope.",
            "Engineering-pilot parents are excluded from unseen B; this ledger does not automatically exclude or admit them for D0/V0/A.",
            "A complete full-dataset history audit remains required before formal role manifests can be frozen.",
        ],
        "status": "PARTIAL_REQUIRES_FULL_DATASET_HISTORY_AUDIT",
    }


def capture_environment(captured_at: str) -> dict:
    distributions = []
    for dist in importlib.metadata.distributions():
        name = dist.metadata.get("Name") or "<unknown>"
        distributions.append({"name": name, "version": dist.version})
    distributions.sort(key=lambda item: (item["name"].lower(), item["version"]))

    nvidia = subprocess.run(
        [
            "nvidia-smi",
            "--query-gpu=index,name,memory.total,driver_version",
            "--format=csv,noheader,nounits",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        check=False,
    )
    selected = {}
    for module_name in ("numpy", "torch", "lightning"):
        try:
            module = __import__(module_name)
            selected[module_name] = getattr(module, "__version__", "unknown")
        except Exception as exc:  # evidence, not a reason to hide the rest
            selected[module_name] = f"IMPORT_ERROR: {type(exc).__name__}: {exc}"

    return {
        "schema": "skillformer_p0_environment_v1",
        "captured_at_utc": captured_at,
        "python": {
            "executable": sys.executable,
            "version": sys.version,
            "implementation": platform.python_implementation(),
        },
        "platform": {
            "platform": platform.platform(),
            "uname": list(platform.uname()),
        },
        "conda": {
            "prefix": os.environ.get("CONDA_PREFIX"),
            "default_env": os.environ.get("CONDA_DEFAULT_ENV"),
        },
        "selected_packages": selected,
        "installed_distributions": distributions,
        "gpu_query": {
            "command": "nvidia-smi --query-gpu=index,name,memory.total,driver_version --format=csv,noheader,nounits",
            "exit_code": nvidia.returncode,
            "stdout": nvidia.stdout.splitlines(),
            "stderr": nvidia.stderr.strip(),
        },
        "external_services_contacted": False,
    }


def capture_budget(captured_at: str) -> dict:
    return {
        "schema": "skillformer_p0_budget_v1",
        "captured_at_utc": captured_at,
        "current_authorization": {
            "stage": "P0_LOCAL_READ_ONLY_CAPTURE",
            "formal_training": False,
            "formal_B_access": False,
            "new_paid_compute": False,
            "external_model_api": False,
        },
        "local_engineering_limits": {
            "max_parallel_processes": 1,
            "max_gpu_smoke_records": 32,
            "per_process_timeout_seconds": 300,
        },
        "formal": {
            "backend": None,
            "gpu_model": "RTX 5090 (user-reported availability; not verified)",
            "gpu_count": None,
            "max_parallel_jobs": None,
            "job_count": None,
            "per_job_wall_seconds": None,
            "total_gpu_hours": None,
            "storage_bytes": None,
            "retry_limit": None,
            "cost_limit": None,
            "status": "UNRESOLVED_NO_FORMAL_EXECUTION_AUTHORITY",
        },
        "production_queue_enabled": False,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--history-exclusions", type=Path, required=True)
    parser.add_argument("--pilot-report", type=Path, action="append", default=[])
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    project = args.project.expanduser().resolve()
    data_root = args.data_root.expanduser().resolve()
    exclusions = args.history_exclusions.expanduser().resolve()
    pilot_reports = [path.expanduser().resolve() for path in args.pilot_report]
    output = args.output.expanduser().resolve()

    def inside(candidate: Path, root: Path) -> bool:
        return candidate == root or root in candidate.parents

    if not (project / ".git").exists():
        raise RuntimeError(f"Not a Git working tree: {project}")
    if not data_root.is_dir():
        raise RuntimeError(f"Data root does not exist: {data_root}")
    if not exclusions.is_file():
        raise RuntimeError(f"Exclusion ledger does not exist: {exclusions}")
    for report in pilot_reports:
        if not report.is_file():
            raise RuntimeError(f"Pilot report does not exist: {report}")
    if inside(output, project) or inside(output, data_root):
        raise RuntimeError(
            "Output must be outside both the inspected project and dataset roots"
        )
    output.mkdir(parents=True, exist_ok=False)

    captured_at = datetime.now(timezone.utc).isoformat()
    source, source_entries = capture_source(project, captured_at)
    assets = capture_assets(project, data_root, captured_at, source_entries)
    history = capture_history(project, exclusions, pilot_reports, captured_at, source_entries)
    environment = capture_environment(captured_at)
    budget = capture_budget(captured_at)

    write_json(output / "source_manifest.json", source)
    write_json(output / "asset_ledger.json", assets)
    write_json(output / "history_exposure.json", history)
    write_json(output / "environment.json", environment)
    write_json(output / "budget.json", budget)
    print(
        json.dumps(
            {
                "status": "P0_LOCAL_CAPTURE_COMPLETE",
                "output": str(output),
                "source_entries": source["entry_count"],
                "source_tree_digest": source["tree_digest_sha256"],
                "assets": len(assets["assets"]),
                "known_all_role_excluded_parents": history["formal_role_exclusions"]["all_roles_D0_V0_A_B"]["parent_count"],
                "known_B_excluded_parents": history["formal_role_exclusions"]["B_union"]["parent_count"],
                "formal_budget_status": budget["formal"]["status"],
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
