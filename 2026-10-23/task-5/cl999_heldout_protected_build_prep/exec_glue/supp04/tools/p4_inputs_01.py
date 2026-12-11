"""CL999A supplement 04 P4 readings on the label-free apply inputs named in the real configuration.

Replays, on the configured files only, the branch conditions that the real run evaluates after load_config and that
the rehearsal ran on stand-ins:
  apply_heldout_r3.eligibility_from_safe_keys: protected-receipt fields, safe-keys digest binding, row schema, byte
      order and uniqueness, canonical key serialization, qualified window set equal to the window set, coverage counts;
  cl965 prejoin.stage: exposure keys present, tight <= wide <= window set, daily_flags day set equal to the
      (city, vehicle_day) set of the windows.
The window set and (city, vehicle_day) pairs come from the window attributes file (load_heldout requires it to equal the
cache window set and grouping; that equality is checked by the loader in the real run, not here: no cache or ledger
file is opened). Imports the staged bound modules from CODE. Prints counts and booleans only (no keys, recordings,
timestamps or days). Writes nothing.
usage: python -I -B p4_inputs_01.py CODE CONFIG CONFIG_SHA256
"""
import hashlib
import json
import sys
from pathlib import Path

CODE, CONFIG, SHA = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
sys.path.insert(0, str(CODE))
import coverage_v1 as coverage  # noqa: E402
import load_heldout as LH  # noqa: E402
from anchor_keys_v1 import key as anchor_key  # noqa: E402
from cl131.common import window_id  # noqa: E402


def read(entry):
    data = Path(entry['path']).read_bytes()
    if hashlib.sha256(data).hexdigest() != entry['sha256']:
        raise SystemExit('digest differs: ' + entry['path'])
    return data


def utf8_sorted(values):
    return sorted(values, key=lambda k: k.encode('utf-8'))


def main():
    raw = CONFIG.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise SystemExit('config digest')
    config = json.loads(raw)
    attrs = LH.read_attributes(read(config['window_attributes']))
    wids = utf8_sorted(attrs)
    day_keys = {(city, day) for _, day, city in attrs.values()}
    out = {'windows': len(wids), 'city_day_pairs': len(day_keys)}
    # protected receipt and safe keys (eligibility_from_safe_keys)
    fields = config['protected_receipt_fields']
    receipt_raw = read(config['protected_receipt'])
    receipt = json.loads(receipt_raw)
    safe_raw = read(config['safe_keys'])
    out['protected_receipt'] = {
        'fields_present': {role: name in receipt for role, name in sorted(fields.items())},
        'binds_configured_safe_keys': receipt.get(fields['safe_keys_sha256']) == hashlib.sha256(safe_raw).hexdigest(),
        'source_value': receipt.get(fields['source']), 'coverage_value': receipt.get(fields['coverage'])}
    rows = json.loads(safe_raw)
    schema_ok = isinstance(rows, list) and all(isinstance(r, dict) and set(r) == {'key', 'qualified'}
                                               and type(r['qualified']) is bool for r in rows)
    keys = [r['key'] for r in rows] if schema_ok else []
    canonical, qualified = 0, []
    for r in rows if schema_ok else []:
        recording, timestamp, track = json.loads(r['key'])
        canonical += anchor_key(recording, timestamp, track) == r['key']
        if r['qualified']:
            qualified.append(window_id(recording, timestamp, track))
    counts = coverage.compare(qualified, wids)
    out['safe_keys'] = {'rows': len(rows) if isinstance(rows, list) else None, 'schema_key_qualified_only': schema_ok,
                        'byte_order_sorted': keys == utf8_sorted(keys), 'unique': len(set(keys)) == len(keys),
                        'canonical_rows': canonical, 'qualified': len(qualified),
                        'coverage_counts': counts, 'coverage_complete': coverage.complete(counts),
                        'qualified_sorted_equals_windows': utf8_sorted(qualified) == wids}
    # exposure (prejoin.stage)
    exposure = json.loads(read(config['exposure']))
    present = {k: k in exposure for k in ('daily_flags', 'tight_hit_keys', 'wide_hit_keys', 'pipeline_sha256')}
    tight, wide = set(exposure.get('tight_hit_keys', [])), set(exposure.get('wide_hit_keys', []))
    flag_days = {tuple(f['day']) for f in exposure.get('daily_flags', [])}
    out['exposure'] = {'keys_present': present, 'tight': len(tight), 'wide': len(wide),
                       'tight_subset_wide': tight <= wide, 'wide_subset_windows': wide <= set(wids),
                       'daily_flags': len(exposure.get('daily_flags', [])), 'flag_days_distinct': len(flag_days),
                       'flag_days_equal_window_city_days': flag_days == day_keys,
                       'flag_days_missing': len(day_keys - flag_days), 'flag_days_extra': len(flag_days - day_keys),
                       'pipeline_sha256': exposure.get('pipeline_sha256'), 'source': exposure.get('source')}
    ok = (all(out['protected_receipt']['fields_present'].values()) and out['protected_receipt']['binds_configured_safe_keys']
          and schema_ok and out['safe_keys']['byte_order_sorted'] and out['safe_keys']['unique']
          and canonical == len(rows) and out['safe_keys']['coverage_complete']
          and out['safe_keys']['qualified_sorted_equals_windows'] and all(present.values())
          and out['exposure']['tight_subset_wide'] and out['exposure']['wide_subset_windows']
          and out['exposure']['flag_days_equal_window_city_days'])
    print(json.dumps(out, indent=1, sort_keys=True))
    print('CHECK P4-INPUTS', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
