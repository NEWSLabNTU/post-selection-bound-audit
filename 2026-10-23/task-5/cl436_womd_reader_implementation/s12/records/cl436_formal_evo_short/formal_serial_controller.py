"""A single admitted CL436 sequence, with an explicit one-seed stand-in branch."""
import argparse
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys


FORMAL = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20')
SHORT = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20_short01')
PACKAGE = FORMAL / 'deploy/dev35'
ENTRY = FORMAL / 'tools/formal_evo_entry.py'
ENTRY_SHA = '604a5dbc74adc67453be7521f88836491fd727a03ac2bc8bfa5718badb8aabee'
PY = Path('/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python')
PY_SHA = '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8'
DEPENDENCY = '/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code'
PHASES = ('20261006', '20261007', '20261008', 'joint')
BUDGET = {'disk_bytes': 8_500_000_000, 'ram_bytes': 25_769_803_776}


def require(ok, category):
    if not ok:
        raise ValueError(category)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def bound(record):
    p = Path(record['path'])
    require(p.is_absolute() and p.resolve(strict=True) == p and sha(p) == record['sha256'], 'bound_file')
    return p


def append(log, event, **data):
    log.write(json.dumps({'at': datetime.now(timezone.utc).isoformat(), 'event': event, **data},
                         sort_keys=True) + '\n')
    log.flush()
    os.fsync(log.fileno())


