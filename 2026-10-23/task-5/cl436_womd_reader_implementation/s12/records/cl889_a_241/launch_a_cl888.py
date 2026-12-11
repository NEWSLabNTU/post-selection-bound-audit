"""Single admitted serial A controller. Requires the separately signed launch envelope digest."""
import argparse
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

# The controller starts with -I. Its companions live in the digest-pinned tool directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from a_exec_common import (BASE, PHASES, PKG, PY, SEEDS, TASK, TOOLS, bound, command, deployed, environment,
                           invoke, linux, load, log, path, put, read, ref, require, sha, verify_tools)
from cl888_rehearsal_capacity import measure, site_observation

RUN, AUDIT, ACCEPT = (TASK / name for name in ('run', 'audit', 'accept'))
DEV34 = ('b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815', 'dev34.tar')
DEV35 = ('c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b', 'dev35.tar')
MEMBERS = ('57a9908d588a1d3e2a92eb1c3a52951a9460b8f898f399f8a26be98019ae4ea3',
           '09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5')
CENSUS = {'prenative': 5867, 'cached': 5858, 'native_failures': 9, 'C': 5858, 'F': 9,
          'C_plus_F': 5867, 'cap': 58, 'cap_pass': True, 'n': 5858}


def checked_history(file, inv):
    rows = [json.loads(line) for line in file.read_bytes().splitlines()]
    require(rows and [r['ordinal'] for r in rows] == list(range(1, len(rows) + 1)), 'history_ordinals')
    require(all(all(r.get(k) == v and type(r.get(k)) is type(v)
                    for k, v in inv.history_identity().items()) for r in rows), 'history_child_identity')
    require(rows[0]['event'] == 'entry' and rows[-1]['event'] == 'exit' and
            rows[-1]['exit_code'] == 0 and rows[-1]['state'] == 'complete', 'history_terminal')


def ready_files(done, adapter, release, manifest, control):
    state = control.inspect_root(RUN)
    require(not state['uncertain_state'] and not state['stop'] and state['access'] == tuple(done)
            and set(state['states']) == set(map(str, done)) and state['release'] == bool(done), 'run_state')
    allowed = set()
    if done:
        released = RUN / 'run/RELEASE.json'
        require(read(released)['release_sha256'] == release['sha256'], 'run_release_binding')
        allowed.update((RUN / 'run/STATUS.json', released))
    for seed in done:
        folder = Path('seed') / str(seed)
        digest = RUN / folder / 'SHA256SUMS.txt'
        products = manifest(RUN, folder)
        st = state['states'][str(seed)]
        require(st['state'] == 'complete' and st['products_sha256'] == sha(digest), 'seed_manifest_identity')
        record = RUN / f'run/ACCESS_{seed}.jsonl'
        lines = record.read_bytes().splitlines()
        require(len(lines) == 1, 'synthetic_access_count')
        row = json.loads(lines[0])
        require(row['seed'] == seed and row['attempt'] == 1 and
                row['source_identity'] == {'provider': 'synthetic', 'sha256': adapter['sha256']}, 'synthetic_access')
        seed_status = read(RUN / folder / 'INPUT_STATUS.json')
        counts = seed_status['boundary']
        require(seed_status['state'] == 'complete' and counts['synthetic_scans'] == {str(seed): 1} and
                all(counts[k] == 0 for k in ('real_constructed', 'real_lookups', 'real_annotation_lookups')),
                'provider_boundary')
        allowed.update({record, digest, *products})
    return allowed


def file_set(root):
    return {path(p, root) for p in root.rglob('*') if not p.is_dir() or p.is_symlink()}


def scope_after_joint(allowed, manifest):
    folder = Path('joint')
    allowed.update({RUN / folder / 'SHA256SUMS.txt', RUN / folder / 'DONE', *manifest(RUN, folder)})
    pair = RUN / 'pair'
    if pair.exists():
        for p in sorted(pair.iterdir()):
            relative = path(p, RUN).relative_to(RUN)
            allowed.update({p / 'SHA256SUMS.txt', p / 'DONE', *manifest(RUN, relative, True)})
    require(allowed == file_set(RUN), 'joint_output_scope')


