"""Rekey authenticated metadata using a pinned MATCH certificate mapping only."""
import argparse
import hashlib
import importlib.util
import json
import re
import sys
import time
from pathlib import Path

CONTRACT = 'SF-OBS-BOUNDARY-20261026-v1'
SPEC_SCHEMA = 'skillformer_anchor_grid_rekey_action_v1'
RESULT_SCHEMA = 'skillformer_anchor_grid_rekey_result_v1'
D1_MODE = 'D1_AUTHENTICATED_D0_V0_ARRAY_AND_EXCLUSION_ADAPTER_V1'
PROXY_MODE = 'D2_REKEYED_IDEAL_GRID_LIDAR_PROXY_V2'
ASSEMBLER_SHA = '7b56455ced63e270ef516117db3b2638b389263bace9c027c0304a412beb548b'
FILTER_SHA = '995c3f95510294debf3b82e6eb916fef0c9357b5acbb58ec40fd41f573c62be3'
CHECKER_SHA = 'c88590b64dfb4b19f8eed9367afac291988a131dff17bee19b5a4ff37d5974f6'
LIMITS = {'max_seconds': 600, 'max_input_bytes': 512 << 20,
          'max_parents': 512, 'max_rows': 2_000_000, 'max_output_bytes': 512 << 20}
MAX_SPEC = 1 << 20
ROW = {'role', 'parent_log', 'grid_timestamp_us', 'anchor_timestamp_us'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=True, allow_nan=False,
                      separators=(',', ':')).encode('utf-8')


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def tick(deadline):
    require(time.monotonic() < deadline, 'rekey time limit exceeded')


def plain(pin, cap, deadline):
    require(isinstance(pin, dict) and set(pin) == {'path', 'sha256'}, 'pin fields differ')
    require(isinstance(pin['sha256'], str) and re.fullmatch('[0-9a-f]{64}', pin['sha256']), 'invalid SHA')
    p = Path(pin['path'])
    require(p.is_absolute() and p.is_file() and not p.is_symlink(), 'input must be absolute regular file')
    require(p.suffix.lower() in {'.json', '.py'}, 'only JSON metadata or source pins permitted')
    require(p.stat().st_size <= cap, 'input byte limit exceeded')
    tick(deadline)
    raw = p.read_bytes()
    tick(deadline)
    require(len(raw) <= cap and digest(raw) == pin['sha256'], 'input SHA/size differs: '+p.name)
    return raw


def read_json(pin, cap, deadline, lf=False):
    require(Path(pin['path']).suffix.lower() == '.json', 'metadata input must be JSON')
    raw = plain(pin, cap, deadline)
    value = json.loads(raw)
    require(raw == canonical(value)+(b'\n' if lf else b''), 'canonical JSON bytes differ')
    tick(deadline)
    return value


def module(pin, expected, name):
    require(pin['sha256'] == expected, 'pinned module version differs')
    plain(pin, 2 << 20, time.monotonic()+30)
    spec = importlib.util.spec_from_file_location(name, pin['path'])
    loaded = importlib.util.module_from_spec(spec)
    sys.modules[name] = loaded
    spec.loader.exec_module(loaded)
    return loaded


def bounds(raw):
    require(isinstance(raw, dict) and set(raw) == set(LIMITS), 'limit fields differ')
    require(all(type(raw[k]) is int and 1 <= raw[k] <= ceiling for k, ceiling in LIMITS.items()),
            'compiled resource limit exceeded')
    return raw


def validate_spec(spec):
    require(isinstance(spec, dict) and set(spec) == {
        'schema', 'contract_id', 'action_id', 'kind', 'roles', 'input_source',
        'mapping_acceptance', 'timeline_certificate', 'assembler_v1', 'limits'}, 'rekey action fields differ')
    require(spec['schema'] == SPEC_SCHEMA and spec['contract_id'] == CONTRACT
            and isinstance(spec['action_id'], str) and spec['action_id'].strip(), 'rekey identity differs')
    require(spec['kind'] in {'D1', 'D2'} and isinstance(spec['roles'], list)
            and spec['roles'] and spec['roles'] == sorted(set(spec['roles']))
            and set(spec['roles']) <= {'D0', 'V0'}, 'rekey kind/roles differ')
    return bounds(spec['limits'])


