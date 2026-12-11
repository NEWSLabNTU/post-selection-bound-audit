"""Support metadata for the registered descriptive report rows."""

import copy

from .common import require


BLOCKS = ("X", "Y", "other")
OFFICIAL_SYSTEMS = (20261006, 20261007, 20261008)


def shared_ids(systems, metric):
    candidates = set.intersection(*(set(rows) for rows in systems))
    return {wid for wid in candidates if all(rows[wid][metric] is not None for rows in systems)}


def recording(row):
    return row.get("recording", row.get("recording_id"))


def support_coverage(authority, roster, identity_fields, family_ids, effective_ids, family_days):
    """Count the same metric-valid windows used by the registered arithmetic."""
    family_ids, effective_ids = set(family_ids), set(effective_ids)
    require(effective_ids <= family_ids, "report support outside its registered family")
    output = {}
    for block in BLOCKS:
        assigned = {wid for wid in family_ids if roster[authority[wid]["vehicle_day"]] == block}
        effective = assigned & effective_ids
        assigned_days = {day for day in family_days if roster[day] == block}
        days = {authority[wid]["vehicle_day"] for wid in effective}
        assigned_recordings = {recording(authority[wid]) for wid in assigned}
        recordings = {recording(authority[wid]) for wid in effective}
        vehicles = {identity_fields[day]["vehicle"] for day in days}
        output[block] = {
            "windows": len(effective),
            "recordings": len(recordings),
            "valid_days": len(days),
            "assigned_days": len(assigned_days),
            "assigned_windows": len(assigned),
            "assigned_recordings": len(assigned_recordings),
            "valid_vehicles": len(vehicles),
            "missing_windows": len(assigned - effective),
            "missing_recordings": len(assigned_recordings - recordings),
            "missing_days": len(assigned_days - days),
            "missing_day_ids": sorted(assigned_days - days, key=lambda day: day.encode("utf-8")),
            "reason": "incomplete_metric_support" if assigned - effective or assigned_days - days else None,
        }
    return output


def required_blocks(coefficients):
    return [block for block, coefficient in zip(BLOCKS, coefficients) if coefficient]


def missing_point_reason(coverage, coefficients):
    return "empty_support" if any(not coverage[block]["valid_days"] for block in required_blocks(coefficients)) else None


def band_with_support(interval, coverage, coefficients):
    """Preserve the original band values and reason while adding its support."""
    row = copy.deepcopy(interval)
    row["coverage"] = copy.deepcopy(coverage)
    row["required_blocks"] = required_blocks(coefficients)
    row["point_reason"] = missing_point_reason(coverage, coefficients) if row["point"] is None else None
    row["direction_qualified"] = False
    return row


def point_support(points, coverage, contrasts):
    return {
        "coverage": copy.deepcopy(coverage),
        "point_reasons": {name: missing_point_reason(coverage, contrasts[name]) if point is None else None
                          for name, point in points.items()},
        "direction_qualified": False,
    }


def annotate_support(view, authority, roster, identity_fields, d5):
    """Add missingness to original/common/pooled rows without recomputing values."""
    result = copy.deepcopy(view)
    ids = set(view["window_ids"])
    family = set(authority)
    coverage = support_coverage(authority, roster, identity_fields, family, ids, set(roster))
    result["coverage"] = coverage
    result["bands"] = {name: band_with_support(interval, coverage, d5.CONTRASTS[name])
                       for name, interval in view["bands"].items()}
    jackknife = result["jackknife"]
    for omission in jackknife["omissions"]:
        vehicle = omission["omitted_vehicle"]
        days = {day for day in roster if identity_fields[day]["vehicle"] != vehicle}
        remaining_family = {wid for wid in family if authority[wid]["vehicle_day"] in days}
        retained = ids & remaining_family
        omission["coverage"] = support_coverage(authority, roster, identity_fields, remaining_family, retained, days)
        omission["point_reason"] = (
            missing_point_reason(omission["coverage"], d5.CONTRASTS["e"]) if omission["point"] is None else None
        )
    return result


