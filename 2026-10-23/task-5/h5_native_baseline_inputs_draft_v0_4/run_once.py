"""Local fixed-input preparation, two independent one-shot summary reads, evidence freeze."""
import csv, difflib, gzip, hashlib, io, json, subprocess, sys, time
from pathlib import Path

OUT = Path(__file__).resolve().parent; ROOT = OUT.parent
PRIOR = ROOT / 'h5_native_baseline_inputs_draft_v0_3'
RAW = ROOT / 'readonly_h5_four_indices_20261027'
PYTHON = r'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
INPUTS = []

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def read(path, expected=None):
    p = Path(path); before = p.stat(); raw = p.read_bytes(); after = p.stat(); digest = sha(raw)
    if expected is not None and digest != expected:
        raise RuntimeError('input hash mismatch: ' + str(p))
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise RuntimeError('input changed while reading: ' + str(p))
    INPUTS.append({'path': str(p.resolve()), 'sha256': digest, 'bytes': len(raw),
                   'read_ns': time.time_ns(), 'mtime_ns': after.st_mtime_ns})
    return raw

def pairs(items):
    result = {}
    for k, v in items:
        if k in result:
            raise ValueError('duplicate JSON key ' + k)
        result[k] = v
    return result

def doc(path, expected=None):
    return json.loads(read(path, expected).decode('utf-8-sig'), object_pairs_hook=pairs)

def put(name, value):
    raw = value if type(value) is bytes else (json.dumps(value, ensure_ascii=True, separators=(',', ':'), allow_nan=False) + '\n').encode('ascii')
    with (OUT / name).open('xb') as f:
        f.write(raw)
    return sha(raw)

def identity(row):
    return row['recording_id'], int(row['actual_anchor_timestamp_us'])

