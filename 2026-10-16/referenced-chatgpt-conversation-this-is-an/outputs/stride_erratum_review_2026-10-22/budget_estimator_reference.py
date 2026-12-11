"""Integer/rational reference for the pre-registered cache budget rules.

The module contains no DB, server, model, filesystem, or GPU access. Production
adapters must supply frozen manifests and measured byte/count records.
"""

from fractions import Fraction
import re


class BudgetInputError(ValueError):
    pass


SHA256_RE = re.compile(r"^[0-9a-f]{64}$")


def validate_pilot_layer_coverage(full_layers, pilot_layers):
    """Fail before conversion if the frozen pilot omits a full-data layer."""
    full = set(full_layers)
    pilot = set(pilot_layers)
    missing = full - pilot
    extra = pilot - full
    if missing:
        raise BudgetInputError(f"pilot layer coverage missing: {sorted(missing)}")
    if extra:
        raise BudgetInputError(f"pilot has unexpected layers: {sorted(extra)}")
    return "COVERAGE_OK"


def validate_shard_bound(*, bound_bytes, bound_kind, evidence_sha256):
    """Accept only a proved schema bound or a pre-allocation hard writer cap."""
    if int(bound_bytes) <= 0:
        raise BudgetInputError("shard bound must be positive")
    if bound_kind not in {"SCHEMA_PROOF", "WRITER_HARD_LIMIT"}:
        raise BudgetInputError("shard bound is neither proved nor enforced")
    if not SHA256_RE.fullmatch(str(evidence_sha256).lower()):
        raise BudgetInputError("invalid shard-bound evidence SHA256")
    return int(bound_bytes)


