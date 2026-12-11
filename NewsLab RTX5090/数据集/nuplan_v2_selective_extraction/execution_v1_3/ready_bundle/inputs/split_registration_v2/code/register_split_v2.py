from __future__ import annotations

import csv
import hashlib
import json
import os
from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction
from pathlib import Path


ROOT = Path(r"D:\Codex\NewsLab RTX5090\数据集\split_registration_v2")
SPLITS = ROOT / "splits"
AUDIT = ROOT / "audit"
CODE = ROOT / "code"
V1 = Path(r"D:\Codex\NewsLab RTX5090\数据集\split_registration_v1")
ADDENDUM_ROOT = Path(r"D:\Codex\NewsLab RTX5090\数据集\split_registration_v1_addendum_v2_precommit")
ADDENDUM = ADDENDUM_ROOT / "SPLIT_REGISTRATION_V1_ADDENDUM_V2_PRECOMMIT.md"

EXPECTED = {
    V1 / "split_registration_v1.json": "c61d36bf9239dbc0ae0ebe8dc136b5dd5630b37247c51d9d66668d85ab329de6",
    V1 / "SPLIT_REGISTRATION_V1_REPORT.md": "78b5207a75f84ce8d5d93fcf746fdf5cac70245285b1ce8e1a1cb5459343a95e",
    V1 / "SHA256SUMS.txt": "b6f0c03f2bd68ca0dfd3e38bda2818d595bffafc768557f2fa579bee0f0f9f9e",
    ADDENDUM: "be2e2746d0f5c9e7ea67042ba58a6c62bee7305141f7aa4be2760012e7f44d6c",
}

TARGET_DEV_DAYS = 40
EXPECTED_STRATA = {"las_vegas": 164, "singapore": 46, "未认证": 26, "boston": 25, "pittsburgh": 22}
EXPECTED_ALLOCATION = {"las_vegas": 23, "singapore": 6, "未认证": 4, "boston": 4, "pittsburgh": 3}


