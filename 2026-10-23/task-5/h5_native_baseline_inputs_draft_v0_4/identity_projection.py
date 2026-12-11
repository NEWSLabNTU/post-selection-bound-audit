"""Fixed-summary identity projection only. No SDK, scene reads, or whole-tree export."""
import collections, hashlib, json, math, pickle, sys, time
from pathlib import Path, PurePosixPath

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT))
import restricted_core as core

CONTAINERS = {'metadata', 'original_metadata', 'source', 'anchor', 'identity'}
IDENTITY = set(('id scenario_id scenario_token original_id recording_id recording log_name '
    'actual_anchor_token anchor_token start_token end_token source_scene_token '
    'actual_anchor_timestamp_us anchor_timestamp_us actual_anchor_timestamp anchor_timestamp '
    'start_timestamp_us end_timestamp_us timestamp_unit time_unit '
    'actual_anchor_index anchor_index current_time_index '
    'source_file source_path source_reference source_id member_path database_file '
    'dataset sdc_id coordinate').split())
VECTORS = {'ts', 'timestamps', 'timestamps_us', 'model_timestamps_us', 'sampled_timestamps_us'}
TARGETS = {'object_summary', 'tracks_to_predict', 'objects_of_interest', 'target_ids',
           'target_id', 'targets', 'eligible_vehicle_track_ids_json',
           'eligible_vehicle_target_count', 'target_count'}
TARGET_SCALARS = {'object_id', 'track_id', 'id', 'type', 'object_type', 'track_index', 'difficulty'}
MAX_FIELDS = 256
MAX_IDS = 4096
MAX_JSON = 64 * 1024**2

def typename(value):
    t = type(value)
    return t.__module__ + '.' + t.__name__

class ProjectionError(ValueError):
    def __init__(self, code, path, detail):
        self.fact = {'code': code, 'path': path, 'detail': detail}
        super().__init__(json.dumps(self.fact, ensure_ascii=True))

def fail(code, path, detail):
    raise ProjectionError(code, path, detail)

def unique_pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            fail('DUPLICATE_KEY', '/', {'key': key})
        result[key] = value
    return result

def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'), object_pairs_hook=unique_pairs)

def encoded(value):
    raw = (json.dumps(value, ensure_ascii=True, separators=(',', ':'), allow_nan=False) + '\n').encode('ascii')
    if len(raw) > MAX_JSON:
        fail('OUTPUT_CAP', '/', {'bytes': len(raw), 'limit': MAX_JSON})
    return raw

def put(name, value):
    raw = encoded(value)
    with (OUT / name).open('xb') as handle:
        handle.write(raw)
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}

def fields(value, path):
    if type(value) not in (dict, collections.defaultdict):
        fail('CONTAINER_TYPE', path, {'type': typename(value)})
    if len(value) > MAX_FIELDS:
        fail('FIELD_CAP', path, {'count': len(value)})
    if any(type(k) is not str for k in value):
        fail('FIELD_NAME_TYPE', path, {'key_types': sorted({typename(k) for k in value})})
    return [{'name': key, 'type': typename(val)} for key, val in value.items()]

def scalar(value, path):
    if type(value) in (str, int, bool, type(None)):
        if type(value) is str and len(value) > 8192:
            fail('STRING_CAP', path, {'length': len(value)})
        return value
    if type(value) is float and math.isfinite(value):
        return value
    # Numeric NumPy scalars retain their original type in the enclosing field record.
    if isinstance(value, (core.NP.integer, core.NP.bool_)):
        return value.item()
    if isinstance(value, core.NP.floating) and value.dtype.itemsize <= 8 and core.NP.isfinite(value):
        return float(value)
    fail('NECESSARY_FIELD_TYPE', path, {'type': typename(value)})

