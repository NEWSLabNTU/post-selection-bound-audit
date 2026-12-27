"""PC only, research 11, 2026-12-22. Order-preserving digests of S5 results (canonical() copied from
cl1330_keyan10/ndp/s5_serial_fixture.py).  Used identically for the old and the new code."""
import dataclasses, hashlib, json


def canonical(v):
    if dataclasses.is_dataclass(v):
        return ['record', type(v).__name__, canonical(dataclasses.asdict(v))]
    if isinstance(v, dict):
        return ['mapping', sorted([[canonical(k), canonical(z)] for k, z in v.items()], key=lambda kv: repr(kv[0]))]
    if isinstance(v, (tuple, list, set)):
        return [type(v).__name__, [canonical(x) for x in (sorted(v) if isinstance(v, set) else v)]]
    if hasattr(v, 'tolist'):
        return canonical(v.tolist())
    return v


def digest(data):
    b = json.dumps(canonical(data), allow_nan=False, separators=(',', ':')).encode()
    return hashlib.sha256(b).hexdigest()


def group_digests(rows):
    """One digest per group of the whole result row, and one of its seven retained controls."""
    return {repr(g): dict(row=digest(r), controls=digest(r['retained'])) for g, r in rows.items()}


def summary_digests(rows, summary):
    assert len(rows) == 107 and len(summary['eligibility']) == 107
    assert not summary['zero_proven'] and not summary['release'] and summary['scope'] == 'E9'
    faults = {k: summary[k] for k in ('fault_events', 'faults_by_seed', 'joint_faults', 'directed_endpoints', 'proof')}
    return dict(groups=len(rows), order=digest(tuple(rows)), rows=digest(rows),
                controls=digest([r['retained'] for r in rows.values()]),
                diagnostics=digest(summary['diagnostics']), eligibility=digest(summary['eligibility']),
                faults=digest(faults), summary=digest(summary), proof=summary['proof'])
