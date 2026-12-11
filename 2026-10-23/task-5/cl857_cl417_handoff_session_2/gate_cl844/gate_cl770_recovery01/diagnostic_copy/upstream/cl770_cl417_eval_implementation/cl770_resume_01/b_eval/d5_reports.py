"""D5 sensitivity and control rows using only scope supplied by a bound caller."""
import numpy as np

import d5


def signed_subset(tables, days):
    return tuple({key: value for key, value in table.items() if key in days} for table in tables)


def point(tables, coefficients):
    selected = [(table, coefficient) for table, coefficient in zip(tables, coefficients) if coefficient]
    if any(not table for table, _ in selected):
        return None
    return float(sum(coefficient * np.mean([table[key] for key in sorted(table, key=lambda k: k.encode("utf-8"))],
                                          dtype=np.float64) for table, coefficient in selected))


def omit_one(tables, roster, identity_fields):
    """Recompute from main support each time, applying shared dates to both blocks."""
    result = {}
    for field in ("vehicle", "date"):
        output = []
        target = {day for day, block in roster.items() if block in {"X", "Y"}}
        for value in sorted({identity_fields[day][field] for day in target}):
            keep = {day for day in roster if identity_fields[day][field] != value}
            retained = signed_subset(tables, keep)
            output.append({"omitted": value, "effective_days": [len(table) for table in retained],
                           "points": {name: point(retained, d5.CONTRASTS[name]) for name in ("e_X", "e_Y", "e")}})
        result[field] = output
    return result


def study_rows(tables, roster, known_city_days, identity_fields):
    known = signed_subset(tables, known_city_days)
    unknown_y = set(tables[1]) - known_city_days
    return {
        "main": {name: d5.band(tables, weights) for name, weights in d5.CONTRASTS.items()},
        "known_city": {name: d5.band(known, d5.CONTRASTS[name]) for name in ("e_X", "e_Y", "e", "delta", "c")},
        "unverified_y": {"point": point(signed_subset(tables, unknown_y), d5.CONTRASTS["e_Y"]),
                         "valid_days": len(unknown_y)},
        "omit_one": omit_one(tables, roster, identity_fields),
    }


def restrict_common(systems, metric):
    windows = set.intersection(*(set(rows) for rows in systems))
    valid = {window for window in windows if all(rows[window][metric] is not None for rows in systems)}
    return tuple({window: rows[window] for window in valid} for rows in systems)


def placebo_rows(systems, roster, metric):
    """The three expected systems are in 20261006/07/08 order."""
    if len(systems) != 3:
        raise ValueError("placebo requires three ordered systems")
    systems = restrict_common(tuple(systems), metric)
    levels, pairs = [], []
    for rows in systems:
        zero = {wid: dict(row, **{metric: 0.0}) for wid, row in rows.items()}
        tables, counts = d5.daily_tables(rows, zero, roster, metric)
        levels.append({"a": d5.band(tables, d5.CONTRASTS["e"]), "coverage": counts})
    for i, j in ((0, 1), (0, 2), (1, 2)):
        tables, counts = d5.daily_tables(systems[i], systems[j], roster, metric)
        pairs.append({"indices": (i, j), "coverage": counts,
                      "contrasts": {k: d5.band(tables, d5.CONTRASTS[k]) for k in ("e", "delta", "c")}})
    return {"levels": levels, "pairs": pairs}


def appended_rows(systems, roster, metric):
    if len(systems) != 4:
        raise ValueError("appended comparison requires four ordered arms")
    before_x, before_y, next_x, next_y = restrict_common(tuple(systems), metric)
    first, counts = d5.daily_tables(before_x, before_y, roster, metric)
    second, second_counts = d5.daily_tables(next_x, next_y, roster, metric)
    if counts != second_counts or any(a.keys() != b.keys() for a, b in zip(first, second)):
        raise ValueError("four-model common support mismatch")
    pooled = tuple({key: (values[key] + following[key]) / 2 for key in values}
                   for values, following in zip(first, second))
    coeff = d5.CONTRASTS["e"]
    first_point, second_point = point(first, coeff), point(second, coeff)
    return {
        "first_on_common": d5.band(first, coeff), "second_on_common": d5.band(second, coeff),
        "difference_point": first_point - second_point if None not in (first_point, second_point) else None,
        "pooled": {k: d5.band(pooled, w) for k, w in d5.CONTRASTS.items()}, "coverage": counts,
    }