def directory_sync(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def output_parent(path, task):
    p = path.parent
    require(p.resolve(strict=True) == p and (p == task or task in p.parents) and
            p.stat().st_dev == task.stat().st_dev, 'output_device')


def check_layout(task, run):
    require(task.resolve(strict=True) == task and task.stat().st_dev == Path('/home').stat().st_dev
            != Path('/mnt/evo').stat().st_dev, 'task_device')
    with Path('/proc/self/mountinfo').open(encoding='utf-8') as entries:
        for line in entries:
            mount = Path(line.split(' - ', 1)[0].split()[4])
            require(mount != task and task not in mount.parents, 'task_nested_mount')
    for p in (task/'history/unused', task/'audit/unused', task/'capture/unused', task/'control/unused',
              task/'tmp/unused', task/'cache/unused', run):
        output_parent(p, task)
    require(not os.path.lexists(run), 'fresh_reader_root')


def phase_environment(task):
    return {'PATH': '/usr/bin:/bin', 'LANG': 'C.UTF-8',
            'PYTHONNOUSERSITE': '1', 'PYTHONDONTWRITEBYTECODE': '1',
            'PYTHONPATH': os.pathsep.join((str(PACKAGE/'frozen'), str(PACKAGE/'cl298'), DEPENDENCY)),
            'OMP_NUM_THREADS': '1', 'OPENBLAS_NUM_THREADS': '1', 'MKL_NUM_THREADS': '1',
            'CUDA_VISIBLE_DEVICES': '', 'TMPDIR': str(task/'tmp'),
            'XDG_CACHE_HOME': str(task/'cache'), 'TORCH_HOME': str(task/'cache')}


def read_history(path, invocation):
    rows = [json.loads(line) for line in path.read_bytes().splitlines()]
    identity = invocation.history_identity()
    require(rows and rows[0]['event'] == 'entry' and rows[-1]['event'] == 'exit' and
            [x['ordinal'] for x in rows] == list(range(1, len(rows)+1)) and
            all(all(type(x.get(k)) is type(v) and x.get(k) == v for k, v in identity.items()) for x in rows)
            and rows[-1]['exit_code'] == invocation.exit_code, 'history_identity')
    return rows[-1]


def phase(task, run, label, mode, cfg, release, plan, log, ac):
    stem = task/'capture'/label
    out, err = stem.with_suffix('.out'), stem.with_suffix('.err')
    history = task/'history'/(label+'.jsonl')
    for path in (out, err, history):
        output_parent(path, task)
        require(not os.path.lexists(path), 'fresh_phase_path')
    require(bound(plan['config']) == cfg and bound(plan['release']) == release and
            bound(plan['entry']) == ENTRY and bound(plan['code_manifest']), 'phase_bindings')
    before = ac.inspect_root(run)
    argv = ['/usr/bin/nice', '-n', '19', '/usr/bin/ionice', '-c2', '-n7', str(PY), '-B', str(ENTRY),
            '--config', str(cfg), '--mode', mode, '--root', str(run), '--launch-history', str(history)]
    if label == 'joint':
        argv.append('joint')
    else:
        argv += ['--release', str(release), '--release-sha', plan['release']['sha256'], 'seed', label]
    append(log, 'will_start', phase=label, mode=mode, argv=argv, before=before)
    with out.open('xb') as stdout, err.open('xb') as stderr:
        require(os.fstat(stdout.fileno()).st_dev == os.fstat(stderr.fileno()).st_dev == task.stat().st_dev,
                'capture_descriptor_device')
        child = subprocess.Popen(argv, cwd=PACKAGE, env=phase_environment(task), stdin=subprocess.DEVNULL,
                                 stdout=stdout, stderr=stderr, start_new_session=True)
        append(log, 'child_started', phase=label, pid=child.pid)
        rc = child.wait()
        os.fsync(stdout.fileno())
        os.fsync(stderr.fileno())
    append(log, 'child_exit', phase=label, pid=child.pid, exit_code=rc, stdout_sha256=sha(out), stderr_sha256=sha(err))
    invocation = ac.ChildInvocation(run, label, mode, child.pid, rc)
    if rc:
        ac.consume_refusal(invocation, before, history, plan['prior_identity_claim'],
                           lambda state: append(log, 'refusal', phase=label, disposition=state))
        raise ValueError('child_nonzero')
    require(read_history(history, invocation)['state'] == 'complete', 'child_complete')
    with out.open('rb') as stream:
        override = json.loads(stream.readline())
    require(override == {
        'event': 'formal_evo_reserve', 'pid': child.pid, 'archived_evo_reserve_bytes': 70_000_000_000,
        'effective_evo_reserve_bytes': 20_000_000_000, 'environment': str(PACKAGE/'womdr/environment.py'),
        'environment_sha256': 'de414135c6002e4627a02e76c671f6cda54559acc49f7aac92fedb53cf06a8b1',
        'entry': str(PACKAGE/'womdr/entry.py'),
        'entry_sha256': 'aaefbc08459321f54a004c98cda12024cbecc8f9de0dc953e4c174ee2a72e17e'}, 'override_evidence')
    if label == 'joint':
        require((run/'joint/DONE').is_file(), 'joint_done')
    else:
        actual = read(run/'run/RELEASE.json')
        require(actual['release_sha256'] == plan['release']['sha256'] and
                actual['code_manifest_sha256'] == plan['code_manifest']['sha256'] and
                actual['recorded_by_seed'] == 20261006 and actual['mode'] == mode and
                actual['run_root'] == str(run), 'manifest_pass_identity')
        append(log, 'match_manifest_evidence', phase=label, pid=child.pid,
               candidate_record=str(run/'run/RELEASE.json'), candidate_record_sha256=sha(run/'run/RELEASE.json'),
               manifest=plan['code_manifest'], release=plan['release'], history_sha256=sha(history))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('plan', type=Path)
    parser.add_argument('sha256')
    args = parser.parse_args()
    approval = {'path': str(args.plan), 'sha256': args.sha256}
    plan = read(bound(approval))
    mode = plan['mode']
    require(mode in ('standin', 'real'), 'mode')
    task, phases, purpose = ((SHORT, PHASES[:1], 'CL436-short-standin') if mode == 'standin' else
                             (FORMAL, PHASES, 'CL436-issued-formal'))
    run = task/'run-root'
    require(plan['purpose'] == purpose and plan['phases'] == list(phases) and plan['run_root'] == str(run) and
            plan['prior_identity_claim'] is False, 'launch_envelope')
    require(bound(plan['controller']) == Path(__file__).resolve() and bound(plan['entry']) == ENTRY and
            plan['entry']['sha256'] == ENTRY_SHA and sha(PY) == PY_SHA, 'controller_entry_interpreter')
    if mode == 'real':
        bound(plan['formal_issuance'])
    cfg, release, manifest = (bound(plan[k]) for k in ('config', 'release', 'code_manifest'))
    config, rel = read(cfg), read(release)
    require(config['budget'] == BUDGET and config['task_root'] == str(task) and
            rel['mode'] == mode and rel['run_root'] == str(run), 'cfg_release_scope')
    require(any(r == plan['code_manifest'] for r in rel['items']['final_code_freeze']) and
            read(manifest)['files'] and read(manifest)['versions'], 'release_manifest_pointer')
    if mode == 'standin':
        adapter = Path(config['standin_truth'][0])
        require(task/'fixture' in adapter.parents and adapter.resolve(strict=True) == adapter
                and 'real' not in config and not any(k in rel for k in ('locators','annotations','existence_check')),
                'fabricated_scope')
    check_layout(task, run)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    for name in ('a_control.py', 'build_a_release.py'):
        require(bound(plan['support'][name]) == Path(__file__).resolve().parent/name, 'control_support')
    import a_control

    lock, registry = task/'control/admission.lock', task/'control/ADMISSION.jsonl'
    require(not os.path.lexists(lock) and not os.path.lexists(registry), 'occupied_controller')
    with lock.open('xb') as lease:
        fcntl.flock(lease, fcntl.LOCK_EX | fcntl.LOCK_NB)
        with registry.open('x', encoding='utf-8') as log:
            append(log, 'admitted', pid=os.getpid(), mode=mode, approval=approval)
            directory_sync(registry.parent)
            try:
                for label in phases:
                    phase(task, run, label, mode, cfg, release, plan, log, a_control)
                append(log, 'complete', phases=list(phases))
            except Exception as exc:
                category = str(exc) if type(exc) is ValueError and str(exc).isidentifier() else type(exc).__name__
                append(log, 'held', category=category)
                raise SystemExit(1) from None


if __name__ == '__main__':
    main()
