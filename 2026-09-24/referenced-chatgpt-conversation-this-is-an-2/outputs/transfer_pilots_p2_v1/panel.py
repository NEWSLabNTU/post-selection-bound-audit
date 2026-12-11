"""Freeze an outcome-blind, recording-balanced common 1-swap pilot panel."""
import csv
import hashlib
import re
from collections import Counter, defaultdict
from pathlib import Path

try:
    from .common import read_json, write_json, sha256, digest_json, load_pool
except ImportError:  # Direct CLI imports from this directory.
    from common import read_json, write_json, sha256, digest_json, load_pool


PROTOCOL = "oracle_transfer_r1_v1"
EPSILON_M = 1e-5


def recording_id(logfile):
    """Group every DB segment of a timestamp-and-vehicle recording together."""
    name = str(logfile).replace("\\", "/").rsplit("/", 1)[-1]
    if name.endswith(".db"):
        name = name[:-3]
    match = re.fullmatch(
        r"(\d{4}\.\d{2}\.\d{2}\.\d{2}\.\d{2}\.\d{2}_veh-\d+)"
        r"(?:_\d+_\d+)?", name
    )
    if not match:
        raise ValueError("Unrecognized recording logfile; cannot guess grouping: " + name)
    return match.group(1)


def _integer(value, name):
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError("Expected integer " + name)
    return value


def _scene_id(value):
    try:
        token, iteration_text = str(value).rsplit("__", 1)
        iteration = int(iteration_text)
    except (ValueError, TypeError):
        raise ValueError("Invalid scene_id: " + str(value))
    if not token or iteration < 0 or str(iteration) != iteration_text:
        raise ValueError("Invalid scene_id: " + str(value))
    return token, iteration


def _normalize_record(row, scene_id):
    if not isinstance(row, dict):
        raise ValueError("Audit record must be an object: " + scene_id)
    token, iteration = _scene_id(scene_id)
    if "scene_id" in row and row["scene_id"] != scene_id:
        raise ValueError("Audit scene_id mismatch: " + scene_id)
    if "scenario_token" in row and row["scenario_token"] != token:
        raise ValueError("Audit scenario token mismatch: " + scene_id)
    if "iteration" in row and _integer(row["iteration"], "audit iteration") != iteration:
        raise ValueError("Audit iteration mismatch: " + scene_id)
    result = dict(row)
    result.update(scene_id=scene_id, scenario_token=token, iteration=iteration)
    if "logfile" in result:
        # Intentionally ignore row['group']; historical audits may use segment IDs.
        result["group"] = recording_id(result["logfile"])
    else:
        result.pop("group", None)
    if "timestamp_us" in result:
        _integer(result["timestamp_us"], "audit timestamp_us")
    return result


def audit_records(audit):
    """Read validated anchors from mappings and/or rich scene rows.

    Old token-keyed mappings describe iteration zero. Their token seed timestamp
    differs from the saved iteration anchor, so only timestamp_us is compared.
    A scenes-only audit must carry its own timestamp_us; copying it from pool
    metadata would not be an independent anchor check.
    """
    if isinstance(audit, list):
        scene_rows, mapping = audit, {}
    elif isinstance(audit, dict):
        scene_rows = audit.get("scenes", [])
        mapping = audit.get("scene_log_mapping", {})
    else:
        raise ValueError("Grouping audit must be an object or scene list")
    if not isinstance(mapping, dict) or not isinstance(scene_rows, list):
        raise ValueError("Invalid grouping audit structure")
    records = {}
    for key, row in mapping.items():
        if not isinstance(row, dict):
            raise ValueError("Invalid scene_log_mapping record: " + str(key))
        if "__" in str(key):
            sid = str(key)
        else:
            iteration = _integer(row.get("iteration", 0), "audit iteration")
            sid = str(key) + "__" + str(iteration)
        records[sid] = _normalize_record(row, sid)
    seen = set()
    for row in scene_rows:
        if not isinstance(row, dict) or "scene_id" not in row:
            raise ValueError("Every audit scene row requires scene_id")
        sid = row["scene_id"]
        if sid in seen:
            raise ValueError("Duplicate scene row in grouping audit: " + sid)
        seen.add(sid)
        normalized = _normalize_record(row, sid)
        if sid in records:
            old = records[sid]
            for key in ("scenario_token", "iteration", "timestamp_us", "group"):
                if key in normalized and key in old and normalized[key] != old[key]:
                    raise ValueError("Conflicting audit records for " + sid + ": " + key)
            # Preserve anchor fields when legacy scene rows omit them.
            old.update(normalized)
        else:
            records[sid] = normalized
    if not records:
        raise ValueError("Grouping audit contains no scene records")
    return records


def _order_key(seed, kind, identity):
    value = str(seed) + "\n" + kind + "\n" + identity
    return hashlib.sha256(value.encode("utf-8")).hexdigest(), identity


