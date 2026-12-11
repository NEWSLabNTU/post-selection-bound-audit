"""Reviewable Gate S launcher; dry-run by default and never changes the pilot list."""
from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import os
import pickle
import shutil
import subprocess
import sys
import time
from pathlib import Path

if os.name != "nt":
    import resource

PILOT_JSON_SHA256 = "0b17905e81d720d6a4df52c75164655c38c7b4f2257c28735f26a4a962142835"
PILOT_CSV_SHA256 = "01aa312ee62441249b93f7c915db050c8803ae71f216bab4cc3c4465ebe3b645"
ALLOWLIST_SHA256 = "71b204f4ed1bd8e93f035eb15396b2711220d70d585bf0e458593c216c652596"
EXPECTED_RECORDINGS = 15
EXPECTED_SHARDS = 134
EXPECTED_INPUT_BYTES = 14_833_389_568
DEFAULT_RLIMIT_AS_BYTES = 16 * 1024**3
DEFAULT_NONWRITER_LIMIT_BYTES = 4 * 1024**3


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def _inside(root: Path, value: Path, label: str) -> Path:
    root = root.resolve()
    value = value.resolve()
    if value != root and root not in value.parents:
        raise ValueError(f"{label} escapes project root: {value}")
    return value


def _read_csv(path: Path) -> list[dict[str, str]]:
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def canonical_plan_sha256(plan: dict) -> str:
    data = json.dumps(plan, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(data).hexdigest()


def build_plan(project_root: Path, pilot_json: Path, pilot_csv: Path, allowlist_csv: Path,
               extracted_root: Path, maps_root: Path, writer_root: Path) -> dict:
    project_root = project_root.resolve()
    if project_root.is_symlink() or not project_root.is_dir():
        raise ValueError("project root must be an existing non-symlink directory")
    for path, expected, label in (
        (pilot_json, PILOT_JSON_SHA256, "pilot json"),
        (pilot_csv, PILOT_CSV_SHA256, "pilot csv"),
        (allowlist_csv, ALLOWLIST_SHA256, "allowlist"),
    ):
        if sha256_file(path) != expected:
            raise ValueError(f"{label} hash mismatch")
    extracted_root = _inside(project_root, extracted_root, "extracted root")
    maps_root = _inside(project_root, maps_root, "maps root")
    writer_root = _inside(project_root, writer_root, "writer root")
    runtime_root = _inside(project_root, project_root / "runtime" / "gate_s_pilot", "runtime root")
    code_root = _inside(project_root, project_root / "code" / "gate_s_pilot_v0_1", "code root")
    if writer_root == runtime_root or writer_root in runtime_root.parents or runtime_root in writer_root.parents:
        raise ValueError("writer and runtime roots must be disjoint")
    pilot = _read_csv(pilot_csv)
    allowlist = _read_csv(allowlist_csv)
    if len(pilot) != EXPECTED_RECORDINGS or len({r["recording_id"] for r in pilot}) != EXPECTED_RECORDINGS:
        raise ValueError("pilot must contain exactly 15 unique recordings")
    selected = []
    for ordinal, row in enumerate(pilot, 1):
        matches = [a for a in allowlist if a["recording_id"] == row["recording_id"]]
        if not matches or any(a["split"] != row["source_split"] or a["archive"] != row["archive"] for a in matches):
            raise ValueError(f"allowlist identity mismatch for {row['recording_id']}")
        declared = int(row["db_shards"])
        if len(matches) != declared:
            raise ValueError(f"shard-count mismatch for {row['recording_id']}")
        shards = []
        for item in matches:
            relative = Path(item["member_path"])
            if relative.is_absolute() or ".." in relative.parts or relative.suffix != ".db":
                raise ValueError("unsafe allowlist member path")
            full = _inside(extracted_root, extracted_root / relative, "DB shard")
            shards.append({"path": str(full), "bytes": int(item["uncompressed_db_bytes"])})
        selected.append({
            "ordinal": ordinal,
            "source_split": row["source_split"],
            "city": row["city"],
            "recording_id": row["recording_id"],
            "archive": row["archive"],
            "shards": shards,
        })
    shard_count = sum(len(r["shards"]) for r in selected)
    input_bytes = sum(s["bytes"] for r in selected for s in r["shards"])
    if shard_count != EXPECTED_SHARDS or input_bytes != EXPECTED_INPUT_BYTES:
        raise ValueError("pilot aggregate shard identity mismatch")
    return {
        "schema": "gate-s-production-plan-candidate-v0.1",
        "recording_count": len(selected),
        "shard_count": shard_count,
        "input_bytes": input_bytes,
        "project_root": str(project_root),
        "extracted_root": str(extracted_root),
        "maps_root": str(maps_root),
        "writer_root": str(writer_root),
        "runtime_root": str(runtime_root),
        "code_root": str(code_root),
        "recordings": selected,
    }


def configure_runtime(project_root: Path, memory_limit_bytes: int) -> dict[str, str]:
    runtime = _inside(project_root, project_root / "runtime" / "gate_s_pilot", "runtime root")
    paths = {
        "TMPDIR": runtime / "tmp", "TMP": runtime / "tmp", "TEMP": runtime / "tmp",
        "XDG_CACHE_HOME": runtime / "cache", "MPLCONFIGDIR": runtime / "mpl",
        "NUMBA_CACHE_DIR": runtime / "numba", "HYDRA_FULL_ERROR": Path("1"),
    }
    for key, path in paths.items():
        if key != "HYDRA_FULL_ERROR":
            path.mkdir(parents=True, exist_ok=True)
        os.environ[key] = str(path)
    for key in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        os.environ[key] = "1"
    os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
    os.environ["CUDA_VISIBLE_DEVICES"] = ""
    if os.name != "nt":
        resource.setrlimit(resource.RLIMIT_AS, (memory_limit_bytes, memory_limit_bytes))
        try:
            os.nice(19 - os.nice(0))
        except PermissionError:
            pass
        ionice = shutil.which("ionice")
        if ionice is None:
            raise RuntimeError("ionice unavailable; shared-server execution refuses to start")
        cp = subprocess.run([ionice, "-c3", "-p", str(os.getpid())], text=True, capture_output=True)
        if cp.returncode != 0:
            raise RuntimeError(f"unable to set idle I/O scheduling: {cp.stderr.strip()}")
    return {k: os.environ[k] for k in paths}


def _cpu_totals() -> tuple[int, int]:
    values = [int(v) for v in Path("/proc/stat").read_text().splitlines()[0].split()[1:]]
    return sum(values), values[4] if len(values) > 4 else 0


def assert_shared_io_safe(threshold_percent: float = 20.0, samples: int = 3, interval: float = 2.0) -> None:
    """Stop before a recording after sustained high host iowait; never tune other jobs."""
    if os.name == "nt" or not Path("/proc/stat").exists():
        return
    breaches = 0
    for _ in range(samples):
        total0, wait0 = _cpu_totals()
        time.sleep(interval)
        total1, wait1 = _cpu_totals()
        pct = 100.0 * max(0, wait1 - wait0) / max(1, total1 - total0)
        breaches += int(pct > threshold_percent)
    if breaches == samples:
        raise RuntimeError(f"SHARED_IO_PAUSE: iowait exceeded {threshold_percent}% in all samples")


def tree_allocated_bytes(root: Path) -> int:
    total = 0
    if not root.exists():
        return 0
    for path in [root, *root.rglob("*")]:
        if path.is_symlink():
            raise RuntimeError(f"symlink in controlled runtime tree: {path}")
        st = path.stat()
        total += int(getattr(st, "st_blocks", 0) * 512 or st.st_size)
    return total


def execute_plan(plan: dict, approved_plan_sha256: str, config_path: Path, approved_config_sha256: str,
                 memory_limit_bytes: int, nonwriter_limit_bytes: int) -> None:
    if canonical_plan_sha256(plan) != approved_plan_sha256.lower():
        raise RuntimeError("approved plan hash mismatch")
    if sha256_file(config_path) != approved_config_sha256.lower():
        raise RuntimeError("approved config hash mismatch")
    raw = json.loads(config_path.read_text(encoding="utf-8"))
    if raw.get("status") != "USER_APPROVED_GATE_S_PILOT_ONLY":
        raise RuntimeError("config is not explicitly approved for the Gate S pilot")
    if int(raw["nonwriter_remaining_peak_bytes"]) != nonwriter_limit_bytes:
        raise RuntimeError("launcher/config nonwriter limits differ")
    project_root = Path(plan["project_root"])
    runtime_root = Path(plan["runtime_root"])
    writer_root = Path(plan["writer_root"])
    if writer_root.exists() and any(writer_root.iterdir()):
        raise RuntimeError("writer root is non-empty; controlled resume is not implemented")
    configure_runtime(project_root, memory_limit_bytes)
    os.environ["NUPLAN_DATA_ROOT"] = str(project_root)
    os.environ["NUPLAN_MAPS_ROOT"] = plan["maps_root"]
    for rec in plan["recordings"]:
        for shard in rec["shards"]:
            path = Path(shard["path"])
            if not path.is_file() or path.is_symlink() or path.stat().st_size != int(shard["bytes"]):
                raise RuntimeError(f"missing or mismatched registered shard: {path}")
    if not Path(plan["maps_root"]).is_dir():
        raise RuntimeError("maps root is unavailable")

    from metadrive.scenario import ScenarioDescription
    from scenarionet.converter.nuplan.utils import get_nuplan_scenarios, convert_nuplan_scenario
    from gate_s_runtime import GateSConfig
    from scenarionet_bounded_integration import run_scenarionet_converter_recording

    cfg = GateSConfig.load(config_path)
    for rec in plan["recordings"]:
        assert_shared_io_safe()
        shard_paths = [Path(s["path"]) for s in rec["shards"]]
        archive_dir = shard_paths[0].parent
        if any(path.parent != archive_dir for path in shard_paths):
            raise RuntimeError("one recording spans multiple archive directories")
        started = time.monotonic()
        input_bytes = sum(int(s["bytes"]) for s in rec["shards"])
        print(json.dumps({
            "event": "recording_start", "ordinal": rec["ordinal"],
            "recording_id": rec["recording_id"], "shard_count": len(shard_paths),
            "input_bytes": input_bytes,
        }, sort_keys=True), flush=True)
        scenarios = get_nuplan_scenarios(
            str(archive_dir), plan["maps_root"], logs=[path.stem for path in shard_paths]
        )
        destination = run_scenarionet_converter_recording(
            Path(plan["writer_root"]), cfg, rec["recording_id"],
            convert_nuplan_scenario, scenarios, "v1.1", "nuplan",
            scenario_description=ScenarioDescription,
            audit_events=[{
                "event": "recording_start", "ordinal": rec["ordinal"],
                "recording_id": rec["recording_id"], "shard_count": len(shard_paths),
            }],
        )
        with (destination / "dataset_summary.pkl").open("rb") as handle:
            scenario_count = len(pickle.load(handle))
        output_bytes = sum(
            path.stat().st_size for path in destination.rglob("*") if path.is_file()
        )
        print(json.dumps({
            "event": "recording_complete", "ordinal": rec["ordinal"],
            "recording_id": rec["recording_id"], "shard_count": len(shard_paths),
            "input_bytes": input_bytes, "scenario_count": scenario_count,
            "output_bytes": output_bytes,
            "elapsed_seconds": round(time.monotonic() - started, 3),
        }, sort_keys=True), flush=True)
        observed_nonwriter = tree_allocated_bytes(runtime_root)
        if observed_nonwriter > nonwriter_limit_bytes:
            raise RuntimeError(
                f"NONWRITER_PEAK_STOP: observed={observed_nonwriter}, limit={nonwriter_limit_bytes}"
            )


def main(argv=None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--project-root", type=Path, required=True)
    p.add_argument("--pilot-json", type=Path, required=True)
    p.add_argument("--pilot-csv", type=Path, required=True)
    p.add_argument("--allowlist-csv", type=Path, required=True)
    p.add_argument("--extracted-root", type=Path, required=True)
    p.add_argument("--maps-root", type=Path, required=True)
    p.add_argument("--writer-root", type=Path, required=True)
    p.add_argument("--memory-limit-bytes", type=int, default=DEFAULT_RLIMIT_AS_BYTES)
    p.add_argument("--nonwriter-limit-bytes", type=int, default=DEFAULT_NONWRITER_LIMIT_BYTES)
    p.add_argument("--config", type=Path)
    p.add_argument("--approved-config-sha256")
    p.add_argument("--approved-plan-sha256")
    p.add_argument("--execute", action="store_true")
    args = p.parse_args(argv)
    plan = build_plan(args.project_root, args.pilot_json, args.pilot_csv, args.allowlist_csv,
                      args.extracted_root, args.maps_root, args.writer_root)
    if not args.execute:
        print(json.dumps({"plan": plan, "canonical_plan_sha256": canonical_plan_sha256(plan)},
                         ensure_ascii=False, sort_keys=True))
        return 0
    if args.config is None or args.approved_config_sha256 is None or args.approved_plan_sha256 is None:
        raise RuntimeError("REAL_PILOT_APPROVAL_REQUIRED: bind explicitly approved plan and config hashes")
    execute_plan(plan, args.approved_plan_sha256, args.config, args.approved_config_sha256,
                 args.memory_limit_bytes, args.nonwriter_limit_bytes)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