def target_field(value, path):
    """Existing target/candidate identities only; never derive native eligibility."""
    result = {'type': typename(value), 'native_eligible_targets_claimed': False}
    if type(value) in (str, int, bool, type(None)):
        result['value'] = scalar(value, path)
        return result
    if type(value) in (list, tuple):
        if len(value) > MAX_IDS:
            fail('TARGET_CAP', path, {'count': len(value)})
        result.update(count=len(value), values=[scalar(v, path + '/' + str(i)) for i, v in enumerate(value)],
                      element_types=[typename(v) for v in value])
        return result
    if type(value) in (dict, collections.defaultdict):
        if len(value) > MAX_IDS or any(type(k) not in (str, int) for k in value):
            fail('TARGET_KEYS', path, {'count': len(value)})
        entries = []
        for key, item in value.items():
            row = {'key': key, 'key_type': typename(key), 'value_type': typename(item)}
            if type(item) in (dict, collections.defaultdict):
                row['fields'] = fields(item, path + '/' + str(key))
                row['selected'] = {name: {'type': typename(v), 'value': scalar(v, path + '/' + str(key) + '/' + name)}
                                   for name, v in item.items() if name in TARGET_SCALARS}
            else:
                row['value'] = scalar(item, path + '/' + str(key))
            entries.append(row)
        result.update(count=len(entries), entries=entries)
        return result
    fail('NECESSARY_FIELD_TYPE', path, {'type': typename(value)})

def project_entry(key, row):
    result = {'summary_key': key, 'summary_type': typename(row), 'containers': [],
              'identity_fields': [], 'timestamp_vectors': [], 'target_fields': [], 'errors': []}
    try:
        def walk(container, path, depth):
            if depth > 4:
                fail('IDENTITY_CONTAINER_DEPTH', path, {})
            result['containers'].append({'path': path, 'fields': fields(container, path)})
            for name, value in container.items():
                at = path + '/' + name
                if name in CONTAINERS:
                    walk(value, at, depth + 1)
                elif name in IDENTITY:
                    result['identity_fields'].append({'path': at, 'name': name,
                        'type': typename(value), 'value': scalar(value, at)})
                elif name in VECTORS:
                    if not isinstance(value, core.NP.ndarray):
                        fail('TIMESTAMP_VECTOR_TYPE', at, {'type': typename(value)})
                    item = {'path': at, 'name': name, 'type': typename(value),
                            'dtype': str(value.dtype), 'shape': list(value.shape), 'values_omitted': True}
                    # Only an explicitly named anchor index in the same metadata container is evidence.
                    indices = [(n, container[n]) for n in ('actual_anchor_index', 'anchor_index') if n in container]
                    if indices:
                        if any(type(v) is not int for _, v in indices) or len({v for _, v in indices}) != 1:
                            fail('ANCHOR_INDEX_TYPE_OR_CONFLICT', at, {'fields': [n for n, _ in indices]})
                        index = indices[0][1]
                        if value.ndim != 1 or not 0 <= index < len(value):
                            fail('ANCHOR_INDEX_BOUNDS', at, {'index': index, 'shape': list(value.shape)})
                        item.update(anchor_index=index, anchor_index_fields=[path + '/' + n for n, _ in indices],
                                    anchor_value=scalar(value[index], at + '/' + str(index)))
                        item['unit'] = 'us' if name.endswith('_us') else container.get('timestamp_unit', container.get('time_unit'))
                        if item['unit'] not in (None, 'us', 'ms', 's', 'ns'):
                            fail('TIME_UNIT_UNSUPPORTED', at, {'unit_type': typename(item['unit'])})
                    else:
                        item['missing'] = 'EXPLICIT_ANCHOR_INDEX_NOT_PRESENT; no first-element/current-time-index inference'
                    result['timestamp_vectors'].append(item)
                elif name in TARGETS:
                    result['target_fields'].append({'path': at, 'name': name, **target_field(value, at)})
                # In particular number_summary is inventoried above but not visited/exported.
        walk(row, '', 0)
    except ProjectionError as exc:
        result['errors'].append(exc.fact)
    return result

def explicit_values(projection, names):
    return [(x['path'], x['value']) for x in projection['identity_fields'] if x['name'] in names and x['value'] is not None]

def one_value(projection, names, value_type):
    items = explicit_values(projection, names)
    if any(type(value) is not value_type for _, value in items):
        fail('IDENTITY_VALUE_TYPE', '/', {'fields': items, 'required_type': value_type.__name__})
    if len({value for _, value in items}) > 1:
        fail('IDENTITY_FIELDS_CONFLICT', '/', {'fields': items})
    return items[0][1] if items else None, items