def mapping_index(acceptance, index, total, deadline):
    require(isinstance(acceptance, dict) and set(acceptance) == {
        'schema', 'status', 'parent_count', 'certificate_total_grid_count', 'D2_total_grid_count',
        'parent_grid_counts', 'mismatches', 'mapping_records', 'approved_filter_sha256', 'rows_modified'},
        'acceptance fields differ')
    require(acceptance['schema'] == 'skillformer_read1_d2_certificate_acceptance_v2'
            and acceptance['status'] == 'MATCH' and acceptance['mismatches'] == []
            and acceptance['rows_modified'] is False and acceptance['approved_filter_sha256'] == FILTER_SHA,
            'acceptance must be checker v2 MATCH')
    require(acceptance['parent_count'] == len(index)
            and acceptance['certificate_total_grid_count'] == total
            and acceptance['D2_total_grid_count'] == total, 'acceptance totals differ')
    records = acceptance['mapping_records']
    require(isinstance(records, list) and len(records) == total, 'mapping row count differs')
    result, ideals = {}, set()
    grouped = {key: [] for key in index}
    for row in records:
        tick(deadline)
        require(isinstance(row, dict) and set(row) == {
            'role', 'parent_log', 'extractor_grid_timestamp_us', 'anchor_timestamp_us',
            'certificate_grid_timestamp_us', 'offset_us', 'anchor_offset_us', 'mapping_error'},
            'mapping row fields differ')
        key = (row['role'], row['parent_log'])
        old, ideal, anchor = row['extractor_grid_timestamp_us'], row['certificate_grid_timestamp_us'], row['anchor_timestamp_us']
        require(key in index and type(old) is int and old > 0 and type(ideal) is int and ideal > 0,
                'mapping grid identity differs')
        item, grids = index[key]
        delta = ideal-item['origin_us']
        require(delta >= 0 and delta % item['stride_us'] == 0
                and delta//item['stride_us'] < len(grids), 'mapping ideal grid outside certificate')
        require((*key, old) not in result and (*key, ideal) not in ideals, 'mapping is not one-to-one')
        require(row['mapping_error'] is None and type(row['offset_us']) is int
                and row['offset_us'] == old-ideal and abs(old-ideal) < 150000, 'mapping offset differs')
        require(anchor is None or (type(anchor) is int and anchor > 0), 'mapping anchor differs')
        require((anchor is None and row['anchor_offset_us'] is None)
                or (anchor is not None and type(row['anchor_offset_us']) is int
                    and row['anchor_offset_us'] == anchor-ideal and abs(anchor-ideal) < 150000),
                'mapping anchor offset differs')
        result[(*key, old)] = row
        ideals.add((*key, ideal))
        grouped[key].append(row)
    expected_counts = []
    for key in sorted(index):
        tick(deadline)
        item, grids = index[key]
        rows = grouped[key]
        require(len(rows) == len(grids), 'mapping parent coverage incomplete')
        offsets = {row['offset_us'] for row in rows}
        require(len(offsets) == 1, 'mapping offset not unique within parent')
        anchor_offsets = [abs(row['anchor_offset_us']) for row in rows if row['anchor_timestamp_us'] is not None]
        expected_counts.append({'role': key[0], 'parent_log': key[1], 'D2_grid_count': len(rows),
            'certificate_extractor_grid_count': len(grids), 'count_match': True, 'mapping_one_to_one': True,
            'offset_us': next(iter(offsets)), 'observed_offsets_us': sorted(offsets), 'offset_unique': True,
            'offset_strictly_below_150ms': True, 'anchors_strictly_below_150ms': True,
            'max_abs_anchor_offset_us': max(anchor_offsets) if anchor_offsets else None})
    require(acceptance['parent_grid_counts'] == expected_counts, 'mapping parent summary differs')
    return result


def run(spec, deadline=None):
    limits = validate_spec(spec)
    deadline = min(deadline, time.monotonic()+limits['max_seconds']) if deadline else time.monotonic()+limits['max_seconds']
    v1 = module(spec['assembler_v1'], ASSEMBLER_SHA, 'rekey_pinned_assembler_v1')
    certificate = read_json(spec['timeline_certificate'], limits['max_input_bytes'], deadline)
    parents, index, total = v1._certificate_index(certificate, spec['roles'], limits, deadline)
    acceptance = read_json(spec['mapping_acceptance'], limits['max_input_bytes'], deadline, lf=True)
    mapping = mapping_index(acceptance, index, total, deadline)
    source = read_json(spec['input_source'], limits['max_input_bytes'], deadline)
    require(isinstance(source, dict) and source.get('contract_id') == CONTRACT, 'source contract differs')
    if spec['kind'] == 'D2':
        require(source.get('schema') == 'skillformer_k_db_metadata_read_report_v1'
                and source.get('status') == 'READ_ONLY_METADATA_COMPLETE'
                and source.get('server_db_read') is True and source.get('array_read') is False
                and source.get('exclusion_file_read') is False and source.get('map_read') is False
                and source.get('B_access') is False and source.get('d2_roles') == spec['roles'],
                'D2 source identity/provenance differs')
        original_parents = source.get('parents')
        require(isinstance(original_parents, list), 'D2 parents missing')
        v1._validate_parents(original_parents, ['A', *spec['roles']], limits['max_parents'], 'D2 original')
        require([p for p in original_parents if p['role'] in spec['roles']] == parents, 'D2 parent scope differs')
        rows = source.get('d2_anchor_rows')
        fields = ROW
        provenance = {'source_mode': source.get('d2_anchor_source'), 'server_file_read': True,
                      'array_read': False, 'exclusion_file_read': False}
    else:
        require(set(source) == {'schema', 'contract_id', 'rule', 'roles', 'parents', 'rows',
                'source_mode', 'server_file_read', 'array_read', 'exclusion_file_read'}
                and source['schema'] == v1.SOURCE_SCHEMA and source['rule'] == 'FULL_TIME_RULE'
                and source['roles'] == spec['roles'] and source['parents'] == parents
                and source['source_mode'] == D1_MODE and source['server_file_read'] is True
                and source['array_read'] is True and source['exclusion_file_read'] is True,
                'D1 adapter identity/provenance differs')
        rows = source['rows']
        fields = ROW | {'eligible', 'reason'}
        provenance = {k: source[k] for k in ('source_mode', 'server_file_read', 'array_read', 'exclusion_file_read')}
    require(isinstance(rows, list) and len(rows) == total and total <= limits['max_rows'], 'input row count differs')
    seen, output = set(), []
    for row in rows:
        tick(deadline)
        require(isinstance(row, dict) and set(row) == fields, 'input row fields differ')
        require(type(row['grid_timestamp_us']) is int, 'input grid must be integer')
        key = (row['role'], row['parent_log'], row['grid_timestamp_us'])
        require(key in mapping and key not in seen, 'input row missing/extra/duplicate relative to mapping')
        m = mapping[key]
        require(row['anchor_timestamp_us'] == m['anchor_timestamp_us']
                and (row['anchor_timestamp_us'] is None or type(row['anchor_timestamp_us']) is int),
                'input anchor changed relative to mapping')
        if spec['kind'] == 'D1':
            require(type(row['eligible']) is bool and ((row['reason'] is None) == row['eligible'])
                    and (row['reason'] is None or (isinstance(row['reason'], str) and row['reason'].strip())),
                    'D1 eligibility/reason differs')
        output.append(dict(row, grid_timestamp_us=m['certificate_grid_timestamp_us']))
        seen.add(key)
    require(seen == set(mapping), 'input mapping coverage incomplete')
    output.sort(key=lambda r: (r['role'], r['parent_log'], r['grid_timestamp_us']))
    result = {'schema': RESULT_SCHEMA, 'contract_id': CONTRACT, 'kind': spec['kind'],
              'roles': spec['roles'], 'parents': parents, 'rows': output, 'action': spec,
              'rekey_tool_sha256': digest(Path(__file__).read_bytes()), 'checker_v2_sha256': CHECKER_SHA,
              'input_provenance': provenance, 'key_space': 'CERTIFICATE_IDEAL_GRID',
              'unchanged_fields': ['anchor_timestamp_us'] + (['eligible', 'reason'] if spec['kind'] == 'D1' else [])}
    encoded = canonical(result)
    require(len(encoded) <= limits['max_output_bytes'], 'rekey output byte limit exceeded')
    tick(deadline)
    return result


def authenticate_result(pin, kind, certificate_pin, limits, deadline):
    result = read_json(pin, limits['max_input_bytes'], deadline)
    require(result.get('schema') == RESULT_SCHEMA and result.get('kind') == kind,
            'rekey result schema/kind differs')
    action = result['action']
    require(action['timeline_certificate'] == certificate_pin, 'rekey certificate binding differs')
    sub = validate_spec(action)
    require(all(sub[k] <= limits[k] for k in LIMITS), 'rekey limits exceed caller limits')
    require(canonical(result) == canonical(run(action, deadline)), 'rekey output changed relative to pinned inputs')
    tick(deadline)
    return result


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--spec', type=Path, required=True)
    p.add_argument('--spec-sha256', required=True)
    args = p.parse_args(argv)
    try:
        spec = read_json({'path': str(args.spec.resolve()), 'sha256': args.spec_sha256}, MAX_SPEC, time.monotonic()+30)
        output = canonical(run(spec))
    except (ValueError, OSError, KeyError, TypeError, ImportError) as exc:
        print('REFUSED: '+str(exc), file=sys.stderr)
        return 2
    sys.stdout.buffer.write(output)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
