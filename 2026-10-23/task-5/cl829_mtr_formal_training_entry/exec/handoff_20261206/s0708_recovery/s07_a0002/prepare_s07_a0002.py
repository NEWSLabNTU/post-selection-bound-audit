"""CL829 WOMD 241, seeds 07/08: prepare one recovery attempt of a later seed in the same serial chain (template r1,
written 2026-12-07 21:0x). Rendered by make_s0708_recovery.py, which fills FACTS; runs on 241 under /usr/bin/python3 -I -S -B.

Authority: the user's standing rule of 2026-12-07 19:4x (handoff_20261206/recovery16/USER_INSTRUCTION_20261207_1944_S07_S08_MANUAL.md):
a CUDA launch timeout resumes from the last archived checkpoint as a new attempt, never a fresh rerun of trained epochs;
a first-batch out-of-memory failure with no new checkpoint waits for GPU1 memory and resumes from the same checkpoint.
Pattern: the first seed-06 resume (gpu1_queue_20261204/receipt_recovery_20261205/prepare_resume.py) and the later ones
(handoff_20261206/recovery16/prepare_resume16.py).

Cases, decided from the failed attempt's own run_failed event:
  advance  last_complete_checkpoint present: resume from it (must be the failed root's last lineage row, archived).
  zero     no checkpoint published by the failed attempt: resume from the previous origin if the failed attempt was a
           resume; if it was the seed's first training attempt with no checkpoint at all, the new attempt trains from
           epoch 0 again (nothing trained is repeated: no checkpoint exists).
Accepted failure types: AcceleratorError with "launch timed out", OutOfMemoryError with "CUDA out of memory". Anything
else stops here (assert) for a person to look at.
REHEARSE=True: writes only under a throwaway DEST, skips the failed-attempt evidence, and launches nothing; with
rehearse_case "advance" it uses the live root's last published checkpoint as a stand-in origin (resume path), with
"zero" it takes the no-checkpoint branch of a first attempt (new train attempt, registration appended).
Writes only under DEST. Sends no signal; starts no process.
"""
import hashlib, json, os, sys
from pathlib import Path

FACTS = json.loads('{"control": "nas_s07_a0002", "disposition": "Seed 20261007 attempt cl829-mtr-womd-s20261007-a0001 stopped with CUDA launch timed out (AcceleratorError, last step {\\"batch_idx\\": 1286, \\"epoch\\": 16, \\"global_step\\": 28836}); resume from its last archived checkpoint, epoch 15. Standing rule of the user, 2026-12-07 19:4x; no automatic restart loop.", "expect": {"case": "advance", "mode": "resume", "origin": {"checkpoint": "/home/thsxw/mtr_formal_241/runs/cl829-mtr-womd-s20261007-a0001/checkpoints/epoch=015-b6a6e619d7c534adf.ckpt", "epoch": 15, "global_step": 28515, "root_id": "cl829-mtr-womd-s20261007-a0001", "run_id": "6a6e619d7c534adf86f6778649030452", "sha256": "39721e01358afda33edbc373026be6e0ba6c5553eb15233226b00b7873474f81"}}, "failed_attempt": 1, "failed_run_id": "6a6e619d7c534adf86f6778649030452", "later_seeds": [20261008], "new_attempt": 2, "old_config_sha256": "770006333a04da818b4295f2f19f430bf315a23ac0db674361bb4a3e1a80147d", "old_control": "nas_cuda_recovery16", "old_driver": "run_three_seeds_nas.py", "old_package": "evo_nas_cuda_recovery16", "old_receipt_sha256": "0a5147ee614880b0beeda7f88ce1053586ffda1b0159632a9f6515cbdfb79df7", "old_work": "fr16", "package": "evo_nas_s07_a0002", "rehearse": false, "rehearse_case": null, "seed": 20261007, "tag": "s07_a0002", "work": "f702"}')

