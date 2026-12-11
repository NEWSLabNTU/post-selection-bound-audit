"""Complete registered descriptive rows, retaining support and availability reasons."""

import copy

from .common import require
from .statistics import support_statistics, validate_systems
from .terminal import terminal_statement


LIMITATIONS = {
    "band": "Nominal daily studentized bands; coverage has not been established.",
    "selection": "Triggering and correlated outcomes may be affected by selection.",
    "clustering": "The nominal daily bands do not correct vehicle clustering or training variation.",
    "interpretation": "Fixed joint-deletion fits on the registered support; the contrast alone does not identify an exposure mechanism.",
}


def describe(row):
    return {"values": row, "direction_qualified": False}


def subset(rows, keep):
    return {wid: value for wid, value in rows.items() if wid in keep}


def report(systems, authority, roster, identity_fields, d5, reports_module, *, known_city_days,
           exclusion_hits, official_systems, appended, second_state, unavailable_reason=None):
    validate_systems(systems, authority, roster, identity_fields)
    require(len(official_systems) == 3 and set(exclusion_hits) == {"tight", "wide"},
            "registered placebo or two exclusion masks missing")
    require(all(set(mask) <= set(authority) for mask in exclusion_hits.values()), "exclusion mask outside frozen windows")
    require(set(exclusion_hits["tight"]) <= set(exclusion_hits["wide"]), "tight hits are not a wide-hit subset")
    require(set(known_city_days) <= set(roster), "known-city identity differs")
    validate_systems(official_systems[:2], authority, roster, identity_fields)
    validate_systems(official_systems[1:], authority, roster, identity_fields)
    summaries = support_statistics(systems, authority, roster, identity_fields, d5)
    result = {"metrics": {}, "limitations": LIMITATIONS, "third_layer": "skipped_optional_layer_not_enabled"}
    first_x, first_y = systems[:2]
    for metric in ("J", "H", "Hdel"):
        first = summaries[metric]["first_original"]
        tables, coverage = d5.daily_tables(first_x, first_y, roster, metric)
        sensitivity = reports_module.study_rows(tables, roster, known_city_days, identity_fields)
        known = reports_module.signed_subset(tables, known_city_days)
        sensitivity["known_other"] = d5.band(known, d5.CONTRASTS["c"])
        exclusions = {}
        for level, hits in exclusion_hits.items():
            left = subset(first_x, set(first_x) - set(hits))
            right = subset(first_y, set(first_y) - set(hits))
            removed_tables, counts = d5.daily_tables(left, right, roster, metric)
            exclusions[level] = {"points": {key: reports_module.point(removed_tables, d5.CONTRASTS[key])
                                           for key in ("e", "e_X", "e_Y", "c")},
                                 "coverage": counts}
        base_interval = summaries["J"]["first_original"]["bands"]["e"]
        combined = summaries[metric].get("pooled")
        statement = terminal_statement(base_interval, appended, second_state,
                                       metric_interval=combined["bands"]["e"] if combined else None,
                                       first_common_point=summaries[metric].get("first_common", {}).get("bands", {}).get("e", {}).get("point"),
                                       second_common_point=summaries[metric].get("second_common", {}).get("bands", {}).get("e", {}).get("point"),
                                       metric=metric, unavailable_reason=unavailable_reason)
        result["metrics"][metric] = {
            "supports": copy.deepcopy(summaries[metric]),
            "main_statement": statement,
            "sensitivity": describe(sensitivity),
            "exclusion": describe(exclusions),
            "placebo": describe(reports_module.placebo_rows(tuple(official_systems), roster, metric)),
        }
    return result
