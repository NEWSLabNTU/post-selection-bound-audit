"""Read local preregistration metadata; run small, explicitly synthetic checks.

No network, SSH, real ZIP payload, database, model or GPU access.
This does not implement or certify the registered inference/extraction pipelines.
"""
import collections
import csv
import hashlib
import io
import json
import math
import pathlib
import stat
import zipfile
from datetime import datetime, timezone, timedelta

HERE = pathlib.Path(__file__).resolve().parent
RESEARCH = HERE.parent
DATA = RESEARCH.parent / '数据集'
EXTRACT = DATA / 'nuplan_v2_selective_extraction'
SPLIT = DATA / 'split_registration_v2'


def sha(path):
    with path.open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest() if hasattr(hashlib, 'file_digest') else sha39(handle)


def sha39(handle):
    digest = hashlib.sha256()
    for block in iter(lambda: handle.read(1024 * 1024), b''):
        digest.update(block)
    return digest.hexdigest()


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def file_meta(path):
    return {'path': str(path), 'bytes': path.stat().st_size, 'sha256': sha(path)}


def day_summary(items):
    days = sorted(set(r['vehicle_day'] for r in items))
    vehicles = collections.Counter(d.split('_veh-', 1)[1] for d in days)
    dates = collections.Counter(d[:10] for d in days)
    return {'recordings': len(items), 'vehicle_days': len(days), 'vehicles': len(vehicles),
            'calendar_dates': len(dates), 'largest_vehicle_days': max(vehicles.values()),
            'largest_date_vehicle_days': max(dates.values()),
            'days_on_vehicles_reused_across_days': sum(n for n in vehicles.values() if n > 1),
            'days_on_dates_with_multiple_vehicles': sum(n for n in dates.values() if n > 1),
            'cities': dict(sorted(collections.Counter(r['city'] for r in items).items()))}


