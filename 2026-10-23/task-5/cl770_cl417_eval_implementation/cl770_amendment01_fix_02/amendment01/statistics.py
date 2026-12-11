"""M2 descriptive vehicle jackknife and validated four-model D5 support."""

from collections.abc import Mapping
import math

import numpy as np


METRICS = ("J", "H", "Hdel")
BLOCKS = ("X", "Y", "other")
DESCRIPTIVE_SE = "固定拟合的、删一车号的描述性 SE，完整主域 X 5 车、Y 2 车"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def finite_value(raw, label):
    value = float(raw)
    require(math.isfinite(value), "nonfinite " + label)
    return value


def window_identity(row):
    recording = row.get("recording", row.get("recording_id"))
    require(isinstance(recording, str) and bool(recording), "missing recording identity")
    day = row.get("vehicle_day")
    require(isinstance(day, str) and bool(day), "missing vehicle-day identity")
    return recording, day


def validate_systems(systems, authority, roster, identity_fields):
    """Compare every provided row with the same frozen window identity."""
    require(len(systems) in (2, 4), "expected one or two ordered model pairs")
    require(isinstance(authority, Mapping) and bool(authority), "empty authoritative window metadata")
    require(set(roster.values()) <= set(BLOCKS), "unknown roster block")
    recording_days = {}
    for wid, frozen in authority.items():
        require(isinstance(wid, str) and bool(wid), "invalid authoritative window key")
        recording, day = window_identity(frozen)
        require(day in roster, "authoritative day outside roster")
        if "block" in frozen:
            require(frozen["block"] == roster[day], "authoritative block differs from roster")
        require(recording_days.setdefault(recording, day) == day, "authoritative recording mapped to multiple days")
    for day in roster:
        identity = identity_fields.get(day)
        require(isinstance(identity, Mapping), "missing vehicle/date identity")
        require(all(isinstance(identity.get(field), str) and identity[field] for field in ("vehicle", "date")),
                "invalid vehicle/date identity")
    for index, rows in enumerate(systems):
        require(isinstance(rows, Mapping), "system rows must be a mapping")
        require(set(rows) <= set(authority), "window outside frozen authority")
        for wid, row in rows.items():
            require(window_identity(row) == window_identity(authority[wid]),
                    f"system {index} window identity differs from authority")
            for metric in METRICS:
                require(metric in row, "missing per-window metric")
                if row[metric] is not None:
                    finite_value(row[metric], metric)
    return True


def validate_tables(tables, roster, identity_fields):
    require(len(tables) == 3, "expected X, Y and other day tables")
    observed = set()
    for block, table in zip(BLOCKS, tables):
        require(isinstance(table, Mapping), "day table must be a mapping")
        require(not (observed & set(table)), "day appears in multiple blocks")
        observed.update(table)
        for day, raw in table.items():
            require(day in roster and roster[day] == block, "day table block differs from frozen roster")
            identity = identity_fields.get(day)
            require(isinstance(identity, Mapping) and
                    all(isinstance(identity.get(field), str) and identity[field] for field in ("vehicle", "date")),
                    "missing effective vehicle/date identity")
            finite_value(raw, "day value")


def equal_block_point(tables):
    """Return the original equal-block e point whenever both blocks exist."""
    if not tables[0] or not tables[1]:
        return None
    values = [
        np.asarray([table[day] for day in sorted(table, key=lambda key: key.encode("utf-8"))], dtype=np.float64)
        for table in tables[:2]
    ]
    result = np.float64(0.5) * np.mean(values[0], dtype=np.float64)
    result += np.float64(0.5) * np.mean(values[1], dtype=np.float64)
    require(np.isfinite(result), "nonfinite equal-block point")
    return float(result)