def associate(projection, mapping, context):
    """Join exact declared scalar keys. Filename parsing and vector-position assumptions forbidden."""
    key = projection['summary_key']
    if projection['errors']:
        return {'summary_key': key, 'status': 'PROJECTION_REJECTED', 'errors': projection['errors']}
    try:
        if key not in mapping:
            fail('SUMMARY_MAPPING_MISMATCH', '/' + key, {'reason': 'summary key absent in mapping'})
        directory = mapping[key]
        if type(directory) is not str or PurePosixPath(key).name != key or PurePosixPath(directory).is_absolute() or '..' in PurePosixPath(directory).parts:
            fail('MAPPING_PATH', '/' + key, {})
        path = str(PurePosixPath(context['server_root']) / directory / key)
        source_sha = context['scene_shas'].get(path)
        if context['split'] == 'train' and source_sha is None:
            fail('MAPPING_ARTIFACT_MISMATCH', path, {})
        rid, rid_fields = one_value(projection, {'recording_id'}, str)
        ts, ts_fields = one_value(projection, {'actual_anchor_timestamp_us', 'anchor_timestamp_us'}, int)
        token, token_fields = one_value(projection, {'actual_anchor_token', 'anchor_token'}, str)
        start, start_fields = one_value(projection, {'start_token'}, str)
        units = explicit_values(projection, {'timestamp_unit', 'time_unit'})
        if any(type(u) is not str or u not in ('us', 'ms', 's', 'ns') for _, u in units):
            fail('TIME_UNIT_UNSUPPORTED', '/', {'fields': units})
        if len({u for _, u in units}) > 1 or (ts is not None and any(u != 'us' for _, u in units)):
            fail('TIME_UNIT_CONFLICT', '/', {'explicit_us_fields': ts_fields, 'unit_fields': units})
        # Unqualified timestamps are retained but not converted into an identity key.
        # Vectors are retained with their evidenced selected element; not used without a frozen mapping rule.
        constraints = []
        if rid is not None and ts is not None:
            constraints.append(('recording_id+actual_anchor_timestamp_us', rid_fields + ts_fields,
                                lambda r: r['recording_id'] == rid and r['actual_anchor_timestamp_us'] == ts))
        if token is not None:
            constraints.append(('actual_anchor_token', token_fields, lambda r: r['actual_anchor_token'] == token))
        if start is not None:
            constraints.append(('registered_start_token', start_fields, lambda r: r.get('start_token') == start))
        # The 8 historical sample links are existing evidence, not a new filename-derived association.
        prior = context['existing_path_anchors'].get(path)
        if not constraints:
            if prior is not None:
                return {'summary_key': key, 'status': 'EXISTING_LINK_CONFIRMED_ONLY', 'source_path': path,
                        'source_sha256': source_sha, 'identity': prior, 'new_association': False}
            return {'summary_key': key, 'status': 'UNRESOLVED', 'source_path': path,
                    'source_sha256': source_sha, 'missing': ['explicit recording_id+anchor_timestamp_us OR actual_anchor_token OR registered start_token'],
                    'no_filename_or_array_position_inference': True}
        hits = context['anchors']
        evidence = []
        for name, source_fields, match in constraints:
            selected = [r for r in context['anchors'] if match(r)]
            if len(selected) != 1:
                fail('IDENTITY_NOT_ONE_TO_ONE', '/' + key, {'rule': name, 'matches': len(selected), 'fields': source_fields})
            hits = [r for r in hits if match(r)]
            evidence.append({'rule': name, 'fields': source_fields, 'registered_evidence': selected[0]['evidence']})
        if len(hits) != 1:
            fail('IDENTITY_FIELDS_CONFLICT', '/' + key, {'rules': evidence})
        hit = hits[0]
        if rid is not None and hit['recording_id'] != rid:
            fail('RECORDING_CONFLICT', '/' + key, {'recording_id': rid})
        if ts is not None and hit['actual_anchor_timestamp_us'] != ts:
            fail('ANCHOR_TIME_CONFLICT', '/' + key, {'timestamp_us': ts})
        identity = [hit['recording_id'], hit['actual_anchor_timestamp_us']]
        if prior is not None and prior != identity:
            fail('EXISTING_LINK_CONFLICT', '/' + key, {'prior': prior, 'candidate': identity})
        comparisons = []
        for field in projection['target_fields']:
            record = {'path': field['path'], 'original_name': field['name'], 'original_type': field['type'],
                      'summary_count': field.get('count'), 'native_eligible_targets_claimed': False}
            if field['name'] == 'eligible_vehicle_track_ids_json' and type(field.get('value')) is str:
                ids = json.loads(field['value'])
                if type(ids) is not list or any(type(v) is not str for v in ids):
                    fail('TARGET_JSON_TYPE', field['path'], {})
                record['registered_A_exact_list_match'] = ids == hit.get('A_target_ids')
            comparisons.append(record)
        return {'summary_key': key, 'status': 'JOINED', 'source_path': path, 'source_sha256': source_sha,
                'identity': identity, 'actual_anchor_token': hit['actual_anchor_token'], 'evidence': evidence,
                'new_association': prior is None, 'target_field_relations': comparisons}
    except ProjectionError as exc:
        return {'summary_key': key, 'status': 'ASSOCIATION_REJECTED', 'errors': [exc.fact]}

