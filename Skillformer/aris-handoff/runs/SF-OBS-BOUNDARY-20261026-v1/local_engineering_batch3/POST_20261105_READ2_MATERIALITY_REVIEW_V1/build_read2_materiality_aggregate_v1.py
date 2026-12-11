"""Build a deterministic compact aggregate from the authenticated read2 JSON evidence."""
import collections
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
RECORD = ROOT / "aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/KR2/k_read2_fv2br/ATTEMPT1"
OUT = Path(__file__).with_name("READ2_MATERIALITY_AGGREGATE_V1.json")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


comparison_path = RECORD / "comparison.json"
reason_path = RECORD / "reason_counts.json"
acceptance_path = RECORD / "LOCAL_ACCEPTANCE.json"
comparison = json.loads(comparison_path.read_bytes())
reason_counts = json.loads(reason_path.read_bytes())
acceptance = json.loads(acceptance_path.read_bytes())

change_sets = collections.Counter(tuple(row["changes"]) for row in comparison["differences"])
reason_pairs = collections.Counter(
    (str(row["full_time_rule"].get("reason")), str(row["lidar_proxy"].get("reason")))
    for row in comparison["differences"]
)
eligibility_directions = collections.Counter()
eligibility_by_parent = collections.Counter()
for row in comparison["differences"]:
    if "ELIGIBILITY_DIFFERENT" not in row["changes"]:
        continue
    key = (row["role"], row["full_time_rule"]["eligible"], row["lidar_proxy"]["eligible"])
    eligibility_directions[key] += 1
    eligibility_by_parent[(row["role"], row["parent_log"])] += 1

role_diagnostics = collections.defaultdict(lambda: {"parents": 0, "records": 0, "exclusions": 0})
exclusion_reasons = collections.Counter()
for row in reason_counts["by_parent"]:
    role = row["role"]
    role_diagnostics[role]["parents"] += 1
    role_diagnostics[role]["records"] += row["records"]
    role_diagnostics[role]["exclusions"] += row["exclusions"]
    for reason, count in row["by_reason"].items():
        exclusion_reasons[(role, reason)] += count

payload = {
    "schema": "skillformer_read2_materiality_aggregate_v1",
    "contract_id": "SF-OBS-BOUNDARY-20261026-v1",
    "source_pins": {
        "comparison.json": sha(comparison_path),
        "reason_counts.json": sha(reason_path),
        "LOCAL_ACCEPTANCE.json": sha(acceptance_path),
    },
    "source_status": {
        "comparison": comparison["status"],
        "local_acceptance": acceptance["status"],
        "materiality_decision_made": comparison["materiality_decision_made"],
        "K_frozen": acceptance["K_frozen"],
    },
    "comparison": {
        "roles": comparison["roles"],
        "parents_by_role": comparison["parents_by_role"],
        "full_row_count": comparison["full_row_count"],
        "proxy_row_count": comparison["proxy_row_count"],
        "difference_count": comparison["difference_count"],
        "difference_fraction": comparison["difference_count"] / comparison["full_row_count"],
        "by_role": comparison["by_role"],
        "change_sets": [
            {"changes": list(key), "count": count}
            for key, count in sorted(change_sets.items(), key=lambda item: (-item[1], item[0]))
        ],
        "eligibility_directions": [
            {
                "role": key[0],
                "full_time_rule_eligible": key[1],
                "lidar_proxy_eligible": key[2],
                "count": count,
            }
            for key, count in sorted(eligibility_directions.items())
        ],
        "eligibility_difference_parent_count": len(eligibility_by_parent),
        "eligibility_difference_by_parent": [
            {"role": key[0], "parent_log": key[1], "count": count}
            for key, count in sorted(eligibility_by_parent.items())
        ],
        "reason_pairs": [
            {"full_time_rule_reason": key[0], "lidar_proxy_reason": key[1], "count": count}
            for key, count in sorted(reason_pairs.items(), key=lambda item: (-item[1], item[0]))
        ],
    },
    "exclusion_diagnostics": {
        "total_exclusions": reason_counts["total_exclusions"],
        "A_arrays_read": reason_counts["A_arrays_read"],
        "statistical_method_changed": reason_counts["statistical_method_changed"],
        "by_role": dict(sorted(role_diagnostics.items())),
        "by_role_reason": [
            {"role": key[0], "reason": key[1], "count": count}
            for key, count in sorted(exclusion_reasons.items(), key=lambda item: (item[0][0], -item[1], item[0][1]))
        ],
    },
    "interpretation": "Deterministic engineering aggregation only; no materiality or K-freeze decision is made.",
}
OUT.write_bytes(json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8") + b"\n")
print(json.dumps({"output": str(OUT), "sha256": sha(OUT), "bytes": OUT.stat().st_size}, sort_keys=True))