def now_local() -> datetime:
    return datetime.now().astimezone()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def digest_text(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def sk(value: str) -> bytes:
    return value.encode("utf-8")


def write_bytes_atomic(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def write_text_atomic(path: Path, text: str, encoding: str = "utf-8") -> None:
    write_bytes_atomic(path, text.encode(encoding))


def write_json_atomic(path: Path, obj) -> None:
    write_text_atomic(path, json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def load_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv_atomic(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="raise", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    os.replace(tmp, path)


def md_table(headers: list[str], rows: list[list[object]], right: set[int] | None = None) -> str:
    right = right or set()
    result = ["| " + " | ".join(headers) + " |"]
    result.append("|" + "|".join("---:" if i in right else "---" for i in range(len(headers))) + "|")
    result.extend("| " + " | ".join(str(v) for v in row) + " |" for row in rows)
    return "\n".join(result)


def main() -> None:
    started = now_local()
    for directory in (SPLITS, AUDIT, CODE):
        directory.mkdir(parents=True, exist_ok=True)
    # A successful rerun supersedes any diagnostic marker from an earlier failed attempt.
    (ROOT / "FAILED.md").unlink(missing_ok=True)

    input_rows = []
    for path, expected in EXPECTED.items():
        assert path.is_file(), f"missing input: {path}"
        observed = sha256_file(path)
        assert observed == expected, f"input SHA256 mismatch: {path}"
        input_rows.append({"path": str(path), "expected_sha256": expected, "observed_sha256": observed, "status": "match"})

    # Verify every artifact covered by the immutable v1 manifest.
    v1_manifest_lines = (V1 / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines()
    v1_manifest_verified = []
    for line in v1_manifest_lines:
        digest, relative = line.split("  ", 1)
        path = V1 / Path(relative)
        observed = sha256_file(path)
        assert observed == digest, f"v1 artifact mismatch: {relative}"
        v1_manifest_verified.append({"relative_path": relative, "sha256": observed, "status": "match"})

    all_recording_rows = load_csv(V1 / "catalog" / "all_recordings.csv")
    db_rows = load_csv(V1 / "catalog" / "all_db_members.csv")
    assert len(all_recording_rows) == 1649
    assert len(db_rows) == 15910

    numeric_fields = ("db_shards", "compressed_member_bytes", "uncompressed_db_bytes")
    recordings = {}
    day_to_recordings = defaultdict(set)
    for row in all_recording_rows:
        for field in numeric_fields:
            row[field] = int(row[field])
        rid = row["recording_id"]
        assert rid not in recordings
        recordings[rid] = row
        day_to_recordings[row["vehicle_day"]].add(rid)
    assert len(day_to_recordings) == 442

    v1_train = load_csv(V1 / "splits" / "train_pool_extended_recordings.csv")
    v1_development = load_csv(V1 / "splits" / "development_recordings.csv")
    v1_sealed = load_csv(V1 / "splits" / "sealed20_recordings.csv")
    v1_confirmation = load_csv(V1 / "splits" / "confirmation_recordings.csv")
    assert (len(v1_train), len(v1_development), len(v1_sealed), len(v1_confirmation)) == (257, 80, 20, 283)

    v1_train_days = {r["vehicle_day"] for r in v1_train}
    old_dev_days = {r["vehicle_day"] for r in v1_development}
    sealed_days = {r["vehicle_day"] for r in v1_sealed}
    v1_confirmation_days = {r["vehicle_day"] for r in v1_confirmation}
    assert (len(v1_train_days), len(old_dev_days), len(sealed_days), len(v1_confirmation_days)) == (59, 80, 20, 283)
    assert not (v1_train_days & old_dev_days or v1_train_days & sealed_days or old_dev_days & sealed_days)

    v1_confirmation_map = {r["vehicle_day"]: r["recording_id"] for r in v1_confirmation}
    v1_confirmation_city = {r["vehicle_day"]: r["city"] for r in v1_confirmation}
    v1_confirmation_city_status = {r["vehicle_day"]: r["city_status"] for r in v1_confirmation}
    assert len(v1_confirmation_map) == 283
    observed_strata = Counter(v1_confirmation_city.values())
    assert dict(observed_strata) == EXPECTED_STRATA, f"city strata mismatch: {observed_strata}"

    # Largest remainder allocation, exact rational arithmetic.
    total = len(v1_confirmation_days)
    allocation_rows = []
    floors = {}
    remainders = {}
    for city in sorted(EXPECTED_STRATA, key=sk):
        quota = Fraction(TARGET_DEV_DAYS * EXPECTED_STRATA[city], total)
        floors[city] = quota.numerator // quota.denominator
        remainders[city] = quota - floors[city]
    seats_left = TARGET_DEV_DAYS - sum(floors.values())
    remainder_order = sorted(EXPECTED_STRATA, key=lambda city: (-remainders[city], sk(city)))
    allocation = dict(floors)
    for city in remainder_order[:seats_left]:
        allocation[city] += 1
    assert allocation == EXPECTED_ALLOCATION
    for city in sorted(EXPECTED_STRATA, key=sk):
        quota = Fraction(TARGET_DEV_DAYS * EXPECTED_STRATA[city], total)
        allocation_rows.append({
            "city": city,
            "population_vehicle_days": EXPECTED_STRATA[city],
            "quota_exact": f"{quota.numerator}/{quota.denominator}",
            "quota_decimal": f"{float(quota):.9f}",
            "floor": floors[city],
            "remainder_exact": f"{remainders[city].numerator}/{remainders[city].denominator}",
            "remainder_decimal": f"{float(remainders[city]):.9f}",
            "remainder_rank": remainder_order.index(city) + 1,
            "final_allocation": allocation[city],
        })

    # Select 40 complete vehicle-days by SHA256(vehicle_day), independently by city stratum.
    day_rank_rows = []
    development_days = set()
    for city in sorted(EXPECTED_STRATA, key=sk):
        days = [day for day in v1_confirmation_days if v1_confirmation_city[day] == city]
        ranked = sorted(((digest_text(day), day) for day in days), key=lambda pair: (pair[0], sk(pair[1])))
        quota = allocation[city]
        for rank, (digest, day) in enumerate(ranked, start=1):
            selected = rank <= quota
            if selected:
                development_days.add(day)
            day_rank_rows.append({
                "city": city,
                "city_status": v1_confirmation_city_status[day],
                "vehicle_day": day,
                "sha256_vehicle_day_utf8": digest,
                "rank_within_city": rank,
                "city_quota": quota,
                "selected_for_development_v2": str(selected).lower(),
            })
    assert len(development_days) == 40
    assert Counter(v1_confirmation_city[d] for d in development_days) == Counter(EXPECTED_ALLOCATION)

    remaining_confirmation_days = v1_confirmation_days - development_days
    assert len(remaining_confirmation_days) == 243

    train_days = v1_train_days | old_dev_days
    train_ids = {rid for day in train_days for rid in day_to_recordings[day]}
    development_full_ids = {rid for day in development_days for rid in day_to_recordings[day]}
    development_matched_ids = {v1_confirmation_map[day] for day in development_days}
    confirmation_ids = {v1_confirmation_map[day] for day in remaining_confirmation_days}
    sealed_ids = {r["recording_id"] for r in v1_sealed}
    assert len(train_days) == 139 and len(train_ids) == 564
    assert len(development_matched_ids) == 40 and development_matched_ids <= development_full_ids
    assert len(confirmation_ids) == 243
    assert len(sealed_ids) == 20

    # Recompute per-day recording selection and prove equality to v1 for all 283 days.
    mapping_rows = []
    for day in sorted(v1_confirmation_days, key=sk):
        ranked = sorted(((digest_text(rid), rid) for rid in day_to_recordings[day]), key=lambda pair: (pair[0], sk(pair[1])))
        recomputed = ranked[0][1]
        v1_selected = v1_confirmation_map[day]
        v2_role = "development_v2_matched" if day in development_days else "confirmation"
        same = recomputed == v1_selected
        mapping_rows.append({
            "vehicle_day": day,
            "v2_role": v2_role,
            "v1_selected_recording_id": v1_selected,
            "v2_recomputed_recording_id": recomputed,
            "same": str(same).lower(),
            "v1_recording_sha256": digest_text(v1_selected),
            "candidate_recordings": len(day_to_recordings[day]),
        })
        assert same, f"v1/v2 recording selection mismatch: {day}"
    remaining_mapping_rows = [r for r in mapping_rows if r["v2_role"] == "confirmation"]
    assert len(remaining_mapping_rows) == 243 and all(r["same"] == "true" for r in remaining_mapping_rows)

    logical_days = {
        "train_pool_v2": train_days,
        "development_v2_full": development_days,
        "sealed20": sealed_days,
        "confirmation": remaining_confirmation_days,
    }
    for left, left_days in logical_days.items():
        for right, right_days in logical_days.items():
            if left < right:
                assert not left_days & right_days, f"vehicle-day overlap: {left}, {right}"
    assert set().union(*logical_days.values()) == set(day_to_recordings)

    category = {}
    reason = {}
    for rid, row in recordings.items():
        day = row["vehicle_day"]
        if day in train_days:
            category[rid] = "train_pool_v2"
            reason[rid] = "all recordings on the 139 training vehicle-days"
        elif rid in development_matched_ids:
            category[rid] = "development_v2_matched"
            reason[rid] = "preselected one-recording-per-day matched development member"
        elif day in development_days:
            category[rid] = "development_v2_same_day_unmatched"
            reason[rid] = "additional recording on a selected development vehicle-day; included in full but not matched"
        elif rid in sealed_ids:
            category[rid] = "sealed20_selected"
            reason[rid] = "explicit sealed20 recording"
        elif day in sealed_days:
            category[rid] = "sealed20_same_day_blocked"
            reason[rid] = "same vehicle-day as sealed20; blocked"
        elif rid in confirmation_ids:
            category[rid] = "confirmation_selected"
            reason[rid] = "v1 SHA256(recording_id) rank-1 selection retained"
        elif day in remaining_confirmation_days:
            category[rid] = "confirmation_hash_not_selected"
            reason[rid] = "same confirmation vehicle-day; recording hash rank is not 1"
        else:
            raise AssertionError(f"unclassified recording: {rid}")
    assert len(category) == 1649
    category_counts = Counter(category.values())
    expected_category_names = {
        "train_pool_v2", "development_v2_matched", "development_v2_same_day_unmatched", "sealed20_selected",
        "sealed20_same_day_blocked", "confirmation_selected", "confirmation_hash_not_selected",
    }
    assert set(category_counts) <= expected_category_names
    for name in expected_category_names:
        category_counts.setdefault(name, 0)
    expected_category_counts = {
        "train_pool_v2": 564,
        "development_v2_matched": 40,
        "development_v2_same_day_unmatched": 106,
        "sealed20_selected": 20,
        "sealed20_same_day_blocked": 45,
        "confirmation_selected": 243,
        "confirmation_hash_not_selected": 631,
    }
    assert dict(category_counts) == expected_category_counts, f"v2 category counts mismatch: {category_counts}"
    assert sum(category_counts.values()) == 1649

    def stats(ids: set[str]) -> dict:
        return {
            "recordings": len(ids),
            "vehicle_days": len({recordings[r]["vehicle_day"] for r in ids}),
            "db_shards": sum(recordings[r]["db_shards"] for r in ids),
            "compressed_member_bytes": sum(recordings[r]["compressed_member_bytes"] for r in ids),
            "uncompressed_db_bytes": sum(recordings[r]["uncompressed_db_bytes"] for r in ids),
        }

    def dist(ids: set[str], field: str) -> list[dict]:
        groups = defaultdict(set)
        for rid in ids:
            groups[recordings[rid][field]].add(rid)
        return [{field: value, **stats(groups[value])} for value in sorted(groups, key=sk)]

    set_stats = {
        "train_pool_v2": stats(train_ids),
        "development_v2_full": stats(development_full_ids),
        "development_v2_matched": stats(development_matched_ids),
        "sealed20": stats(sealed_ids),
        "confirmation_candidate_boundary": stats({rid for day in remaining_confirmation_days for rid in day_to_recordings[day]}),
        "confirmation": stats(confirmation_ids),
    }
    assert set_stats["train_pool_v2"] == {
        "recordings": 564, "vehicle_days": 139, "db_shards": 5315,
        "compressed_member_bytes": 323500295185, "uncompressed_db_bytes": 544535990272,
    }, set_stats["train_pool_v2"]
    assert set_stats["development_v2_full"] == {
        "recordings": 146, "vehicle_days": 40, "db_shards": 1572,
        "compressed_member_bytes": 143168125845, "uncompressed_db_bytes": 240021991424,
    }, set_stats["development_v2_full"]
    assert set_stats["development_v2_matched"] == {
        "recordings": 40, "vehicle_days": 40, "db_shards": 469,
        "compressed_member_bytes": 44981366705, "uncompressed_db_bytes": 75369410560,
    }, set_stats["development_v2_matched"]
    assert set_stats["confirmation_candidate_boundary"] == {
        "recordings": 874, "vehicle_days": 243, "db_shards": 8436,
        "compressed_member_bytes": 718501491066, "uncompressed_db_bytes": 1205379190784,
    }, set_stats["confirmation_candidate_boundary"]
    assert set_stats["confirmation"] == {
        "recordings": 243, "vehicle_days": 243, "db_shards": 2430,
        "compressed_member_bytes": 247347132789, "uncompressed_db_bytes": 414119731200,
    }, set_stats["confirmation"]

    split_fields = [
        "split", "vehicle_day", "vehicle_day_legacy", "recording_id", "archive", "city", "city_status",
        "selection_sha256", "db_shards", "compressed_member_bytes", "uncompressed_db_bytes",
    ]
    def split_rows(ids: set[str], split: str, selection_field: str = "") -> list[dict]:
        rows = []
        for rid in sorted(ids, key=sk):
            src = recordings[rid]
            digest = digest_text(src[selection_field]) if selection_field else ""
            rows.append({
                "split": split, "vehicle_day": src["vehicle_day"], "vehicle_day_legacy": src["vehicle_day_legacy"],
                "recording_id": rid, "archive": src["archive"], "city": src["city"], "city_status": src["city_status"],
                "selection_sha256": digest, "db_shards": src["db_shards"],
                "compressed_member_bytes": src["compressed_member_bytes"], "uncompressed_db_bytes": src["uncompressed_db_bytes"],
            })
        return rows

    split_files = {
        "train_pool_v2": SPLITS / "train_pool_v2_recordings.csv",
        "development_v2_full": SPLITS / "development_v2_full_recordings.csv",
        "development_v2_matched": SPLITS / "development_v2_matched_recordings.csv",
        "sealed20": SPLITS / "sealed20_recordings.csv",
        "confirmation": SPLITS / "confirmation_recordings.csv",
    }
    split_id_sets = {
        "train_pool_v2": train_ids,
        "development_v2_full": development_full_ids,
        "development_v2_matched": development_matched_ids,
        "sealed20": sealed_ids,
        "confirmation": confirmation_ids,
    }
    for name, path in split_files.items():
        selection_field = "vehicle_day" if name == "development_v2_full" else ("recording_id" if name in {"development_v2_matched", "confirmation"} else "")
        write_csv_atomic(path, split_rows(split_id_sets[name], name, selection_field), split_fields)

    allow_ids = train_ids | development_full_ids
    allow_rows = []
    for row in db_rows:
        rid = row["recording_id"]
        if rid not in allow_ids:
            continue
        allow_rows.append({
            "split": "train_pool_v2" if rid in train_ids else "development_v2_full",
            "vehicle_day": row["vehicle_day"], "recording_id": rid, "archive": row["archive"],
            "member_path": row["member_path"], "uncompressed_db_bytes": int(row["file_size"]),
            "compressed_member_bytes": int(row["compress_size"]),
        })
    assert {r["recording_id"] for r in allow_rows} == allow_ids
    assert len(allow_ids) == 710 and len(allow_rows) == 6887
    assert sum(r["uncompressed_db_bytes"] for r in allow_rows) == 784557981696
    assert sum(r["compressed_member_bytes"] for r in allow_rows) == 466668421030
    allow_rows.sort(key=lambda r: (sk(r["split"]), sk(r["vehicle_day"]), sk(r["recording_id"]), sk(r["member_path"])))
    allow_path = SPLITS / "train_development_full_db_extraction_allowlist.csv"
    write_csv_atomic(allow_path, allow_rows, ["split", "vehicle_day", "recording_id", "archive", "member_path", "uncompressed_db_bytes", "compressed_member_bytes"])

    day_rank_rows.sort(key=lambda r: (sk(r["city"]), int(r["rank_within_city"]), sk(r["vehicle_day"])))
    write_csv_atomic(AUDIT / "development_vehicle_day_candidates_and_hash_rank.csv", day_rank_rows, ["city", "city_status", "vehicle_day", "sha256_vehicle_day_utf8", "rank_within_city", "city_quota", "selected_for_development_v2"])
    write_csv_atomic(AUDIT / "largest_remainder_allocation.csv", allocation_rows, ["city", "population_vehicle_days", "quota_exact", "quota_decimal", "floor", "remainder_exact", "remainder_decimal", "remainder_rank", "final_allocation"])
    write_csv_atomic(AUDIT / "v1_v2_confirmation_mapping_check.csv", mapping_rows, ["vehicle_day", "v2_role", "v1_selected_recording_id", "v2_recomputed_recording_id", "same", "v1_recording_sha256", "candidate_recordings"])

    classification_rows = []
    for rid in sorted(recordings, key=sk):
        src = recordings[rid]
        classification_rows.append({
            "recording_id": rid, "vehicle_day": src["vehicle_day"], "archive": src["archive"], "city": src["city"],
            "v1_category": src["category"], "v2_category": category[rid], "reason": reason[rid],
            "in_development_v2_matched": str(rid in development_matched_ids).lower(),
            "db_shards": src["db_shards"], "compressed_member_bytes": src["compressed_member_bytes"],
            "uncompressed_db_bytes": src["uncompressed_db_bytes"],
        })
    write_csv_atomic(AUDIT / "all_recordings_v2_classification.csv", classification_rows, ["recording_id", "vehicle_day", "archive", "city", "v1_category", "v2_category", "reason", "in_development_v2_matched", "db_shards", "compressed_member_bytes", "uncompressed_db_bytes"])

    transition_counts = Counter((recordings[rid]["category"], category[rid]) for rid in recordings)
    transition_rows = [
        {"v1_category": old, "v2_category": new, "recordings": count}
        for (old, new), count in sorted(transition_counts.items(), key=lambda item: (sk(item[0][0]), sk(item[0][1])))
    ]
    write_csv_atomic(AUDIT / "v1_v2_transition_summary.csv", transition_rows, ["v1_category", "v2_category", "recordings"])

    overlap_rows = []
    for left, left_days in logical_days.items():
        for right, right_days in logical_days.items():
            overlap_rows.append({"left": left, "right": right, "vehicle_day_intersection": len(left_days & right_days)})
    write_csv_atomic(AUDIT / "vehicle_day_overlap_matrix.csv", overlap_rows, ["left", "right", "vehicle_day_intersection"])
    write_csv_atomic(AUDIT / "input_inventory.csv", input_rows, ["path", "expected_sha256", "observed_sha256", "status"])
    write_csv_atomic(AUDIT / "v1_manifest_verification.csv", v1_manifest_verified, ["relative_path", "sha256", "status"])

    selector_protocol = """# Selector grouping protocol locked by split_registration_v2

- Final method follows Q2's evaluation-set internal cross-fitting, strengthened to group by vehicle-day.
- Every recording and window from one vehicle-day must remain in the same fold.
- development_v2_full supplies all recordings for development-side selector cross-fitting.
- development_v2_matched is a preselected one-recording-per-day subset used only to compute matched variance/power from those full-cross-fit out-of-fold predictions.
- The final confirmation selector is cross-fitted internally on the 243 confirmation vehicle-days after stage 7b is frozen.
- Strategy-outcome power estimates from 40 development days are approximate and potentially conservative; they cannot alone trigger claim downgrade or repartition. Oracle outcomes are not selector-dependent.
"""
    selector_protocol_path = ROOT / "SELECTOR_GROUPING_PROTOCOL.md"
    write_text_atomic(selector_protocol_path, selector_protocol)

    assertions = {
        "v1_all_covered_artifacts_hash_verified": len(v1_manifest_verified) == len(v1_manifest_lines),
        "largest_remainder_allocation_23_6_4_4_3": allocation == EXPECTED_ALLOCATION,
        "development_40_vehicle_days": len(development_days) == 40,
        "development_matched_40_recordings": len(development_matched_ids) == 40,
        "development_matched_subset_full": development_matched_ids <= development_full_ids,
        "train_564_recordings_139_days": len(train_ids) == 564 and len(train_days) == 139,
        "confirmation_243_recordings_243_days": len(confirmation_ids) == 243 and len(remaining_confirmation_days) == 243,
        "remaining_243_selection_equal_v1_itemwise": len(remaining_mapping_rows) == 243 and all(r["same"] == "true" for r in remaining_mapping_rows),
        "all_283_hash_selections_recomputed_equal_v1": len(mapping_rows) == 283 and all(r["same"] == "true" for r in mapping_rows),
        "sealed20_unchanged": len(sealed_ids) == 20 and category_counts["sealed20_same_day_blocked"] == 45,
        "four_logical_vehicle_day_sets_disjoint_cover_442": sum(len(v) for v in logical_days.values()) == 442 and set().union(*logical_days.values()) == set(day_to_recordings),
        "all_1649_recordings_mutually_classified": sum(category_counts.values()) == 1649,
        "seven_category_counts_exact": dict(category_counts) == expected_category_counts,
        "extraction_allowlist_only_train_and_development_full": {r["recording_id"] for r in allow_rows} == allow_ids,
        "extraction_allowlist_710_recordings_6887_members": len(allow_ids) == 710 and len(allow_rows) == 6887,
        "extraction_allowlist_uncompressed_bytes_784557981696": sum(r["uncompressed_db_bytes"] for r in allow_rows) == 784557981696,
        "selector_grouping_unit_vehicle_day": True,
    }
    assert all(assertions.values())

    distributions = {
        "train_by_city": dist(train_ids, "city"),
        "train_by_archive": dist(train_ids, "archive"),
        "development_full_by_city": dist(development_full_ids, "city"),
        "development_matched_by_city": dist(development_matched_ids, "city"),
        "confirmation_by_city": dist(confirmation_ids, "city"),
    }

    pre_registration = sorted(
        [p for p in ROOT.rglob("*") if p.is_file() and p.name not in {"split_registration_v2.json", "SPLIT_REGISTRATION_V2_REPORT.md", "SHA256SUMS.txt", "FAILED.md"} and not p.name.endswith(".tmp")],
        key=lambda p: sk(p.relative_to(ROOT).as_posix()),
    )
    registration = {
        "version": "split_registration_v2",
        "created_at": now_local().isoformat(),
        "parent_registration": {"path": str(V1), "registration_sha256": EXPECTED[V1 / "split_registration_v1.json"]},
        "precommit_addendum": {"path": str(ADDENDUM), "sha256": EXPECTED[ADDENDUM]},
        "decision": "unconditional v2; no v1 model may be trained",
        "development_day_allocation": {"method": "largest remainder from the 283 v1 confirmation vehicle-days", "allocation": allocation},
        "development_day_selection": "within city: ascending (SHA256(exact UTF-8 canonical vehicle_day), vehicle_day UTF-8 byte order); no salt",
        "recording_selection": "within vehicle-day: ascending (SHA256(exact UTF-8 recording_id), recording_id UTF-8 byte order); no salt",
        "selector_grouping": "vehicle-day grouped cross-fitting; development full trains folds, matched subset measures variance; confirmation internally cross-fitted after stage 7b freeze",
        "set_statistics": set_stats,
        "category_counts": dict(sorted(category_counts.items())),
        "distributions": distributions,
        "assertions": assertions,
        "safety": {"server_accessed": False, "zip_opened": False, "db_opened": False, "sql_executed": False, "timestamps_read": False, "labels_read": False, "extracted": False, "converted": False, "trained": False},
        "artifact_sha256_before_registration": {p.relative_to(ROOT).as_posix(): sha256_file(p) for p in pre_registration},
    }
    registration_path = ROOT / "split_registration_v2.json"
    write_json_atomic(registration_path, registration)

    def fmt(n: int) -> str:
        return f"{n:,}"

    stats_order = ["train_pool_v2", "development_v2_full", "development_v2_matched", "sealed20", "confirmation_candidate_boundary", "confirmation"]
    stats_table = md_table(
        ["集合", "recording", "vehicle-day", "DB分片", "成员压缩字节", "DB未压缩字节"],
        [[name, fmt(set_stats[name]["recordings"]), fmt(set_stats[name]["vehicle_days"]), fmt(set_stats[name]["db_shards"]), fmt(set_stats[name]["compressed_member_bytes"]), fmt(set_stats[name]["uncompressed_db_bytes"])] for name in stats_order],
        {1, 2, 3, 4, 5},
    )
    allocation_table = md_table(
        ["城市层", "总体天数", "原始配额", "下整", "余数", "最终名额"],
        [[r["city"], r["population_vehicle_days"], r["quota_decimal"], r["floor"], r["remainder_decimal"], r["final_allocation"]] for r in allocation_rows],
        {1, 2, 3, 4, 5},
    )
    category_table = md_table(["互斥类别", "recording"], [[k, fmt(v)] for k, v in sorted(category_counts.items())], {1})

    official_paths = [*split_files.values(), allow_path, selector_protocol_path, registration_path]
    official_hashes = {p.name: sha256_file(p) for p in official_paths}
    hash_table = md_table(["正式文件", "SHA256"], [[name, digest] for name, digest in sorted(official_hashes.items())])

    report = f"""# nuPlan split_registration_v2 登记报告

生成时间：{now_local().isoformat()}

## 结论

- v2登记成功；全部输入哈希、机械选择、互斥分类和映射断言通过。
- v2无条件采用，不产生v1模型。
- 训练池为139个vehicle-day下全部564个recording；新开发集从原确认侧按城市分层和SHA256(vehicle_day)机械选择40个完整vehicle-day；确认集保留243天。
- 未连接服务器、未解压、未打开DB、未转换、未训练。

## 最大余数名额

{allocation_table}

最终名额：las_vegas 23、singapore 6、未认证4、boston 4、pittsburgh 3。

## 集合规模

{stats_table}

## 1,649个recording互斥分类

{category_table}

## v1到v2确认映射门禁

- 原v1确认侧283个vehicle-day均重新计算了 `SHA256(recording_id)` 选择，和v1逐项一致。
- 移出40个开发日后，剩余243个确认vehicle-day的选中recording与v1逐项一致；差异数为0。
- 逐项证据见 `audit/v1_v2_confirmation_mapping_check.csv`。

## 开发full/matched与交叉拟合边界

- `development_v2_full` 包含入选40个vehicle-day下的全部recording，用于调参、流程和开发侧选择器交叉拟合。
- `development_v2_matched` 每天只含预先哈希选中的1个recording，是full的子集；方差和检验力只从这些recording对应的full口径out-of-fold结果计算。
- 选择器统一按vehicle-day分组：同一天的全部recording和窗口必须位于同一折。
- 策略类结局的开发侧检验力是近似且可能偏保守，不能单独触发降级或改切分；oracle类结局不依赖选择器。

## 后续解压白名单规模

- 白名单严格等于 `train_pool_v2 ∪ development_v2_full`，不能复用或追加v1白名单。
- 共710个recording、179个vehicle-day、6,887个DB成员。
- 未压缩字节为784,557,981,696，压缩成员字节为466,668,421,030。
- matched只是full子集，不重复列入；sealed、confirmation及确认同日未选recording均不在白名单。
- 该规模显著高于此前按v1估计的约417 GB；真正解压前必须重新核查共享盘空间。

## 正式文件SHA256

{hash_table}

## 停止点

v2登记到此停止。尚未解压、读取DB、转换、执行7a或训练。下一步只有在用户另行授权后，才可按 `train_development_full_db_extraction_allowlist.csv` 选择性解压训练集与full开发集。
"""
    report_path = ROOT / "SPLIT_REGISTRATION_V2_REPORT.md"
    write_text_atomic(report_path, report)

    final_files = sorted(
        [p for p in ROOT.rglob("*") if p.is_file() and p.name not in {"SHA256SUMS.txt", "FAILED.md"} and not p.name.endswith(".tmp")],
        key=lambda p: sk(p.relative_to(ROOT).as_posix()),
    )
    sums = "".join(f"{sha256_file(p)}  {p.relative_to(ROOT).as_posix()}\n" for p in final_files)
    write_text_atomic(ROOT / "SHA256SUMS.txt", sums, encoding="ascii")

    print(json.dumps({
        "status": "success",
        "elapsed_seconds": (now_local() - started).total_seconds(),
        "allocation": allocation,
        "set_statistics": set_stats,
        "category_counts": dict(sorted(category_counts.items())),
        "mapping_mismatches": sum(r["same"] != "true" for r in remaining_mapping_rows),
        "official_hashes": official_hashes,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        ROOT.mkdir(parents=True, exist_ok=True)
        write_text_atomic(ROOT / "FAILED.md", f"# split_registration_v2 FAILED\n\n{now_local().isoformat()}\n\n`{type(exc).__name__}: {exc}`\n")
        raise