def vehicle_jackknife(tables, roster, identity_fields):
    """Describe deleting each actually contributing vehicle from one support."""
    validate_tables(tables, roster, identity_fields)
    effective_days = set(tables[0]) | set(tables[1])
    vehicles = sorted({identity_fields[day]["vehicle"] for day in effective_days},
                      key=lambda value: value.encode("utf-8"))
    n = len(vehicles)
    omissions = []
    for vehicle in vehicles:
        retained = tuple({
            day: value for day, value in table.items() if identity_fields[day]["vehicle"] != vehicle
        } for table in tables)
        omissions.append({
            "omitted_vehicle": vehicle,
            "effective_days": [len(table) for table in retained],
            "point": equal_block_point(retained),
        })
    output = dict(
        se_mm=None,
        usable=False,
        reason=None,
        n=n,
        point=equal_block_point(tables),
        omission_mean_mm=None,
        omissions=omissions,
        description=DESCRIPTIVE_SE,
    )
    if not tables[0] or not tables[1]:
        return dict(output, reason="empty_original_block")
    if n < 2:
        return dict(output, reason="fewer_than_two_effective_vehicles")
    if any(row["point"] is None for row in omissions):
        return dict(output, reason="empty_block_after_omission")
    points = np.asarray([row["point"] for row in omissions], dtype=np.float64)
    average = np.mean(points, dtype=np.float64)
    squared = np.sum((points - average) ** 2, dtype=np.float64)
    variance = np.float64(n - 1) / np.float64(n) * squared
    require(np.isfinite(average) and np.isfinite(variance) and variance >= 0, "nonfinite vehicle jackknife")
    return dict(output, se_mm=float(np.sqrt(variance)), usable=True, omission_mean_mm=float(average))


def describe_support(tables, counts, window_ids, roster, identity_fields, d5_module):
    validate_tables(tables, roster, identity_fields)
    return {
        "tables": tuple(dict(table) for table in tables),
        "coverage": counts,
        "window_ids": list(window_ids),
        "bands": {name: d5_module.band(tables, coefficients)
                  for name, coefficients in d5_module.CONTRASTS.items()},
        "jackknife": vehicle_jackknife(tables, roster, identity_fields),
        "direction_qualified": False,
    }


def valid_shared_ids(systems, metric):
    shared = set.intersection(*(set(rows) for rows in systems))
    return sorted((wid for wid in shared if all(rows[wid][metric] is not None for rows in systems)),
                  key=lambda wid: wid.encode("utf-8"))


def pair_support(left, right, ids, roster, metric, identity_fields, d5_module):
    left = {wid: left[wid] for wid in ids}
    right = {wid: right[wid] for wid in ids}
    tables, counts = d5_module.daily_tables(left, right, roster, metric)
    return describe_support(tables, counts, ids, roster, identity_fields, d5_module)


def support_statistics(systems, authority, roster, identity_fields, d5_module):
    """Report first-original and, with four arms, three common-support views."""
    validate_systems(systems, authority, roster, identity_fields)
    result = {}
    for metric in METRICS:
        first_ids = valid_shared_ids(systems[:2], metric)
        entry = {
            "first_original": pair_support(*systems[:2], first_ids, roster, metric, identity_fields, d5_module),
        }
        if len(systems) == 4:
            ids = valid_shared_ids(systems, metric)
            first = pair_support(*systems[:2], ids, roster, metric, identity_fields, d5_module)
            second = pair_support(*systems[2:], ids, roster, metric, identity_fields, d5_module)
            require(first["coverage"] == second["coverage"] and
                    all(a.keys() == b.keys() for a, b in zip(first["tables"], second["tables"])),
                    "four-model common support differs")
            pooled = tuple({
                day: float((np.float64(value) + np.float64(second["tables"][i][day])) / np.float64(2))
                for day, value in table.items()
            } for i, table in enumerate(first["tables"]))
            entry.update(
                first_common=first,
                second_common=second,
                pooled=describe_support(pooled, first["coverage"], ids, roster, identity_fields, d5_module),
            )
        result[metric] = entry
    return result