def _round_robin(entries, size, seed):
    groups = defaultdict(list)
    for row in entries:
        groups[row["group"]].append(row)
    ordered_groups = sorted(groups, key=lambda g: _order_key(seed, "recording", g))
    for group in ordered_groups:
        groups[group].sort(key=lambda r: _order_key(seed, "scene", r["scene_id"]))
    chosen, level = [], 0
    while len(chosen) < size:
        for group in ordered_groups:
            if level < len(groups[group]):
                chosen.append(groups[group][level])
                if len(chosen) == size:
                    break
        level += 1
    return chosen, len(groups)


def prepare(args):
    """Validate every pool, then write one frozen shared pilot manifest."""
    size = _integer(getattr(args, "size", 50), "panel size")
    seed = _integer(getattr(args, "seed", 20260930), "panel seed")
    if size <= 0:
        raise ValueError("Panel size must be positive")
    pools = Path(args.pools).resolve()
    audit_path = Path(args.groups_audit).resolve()
    output = Path(args.output)
    if output.exists():
        raise FileExistsError("Preserving existing panel output: " + str(output))
    records = audit_records(read_json(audit_path))
    files = sorted(pools.glob("*.npz"))
    if not files:
        raise ValueError("No extracted pools found: " + str(pools))
    entries, population, seen = [], Counter(), set()
    for path in files:
        arrays, meta = load_pool(path)
        sid = meta["scene_id"]
        token, iteration = _scene_id(sid)
        if sid in seen or path.stem != sid:
            raise ValueError("Duplicate or misnamed pool scene: " + sid)
        seen.add(sid)
        if meta.get("scenario_token") != token or meta.get("iteration") != iteration:
            raise ValueError("Pool scenario/iteration mismatch: " + sid)
        n, k = _integer(meta["N"], "N"), _integer(meta["K"], "K")
        if (k != 18 or meta.get("pipeline_config_NUM_AGENTS") != 19
                or meta.get("ego_slots") != 1
                or meta.get("pipeline_variant") != "local_token_aware_ego_in_NUM_AGENTS"):
            raise ValueError("Requires audited local K=18, ego+neighbors=19 pipeline: " + sid)
        population["N>K" if n > k else "N=K" if n == k else "N<K"] += 1
        if n <= k:
            continue
        if sid not in records:
            raise ValueError("Eligible scene lacks independent grouping audit: " + sid)
        record = records[sid]
        if "timestamp_us" not in record or "logfile" not in record:
            raise ValueError("Grouping audit requires logfile and independent timestamp_us: " + sid)
        timestamp = _integer(meta.get("timestamp_us"), "pool timestamp_us")
        if (record["scenario_token"] != token or record["iteration"] != iteration
                or record["timestamp_us"] != timestamp):
            raise ValueError("Audit scenario/iteration/anchor timestamp mismatch: " + sid)
        pool_hash, metadata_hash = sha256(path), sha256(path.with_suffix(".json"))
        if "pool_sha256" in record and record["pool_sha256"] != pool_hash:
            raise ValueError("Grouping audit pool checksum mismatch: " + sid)
        if any(key in record and record[key] != meta[key] for key in ("N", "K")):
            raise ValueError("Grouping audit pool cardinality mismatch: " + sid)
        entries.append(dict(scene_id=sid, scenario_token=token, iteration=iteration,
                            timestamp_us=timestamp, logfile=record["logfile"],
                            group=recording_id(record["logfile"]), N=n, K=k,
                            pool_sha256=pool_hash, metadata_sha256=metadata_hash))
    if len(entries) < size:
        raise ValueError("Insufficient eligible audited scenes: " + str(len(entries))
                         + "; required " + str(size))
    selected, available_groups = _round_robin(entries, size, seed)
    selected_groups = len({row["group"] for row in selected})
    if selected_groups != min(size, available_groups):
        raise RuntimeError("Recording coverage invariant failed")
    budget = sum(row["K"] * (row["N"] - row["K"]) for row in selected)
    manifest = dict(schema=1, protocol=PROTOCOL, size=size, seed=seed,
                    decision_epsilon_m=EPSILON_M,
                    selection_rule="recording round-robin; SHA256(seed,kind,identity) order; no outcomes",
                    grouping="full timestamp-and-vehicle recording; DB segments grouped together",
                    population=dict(population), eligible_scenes=len(entries),
                    available_recording_groups=available_groups,
                    selected_recording_groups=selected_groups, total_r1_swaps=budget,
                    pools_root=str(pools), groups_audit=str(audit_path),
                    groups_audit_sha256=sha256(audit_path), entries=selected)
    manifest["signature"] = digest_json(manifest)
    output.mkdir(parents=True)
    write_json(output / "panel.json", manifest)
    write_json(output / "scene_ids.json", [row["scene_id"] for row in selected])
    with (output / "panel.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(selected[0]))
        writer.writeheader()
        writer.writerows(selected)
    print("Panel scenes:", size)
    print("Recording coverage:", str(selected_groups) + "/" + str(available_groups))
    print("K:", 18)
    print("Exact r=1 swap budget per new model:", budget)
    print("Panel manifest:", output / "panel.json")
    print("No model inference performed; no gain/loss values used in panel selection.")
    return manifest
