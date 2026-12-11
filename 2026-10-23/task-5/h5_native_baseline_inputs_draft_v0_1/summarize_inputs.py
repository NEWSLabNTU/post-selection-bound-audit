"""Local metadata-only draft. No network, pickle, SDK, database, or H5 imports.

Reads the explicitly registered JSON / A-B CSV inputs, hashes their exact bytes,
joins only explicit identity fields, and emits a partial, unauthorized registry.
Original sources and execution candidates are never modified.
"""
import ast
import csv
import gzip
import hashlib
import io
import json
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
HIST = Path(r'D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23')
RB = ROOT / 'readonly_h5_inputs_and_filelock_20261026'
FINAL = ROOT / 'task_D_batch6_recovery_approval_final_v0_2/final'
CAND = ROOT / 'autobot_native_baseline_h5_candidate_v0_2'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
STATUS = 'DRAFT_NOT_EXECUTION_AUTHORIZATION'
INPUTS = []
BY_PATH = {}
ISSUES = defaultdict(list)
CHECKS = []


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read(path, role, expected=None, provenance=None):
    path = Path(path).resolve()
    if not (path.name.endswith(('.json', '.csv', '.csv.gz', '.py', '.md', '.txt'))):
        raise ValueError('metadata-only suffix restriction: ' + str(path))
    before = path.stat()
    raw = path.read_bytes()
    after = path.stat()
    actual = digest(raw)
    if (before.st_size, before.st_mtime_ns, before.st_ino) != (after.st_size, after.st_mtime_ns, after.st_ino):
        raise ValueError('source changed while reading: ' + str(path))
    if expected is not None and actual != expected.lower():
        raise ValueError('expected SHA mismatch: ' + str(path))
    key = str(path)
    if key not in BY_PATH:
        ident = 'I%03d' % (len(INPUTS) + 1)
        BY_PATH[key] = ident
        INPUTS.append({'id': ident, 'path': key, 'sha256': actual, 'bytes': len(raw),
                       'expected_sha256': expected, 'roles': [role],
                       'provenance': [provenance] if provenance else [],
                       'read_time_ns': time.time_ns(), 'source_mtime_ns': after.st_mtime_ns,
                       'before_after_stat_equal': True})
    else:
        ident = BY_PATH[key]
        item = next(x for x in INPUTS if x['id'] == ident)
        if item['sha256'] != actual:
            raise ValueError('source changed between reads: ' + key)
        if role not in item['roles']:
            item['roles'].append(role)
        if provenance and provenance not in item['provenance']:
            item['provenance'].append(provenance)
    return raw, ident


def doc(path, role, expected=None, provenance=None):
    raw, ident = read(path, role, expected, provenance)
    return json.loads(raw.decode('utf-8-sig')), ident


def csv_rows(path, role, expected, provenance):
    raw, ident = read(path, role, expected, provenance)
    text = gzip.decompress(raw) if str(path).endswith('.gz') else raw
    reader = csv.DictReader(io.StringIO(text.decode('utf-8-sig'), newline=''))
    return list(reader), reader.fieldnames, ident


def ref(ident, pointer):
    return {'input_id': ident, 'pointer': pointer}


def identity(row):
    return str(row['recording_id']), int(row['actual_anchor_timestamp_us'])


def unique(rows, label):
    result = {}
    for i, row in enumerate(rows):
        key = identity(row)
        if key in result:
            ISSUES['duplicate_anchor'].append({'source': label, 'key': list(key), 'row': i})
        else:
            result[key] = row
    return result


def compare_keys(left, right, label):
    missing = sorted(set(left) - set(right))
    extra = sorted(set(right) - set(left))
    ISSUES['missing_anchor'].extend({'comparison': label, 'key': list(k)} for k in missing)
    ISSUES['extra_anchor'].extend({'comparison': label, 'key': list(k)} for k in extra)
    CHECKS.append({'check': label, 'left': len(left), 'right': len(right),
                   'missing': len(missing), 'extra': len(extra)})


