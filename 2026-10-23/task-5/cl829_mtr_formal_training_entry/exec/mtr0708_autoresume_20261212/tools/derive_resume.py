"""Write the documents of one resumed attempt and test them with the entry's own checks; starts nothing, uses no GPU.
Pattern: prepare_template.py of the 241 line (handoff_20261206/s0708_recovery), which prepared the real WOMD resumes.
usage: venv python -B derive_resume.py --order ORDER.json      (called by auto_resume_142.py; writes beside ORDER.json)
Only these things differ from the failed attempt's configuration: attempt identity, output folder, controlled-stop path, application,
parent roots, verification roots and rule version, the entry file mtr_runtime.py (registration block), restart record, mount-lost path.
All of them lie outside the scientific binding; the binding digest is recomputed by the entry code and must equal the origin run's."""
import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

PENDING, RULE, BASIS = '__PENDING_DECISION__', 'cl94-crossroot-v1', '有证据的基础设施中断'


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def bind(path):
    return {'path': str(path), 'sha256': sha(path)}


def bound(b):
    if sha(b['path']) != b['sha256']:
        raise ValueError('binding differs: ' + b['path'])
    return json.loads(Path(b['path']).read_bytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--order', type=Path, required=True)
    path = ap.parse_args().order
    order, here = json.loads(path.read_bytes()), path.parent
    f, origin = order['facts'], order['origin']
    runs = Path(f['runs'])
    new, failed = ['%s-a%04d' % (f['identity'], order[k]) for k in ('attempt', 'failed_attempt')]

    def write(name, value):
        with open(here / name, 'x', encoding='utf-8') as h:
            h.write(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + '\n')
        return bind(here / name)

    doc = bound(order['parent_config'])
    v = doc['fields']
    if v['run_identity']['value'] != failed or v['seed']['value'] != f['seed']:
        raise ValueError('the parent configuration is not the failed attempt')

    # registration: this attempt appended to the unchanged scientific registration
    original = bound(doc['mtr']['registration'])
    prior = bound(bound(doc['mtr']['restart'])['evidence']['attempt_registration']) if doc['mtr']['restart'] else original
    if prior['attempt_ids'][-1] != failed or new in prior['attempt_ids'] or BASIS not in original['approved_restart_bases']:
        raise ValueError('registration does not end with the failed attempt: %r' % (prior['attempt_ids'],))
    registration = write('registration.json', dict(prior, attempt_ids=prior['attempt_ids'] + [new]))
    doc['mtr']['restart'] = write('restart.json', {
        'identity': original['identity'], 'attempt_id': new, 'basis': BASIS, 'training_curve_used': False,
        'evidence': {'attempt_registration': registration, 'failed_attempt': failed, 'cause': order['cause'], 'stop': order['evidence'], 'origin': origin,
                     'archive': order['archive'], 'parent_config': order['parent_config'], 'resume_number': order['resume_number'], 'order': bind(path)}})
    doc['mtr']['mount_status_path'] = str(here / 'mount_lost.json')

    def listed(name):
        return v[name]['value'] if isinstance(v[name]['value'], list) else []

    parents, records, root = listed('parent_roots'), listed('verification_roots'), runs / failed
    if (root / 'RUN_LINEAGE.jsonl').is_file():
        parents = parents + [{'root_id': failed, 'path': str(root), 'lineage_sha256': sha(root / 'RUN_LINEAGE.jsonl')}]
    if (root / 'verification_records.jsonl').is_file():
        records = records + [bind(root / 'verification_records.jsonl')]
    v['parent_roots']['value'], v['verification_roots']['value'] = parents, records
    if v['approved_verification_rule_version']['value'] not in (PENDING, RULE):
        raise ValueError('verification rule version')
    v['approved_verification_rule_version']['value'] = RULE

    app = bound(v['formal_run_application']['value'])
    mine, = [r for r in app['runs'] if r['run_identity'] == failed]
    mine.update(run_identity=new, output_dir=str(runs / new), controlled_stop={'control_path': str(here / 'controlled_stop.json')})
    v['formal_run_application']['value'] = write('application.json', app)
    for key in ('run_identity', 'output_dir', 'controlled_stop'):
        v[key]['value'] = mine[key]
    entry, have = Path(f['entry_resume']), v['entry_code_sha256']['value']
    changed = sorted(n for n in set(have) | set(f['entry_resume_sha256']) if have.get(n) != f['entry_resume_sha256'].get(n))
    if changed not in (['mtr_runtime.py'], []):
        raise ValueError('entry files differ: %r' % changed)
    v['entry_code_sha256']['value'] = dict(f['entry_resume_sha256'])
    config = write('MTR_NUPLAN_S%d_RESUME_A%04d.json' % (f['seed'], order['attempt']), doc)

    # the entry's own checks, in the order the entry makes them, on CPU
    for n, h in f['entry_resume_sha256'].items():
        if sha(entry / n) != h:
            raise ValueError('entry file differs: ' + n)
    sys.path.insert(0, str(entry))
    import entry_checkpoint
    import entry_config
    import entry_ledger
    import entry_verification
    import lineage_check
    import mtr_runtime
    raw = json.loads(Path(config['path']).read_bytes())
    values = entry_config.resolve({k: x for k, x in raw.items() if k != 'mtr'}, 'resume')
    entry_config.check_flow(values, 'resume', 'resume')
    values['mtr'] = mtr_runtime.check_options(values, raw['mtr'], 'resume', {})
    entry_ledger.load_formal_application(values)
    for b in (raw['mtr']['anchors'], raw['mtr']['order'], values['frozen_root_record'], values['frozen_h_manifest'], values['method_yaml'], values['upstream_config_yaml']):
        if sha(b['path']) != b['sha256']:
            raise ValueError('binding differs: ' + b['path'])
    for base, names in ((values['unitraj_root'], values['bound_source_sha256']), (values['site_pth_bindings']['purelib'], values['bound_import_sha256'])):
        for n, h in names.items():
            if sha(Path(base) / n) != h:
                raise ValueError('bound source differs: ' + n)
    if not all((Path(r['h5_dir']) / n).is_file() for r in values['train_roots'] for n in ('0.h5', 'file_list.pkl')):
        raise ValueError('a training input file is absent')
    view = lineage_check.load_bound_roots(values['parent_roots'])
    row = entry_checkpoint.resolve_resume(view, origin['root_id'], origin['checkpoint_path'], origin['checkpoint_sha256'], origin['run_id'])
    start, = [r for r in view['rows'] if r['kind'] == 'run_start' and r['run_id'] == origin['run_id'] and r['root_id'] == origin['root_id']]
    expected = {'binding_config_sha256': entry_checkpoint.binding_config_sha256(values), 'manifest_sha256': start['manifest_sha256'],
                'source_sha256': hashlib.sha256(json.dumps(values['bound_source_sha256'], sort_keys=True).encode()).hexdigest(), 'seed': values['seed']}
    if expected['binding_config_sha256'] != start['binding_config_sha256']:
        raise ValueError('scientific binding differs from the origin run')
    import torch
    state = entry_checkpoint.recovery_state_problems(lambda p: torch.load(p, map_location='cpu', weights_only=False))
    problems = entry_checkpoint.qualify_row(view, row, expected, state)
    chain = lineage_check.main_chain(view['rows'], origin['checkpoint_sha256'])
    problems += lineage_check.check_running_prefix(chain)
    if lineage_check.registered_reasons(view['rows']) != values['preregistered_recovery_reasons']:
        problems.append('recovery reasons differ from the first run_start line')
    entry_verification.load_records(values['verification_roots'])
    budget, free = values['local_budget'], shutil.disk_usage(values['write_domain']).free
    if free < budget['quota_bytes'] + budget['free_floor_bytes']:
        problems.append('free space %d below quota and floor' % free)
    if Path(values['output_dir']).exists():
        problems.append('output folder exists')
    if problems:
        raise ValueError('; '.join(problems))
    print('DERIVED ' + json.dumps({'config': config, 'checks': {
        'entry_checks': 'resolve, check_flow, check_options, application, parent lineage, origin row, recovery state', 'scientific_binding': expected['binding_config_sha256'],
        'equal_to_origin_run': True, 'chain_epochs': [r['epoch'] for r in chain], 'parents': [p['root_id'] for p in parents], 'entry_files_changed': changed, 'free_bytes': free}}, sort_keys=True))


if __name__ == '__main__':
    main()