def launch(doc, approval, registry, lock):
    verify_tools(bound(doc['tools_manifest']))
    for p in ('base', 'r3'):
        sys.path.insert(0, str(TOOLS / p))
    import a_control
    from check_a_outputs import manifest

    registration_errors = []

    def start_child(*args, **kwargs):
        child = subprocess.Popen(*args, **kwargs, pass_fds=(lock.fileno(),))
        try:
            log(registry, 'child_started', pid=child.pid)
        except OSError:
            registration_errors.append('child_start_record_io')
        return child

    a_control.subprocess = SimpleNamespace(Popen=start_child, DEVNULL=subprocess.DEVNULL, STDOUT=subprocess.STDOUT)
    require(bound(doc['python'], Path('/mnt/evo/thsxw/unitraj_av2_v1')).samefile(PY), 'interpreter')
    require(os.getpriority(os.PRIO_PROCESS, 0) == 19, 'controller_priority')
    archive_refs = doc['archives']
    for package, pins, manifest_pin in zip((BASE, PKG), (DEV34, DEV35), MEMBERS):
        archive, manifest_ref = archive_refs[package.name]['archive'], archive_refs[package.name]['members']
        require(archive['sha256'] == pins[0] and manifest_ref['sha256'] == manifest_pin, 'archive_pins')
        require(bound(archive).name == pins[1], 'archive_name')
        deployed(package, bound(manifest_ref), *pins)
    rr = read(bound(doc['release_receipt']))
    require(rr['purpose'] == 'CL436-A-release-ready-r5' and rr['tools_manifest'] == doc['tools_manifest']
            and rr['environment'] == doc['environment'], 'release_receipt_bindings')
    staged = read(bound(rr['stage_receipt']))
    require(staged['adapter'] == rr['adapter'], 'stage_release_adapter')
    env = environment(bound(doc['environment']))
    cfg = bound(rr['config'])
    rel = bound(rr['release'])
    full = bound(rr['final_binding'])
    for name in ('release_build_approval', 'stage_check'):
        bound(rr[name])
    require(rr['adapter']['path'] == str(TASK / 'stage/adapter/ADAPTER.npz')
            and read(cfg)['standin_truth'] == [rr['adapter']['path'], rr['adapter']['sha256']]
            and 'real' not in read(cfg), 'launch_mode')
    require(read(full)['t3'] == ref(TOOLS / 'preaccess/s1_prepare_check_r2.py')
            and read(full)['launch_checker'] == ref(TOOLS / 'exec/launch_a_cl888.py'), 'launch_tool_identity')
    require(read(full)['candidate_manifest'] == archive_refs['dev35']['members'], 'release_candidate_identity')
    require(read(rel)['a_binding_sha256'] == rr['final_binding']['sha256'] and
            read(rel)['environment_sha256'] == doc['environment']['sha256'], 'release_chain')
    budget = read(cfg)['budget']
    site = read(bound(doc['site_binding']))
    previous_site = read(bound(doc['site_approval_receipt']))
    require(site['purpose'] == 'CL436-A-site-r5' and site['budget'] == budget and site['pending_stage_bytes'] == 0
            and previous_site['host'] == site['host'] and previous_site['budget'] == budget
            and previous_site['status'] == 'pass' and previous_site['pending_stage_bytes'] == 0, 'site_receipt')
    wording = read(bound(doc['wording']))
    case = bound(doc['cases'])
    require(case == TOOLS / 'exec/cases_r5.json', 'case_path')
    interval = doc['rss_sample_interval_seconds']
    require(type(interval) is int and interval >= 1, 'sample_interval')
    for part, plan in doc['import_plans'].items():
        require(part in ('seed', 'joint') and read(bound(plan))['config'] == rr['config'], 'import_config')
    require(set(doc['import_plans']) == {'seed', 'joint'}, 'import_phases')
    nodes = read(bound(doc['import_plans']['seed']))['expected']['seed']
    for name in ('cl298_core', 'cl259_core'):
        actual = ref(PKG / f'cl298/{name}.py')
        found = [step['modules'][name] for step in nodes.values() if name in step['modules']]
        require(found == [[actual['path'], actual['sha256']]], 'effective_frozen_import')
    require(all(not os.path.lexists(p) for p in (RUN, AUDIT, ACCEPT)), 'fresh_task_outputs')
    log(registry, 'admitted', approval=approval, identity=doc['registered_identity'], mode='standin')
    AUDIT.mkdir()

    def capacity(where):
        check = site_observation(site)
        receipt = put(AUDIT / f'{where}.capacity.json', check)
        log(registry, 'capacity', stage=where, receipt=receipt, status=check['status'])
        require(check['status'] == 'pass', 'capacity_hold')

    def preflight(phase):
        capacity(phase)
        require(bound(rr['config']) == cfg and bound(rr['release']) == rel and bound(rr['adapter']),
                'preflight_pins')
        deployed(PKG, bound(archive_refs['dev35']['members']), *DEV35)
        verify_tools(bound(doc['tools_manifest']))
        probe = "import json,os,sys; print(json.dumps(dict(status='pass', path=[os.path.abspath(p) for p in sys.path])))"
        search = invoke([str(PY), '-B', '-c', probe], PKG, env, AUDIT / f'{phase}.search.out')
        require(search['path'] == doc['search_path'], 'effective_search_path')
        kind = 'joint' if phase == 'joint' else 'seed'
        plan = doc['import_plans'][kind]
        p = bound(plan)
        walk = invoke(command('base/import_walk.py', kind, p, plan['sha256']), PKG, env,
                      AUDIT / f'{phase}.import.out')
        require(walk['module_count'] > 0 and walk['provider_calls'] == walk['disallowed_opens'] == 0,
                'import_walk_boundary')
        tri = command('preaccess/s1_prepare_check_r2.py', '--config', cfg, '--config-sha', rr['config']['sha256'],
                      '--package-root', PKG)
        invoke(tri, PKG, env, AUDIT / f'{phase}.t3.out', level='boolean')
        st = invoke(command('base/check_a_staging.py', full, rr['final_binding']['sha256']), PKG, env,
                    AUDIT / f'{phase}.staging.out')
        require(st['cached'] == CENSUS['cached'] and st['context_full_length_mismatches'] == 0, 'staging_census')

    capacity('accept')
    require(budget['ram_bytes'] >= 4 * 10**9 and budget['disk_bytes'] >= 2 * 10**9, 'comparator_budget')
    ACCEPT.mkdir()
    oracle = invoke(command('exec/check_r5_cases.py', case, doc['cases']['sha256'], ACCEPT / 'cases'),
                    PKG, env, AUDIT / 'cases.out')
    require(oracle['cases'] == doc['cases'], 'case_reference')
    capacity('comparator')
    search = [Path(p) for p in env['PYTHONPATH'].split(os.pathsep)]
    compare_env = dict(env, PYTHONPATH=os.pathsep.join(
        str(BASE / p.relative_to(PKG)) if p == PKG or PKG in p.parents else str(p) for p in search))
    cmp = invoke(command('exec/dev34_comparator_cl888.py', case, doc['cases']['sha256'],
                         doc['environment']['path'], doc['environment']['sha256'], ACCEPT / 'compare'),
                 BASE, compare_env, AUDIT / 'compare.out')
    require(bound(cmp['receipt']) == ACCEPT / 'compare/COMPARE_RECEIPT.json', 'comparator_receipt')
    results, done = [], []
    for phase in PHASES:
        preflight(phase)
        if not done:
            RUN.mkdir()
        allow = ready_files(done, rr['adapter'], rr['release'], manifest, a_control)
        require(allow == file_set(RUN), 'pre_phase_output_scope')
        before = a_control.inspect_root(RUN)
        history, capture = AUDIT / f'{phase}.jsonl', AUDIT / f'{phase}.out'
        samples = AUDIT / f'RSS_{phase}.jsonl'
        argv = [*command('exec/cl888_rehearsal_capacity.py', 'entry'), '--config', str(cfg), '--mode', 'standin',
                '--root', str(RUN), '--launch-history', str(history)]
        if phase == 'joint':
            argv += ['joint']
        else:
            argv += ['--release', str(rel), '--release-sha', rr['release']['sha256'], 'seed', phase]
        log(registry, 'will_start', phase=phase, argv=argv, root=str(RUN), mode='standin')
        rec = a_control.observe_child(argv, PKG, env, capture, samples, interval)
        log(registry, 'child_exit', phase=phase, observed=rec, capture=ref(capture))
        require(not registration_errors, 'child_start_record_io')
        inv = a_control.ChildInvocation(RUN, phase, 'standin', rec['pid'], rec['exit_code'])
        if rec['exit_code'] != 0:
            a_control.consume_refusal(inv, before, history, False,
                                      lambda d: log(registry, 'refusal', phase=phase, disposition=d))
            raise ValueError('reader_child_failed')
        checked_history(history, inv)
        a_control.memory_summary(rec, samples, interval)
        if phase != 'joint':
            done.append(int(phase))
        allow = ready_files(done, rr['adapter'], rr['release'], manifest, a_control)
        if phase == 'joint':
            scope_after_joint(allow, manifest)
        else:
            require(allow == file_set(RUN), 'post_phase_output_scope')
        results.append(dict(rec, phase=phase, state='complete', import_check='pass', t3='pass', staged_inputs='pass',
                            capture=ref(capture), launch_history=ref(history)))

    after = measure()
    require(max(after['written_bytes'], after['allocated_bytes']) < 10 * 10**9, 'cl888_write_limit')
    control = put(AUDIT / 'CONTROL_RECEIPT.json', {
        'purpose': 'CL436-A', 'phases': results, 'census': CENSUS, 'context_full_length_mismatches': 0,
        'adapter_sha256': rr['adapter']['sha256'], 'rss_sample_interval_seconds': interval,
        'joint_wording': wording['joint_wording'], 'joint_disclosure': wording['joint_disclosure'],
        'launch_approval': approval, 'release_receipt': doc['release_receipt'], 'case_receipt': ref(AUDIT / 'cases.out'),
        'compare_receipt': cmp['receipt'], 'cl888_final_capacity': after,
    })
    checks = {'coverage': AUDIT / 'output_review.out', 'endpoint': AUDIT / 'endpoints_review.out'}
    invoke(command('r2/a_output_review.py', RUN, control['path'], control['sha256'], AUDIT),
           PKG, env, checks['coverage'])
    invoke(command('dev35/check_a_endpoint_receipts.py', RUN, AUDIT), PKG, env, checks['endpoint'])
    terminal = put(AUDIT / 'RESULT.json', {'status': 'pass', 'control': control,
                   'checks': {k: ref(p) for k, p in checks.items()}})
    log(registry, 'complete', receipt=terminal)
    print(json.dumps({'status': 'pass', 'receipt': terminal}, sort_keys=True), flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('binding', type=Path)
    p.add_argument('sha256')
    a = p.parse_args()
    linux()
    require(a.binding == TASK / 'bindings/launch.json' and Path(sys.executable).samefile(PY), 'fixed_entry')
    doc = load(a.binding, a.sha256, 'CL436-A-launch-r5')
    approval = {'path': str(a.binding), 'sha256': a.sha256}
    require(doc['registered_identity'] == 'CL436-A-dev35-241' and doc['prior_claim'] is False, 'registry_identity')
    attempt = path(TASK / 'ADMISSION.jsonl')
    with attempt.open('x', encoding='utf-8') as registry:
        log(registry, 'invoked', approval=approval)
        dir_fd = os.open(TASK, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(dir_fd)
        finally:
            os.close(dir_fd)
        try:
            with path(TASK / '.launch.lock').open('ab') as lock:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                launch(doc, approval, registry, lock)
        except Exception as exc:
            code = exc.args[0] if type(exc) is ValueError and exc.args and str(exc.args[0]).isidentifier() else type(exc).__name__
            log(registry, 'held', category=code)
            print(json.dumps({'status': 'held', 'category': code}, sort_keys=True), flush=True)
            raise SystemExit(1) from None