def project_and_associate(obj, mapping, context):
    if type(obj) is not dict or len(obj) > 100000 or any(type(k) is not str for k in obj):
        fail('SUMMARY_ROOT', '/', {'type': typename(obj)})
    if type(mapping) is not dict:
        fail('MAPPING_ROOT', '/', {'type': typename(mapping)})
    anchors = [(r['recording_id'], r['actual_anchor_timestamp_us']) for r in context['anchors']]
    if len(anchors) != len(set(anchors)):
        fail('DUPLICATE_REGISTERED_IDENTITY', '/', {})
    rows = []; joins = []; seen = {}
    for key, value in obj.items():
        projection = project_entry(key, value)
        relation = associate(projection, mapping, context)
        if relation['status'] in ('JOINED', 'EXISTING_LINK_CONFIRMED_ONLY'):
            identity = tuple(relation['identity'])
            if identity in seen:
                relation = {'summary_key': key, 'status': 'ASSOCIATION_REJECTED',
                            'errors': [{'code': 'DUPLICATE_SUMMARY_IDENTITY', 'first_key': seen[identity], 'identity': list(identity)}]}
                # Reject both members, not just the later one.
                for older in joins:
                    if older.get('identity') == list(identity):
                        older.update(status='ASSOCIATION_REJECTED', errors=[{'code': 'DUPLICATE_SUMMARY_IDENTITY', 'other_key': key}])
            else:
                seen[identity] = key
        rows.append(projection); joins.append(relation)
    return {'root_type': typename(obj), 'root_fields': [{'name': k, 'type': typename(v)} for k, v in obj.items()],
            'rows': rows, 'relations': joins, 'mapping_only_keys': sorted(set(mapping) - set(obj)),
            'summary_only_keys': sorted(set(obj) - set(mapping)), 'production_authorized': False,
            'target_semantics': 'Summary fields are raw metadata, not final UniTraj eligible targets.'}

def fixtures():
    def context():
        return {'split': 'dev', 'server_root': '/fixed', 'scene_shas': {}, 'existing_path_anchors': {},
                'anchors': [{'recording_id': 'R', 'actual_anchor_timestamp_us': 1234567,
                             'actual_anchor_token': 'A', 'evidence': {'handwritten': True}, 'A_target_ids': ['ego']}]}
    good = {'metadata': {'recording_id': 'R', 'actual_anchor_timestamp_us': 1234567, 'actual_anchor_token': 'A'},
            'number_summary': {'object_types': {'VEHICLE'}}}
    tests = []
    def check(name, summary, mapping, ctx, want):
        try:
            value = project_and_associate(summary, mapping, ctx)
            # Exercise the same actual JSON boundary as the real projection, then read it back.
            raw = encoded(value); actual = json.loads(raw)
            states = [r['status'] for r in actual['relations']]
            got = states
        except ProjectionError as exc:
            raw = encoded({'error': exc.fact}); actual = json.loads(raw); got = exc.fact['code']
        tests.append({'name': name, 'expected': want, 'actual': got, 'matches': got == want,
                      'output_sha256': hashlib.sha256(raw).hexdigest(), 'raw_result': actual})
        if got != want:
            raise AssertionError(name)
    check('irrelevant_set_full_chain', {'one.pkl': good}, {'one.pkl': 'scenarios'}, context(), ['JOINED'])
    check('necessary_field_set_rejected', {'one.pkl': {'metadata': {'actual_anchor_token': {'A'}}}}, {'one.pkl': 'scenarios'}, context(), ['PROJECTION_REJECTED'])
    check('missing_identity', {'one.pkl': {'number_summary': {'object_types': {'X'}}}}, {'one.pkl': 'scenarios'}, context(), ['UNRESOLVED'])
    check('duplicate_summary_identity', {'one.pkl': good, 'two.pkl': good}, {'one.pkl': 'scenarios', 'two.pkl': 'scenarios'}, context(), ['ASSOCIATION_REJECTED', 'ASSOCIATION_REJECTED'])
    bad_context = context(); bad_context['anchors'] *= 2
    check('duplicate_registered_identity', {'one.pkl': good}, {'one.pkl': 'scenarios'}, bad_context, 'DUPLICATE_REGISTERED_IDENTITY')
    conflict = {'metadata': dict(good['metadata'], timestamp_unit='ms')}
    check('microseconds_unit_conflict', {'one.pkl': conflict}, {'one.pkl': 'scenarios'}, context(), ['ASSOCIATION_REJECTED'])
    check('summary_mapping_key_conflict', {'one.pkl': good}, {'two.pkl': 'scenarios'}, context(), ['ASSOCIATION_REJECTED'])
    vec = {'metadata': dict(good['metadata'], ts=core.NP.array([9.0, 10.0]))}
    check('vector_without_anchor_index_omitted', {'one.pkl': vec}, {'one.pkl': 'scenarios'}, context(), ['JOINED'])
    if tests[-1]['raw_result']['rows'][0]['timestamp_vectors'][0].get('anchor_value') is not None:
        raise AssertionError('inferred vector anchor')
    try:
        json.loads('{"same":1,"same":2}', object_pairs_hook=unique_pairs)
    except ProjectionError as exc:
        tests.append({'name': 'duplicate_JSON_key', 'expected': 'DUPLICATE_KEY', 'actual': exc.fact, 'matches': exc.fact['code'] == 'DUPLICATE_KEY'})
    else:
        raise AssertionError('duplicate JSON key accepted')
    return tests