def prepare():
    budget_root = ROOT / 'autobot_native_baseline_h5_candidate_v0_3'
    budget_manifest = doc(budget_root / 'FILES.json', '3895d933d2f97722d378973aad327c932f30070ffdde8fa60735ab0583afed53')
    for name in ('future_obligations.py', 'h5_budget.py', 'h5_cli.py', 'h5_contract.py'):
        entry = budget_manifest['files'][name]
        read(budget_root / name, entry['sha256'] if type(entry) is dict else entry)
    v3 = doc(PRIOR / 'FILES.json', '544bfbb862631f7e0797f561c26fd8bcd75c426aa0efb4308617e91a27cc3060')['files']
    core = read(OUT / 'restricted_core.py', '9dc752b4c18768cec4e614fb52cd1bc7cbec8fee29dd4257956e8c2aa7ebda3f')
    if core != read(PRIOR / 'restricted_indices.py', v3['restricted_indices.py']['sha256']):
        raise RuntimeError('restricted core not byte-identical')
    # All four raw index bytes remain SHA-bound; only the two summaries are unpickled.
    expected = ['c0a6723d36ab5bdfc1013df482a9d45037351adf05e4c29174a0fbec49d59fd3',
                'ddd3190c8f4d74f481e69cc07fd2ebbc8397edb70cf0384b26448f4a48cac30d',
                'b8ade8236e6eedce147637ab1aafb3437bf483c8e02cfffb88fee4c816d7fac2',
                '6cb6175cb24f4915912c255d8145cd7099cceaf1d0428f419c8856dd696a1048']
    readback = doc(RAW / 'READBACK.json', '60c6152b8b96c05462a3d70960840094f799e9734dea8e0de5a7864d6a7b2284')
    total = 0
    for i, r in enumerate(readback['records']):
        raw = read(RAW / r['local_path'], expected[i]); total += len(raw)
        if r['sha256'] != expected[i] or len(raw) > 128 * 1024**2:
            raise RuntimeError('fixed index binding/cap')
    if len(readback['records']) != 4 or total > 256 * 1024**2:
        raise RuntimeError('aggregate input cap')
    source = doc(ROOT / 'h5_native_baseline_inputs_draft_v0_1/INPUT_MANIFEST.json', '6fdf66b1b7dfaa878c61cda7f84b6d32cf602150f1d100b6c4c11229dffead32')
    byid = {r['id']: r for r in source['inputs']}
    raw_refs = {i: read(byid[i]['path'], byid[i]['sha256']) for i in ('I049', 'I062', 'I066', 'I067', 'I088')}
    train = doc(PRIOR / 'PARTIAL_REGISTRY_TRAIN.json', v3['PARTIAL_REGISTRY_TRAIN.json']['sha256'])
    dev = doc(PRIOR / 'PARTIAL_REGISTRY_DEV.json', v3['PARTIAL_REGISTRY_DEV.json']['sha256'])
    tr = [s for r in train['recordings'] for s in r['scenes']]
    dv = [s for r in dev['recordings'] for s in r['scenes']]
    first = {identity(s): s for s in tr if s['batch_id'] == 'train-s02-batch-0001'}
    if len(first) != 1416:
        raise RuntimeError('frozen first batch count')
    csv_a = csv.DictReader(io.StringIO(gzip.decompress(raw_refs['I062']).decode('utf-8-sig'), newline=''))
    a = {}; target_total = 0
    for line, row in enumerate(csv_a, 2):
        key = identity(row)
        if key in a:
            raise RuntimeError('duplicate A identity')
        targets = json.loads(row['eligible_vehicle_track_ids_json'])
        if len(targets) != len(set(targets)) or len(targets) != int(row['eligible_vehicle_target_count']):
            raise RuntimeError('A target field inconsistent')
        a[key] = {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                  'actual_anchor_token': row['actual_anchor_token'], 'A_target_ids': targets,
                  'evidence': {'input_id': 'I062', 'sha256': byid['I062']['sha256'], 'csv_line': line}}
        target_total += len(targets)
    if set(a) != {identity(s) for s in tr} or target_total != 705826:
        raise RuntimeError('A/prior identity or registered count mismatch')
    for s in tr:
        if a[identity(s)]['A_target_ids'] != s['target_ids']:
            raise RuntimeError('prior A target field changed')
    samples = json.loads(raw_refs['I067'])['anchors']
    for s in samples:
        key = identity(s)
        if key not in first or a[key]['actual_anchor_token'] != s['actual_anchor_token']:
            raise RuntimeError('frozen 8 sample mismatch')
        a[key]['start_token'] = s['start_token']
        a[key]['sample_evidence'] = {'input_id': 'I067', 'sha256': byid['I067']['sha256']}
    b = {}; csv_b = csv.DictReader(io.StringIO(raw_refs['I088'].decode('utf-8-sig'), newline=''))
    for line, row in enumerate(csv_b, 2):
        key = identity(row)
        if key in b:
            raise RuntimeError('duplicate B identity')
        b[key] = {'recording_id': key[0], 'actual_anchor_timestamp_us': key[1],
                  'actual_anchor_token': row['canonical_actual_anchor_token'], 'start_token': row['start_token'],
                  'evidence': {'input_id': 'I088', 'sha256': byid['I088']['sha256'], 'csv_line': line}}
    cbound = json.loads(raw_refs['I049'])['rows']; cbkeys = set()
    for r in cbound:
        key = identity(r)
        if key in cbkeys or key not in b or r['actual_anchor_token'] != b[key]['actual_anchor_token'] or r['start_token'] != b[key]['start_token']:
            raise RuntimeError('B/cbound explicit field mismatch')
        cbkeys.add(key); b[key]['evidence']['cbound_sha256'] = byid['I049']['sha256']
    if set(b) != cbkeys or set(b) != {identity(s) for s in dv}:
        raise RuntimeError('B/cbound/prior identity closure')
    artifacts = json.loads(raw_refs['I066'])['artifacts']
    scene_shas = {r['path']: r['sha256'] for r in artifacts if r['path'].endswith('.pkl') and '/scenarios/' in r['path']}
    if len(scene_shas) != 1416:
        raise RuntimeError('first batch scene SHA count')
    bindings = {'status': 'DRAFT_NOT_EXECUTION_AUTHORIZATION', 'production_authorized': False, 'summaries': {}}
    for split, i, registry, anchors in (('train', 0, list(first.values()), [a[k] for k in first]), ('dev', 2, dv, list(b.values()))):
        mapping_name = 'index_%d_metadata.json' % (i + 1)
        mapping = doc(PRIOR / mapping_name, v3[mapping_name]['sha256'])
        result = doc(PRIOR / ('index_%d_result.json' % (i + 1)), v3['index_%d_result.json' % (i + 1)]['sha256'])
        if result['status'] != 'PARSED_RESTRICTED' or result['sha256'] != expected[i + 1]:
            raise RuntimeError('mapping output was not accepted from fixed raw index')
        existing = {s['source']['path']: list(identity(s)) for s in registry if s['source']['path'] is not None}
        context = {'split': split, 'server_root': str(Path(readback['records'][i]['path']).parent).replace('\\', '/'),
                   'scene_shas': scene_shas if split == 'train' else {}, 'anchors': anchors,
                   'existing_path_anchors': existing, 'expected_mapping_rows': len(mapping)}
        # The source is a POSIX path even on this Windows host.
        from pathlib import PurePosixPath
        context['server_root'] = str(PurePosixPath(readback['records'][i]['path']).parent)
        h = put(split + '_context.json', context)
        bindings['summaries'][split] = {'summary_path': str(RAW / readback['records'][i]['local_path']),
            'summary_sha256': expected[i], 'mapping_json': str(PRIOR / mapping_name),
            'mapping_json_sha256': v3[mapping_name]['sha256'], 'mapping_raw_sha256': expected[i + 1],
            'context_file': split + '_context.json', 'context_sha256': h}
    put('RUN_BINDINGS.json', bindings)
    put('INPUT_MANIFEST.json', {'files': INPUTS, 'only_summary_indices_to_parse': [0, 2],
        'mapping_unpickle_count': 0, 'sdk_imports': 0, 'scene_reads': 0, 'network_actions': 0})
    return train, dev, v3