def same(got, wanted, label, key=None):
    if got != wanted:
        ISSUES['conflict'].append({'comparison': label, 'key': list(key) if key else None,
                                  'observed': got, 'reference': wanted})


def put(name, value):
    path = OUT / name
    if path.exists():
        raise ValueError('new outputs only, refusing overwrite: ' + str(path))
    data = (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'),
                       allow_nan=False) + '\n').encode('utf-8')
    with path.open('xb') as f:
        f.write(data)


def excerpt(path, role, selectors, expected=None):
    raw, ident = read(path, role, expected)
    text = raw.decode('utf-8-sig')
    lines = text.splitlines()
    tree = ast.parse(text)
    found = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name in selectors:
            found.append({'input_id': ident, 'path': str(path), 'sha256': digest(raw),
                          'name': node.name, 'start_line': node.lineno, 'end_line': node.end_lineno,
                          'source': '\n'.join('%d: %s' % (i + 1, lines[i])
                                             for i in range(node.lineno - 1, node.end_lineno))})
    return found


def summary(rows):
    known = [r for r in rows if r['target_ids'] is not None]
    hashed = [r for r in rows if r['source']['sha256'] is not None]
    mapped = [r for r in rows if r['source']['path'] is not None]
    n = len(rows)
    return {'scenes': n, 'recordings': len({r['recording_id'] for r in rows}),
            'registered_targets_known_subtotal': sum(len(r['target_ids']) for r in known),
            'registered_target_total': sum(len(r['target_ids']) for r in known) if len(known) == n else None,
            'native_h5_measured_target_count': None,
            'target_id_covered_anchors': len(known), 'target_id_anchor_coverage': len(known) / n if n else None,
            'source_path_covered_anchors': len(mapped),
            'source_sha_covered_anchors': len(hashed), 'source_sha_anchor_coverage': len(hashed) / n if n else None,
            'source_files_rehashed_this_task': 0}


