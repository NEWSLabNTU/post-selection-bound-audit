"""Complete registered descriptive rows, retaining support and availability reasons."""

from .common import require
from .reporting_helpers import (annotate_sensitivity, annotate_support, annotated_placebo, common_pair_difference,
                                point_support, shared_ids, support_coverage)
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
        tables, _ = d5.daily_tables(first_x, first_y, roster, metric)
        sensitivity = reports_module.study_rows(tables, roster, known_city_days, identity_fields)
        known = reports_module.signed_subset(tables, known_city_days)
        sensitivity["known_other"] = d5.band(known, d5.CONTRASTS["c"])
        sensitivity = annotate_sensitivity(sensitivity, first_x, first_y, authority, roster, identity_fields,
                                          metric, known_city_days, d5)
        exclusions = {}
        for level, hits in exclusion_hits.items():
            kept = set(authority) - set(hits)
            left = subset(first_x, kept)
            right = subset(first_y, kept)
            removed_tables, _ = d5.daily_tables(left, right, roster, metric)
            points = {key: reports_module.point(removed_tables, d5.CONTRASTS[key])
                      for key in ("e", "e_X", "e_Y", "c")}
            effective = shared_ids((left, right), metric)
            counts = support_coverage(authority, roster, identity_fields, kept, effective, set(roster))
            exclusions[level] = {"points": points, "excluded_windows": len(set(hits)),
                                 **point_support(points, counts, d5.CONTRASTS)}
        base_interval = summaries["J"]["first_original"]["bands"]["e"]
        combined = summaries[metric].get("pooled")
        statement = terminal_statement(base_interval, appended, second_state,
                                       metric_interval=combined["bands"]["e"] if combined else None,
                                       first_common_point=summaries[metric].get("first_common", {}).get("bands", {}).get("e", {}).get("point"),
                                       second_common_point=summaries[metric].get("second_common", {}).get("bands", {}).get("e", {}).get("point"),
                                       metric=metric, unavailable_reason=unavailable_reason)
        supports = {name: annotate_support(view, authority, roster, identity_fields, d5)
                    for name, view in summaries[metric].items()}
        difference = common_pair_difference(summaries[metric], authority, roster, identity_fields, d5, second_state)
        result["metrics"][metric] = {
            "supports": supports,
            "difference_point": difference["point"],
            "common_pair_difference": difference,
            "main_statement": statement,
            "sensitivity": describe(sensitivity),
            "exclusion": describe(exclusions),
            "placebo": describe(annotated_placebo(reports_module.placebo_rows(tuple(official_systems), roster, metric),
                                                 official_systems, authority, roster, identity_fields, metric, d5)),
        }
    return result