def ceil_fraction(value: Fraction) -> int:
    return -(-value.numerator // value.denominator)


def max_rate(rows, byte_key, unit_key):
    rates = []
    for row in rows:
        b = int(row[byte_key])
        u = int(row[unit_key])
        if b < 0 or u <= 0:
            raise BudgetInputError("bytes must be nonnegative and units positive")
        rates.append(Fraction(b, u))
    if not rates:
        raise BudgetInputError("no measurable pilot rows")
    return max(rates)


def scenarionet_estimate(full_raw_bytes_by_layer, pilot_rows_by_layer, *, audit_status):
    if audit_status != "SINGLE_UNIT_APPROVED":
        raise BudgetInputError("ScenarioNet single-unit model lacks audit approval")
    rates = {}
    contributions = {}
    for layer, raw_bytes in full_raw_bytes_by_layer.items():
        raw_bytes = int(raw_bytes)
        if raw_bytes < 0:
            raise BudgetInputError("negative full raw bytes")
        if layer not in pilot_rows_by_layer:
            raise BudgetInputError(f"missing ScenarioNet pilot layer: {layer}")
        rates[layer] = max_rate(
            pilot_rows_by_layer[layer], "scenario_bytes", "raw_db_bytes"
        )
        contributions[layer] = ceil_fraction(rates[layer] * raw_bytes)
    extra = set(pilot_rows_by_layer) - set(full_raw_bytes_by_layer)
    if extra:
        raise BudgetInputError(f"unexpected ScenarioNet pilot layers: {sorted(extra)}")
    return {"rates": rates, "contributions": contributions, "total": sum(contributions.values())}


def h5_rates(required_layers, pilot_rows_by_layer, *, audit_status):
    """Single-component H5 estimator, allowed only after cost-model audit.

    Rates are never borrowed across (split, city) layers. A required layer with
    positive full charge but no measurable pilot artifact is unestimable.
    """
    if audit_status != "SINGLE_UNIT_APPROVED":
        raise BudgetInputError("H5 single-unit model lacks audit approval")
    required_layers = tuple(required_layers)
    extra = set(pilot_rows_by_layer) - set(required_layers)
    if extra:
        raise BudgetInputError(f"unexpected H5 pilot layers: {sorted(extra)}")
    rates = {}
    for layer in required_layers:
        rows = pilot_rows_by_layer.get(layer, [])
        usable = [r for r in rows if int(r.get("charged_units", 0)) > 0]
        if not usable:
            raise BudgetInputError(f"unestimable H5 pilot layer: {layer}")
        rates[layer] = max_rate(usable, "bytes", "charged_units")
    return rates


def h5_estimate(full_units_by_layer, rates):
    if set(full_units_by_layer) != set(rates):
        raise BudgetInputError("full-unit and rate layers differ")
    contributions = {}
    for layer, units in full_units_by_layer.items():
        units = int(units)
        if units < 0:
            raise BudgetInputError("negative full charged units")
        contributions[layer] = ceil_fraction(rates[layer] * units)
    return {"contributions": contributions, "total": sum(contributions.values())}


def component_stress_estimate(full_charges_by_layer, pilot_rows_by_layer):
    """Observed-max multi-component estimate with strict same-layer coverage.

    Each pilot row has two mappings: ``charges`` and ``bytes_by_component``.
    Bytes must have been attributable under a frozen pre-pilot cost-structure
    audit. Every positive full charge needs a positive pilot charge in the same
    layer and component. This function deliberately has no cross-layer fallback.
    """
    if set(full_charges_by_layer) != set(pilot_rows_by_layer):
        raise BudgetInputError("full-charge and pilot layers differ")
    rates = {}
    contributions = {}
    for layer, full_charges in full_charges_by_layer.items():
        if not isinstance(full_charges, dict) or not full_charges:
            raise BudgetInputError(f"missing component charges for layer: {layer}")
        rows = pilot_rows_by_layer[layer]
        rates[layer] = {}
        contributions[layer] = {}
        for row in rows:
            if "published_bytes" not in row:
                raise BudgetInputError(f"missing published_bytes for layer: {layer}")
            attributed = sum(int(v) for v in row.get("bytes_by_component", {}).values())
            if attributed != int(row["published_bytes"]):
                raise BudgetInputError(f"component bytes do not reconcile for layer: {layer}")
            for component, byte_count in row.get("bytes_by_component", {}).items():
                if int(byte_count) < 0:
                    raise BudgetInputError("negative component bytes")
                if int(byte_count) > 0 and int(row.get("charges", {}).get(component, 0)) <= 0:
                    raise BudgetInputError(
                        f"positive bytes without positive charge: {layer}/{component}"
                    )
        for component, full_charge in full_charges.items():
            full_charge = int(full_charge)
            if full_charge < 0:
                raise BudgetInputError("negative full component charge")
            if full_charge == 0:
                rates[layer][component] = Fraction(0, 1)
                contributions[layer][component] = 0
                continue
            component_rates = []
            for row in rows:
                charges = row.get("charges", {})
                bytes_by_component = row.get("bytes_by_component", {})
                charge = int(charges.get(component, 0))
                if charge <= 0:
                    continue
                if component not in bytes_by_component:
                    raise BudgetInputError(
                        f"unattributed pilot bytes for {layer}/{component}"
                    )
                byte_count = int(bytes_by_component[component])
                if byte_count < 0:
                    raise BudgetInputError("negative component bytes")
                component_rates.append(Fraction(byte_count, charge))
            if not component_rates:
                raise BudgetInputError(
                    f"unestimable pilot component: {layer}/{component}"
                )
            rates[layer][component] = max(component_rates)
            contributions[layer][component] = ceil_fraction(
                rates[layer][component] * full_charge
            )
        declared = set(full_charges)
        for row in rows:
            if set(row.get("charges", {})) - declared:
                raise BudgetInputError(f"unexpected pilot charge component: {layer}")
            if set(row.get("bytes_by_component", {})) - declared:
                raise BudgetInputError(f"unexpected pilot byte component: {layer}")
    total = sum(sum(parts.values()) for parts in contributions.values())
    return {"rates": rates, "contributions": contributions, "total": total}


def select_stride(candidates, model_estimates, limits):
    if set(model_estimates) != set(limits):
        raise BudgetInputError("model estimate and limit keys differ")
    candidates = tuple(sorted(set(int(s) for s in candidates)))
    if not candidates:
        raise BudgetInputError("no stride candidates")
    for model, estimates in model_estimates.items():
        if set(int(s) for s in estimates) != set(candidates):
            raise BudgetInputError(f"candidate estimates incomplete for model: {model}")
    for s in candidates:
        if all(int(model_estimates[m][s]) <= int(limits[m]) for m in limits):
            return s
    return None


def prewrite_status(*, published_bytes, staged_bytes, next_shard_upper_bytes, next_shard_bound_kind, bound_evidence_sha256, fixed_limit, free_bytes, remaining_peak_bytes, reserve_bytes):
    """Permission checked before creating/writing the next bounded shard."""
    values = [published_bytes, staged_bytes, next_shard_upper_bytes, fixed_limit, free_bytes, remaining_peak_bytes, reserve_bytes]
    if any(int(x) < 0 for x in values):
        raise BudgetInputError("negative runtime quantity")
    validate_shard_bound(
        bound_bytes=next_shard_upper_bytes,
        bound_kind=next_shard_bound_kind,
        evidence_sha256=bound_evidence_sha256,
    )
    if int(published_bytes) + int(staged_bytes) + int(next_shard_upper_bytes) > int(fixed_limit):
        return "BUDGET_BREACH_STOP"
    if int(free_bytes) - int(remaining_peak_bytes) < int(reserve_bytes):
        return "SPACE_PAUSE"
    return "CONTINUE"


def prepublish_recording_status(*, published_bytes, staged_recording_bytes, fixed_limit):
    """Exact check before atomically publishing one recording-scoped group."""
    values = [published_bytes, staged_recording_bytes, fixed_limit]
    if any(int(x) < 0 for x in values):
        raise BudgetInputError("negative publication quantity")
    if int(published_bytes) + int(staged_recording_bytes) > int(fixed_limit):
        return "BUDGET_BREACH_STOP"
    return "PUBLISH"