def main():
    started = time.time_ns()
    rb, rb_id = doc(RB / 'READBACK.json', 'completed_readback',
                    '72816cff1bafc55ad3382a16af11e9ed5bd2da8b0dd02db3dcebdecdce415852')
    remote_request, request_id = doc(RB / 'REQUEST.json', 'readback_request',
                                    '927e1ce2cbeee8ddfd57466f2f46da8c83e05fae0052c41712348d555b2d829e')
    deployment, deployment_id = doc(FINAL / 'DEPLOYMENT_FILES_PROPOSED.json', 'historic_deployment_map')
    source_plan, source_plan_id = doc(FINAL / 'MACHINE_PLAN_FINAL_PENDING_EXECUTION_APPROVAL.json',
        'approved_historic_conversion_plan', '9aa4e119498d86e66e563727007f23d3bb5a4cb82be873153ca4a5e6071c3ffd')
    deployed = {r['sha256']: r for r in deployment['files']}

    def by_sha(sha, role):
        item = deployed[sha]
        return doc(item['source'], role, sha, ref(deployment_id, 'files destination=' + item['destination']))

    def captured(item, role):
        path = Path(item['local_path'])
        if not path.is_absolute():
            path = RB / path
        return doc(path, role, item['sha256'],
                   {'readback': rb_id, 'server_path': item['path'],
                    'acquisition_status': item['status'],
                    'server_time_ns': item.get('observed_server_ns')})

    # Only previously returned index JSON and explicitly reused metadata are parsed.
    metadata = {}
    for item in rb['records'] + rb['reuse']:
        if item.get('mode') == 'hash_only':
            continue
        if item['path'].endswith('.json') and ('/scenes/index/' in item['path']
            or '/production_manifest.json' in item['path'] or item['path'].endswith('/dev2915.cbound.json')):
            metadata[item['path']] = (*captured(item, 'existing_index_metadata'), item)

    def batch_meta(batch, filename):
        matches = [v for p, v in metadata.items() if '/%s/' % batch in p and p.endswith('/' + filename)]
        if len(matches) != 1:
            raise ValueError('exact batch metadata match required: ' + batch + '/' + filename)
        return matches[0]

    formal, formal_id = by_sha(source_plan['formal_plan']['sha256'], 'frozen_formal_plan')
    a_sha = '355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3'
    a_rows, a_headers, a_id = csv_rows(deployed[a_sha]['source'], 'A_frozen_train_target_rows',
                                    a_sha, ref(deployment_id, 'files sha256=' + a_sha))
    a = unique(a_rows, a_id)
    a_positions = {identity(r): i + 2 for i, r in enumerate(a_rows)}
    targets = {}
    for key, row in a.items():
        ids = json.loads(row['eligible_vehicle_track_ids_json'])
        if not isinstance(ids, list) or any(not isinstance(v, str) or not v for v in ids):
            raise ValueError('invalid registered target IDs, no coercion')
        same(len(ids), int(row['eligible_vehicle_target_count']), 'A target count/list', key)
        if len(ids) != len(set(ids)):
            ISSUES['duplicate_target'].append({'source': a_id, 'key': list(key), 'ids': ids})
        targets[key] = ids
    a_result, a_result_id = doc(HIST / 'task_A/outputs/full_v1_0_2_final/run_result.json', 'A_eligibility_definition')
    a_report, a_report_id = read(HIST / 'task_A/REPORT.md', 'A_original_target_semantics')

    train = []
    batch_summaries = []
    first_unassociated = []
    frozen_all = []
    for b in formal['batches']:
        batch = b['batch_id']
        ordinal = int(batch.rsplit('-', 1)[1])
        identities, ids_id = doc(b['identities']['path'], 'frozen_batch_identities', b['identities']['sha256'],
                                 ref(formal_id, 'batches batch_id=' + batch + '/identities'))
        keys = [(str(k[0]), int(k[1])) for k in identities]
        frozen_all.extend(keys)
        if len(keys) != len(set(keys)):
            ISSUES['duplicate_anchor'].append({'source': ids_id, 'duplicate_count': len(keys) - len(set(keys))})
        batch_rows = []
        sm = {}
        row_refs = {}
        bindings = {}
        binding_id = None
        extra_evidence = []
        if ordinal == 1:
            index, index_id = by_sha(source_plan['first_batch_reuse']['batch_index']['sha256'], 'batch1_original_index')
            prod, prod_id, _ = batch_meta(batch, 'production_manifest.json')
            sample, sample_id = doc(b['sample']['path'], 'batch1_fixed_start_token_sample', b['sample']['sha256'])
            artifacts = {PurePosixPath(r['path']).name: (r, i) for i, r in enumerate(index['artifacts'])
                         if '/scenarios/' in r['path'] and r['path'].endswith('.pkl')}
            same(len(artifacts), len(keys), 'batch1 indexed scenario count')
            if not isinstance(prod['list_inputs'], list) or len(prod['list_inputs']) != 1:
                raise ValueError('original batch1 manifest requires exactly one list_inputs entry')
            same(index['bound_list_sha256'], prod['list_inputs'][0]['sha256'], 'batch1 list binding')
            same(index['rows'], len(keys), 'batch1 rows')
            # Exact original sample start_token plus index filename is the only
            # per-anchor join available here. Never assign artifact order to A order.
            for i, s in enumerate(sample['anchors']):
                key = identity(s)
                name = 'sd_nuplan_v1.1_' + s['start_token'] + '.pkl'
                if name not in artifacts:
                    ISSUES['missing_source_artifact'].append({'batch': batch, 'key': list(key), 'name': name})
                    continue
                art, pos = artifacts[name]
                sm[key] = dict(art, recording_id=key[0], actual_anchor_timestamp_us=key[1], scenario_id=s['start_token'])
                row_refs[key] = [ref(sample_id, '/anchors/%d' % i), ref(index_id, '/artifacts/%d' % pos)]
                bindings[key] = s
            mapped_paths = {x['path'] for x in sm.values()}
            first_unassociated = [dict(r, evidence=ref(index_id, '/artifacts/%d' % i))
                                  for r, i in artifacts.values() if r['path'] not in mapped_paths]
            extra_evidence = [ref(index_id, '/'), ref(prod_id, '/')]
        else:
            scene_doc, scene_id, _ = batch_meta(batch, 'scene_manifest.json')
            prod, prod_id, _ = batch_meta(batch, 'production_manifest.json')
            sm = unique(scene_doc['scenes'], scene_id)
            pm = unique(prod['scenes'], prod_id)
            compare_keys(sm, pm, batch + ' scene/production identities')
            for key in set(sm) & set(pm):
                for field in ('path', 'sha256', 'scenario_id', 'export_name'):
                    same(sm[key].get(field), pm[key].get(field), batch + ' scene/production ' + field, key)
            row_refs = {identity(s): [ref(scene_id, '/scenes/%d' % i)] for i, s in enumerate(scene_doc['scenes'])}
            compare_keys(keys, sm, batch + ' frozen identities/scene manifest')
            extra_evidence = [ref(scene_id, '/'), ref(prod_id, '/')]
            if ordinal >= 6:
                cb, binding_id, _ = batch_meta(batch, 'conversion_binding.json')
                bindings = unique(cb['rows'], binding_id)
                compare_keys(keys, bindings, batch + ' frozen identities/conversion binding')
                for pos, s in enumerate(cb['rows']):
                    key = identity(s)
                    if key in row_refs:
                        row_refs[key].append(ref(binding_id, '/rows/%d' % pos))
                    if key in sm:
                        same(s['start_token'], sm[key]['scenario_id'], batch + ' start token/scenario ID', key)
                extra_evidence.append(ref(binding_id, '/'))

        for i, key in enumerate(keys):
            ar = a.get(key)
            if ar is None:
                ISSUES['missing_anchor'].append({'comparison': 'batch missing from A', 'key': list(key), 'batch': batch})
            cr = bindings.get(key)
            if cr and ar:
                for field in ('actual_anchor_token', 'member_path'):
                    same(cr[field], ar[field], batch + ' conversion/A ' + field, key)
                same(cr.get('expected_timestamps_sha256'), ar['model_timestamps_sha256'], batch + ' timestamps/A', key)
                same(json.loads(cr['eligible_vehicle_track_ids_json']), targets[key], batch + ' target ID order/A', key)
                same(int(cr['eligible_vehicle_target_count']), len(targets[key]), batch + ' target count/A', key)
            sr = sm.get(key)
            provenance = [ref(ids_id, '/%d' % i)] + row_refs.get(key, [])
            if ar:
                provenance.append(ref(a_id, 'CSV data row %d' % a_positions[key]))
            row = {'split': 'train', 'batch_id': batch, 'recording_id': key[0],
                   'actual_anchor_timestamp_us': key[1], 'anchor_id': ar.get('anchor_id') if ar else None,
                   'actual_anchor_token': ar.get('actual_anchor_token') if ar else None,
                   'source_member_path': ar.get('member_path') if ar else None,
                   'scenario_id': sr.get('scenario_id') if sr else None,
                   'source': {'path': sr.get('path') if sr else None, 'sha256': sr.get('sha256') if sr else None},
                   'target_ids': targets.get(key), 'registered_target_count': len(targets[key]) if key in targets else None,
                   'target_semantics': 'FROZEN_A_ELIGIBLE_VEHICLE_EXPECTATION_NOT_CURRENT_H5_MEASUREMENT',
                   'evidence': provenance}
            batch_rows.append(row)
        train.extend(batch_rows)
        s = summary(batch_rows)
        s.update(batch_id=batch, original_schema=prod.get('schema'), evidence=extra_evidence,
                 expected_scenes_from_formal=b['anchors'], expected_targets_from_formal=b['all_targets_per_model'])
        same(s['scenes'], b['anchors'], batch + ' formal scene count')
        same(s['registered_target_total'], b['all_targets_per_model'], batch + ' formal target count')
        batch_summaries.append(s)
    compare_keys(a, frozen_all, 'A versus full frozen batch identity union')
    train_by_key = unique(train, 'normalized train')
    if len(frozen_all) != len(set(frozen_all)):
        ISSUES['duplicate_anchor'].append({'source': 'frozen all batches', 'duplicate_count': len(frozen_all) - len(set(frozen_all))})
    paths = Counter(x['source']['path'] for x in train if x['source']['path'])
    ISSUES['duplicate_source_path'].extend({'path': k, 'count': v} for k, v in paths.items() if v > 1)

    dev_config_path = HIST / 'task_D/config/dev_conversion.actual.json'
    dev_config, dev_config_id = doc(dev_config_path, 'dev_registered_conversion_config',
                                   '3321a2cbc7fb3b73b261a120bcd4aea78b0cc8271a007bedd51b1c735f916d8e')
    b_path = HIST / dev_config['bindings']['locked_dev_anchor_manifest']
    b_rows, b_headers, b_id = csv_rows(b_path, 'B_frozen_dev_anchor_rows',
        dev_config['bindings']['locked_dev_anchor_manifest_sha256'], ref(dev_config_id, '/bindings'))
    bmap = unique(b_rows, b_id)
    dev_cb, dev_cb_id, _ = metadata[dev_config['bindings']['c_bound_dev_list']]
    cmap = unique(dev_cb['rows'], dev_cb_id)
    dev_prod, dev_prod_id, _ = metadata[dev_config['dev']['output'] + '/production_manifest.json']
    dev_reconciliation, dev_recon_id = doc(HIST / 'task_D/reports/server/dev_final_reconciliation.json',
                                         'existing_dev_conversion_reconciliation')
    compare_keys(bmap, cmap, 'B dev anchors versus dev cbound')
    if not isinstance(dev_prod['list_inputs'], list) or len(dev_prod['list_inputs']) != 1:
        raise ValueError('original dev manifest requires exactly one list_inputs entry')
    same(dev_prod['list_inputs'][0]['sha256'], dev_config['bindings']['c_bound_dev_list_sha256'], 'dev manifest/cbound')
    same(dev_cb['source_csv_sha256'], dev_config['bindings']['locked_dev_anchor_manifest_sha256'], 'dev cbound/B SHA')
    dev = []
    dev_pos = {identity(r): i for i, r in enumerate(dev_cb['rows'])}
    for i, br in enumerate(b_rows):
        key = identity(br); cr = cmap.get(key)
        if cr:
            for field, bf in (('actual_anchor_token','canonical_actual_anchor_token'),('member_path','canonical_member_path'),
                              ('start_token','start_token'),('expected_timestamps_sha256','sampled_81_timestamps_sha256')):
                same(cr[field], br[bf], 'dev cbound/B ' + field, key)
        dev.append({'split': 'dev', 'batch_id': 'dev2915', 'recording_id': key[0],
                    'actual_anchor_timestamp_us': key[1], 'anchor_id': br['anchor_id'],
                    'actual_anchor_token': br['canonical_actual_anchor_token'],
                    'source_member_path': br['canonical_member_path'],
                    'registered_start_token': cr.get('start_token') if cr else None,
                    'scenario_id': None, 'source': {'path': None, 'sha256': None},
                    'registered_scene_root': dev_config['dev']['output'],
                    'target_ids': None, 'registered_target_count': None,
                    'target_semantics': 'NO_TARGET_ID_OR_TARGET_COUNT_FIELD_IN_B_OR_DEV_CBOUND',
                    'evidence': [ref(b_id, 'CSV data row %d' % (i + 2)),
                                 ref(dev_cb_id, '/rows/%d' % dev_pos[key])] if cr else [ref(b_id, 'CSV data row %d' % (i + 2))]})

    # Preserve accepted boundary references, not approval booleans or new approvals.
    historical = {'status': STATUS, 'source_plan': ref(source_plan_id, '/'),
        'source_213_risk_existing': source_plan['recovery_contract']['source_213_risk'],
        'not_reinvestigated': True, 'runtime_drift_records': []}
    registry, registry_id = doc(FINAL / 'PRODUCTION_REVALIDATION_REGISTRY.json', 'historic_revalidation_registry',
                               '4f577864e8b49d7ea4cfa5a08ff16e616fedee75b2fc1a994636ff6b190824cc')
    for row in registry['entries']:
        old, old_id = by_sha(row['record']['sha256'], 'accepted_historic_runtime_drift')
        historical['runtime_drift_records'].append({'batch': old['batch_id'], 'recording_id': old['recording_id'],
            'evidence': ref(old_id, '/'), 'registry_evidence': ref(registry_id, '/entries'),
            'difference_original': old['difference'], 'old_commit_and_old_pass_edited': old['old_commit_and_old_pass_edited']})
    for sha, role in [(source_plan['first_batch_reuse']['corrected_gate_evidence']['sha256'],'batch1_accepted_corrected_gate'),
                      (source_plan['first_batch_reuse']['scene_identity_evidence']['sha256'],'batch1_accepted_identity_evidence')]:
        _, eid = by_sha(sha, role)
        historical.setdefault('batch1_accepted_references', []).append(ref(eid, '/'))
    for item in source_plan['completed_batch_evidence']:
        _, eid = by_sha(item['sha256'], 'accepted_batch_1_to_5_history')
        historical.setdefault('completed_history_references', []).append(ref(eid, '/'))
    final_doc, final_id = doc(ROOT / 'task_D_recovery_morning_snapshot_20261026/evidence/files/runtime/task_D_batch6_recovery_v0_5_attempt1/FINAL.json',
                            'completed_batches_6_to_20_receipt', '1e1cbe3060ab505bac774904dc18853b597789763743251ace3ac5e5c1a9e159')
    historical['completed_6_to_20'] = ref(final_id, '/')

    # Mechanical budget/callsite extraction. No function from these files executes.
    extracts = []
    for name, selectors in [('h5_budget.py', {'Budget','AccountedControl'}), ('h5_cli.py', {'dispatch'}),
         ('h5_parent.py', {'run_recording'}), ('runtime_contract.py', {'no_writers'}),
         ('h5_native.py', {'checker_rows','build_recording'}), ('shared_budget.py', {'evaluate'}),
         ('h5_contract.py', {'validate_candidate'}), ('ledger_client.py', {'call','reserve'})]:
        extracts.extend(excerpt(CAND / name, 'unchanged_H5_execution_code', selectors))
    scheduler_path = HIST / 'task_C_v1_2/code/cross_stage_ledger.py'
    extracts.extend(excerpt(scheduler_path, 'bound_production_scheduler_source', {'reserve','close_held'},
                           '81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f'))
    code_facts = {'status': STATUS, 'execution_performed': False,
        'future_forecast': {'scope': 'current supplied registry recordings only',
            'components': ['unreserved publication','unreserved runtime','remaining parent control slots','initial directory allowance'],
            'future_by_stage_argument': "{'autobot_h5':future+dirs}",
            'next_by_stage_argument': "{'autobot_h5':next_bytes}",
            'separate_dev_future_computed_when_split_train': False,
            'later_unreserved_stages_computed': False,
            'existing_other_stage_obligations': 'collect includes registered existing reservations/artifacts; evaluate loops cfg budgets, absent future stage defaults 0'},
        'parent_control': {'reserve_location': 'AccountedControl.store in H5 parent, before each control file write',
            'budget_refresh': 'Budget.check(size) before control reserve',
            'success_minimum_file_slots': '11 * len(registry.recordings) + 2',
            'worker_launch_order': 'Popen -> exact identity -> store(launch) -> communicate(encoded request)',
            'no_writers_order': 'after communicate successful wait, process/stdout/stderr/prepared control records and check_prepared',
            'scheduler_reserve_quiescence_check': 'none in exact bound LedgerScheduler.reserve; transaction project/disk checks only',
            'runtime_close_quiescence_check': 'parent no_writers plus scheduler close_held process references / 2 second stable tree',
            'runtime_measured_event_this_task': None},
        'native_processing': {'per_scene_baseline': 'ds.postprocess(ds.process(ds.preprocess(original)))',
            'per_scene_observed_native_writer': 'with observer: index = ds.process_data_chunk(i)',
            'same_scene_processing_invocations': 2,
            'frozen_A_scan': 'checker_rows reads full A once per recording before scene loop',
            'runtime_H5_or_SDK_called': False},
        'excerpts': [{k:v for k,v in x.items() if k != 'source'} for x in extracts]}

    all_rows = train + dev
    per_rec = []
    for split in ('train','dev'):
        groups = defaultdict(list)
        for row in all_rows:
            if row['split'] == split: groups[row['recording_id']].append(row)
        for rec, rows in sorted(groups.items()):
            per_rec.append(dict(summary(rows), split=split, recording_id=rec,
                                batch_ids=sorted({r['batch_id'] for r in rows})))
    train_stats, dev_stats = summary(train), summary(dev)
    same(train_stats['scenes'],69149,'train expected scene total')
    same(train_stats['registered_target_total'],705826,'train expected target total (not used to fill data)')
    same(dev_stats['scenes'],2915,'dev expected anchor total')
    gaps = [{'scope':'batch1 non-sample anchors', 'count':sum(r['source']['path'] is None for r in train if r['batch_id'].endswith('0001')),
             'fields':['scenario_id','source.path associated with anchor','source.sha256 associated with anchor'],
             'known':'Original batch_index has every scenario path/SHA; frozen identities and A have anchors/targets. Only fixed 8-anchor sample supplies explicit start_token join in selected JSON.',
             'not_a_gap':'Absence of a newer file named scene_manifest or conversion_binding is not itself a scientific blocker.'},
            {'scope':'dev','count':len(dev),'fields':['target_ids','registered_target_count','per-anchor source.path','per-anchor source.sha256','actual scenario_id'],
             'known':'B and cbound provide anchors/start_tokens; manifest and reconciliation bind root/counts/mapping summaries, not individual scene SHA or H5 targets.'}]
    header_info = {'status': STATUS, 'A': {'input_id':a_id,'header':a_headers,'rows':len(a_rows),
        'unique_anchors':len(a),'target_id_column':'eligible_vehicle_track_ids_json',
        'target_count_column':'eligible_vehicle_target_count','target_list_sum':sum(len(v) for v in targets.values()),
        'target_count_sum':sum(int(r['eligible_vehicle_target_count']) for r in a_rows),
        'semantics_reference':ref(a_report_id,'full final results / shared eligibility'),
        'eligibility_namespace':a_result['eligibility_cache_namespace'],'not_current_H5_measurement':True},
        'B': {'input_id':b_id,'header':b_headers,'rows':len(b_rows),'unique_anchors':len(bmap),
              'target_id_column':None,'target_count_column':None,'targets':None},
        'dev_cbound': {'input_id':dev_cb_id,'row_fields':sorted(set().union(*(r.keys() for r in dev_cb['rows']))),
                       'targets':None,'root_evidence':ref(dev_config_id,'/dev/output'),
                       'reconciliation':ref(dev_recon_id,'/outputs')}}
    result = {'status':STATUS,'approved':False,'production_authorized':False,'h5_build_authorized':False,
        'train':train_stats,'dev':dev_stats,'batch_summaries':batch_summaries,
        'issues_counts':{k:len(v) for k,v in ISSUES.items()},'input_scene_bytes_read':0,
        'batch1_unassociated_index_files':len(first_unassociated),
        'registered_targets_are_existing_expectations':True,'native_target_revalidation':False,
        'source_SHA_semantics':'Historical/index recorded SHA only; no scene file read or current-byte attestation.',
        'per_recording_summary':'RECORDING_SUMMARY.json','gaps':'MISSING_FIELDS.json',
        'historical_boundary_policy':'Existing accepted runtime drift and 213-scene boundary referenced unchanged, not re-investigated.',
        'server_operations':0,'budget_execution':False}
    for split, rows in [('train',train),('dev',dev)]:
        groups = defaultdict(list)
        for row in rows:groups[row['recording_id']].append(row)
        put('PARTIAL_REGISTRY_'+split.upper()+'.json', {'schema':'h5-native-baseline-inputs-partial-draft-v1',
            'status':STATUS,'approved':False,'production_authorized':False,'split':split,
            'source_manifest':'INPUT_MANIFEST.json','summary':summary(rows),
            'recordings':[{'recording_id':k,'scenes':v} for k,v in sorted(groups.items())]})
    put('BATCH1_UNASSOCIATED_SOURCE_ARTIFACTS.json', {'status':STATUS,'artifacts':first_unassociated,
        'note':'Recorded file hashes retained. No artifact-order-to-anchor-order inference.'})
    put('RECORDING_SUMMARY.json', {'status':STATUS,'rows':per_rec})
    put('SCHEMA_AND_TARGET_FIELDS.json', header_info)
    put('HISTORICAL_BOUNDARIES.json', historical)
    put('MISSING_FIELDS.json', {'status':STATUS,'items':gaps})
    put('ISSUES.json', {'status':STATUS,'lists':dict(ISSUES),'key_comparisons':CHECKS})
    put('BUDGET_CODE_FACTS.json', code_facts)
    text='\n\n'.join('%s\nSHA256 %s\n%s' % (x['path'],x['sha256'],x['source']) for x in extracts)
    with (OUT/'BUDGET_CODE_EXCERPTS.txt').open('x',encoding='utf-8',newline='\n') as f:f.write(text+'\n')
    put('SUMMARY.json', result)
    # Rehash every actual input, not any path merely contained in a JSON reference.
    for item in INPUTS:
        current = digest(Path(item['path']).read_bytes())
        if current != item['sha256']:raise ValueError('source changed by end: '+item['path'])
        item['end_sha256']=current
    put('INPUT_MANIFEST.json', {'status':STATUS,'inputs':INPUTS,'all_input_bytes_unchanged':True,
        'actual_local_reads_only':True,'references_not_followed':'scene/pkl/DB paths are strings only'})
    check={'status':'LOCAL_METADATA_PARSE_COMPLETED','started_ns':started,'finished_ns':time.time_ns(),
        'python':sys.version,'executable':sys.executable,'inputs':len(INPUTS),'all_input_sha_reverified':True,
        'train_scenes':train_stats['scenes'],'train_registered_targets':train_stats['registered_target_total'],
        'dev_scenes':dev_stats['scenes'],'dev_targets':None,'issues_counts':result['issues_counts'],
        'no_network_no_sdk_no_db_no_pkl':True,'not_execution_authorization':True}
    # Basic output parse checks only; no import or execution of H5 candidate.
    for path in sorted(OUT.glob('*.json')):
        value=json.loads(path.read_text(encoding='utf-8'))
        def no_approval(x):
            if isinstance(x,dict):
                for k,v in x.items():
                    if k in ('approved','production_authorized','h5_build_authorized','server_execution_approved') and v is True:
                        raise ValueError('unexpected authorization in draft: '+str(path))
                    no_approval(v)
            elif isinstance(x,list):
                for v in x:no_approval(v)
        no_approval(value)
    put('PARSE_RECEIPT.json',check)
    files=[{'path':str(p.relative_to(OUT)).replace('\\','/'),'bytes':p.stat().st_size,'sha256':digest(p.read_bytes())}
           for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='FILES.json']
    put('FILES.json', {'status':STATUS,'files':files})
    print(json.dumps(check,ensure_ascii=True,sort_keys=True))
    print('FILES_SHA256='+digest((OUT/'FILES.json').read_bytes()))


if __name__ == '__main__':
    main()