def main():
    checks, manifest_files = [], []
    def check(name, passed, detail=None):
        checks.append({'name': name, 'passed': bool(passed), 'detail': detail})

    for base in [RESEARCH, EXTRACT]:
        manifest_path = base / 'FROZEN_MANIFEST_V1_2.json'
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        manifest_files.append(file_meta(manifest_path))
        for section in ['files', 'source_bindings', 'connection_evidence']:
            for item in manifest.get(section, []):
                path = pathlib.Path(item['path'])
                if not path.is_absolute():
                    path = base / path
                correct = path.is_file() and sha(path) == item['sha256']
                if 'bytes' in item:
                    correct = correct and path.stat().st_size == item['bytes']
                check('manifest:' + str(path), correct)
        sums = base / 'FROZEN_SHA256SUMS_V1_2.txt'
        for line in sums.read_text(encoding='utf-8').splitlines():
            digest, relative = line.split('  ', 1)
            check('checksum-index:' + str(base / relative), sha(base / relative) == digest)

    data_sets = {name: rows(SPLIT / 'splits' / (name + '_recordings.csv')) for name in
                 ['train_pool_v2', 'development_v2_full', 'development_v2_matched', 'confirmation', 'sealed20']}
    all_rows = rows(SPLIT / 'splits' / 'train_development_full_db_extraction_allowlist.csv')
    check('allowlist_exact_count', len(all_rows) == 6887)
    check('allowlist_unique_members', len({r['member_path'] for r in all_rows}) == 6887)
    check('allowlist_uncompressed_bytes', sum(int(r['uncompressed_db_bytes']) for r in all_rows) == 784557981696)
    check('allowlist_compressed_bytes', sum(int(r['compressed_member_bytes']) for r in all_rows) == 466668421030)
    for a, b in [('train_pool_v2','development_v2_full'), ('train_pool_v2','confirmation'),
                 ('development_v2_full','confirmation'), ('train_pool_v2','sealed20'),
                 ('development_v2_full','sealed20'), ('confirmation','sealed20')]:
        check('day-disjoint:' + a + ':' + b,
              not ({r['vehicle_day'] for r in data_sets[a]} & {r['vehicle_day'] for r in data_sets[b]}))
    check('matched_subset_full', {r['recording_id'] for r in data_sets['development_v2_matched']} <=
          {r['recording_id'] for r in data_sets['development_v2_full']})

    grouped = collections.defaultdict(list)
    for row in all_rows:
        grouped[row['recording_id']].append(row)
        components = row['member_path'].split('/')
        check('raw-path:' + row['member_path'], not row['member_path'].startswith('/') and
              not any(p in ('', '.', '..') for p in components) and '\\' not in row['member_path'])
    expected = data_sets['train_pool_v2'] + data_sets['development_v2_full']
    check('recording_identity_union', set(grouped) == {r['recording_id'] for r in expected})
    for recording in expected:
        members = grouped[recording['recording_id']]
        check('recording-count-bytes:' + recording['recording_id'],
              len(members) == int(recording['db_shards']) and
              sum(int(r['uncompressed_db_bytes']) for r in members) == int(recording['uncompressed_db_bytes']) and
              sum(int(r['compressed_member_bytes']) for r in members) == int(recording['compressed_member_bytes']))

    cities = collections.Counter(r['city'] for r in data_sets['confirmation'])
    folds = [sum(n // 5 + (f < n % 5) for n in cities.values()) for f in range(5)]
    check('confirmation_fold_counts', folds == [51,49,48,48,47], folds)
    check('absolute_t_quantile_index', math.ceil(.9875 * 10000) - 1 == 9874)
    check('four_parameter_union_bound', math.isclose(4 * (1 - .9875), .05))
    check('monte_carlo_gate_number', abs((.05 + 3 * math.sqrt(.05 * .95 / 2000)) - .06462) < .00001)

    # Counterexample: a valid Unix ZIP produced without an explicit S_IFREG bit.
    fake = io.BytesIO()
    with zipfile.ZipFile(fake, 'w') as archive:
        info = zipfile.ZipInfo('data/cache/train_boston/SYNTHETIC_ONLY.db')
        info.create_system = 3
        info.external_attr = 0o600 << 16
        archive.writestr(info, b'FAKE_BYTES_NOT_A_DATABASE')
    fake.seek(0)
    with zipfile.ZipFile(fake) as archive:
        info = archive.infolist()[0]
        unspecified_type = stat.S_IFMT(info.external_attr >> 16) == 0
        check('synthetic_zip_has_unspecified_unix_type', unspecified_type and not info.is_dir())

    # Selection overlap does not ensure that overlapping source clips agree in coverage.
    source_short = {'identity': ('fake_recording', 10000000), 'future_end_us': 12000000}
    source_long = {'identity': ('fake_recording', 10000000), 'future_end_us': 15000000}
    check('synthetic_anchor_coverage_counterexample', source_short['identity'] == source_long['identity'] and
          source_short['future_end_us'] != source_long['future_end_us'])

    # One actual parameter satisfies two status statements simultaneously.
    interval = (.002, .008)
    check('synthetic_interval_positive_and_small_overlap', interval[0] > 0 and
          -.01 < interval[0] and interval[1] < .01)

    cross = {}
    for a, b in [('train_pool_v2','confirmation'), ('development_v2_full','confirmation')]:
        ad = {r['vehicle_day'] for r in data_sets[a]}
        bd = {r['vehicle_day'] for r in data_sets[b]}
        av = {d.split('_veh-',1)[1] for d in ad}
        bv = {d.split('_veh-',1)[1] for d in bd}
        cross[a + ':' + b] = {'overlapping_vehicle_days': len(ad & bd),
                            'overlapping_vehicle_ids': len(av & bv),
                            'overlapping_calendar_dates': len({d[:10] for d in ad} & {d[:10] for d in bd})}

    frozen = [RESEARCH / 'EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md',
              RESEARCH / 'STAT_INFERENCE_REGISTRATION_V1.md', RESEARCH / 'FINAL_DECISION_TABLE_V1.md',
              EXTRACT / 'EXECUTOR_PROMPT_NUPLAN_V2_SELECTIVE_EXTRACTION_V1_2.md',
              SPLIT / 'split_registration_v2.json',
              SPLIT / 'splits' / 'train_development_full_db_extraction_allowlist.csv']
    results = {'created_at': datetime.now(timezone(timedelta(hours=8))).isoformat(),
               'scope': 'Local metadata and synthetic counterexamples only; no real ZIP or DB payloads.',
               'check_count': len(checks), 'failed_count': sum(not c['passed'] for c in checks),
               'checks_note': 'Counts include per-member path checks. Passing does not certify the study design.',
               'source_files': [file_meta(p) for p in frozen] + manifest_files,
               'metadata_summaries': {name: day_summary(items) for name,items in data_sets.items()},
               'cross_set_metadata': cross,
               'statistical_simulation_cost': {'outer_replicates_per_scenario':2000,
                    'inner_bootstrap_replicates':10000,'days':243,
                    'day_index_draws_per_scenario':2000*10000*243,
                    'note':'Indices can be shared by all four parameters; scenario count is not yet fixed.'},
               'demonstrations': {'valid_zip_can_omit_explicit_unix_file_type':unspecified_type,
                    'same_anchor_can_have_different_source_coverage':True,
                    'positive_and_small_effect_labels_are_not_exclusive':list(interval),
                    'synthetic_recordings_are_not_real_dataset_content':True},
               'not_executed':['full inference implementation','2000x10000 coverage simulation',
                               'actual extraction executable acceptance','SSH','real DB or ZIP payload reads'],
               'failed_checks': [c for c in checks if not c['passed']]}
    output = HERE / 'AUDIT_VALIDATION.json'
    with output.open('x',encoding='utf-8') as handle:
        json.dump(results,handle,ensure_ascii=False,indent=2)
        handle.write('\n')
    print(json.dumps({k:results[k] for k in ['check_count','failed_count','metadata_summaries',
                     'cross_set_metadata','statistical_simulation_cost','demonstrations']},ensure_ascii=False,indent=2))
    return int(bool(results['failed_count']))


if __name__ == '__main__':
    raise SystemExit(main())