def invoke(label):
    argv = [PYTHON, '-B', '-I', '-S', str(OUT / 'identity_projection.py'), label]
    started = time.time_ns(); mono = time.monotonic()
    child = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    timed_out = False
    try:
        out, err = child.communicate(timeout=180)
    except subprocess.TimeoutExpired:
        timed_out = True; child.kill(); out, err = child.communicate(timeout=5)
    put(label + '.stdout.txt', out); put(label + '.stderr.txt', err)
    result = {'label': label, 'argv': argv, 'pid': child.pid, 'exit_code': child.returncode,
              'timeout': timed_out, 'started_ns': started, 'finished_ns': time.time_ns(),
              'elapsed_seconds': time.monotonic() - mono, 'stdout_bytes': len(out), 'stderr_bytes': len(err),
              'stdout_sha256': sha(out), 'stderr_sha256': sha(err), 'retry_count': 0}
    put(label + '.receipt.json', result); print(json.dumps(result), flush=True)
    return result

def finalize(train, dev, receipts, code_before):
    split_results = {}; issues = []; proof_rows = []
    for split, reg in (('train', train), ('dev', dev)):
        target = OUT / (split + '_projection.json')
        projection = doc(target) if target.exists() else None
        projection_sha = sha(target.read_bytes()) if projection is not None else None
        rows = [s for r in reg['recordings'] for s in r['scenes']]; by_identity = {identity(s): s for s in rows}
        previous_coverage = sum(s['source']['path'] is not None for s in rows)
        new = 0; preserved = 0
        if projection is not None:
            for relation in projection['relations']:
                if relation['status'] not in ('JOINED', 'EXISTING_LINK_CONFIRMED_ONLY'):
                    issues.append({'split': split, **relation}); continue
                key = tuple(relation['identity']); row = by_identity[key]
                source = {'path': relation['source_path'], 'sha256': relation['source_sha256']}
                if row['source']['path'] is not None:
                    if row['source'] != source:
                        raise RuntimeError('existing source would change')
                    preserved += 1
                else:
                    row['source'] = source; new += 1
                    # scenario_id is not inferred from mapping filename.
                row['summary_association_evidence'] = {'projection_path': str(target), 'projection_sha256': projection_sha,
                    'summary_key': relation['summary_key'], 'status': relation['status'], 'rules': relation.get('evidence', [])}
                proof_rows.append({'split': split, **relation})
            for key in projection['mapping_only_keys']:
                issues.append({'split': split, 'status': 'MAPPING_WITHOUT_SUMMARY', 'mapping_key': key})
        result_path = OUT / (split + '_result.json')
        result = doc(result_path) if result_path.exists() else {'status': 'NO_RESULT', 'known_receipt': next((x for x in receipts if x['label'] == split), None)}
        split_results[split] = {'parse': result, 'recordings': len(reg['recordings']), 'registered_anchors': len(rows),
            'previous_source_path_coverage': previous_coverage, 'new_source_path_associations': new,
            'existing_links_confirmed': preserved, 'source_path_coverage': sum(s['source']['path'] is not None for s in rows),
            'source_path_and_sha_coverage': sum(bool(s['source']['path'] and s['source']['sha256']) for s in rows),
            'registered_target_count': sum(s['registered_target_count'] for s in rows) if split == 'train' else None,
            'summary_native_target_count': None}
        reg['status'] = 'DRAFT_NOT_EXECUTION_AUTHORIZATION'; reg['production_authorized'] = False
        reg['current_index_parse_evidence'] = {'directory': str(OUT), 'new_source_associations': new,
            'no_scene_reads': True, 'no_native_eligibility_inference': True, 'production_authorized': False}
        put('PARTIAL_REGISTRY_' + split.upper() + '.json', reg)
    put('ASSOCIATIONS.json', {'status': 'DRAFT_NOT_EXECUTION_AUTHORIZATION', 'production_authorized': False, 'rows': proof_rows})
    put('CONFLICTS_AND_MISSING.json', {'rows': issues, 'dev_per_scene_sha': 'MISSING; no scene files opened',
        'dev_native_target_ids_and_count': None, 'summary_targets_are_not_native_eligibility': True})
    put('SUMMARY.json', {'status': 'DRAFT_NOT_EXECUTION_AUTHORIZATION', 'production_authorized': False,
        'splits': split_results, 'issue_rows': len(issues), 'budget_runtime_guard_ledger_changed': False,
        'SDK_H5_SSH_scene_operations': 0})
    for name, h in code_before.items():
        if sha((OUT / name).read_bytes()) != h:
            raise RuntimeError('code changed during fixed one-shot run')
    old_core = read(PRIOR / 'restricted_indices.py', code_before['restricted_core.py'])
    diff = '# restricted_core.py copied byte-for-byte from v0_3/restricted_indices.py; no unpickler changes\n'
    for name in ('identity_projection.py', 'run_once.py'):
        diff += ''.join(difflib.unified_diff([], (OUT / name).read_text(encoding='utf-8').splitlines(True), fromfile='/dev/null', tofile='v0_4/' + name))
    put('FINAL.diff', diff.encode('utf-8'))
    unchanged = []
    # Recheck every input consumed here; does not execute any old budget/H5 code.
    for r in json.loads((OUT / 'INPUT_MANIFEST.json').read_text(encoding='ascii'))['files']:
        if sha(Path(r['path']).read_bytes()) != r['sha256']:
            raise RuntimeError('original input changed at finish ' + r['path'])
        unchanged.append({'path': r['path'], 'sha256': r['sha256']})
    put('FINAL_UNCHANGED.json', {'input_files': unchanged, 'code_before': code_before,
        'code_after': {n: sha((OUT / n).read_bytes()) for n in code_before},
        'restricted_core_equal': old_core == (OUT / 'restricted_core.py').read_bytes(),
        'find_class_dtype_BUILD_limits_unchanged': True})
    put('FILES.json', {'files': {p.name: {'sha256': sha(p.read_bytes()), 'bytes': p.stat().st_size}
                               for p in sorted(OUT.iterdir()) if p.is_file() and p.name != 'FILES.json'},
                       'status': 'DRAFT_NOT_EXECUTION_AUTHORIZATION'})
    print(json.dumps({'summary_file': str(OUT / 'SUMMARY.json'), 'FILES_sha256': sha((OUT / 'FILES.json').read_bytes()),
                     'train_new': split_results['train']['new_source_path_associations'],
                     'dev_new': split_results['dev']['new_source_path_associations'], 'issue_rows': len(issues)}), flush=True)

def main():
    if (OUT / 'RUN_BINDINGS.json').exists() or (OUT / 'EXECUTION.json').exists():
        raise RuntimeError('already prepared/executed; no automatic retry')
    names = ('restricted_core.py', 'identity_projection.py', 'run_once.py')
    code_before = {n: sha((OUT / n).read_bytes()) for n in names}
    for name in names:
        compile((OUT / name).read_bytes(), str(OUT / name), 'exec')
    train, dev, _ = prepare()
    receipts = [invoke('fixtures')]
    if receipts[0]['exit_code'] == 0 and not receipts[0]['timeout']:
        # Both fixed files are independent; each is attempted once, never repaired/retried here.
        receipts.extend([invoke('train'), invoke('dev')])
    put('EXECUTION.json', {'receipts': receipts, 'code_before': code_before, 'network_actions': 0,
        'summary_max_attempts_each': 1, 'mapping_unpickle_count': 0})
    finalize(train, dev, receipts, code_before)

if __name__ == '__main__':
    main()