def annotate_sensitivity(sensitivity, first_x, first_y, authority, roster, identity_fields, metric, known_city_days, d5):
    result = copy.deepcopy(sensitivity)
    family = set(authority)
    effective = shared_ids((first_x, first_y), metric)
    coverage = support_coverage(authority, roster, identity_fields, family, effective, set(roster))
    result["coverage"] = coverage
    result["main"] = {name: band_with_support(interval, coverage, d5.CONTRASTS[name])
                      for name, interval in sensitivity["main"].items()}
    known_family = {wid for wid in family if authority[wid]["vehicle_day"] in known_city_days}
    known_coverage = support_coverage(authority, roster, identity_fields, known_family, effective & known_family,
                                      set(known_city_days))
    result["known_city"] = {name: band_with_support(interval, known_coverage, d5.CONTRASTS[name])
                            for name, interval in sensitivity["known_city"].items()}
    result["known_city_coverage"] = known_coverage
    unverified_days = {day for day in roster if roster[day] == "Y" and day not in known_city_days}
    unverified_family = {wid for wid in family if authority[wid]["vehicle_day"] in unverified_days}
    unverified_coverage = support_coverage(authority, roster, identity_fields, unverified_family,
                                          effective & unverified_family, unverified_days)
    result["unverified_y"].update(
        coverage=unverified_coverage,
        required_blocks=["Y"],
        point_reason=missing_point_reason(unverified_coverage, d5.CONTRASTS["e_Y"])
        if result["unverified_y"]["point"] is None else None,
        direction_qualified=False,
    )
    result["known_other"] = band_with_support(sensitivity["known_other"], known_coverage, d5.CONTRASTS["c"])
    for field, omissions in result["omit_one"].items():
        for omission in omissions:
            days = {day for day in roster if identity_fields[day][field] != omission["omitted"]}
            kept = {wid for wid in family if authority[wid]["vehicle_day"] in days}
            remaining = support_coverage(authority, roster, identity_fields, kept, effective & kept, days)
            omission.update(point_support(omission["points"], remaining, d5.CONTRASTS))
    return result


def annotated_placebo(values, systems, authority, roster, identity_fields, metric, d5):
    result = copy.deepcopy(values)
    effective = shared_ids(systems, metric)
    coverage = support_coverage(authority, roster, identity_fields, set(authority), effective, set(roster))
    result["coverage"] = coverage
    for index, level in enumerate(result["levels"]):
        level["system"] = OFFICIAL_SYSTEMS[index]
        level["coverage"] = copy.deepcopy(coverage)
        level["a"] = band_with_support(level["a"], coverage, d5.CONTRASTS["e"])
        level["direction_qualified"] = False
    for pair in result["pairs"]:
        pair["systems"] = [OFFICIAL_SYSTEMS[index] for index in pair["indices"]]
        pair["coverage"] = copy.deepcopy(coverage)
        pair["contrasts"] = {name: band_with_support(interval, coverage, d5.CONTRASTS[name])
                             for name, interval in pair["contrasts"].items()}
        pair["direction_qualified"] = False
    return result


def common_pair_difference(summaries, authority, roster, identity_fields, d5, second_state):
    first, second = summaries.get("first_common"), summaries.get("second_common")
    if first is None or second is None:
        empty = support_coverage(authority, roster, identity_fields, set(authority), set(), set(roster))
        return dict(point=None, reason="second_pair_support_missing", second_state=second_state,
                    coverage=empty, required_blocks=["X", "Y"], direction_qualified=False)
    first_point, second_point = first["bands"]["e"]["point"], second["bands"]["e"]["point"]
    coverage = support_coverage(authority, roster, identity_fields, set(authority), set(first["window_ids"]), set(roster))
    point = first_point - second_point if first_point is not None and second_point is not None else None
    return dict(point=point, reason=missing_point_reason(coverage, d5.CONTRASTS["e"]) if point is None else None,
                coverage=coverage, required_blocks=["X", "Y"], direction_qualified=False)