ROOT = Path('/home/thsxw/mtr_formal_241')
SEED, LATER = FACTS['seed'], FACTS['later_seeds']
OLD, DEST = ROOT / FACTS['old_package'], ROOT / FACTS['package']
OLD_WORK = ROOT / FACTS['old_work'] / ('s%d' % SEED)
FAILED_ID = 'cl829-mtr-womd-s%d-a%04d' % (SEED, FACTS['failed_attempt'])
FAILED = ROOT / 'runs' / FAILED_ID
IDENTITY = 'cl829-mtr-womd-s%d-a%04d' % (SEED, FACTS['new_attempt'])
REHEARSE = FACTS.get('rehearse', False)
RULE_VERSION = 'cl94-crossroot-v1'
BASIS = '有证据的基础设施中断'
PENDING = '__PENDING_DECISION__'


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def binding(p):
    return {'path': str(p), 'sha256': sha(p)}


def bound_json(b):
    assert sha(b['path']) == b['sha256'], b
    return json.loads(Path(b['path']).read_bytes())


def write(name, value):
    p = DEST / name
    with p.open('xb') as f:
        f.write((json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n').encode())
    return binding(p)


def lines(p):
    return [json.loads(l) for l in Path(p).read_bytes().splitlines() if l.strip()]


def failure_evidence():
    """The failed attempt's exit, run_failed event and case; returns (case, failure, exit, events_path, origin_or_None)."""
    failed_exit = json.loads((OLD_WORK / 'exit.json').read_bytes())
    assert failed_exit['exit_code'] != 0, failed_exit
    runs = [p for p in (FAILED / 'runs').iterdir()]
    assert len(runs) == 1 and runs[0].name == FACTS['failed_run_id'], runs
    events_path = runs[0] / 'run_events.jsonl'
    events = lines(events_path)
    failure, = [e for e in events if e.get('kind') == 'run_failed']
    stderr = (OLD_WORK / 'stderr.txt').read_text(errors='replace')
    if failure['type'] == 'AcceleratorError':
        assert 'launch timed out' in failure['message'] and 'launch timed out' in stderr, failure['message']
    elif failure['type'] == 'OutOfMemoryError':
        assert 'CUDA out of memory' in failure['message'] and 'CUDA out of memory' in stderr, failure['message']
    else:
        raise AssertionError('failure type outside the standing rule: %r' % failure['type'])
    last = failure['last_complete_checkpoint']
    if last is None:
        published = [r for r in lines(FAILED / 'RUN_LINEAGE.jsonl') if r['kind'] == 'checkpoint_complete'] \
            if (FAILED / 'RUN_LINEAGE.jsonl').is_file() else []
        assert not published, 'run_failed says no checkpoint but the lineage has one'
        return 'zero', failure, failed_exit, events_path, None
    rows = [r for r in lines(FAILED / 'RUN_LINEAGE.jsonl') if r['kind'] == 'checkpoint_complete']
    row = rows[-1]
    assert row['checkpoint_sha256'] == last['checkpoint_sha256'] and row['epoch'] == last['epoch'], (row, last)
    assert row['checkpoint_path'] == last['checkpoint_path'] and row['global_step'] == last['global_step']
    nxt = Path(row['checkpoint_path']).parent / ('epoch=%03d-%s.ckpt' % (row['epoch'] + 1, row['branch_id']))
    assert not nxt.exists() and not Path(str(nxt) + '.part').exists(), nxt
    archived = [e for e in events if e.get('kind') == 'nas_archive_complete' and e.get('checkpoint') == row['checkpoint_path']]
    assert archived, 'the origin checkpoint has no nas_archive_complete event'
    origin = {'root_id': FAILED_ID, 'checkpoint': row['checkpoint_path'], 'sha256': row['checkpoint_sha256'],
              'epoch': row['epoch'], 'global_step': row['global_step'], 'run_id': row['run_id']}
    return 'advance', failure, failed_exit, events_path, origin


def stand_in_origin():
    """REHEARSE only: the live root's last published checkpoint (read only)."""
    rows = [r for r in lines(FAILED / 'RUN_LINEAGE.jsonl') if r['kind'] == 'checkpoint_complete']
    row = rows[-1]
    return {'root_id': FAILED_ID, 'checkpoint': row['checkpoint_path'], 'sha256': row['checkpoint_sha256'],
            'epoch': row['epoch'], 'global_step': row['global_step'], 'run_id': row['run_id']}


def main():
    source = OLD / ('MTR_WOMD_S%d_NAS.json' % SEED)
    assert sha(source) == FACTS['old_config_sha256'], 'previous configuration changed'
    doc = json.loads(source.read_bytes())
    f = doc['fields']
    assert f['run_identity']['value'] == FAILED_ID and f['seed']['value'] == SEED
    previous_mode = 'resume' if doc['mtr'].get('restart') else 'train'
    if REHEARSE and FACTS.get('rehearse_case') == 'zero':
        case, failure, failed_exit, events_path, origin = 'zero', None, None, None, None
    elif REHEARSE:
        case, failure, failed_exit, events_path, origin = 'advance', None, None, None, stand_in_origin()
    else:
        case, failure, failed_exit, events_path, origin = failure_evidence()
    if case == 'zero' and previous_mode == 'resume':
        old_receipt = OLD / 'TARGET_NAS_PARSE_RECEIPT.json'
        assert sha(old_receipt) == FACTS['old_receipt_sha256']
        job, = [j for j in json.loads(old_receipt.read_bytes()) if j['seed'] == SEED]
        origin = job['resume']
    mode = 'train' if origin is None else 'resume'
    if FACTS.get('expect') is not None:
        assert {'case': case, 'mode': mode, 'origin': origin} == FACTS['expect'], (case, mode, origin)
    if origin is not None:
        receipt = json.loads(Path(origin['checkpoint'] + '.tensor_digests.json').read_bytes())
        assert Path(origin['checkpoint']).stat().st_size == Path(receipt['replica']).stat().st_size
        assert Path(origin['checkpoint'] + '.tensor_digests.json').read_bytes() == Path(receipt['replica'] + '.tensor_digests.json').read_bytes()
    assert not DEST.exists() and not (ROOT / 'runs' / IDENTITY).exists()
    DEST.mkdir(mode=0o700)
    (DEST / 'entry_evo').mkdir(mode=0o700)
    for name, want in f['entry_code_sha256']['value'].items():
        p = OLD / 'entry_evo' / name
        assert sha(p) == want
        with (DEST / 'entry_evo' / name).open('xb') as out:
            out.write(p.read_bytes())

    # Registration: append this attempt to the unchanged scientific registration (mtr_runtime.check_options :84-98).
    original = bound_json(doc['mtr']['registration'])
    prior = bound_json(bound_json(doc['mtr']['restart'])['evidence']['attempt_registration']) if previous_mode == 'resume' else original
    assert prior['attempt_ids'][-1] == FAILED_ID or FAILED_ID in original['attempt_ids'], prior['attempt_ids']
    assert IDENTITY not in prior['attempt_ids'] and BASIS in original['approved_restart_bases']
    continuation = dict(prior, attempt_ids=prior['attempt_ids'] + [IDENTITY])
    attempt_registration = write('registration_s%d_nas.json' % SEED, continuation)

    if mode == 'resume':
        evidence = {'attempt_registration': attempt_registration, 'completed_epoch': origin['epoch'],
                    'checkpoint_sha256': origin['sha256'], 'failed_attempt': FAILED_ID, 'parent_config': binding(source),
                    'disposition': FACTS['disposition']}
        if not REHEARSE:
            evidence.update(failed_exit=failed_exit, failure_events=binding(events_path),
                            failed_stderr=binding(OLD_WORK / 'stderr.txt'), failure=failure)
        else:
            evidence.update(rehearsal='stand-in origin from a live root; no failure; never launched')
        restart = write('restart_s%d_nas.json' % SEED, {'identity': original['identity'], 'attempt_id': IDENTITY,
                                                        'basis': BASIS, 'training_curve_used': False, 'evidence': evidence})
        parents = f['parent_roots']['value'] if isinstance(f['parent_roots']['value'], list) else []
        verification = f['verification_roots']['value'] if isinstance(f['verification_roots']['value'], list) else []
        f['parent_roots']['value'] = parents + [{'root_id': FAILED_ID, 'path': str(FAILED), 'lineage_sha256': sha(FAILED / 'RUN_LINEAGE.jsonl')}]
        if (FAILED / 'verification_records.jsonl').is_file():
            verification = verification + [binding(FAILED / 'verification_records.jsonl')]
        f['verification_roots']['value'] = verification
        assert f['approved_verification_rule_version']['value'] in (PENDING, RULE_VERSION)
        f['approved_verification_rule_version']['value'] = RULE_VERSION
        doc['mtr']['restart'] = restart
    else:
        assert previous_mode == 'train' and doc['mtr']['restart'] is None
        if IDENTITY not in original['attempt_ids']:
            doc['mtr']['registration'] = attempt_registration
    doc['mtr']['mount_status_path'] = str(ROOT / ('control/cl829-mtr-womd-s%d/mount_lost_a%04d.json' % (SEED, FACTS['new_attempt'])))

    app = bound_json(f['formal_run_application']['value'])
    mine, = [r for r in app['runs'] if r['run_identity'] == FAILED_ID]
    mine.update(run_identity=IDENTITY, output_dir=str(ROOT / 'runs' / IDENTITY),
                controlled_stop={'control_path': str(ROOT / ('control/cl829-mtr-womd-s%d/controlled_stop_a%04d.json' % (SEED, FACTS['new_attempt'])))})
    application = write('application_nas.json', app)

    documents = {}
    for seed in [SEED] + LATER:
        d = doc if seed == SEED else json.loads((OLD / ('MTR_WOMD_S%d_NAS.json' % seed)).read_bytes())
        d['fields']['formal_run_application']['value'] = application
        if seed == SEED:
            for key in ('run_identity', 'output_dir', 'controlled_stop'):
                d['fields'][key]['value'] = mine[key]
        documents[seed] = (d, write('MTR_WOMD_S%d_NAS.json' % seed, d))

    sys.path.insert(0, str(DEST / 'entry_evo'))
    import entry_checkpoint, entry_config, entry_ledger, entry_verification, lineage_check, mtr_runtime
    results = []
    for seed, (d, config) in documents.items():
        m = mode if seed == SEED else 'train'
        v = entry_config.resolve({k: value for k, value in d.items() if k != 'mtr'}, m)
        entry_config.check_flow(v, m, m)
        v['mtr'] = d['mtr']
        mtr_runtime.check_options(v, d['mtr'], m, {})
        entry_ledger.load_formal_application(v)
        r = {'seed': seed, 'mode': m, 'config': config, 'resolve': 'PASS', 'check_flow': 'PASS', 'mtr_check_options': 'PASS',
             'application_loader': 'PASS', 'replica': d['mtr']['replica'], 'binding_config_sha256': entry_checkpoint.binding_config_sha256(v)}
        if seed == SEED and m == 'resume':
            view = lineage_check.load_bound_roots(v['parent_roots'])
            starts = [x for x in view['rows'] if x['kind'] == 'run_start' and x.get('run_id') == origin['run_id'] and x.get('root_id') == origin['root_id']]
            start, = starts
            assert r['binding_config_sha256'] == start['binding_config_sha256'], 'scientific binding differs from the origin run'
            row = entry_checkpoint.resolve_resume(view, origin['root_id'], origin['checkpoint'], origin['sha256'], origin['run_id'])
            problems = entry_checkpoint.qualify_row(view, row, {k: start[k] for k in ('binding_config_sha256', 'manifest_sha256')})
            assert not problems, problems
            assert not lineage_check.check_structure(view['rows'])
            entry_verification.load_records(v['verification_roots'])
            r.update(resume=origin, scientific_binding_equal_to_parent=True, case=case)
        elif seed == SEED:
            r.update(case=case, registration_rebound=d['mtr']['registration'] == attempt_registration)
        results.append(r)
    write('TARGET_NAS_PARSE_RECEIPT.json', results)
    print('CL829_S0708_PREPARED', json.dumps(results, sort_keys=True))
    print('CL829_S0708_RECEIPT_SHA', sha(DEST / 'TARGET_NAS_PARSE_RECEIPT.json'))


if __name__ == '__main__':
    main()