def main(which):
    started = time.time_ns(); guard = core.memory_guard()
    sys.path.insert(0, str(Path(sys.executable).parent / 'Lib/site-packages'))
    import numpy
    core.NP = numpy
    env = {'python': sys.version, 'numpy': numpy.__version__, 'numpy_file': numpy.__file__, 'guard': guard}
    if which == 'fixtures':
        checks = fixtures()
        put('FIXTURES.json', {'environment': env, 'tests': checks})
        print(json.dumps({'fixture_count': len(checks), 'all_match': all(x['matches'] for x in checks)}))
        return 0
    config = read_json(OUT / 'RUN_BINDINGS.json')['summaries'][which]
    result = {'split': which, 'started_ns': started, 'environment': env, 'status': 'STOPPED',
              'parse_attempt_number': 1, 'production_authorized': False}
    try:
        context_path = OUT / config['context_file']; context_raw = context_path.read_bytes()
        mapping_path = Path(config['mapping_json']); mapping_raw = mapping_path.read_bytes()
        if core.sha(context_raw) != config['context_sha256'] or core.sha(mapping_raw) != config['mapping_json_sha256']:
            raise core.Denied('context/mapping hash changed')
        context = json.loads(context_raw, object_pairs_hook=unique_pairs)
        mapping = json.loads(mapping_raw, object_pairs_hook=unique_pairs)
        source = Path(config['summary_path']); before = source.stat(); raw = source.read_bytes(); after = source.stat()
        if len(raw) > core.PER_FILE or core.sha(raw) != config['summary_sha256'] or (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
            raise core.Denied('fixed summary bytes/stat mismatch')
        result.update(source=config['summary_path'], source_sha256=core.sha(raw), source_bytes=len(raw),
                      stat_before={'size': before.st_size, 'mtime_ns': before.st_mtime_ns},
                      stat_after={'size': after.st_size, 'mtime_ns': after.st_mtime_ns})
        reader = core.Restricted(raw)
        obj = reader.load()  # Exactly one restricted load of this fixed summary in this invocation.
        result['restricted_load_returned'] = True; result['unpickler_audit'] = reader.audit
        projection = project_and_associate(obj, mapping, context)
        artifact = put(which + '_projection.json', projection)
        counts = dict(collections.Counter(r['status'] for r in projection['relations']))
        result.update(status='PROJECTED_WITH_RECORDED_ASSOCIATION_RESULTS', records=len(obj),
                      relation_counts=counts, projection_file=which + '_projection.json', projection=artifact)
    except Exception as exc:
        result['error'] = {'type': typename(exc), 'message': str(exc)}
    result['finished_ns'] = time.time_ns()
    put(which + '_result.json', result)
    print(json.dumps(result, ensure_ascii=True))
    return 0 if result['status'] == 'PROJECTED_WITH_RECORDED_ASSOCIATION_RESULTS' else 2

if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('fixtures', 'train', 'dev'):
        raise SystemExit('one fixed operation required')
    raise SystemExit(main(sys.argv[1]))
