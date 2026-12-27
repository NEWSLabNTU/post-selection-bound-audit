"""Drive the digest-bound CL788 r6 steps in the registered order on 142."""

import argparse
from datetime import datetime
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import traceback


TASK = 'cl788_wayformer_ledger_stage_b'
ROOT = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
BUNDLE = ROOT / 'bundle'
FULL_CACHE = ROOT.parent / 'full01_20261130_s05/full'
PYTHON = '/home/thsxw/cl464/venv310/bin/python'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
DAEMON = Path('/tmp3/thsxw_wf/formal_v3_2/daemon_state.json')
TRAIN = Path('/tmp3/thsxw_wf/train')
RELEASE_NAME = 'GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md'
RELEASE_SHA = 'a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea'
MANIFEST_SHA = '34551f9eec3174c182845e417817951e713e6173e904177e01411bc87ce1af4a'
ENTRY_SHA = '0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4'
BINDINGS_SHA = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
CACHE_SHA = '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'
PREFLIGHT_SHA = 'da21e253076a4d6e6415bf75ed3000514ae3adf9ef559cc9bf0e9484b27f16f9'
PROBE_SHA = '0045509ad4258652c45010a5d13507defffaba0e7e62833b7c16688981606e99'
COUNT = 2_563_170
SEEDS = (20261006, 20261007, 20261008)
GPU_OPS = ('model_check', 'formal', 'certificate')
PHASES = dict(initial=('model_check', 'formal'), serial=('certificate', 'compare', 'access_check'),
              finish=('compare', 'access_check'))


def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')


def event(tag, payload):
    print(tag, json.dumps(payload, sort_keys=True, allow_nan=False), flush=True)


def bind(path, expected=None):
    path = Path(path)
    sha = sha256()
    with path.open('rb') as stream:
        for part in iter(lambda: stream.read(2**20), b''):
            sha.update(part)
    actual = sha.hexdigest()
    if expected is not None and expected != actual:
        raise ValueError(f'{path} observed={actual} expected={expected}')
    return dict(path=str(path), sha256=actual)


def read(path):
    return json.loads(Path(path).read_bytes())


def write(path, value):
    with Path(path).open('x', encoding='utf-8', newline='\n') as file:
        json.dump(value, file, sort_keys=True, allow_nan=False)
        file.write('\n')
        file.flush()
        os.fsync(file.fileno())
    return bind(path)


def ensure_source():
    if Path(__file__).resolve().parent != BUNDLE or Path(sys.executable).resolve() != Path(PYTHON).resolve():
        raise ValueError('unexpected runner location or interpreter')
    bind(BUNDLE / 'runmeta' / RELEASE_NAME, RELEASE_SHA)
    manifest = bind(BUNDLE / TASK / 'SHA256SUMS_CL788_CODE_r6.txt', MANIFEST_SHA)
    entry = bind(BUNDLE / TASK / 'code/run_stage_b_r6.py', ENTRY_SHA)
    bindings = bind(BUNDLE / TASK / 'PRODUCTION_BINDINGS_CL788.json', BINDINGS_SHA)
    bind(FULL_CACHE / 'receive/INDEX.json', CACHE_SHA)
    inputs = bind(FULL_CACHE / 'input_check/INPUT_PREFLIGHT.json', PREFLIGHT_SHA)
    body = read(inputs['path'])
    all_counts = body['coverage']['all']
    if (body['checks'], body['scope'], body['cache_sha256'], all_counts['n'], all_counts['S0'],
            all_counts['D'], all_counts['R']) != ('pass', 'full', CACHE_SHA, 2915, 2915, 75574, 2484681):
        raise ValueError('full input acceptance does not bind 2,915 windows and registered actions')
    return manifest, entry, bindings, inputs


def final_checkpoint(seed, expected):
    rid = f'formal-s{seed}-v1'
    run = read(DAEMON)['runs'][rid]
    result = run['result'] or {}
    if (run['seed'], run['state'], result.get('status'), result.get('exit_code'), result.get('completed_epochs')) != (
            seed, 'finished', 'finished', 0, 150):
        raise ValueError(f'{rid} does not have the required finished 150-epoch daemon record')
    lineage = TRAIN / rid / 'RUN_LINEAGE.jsonl'
    data = lineage.read_bytes()
    rows = [json.loads(line) for line in data.splitlines() if line.strip()]
    states = [row for row in rows if row['kind'] == 'checkpoint_complete' and row['root_id'] == rid]
    final, = [row for row in states if row['epoch'] == 150]
    run_id = final['run_id']
    if not data.endswith(b'\n') or not re.fullmatch('[a-f0-9]{32}', run_id) or max(r['epoch'] for r in states) != 150:
        raise ValueError('invalid or changing final RUN_LINEAGE identity')
    checkpoint = TRAIN / rid / 'checkpoints' / f'epoch=150-b{run_id[:16]}.ckpt'
    expected_sha = final['checkpoint_sha256']
    if (str(checkpoint) != final['checkpoint_path'] or final['branch_id'] != f'b{run_id[:16]}'
            or final['publication']['sha_readback'] is not True or not re.fullmatch('[a-f0-9]{64}', expected_sha)
            or checkpoint.resolve() != checkpoint):
        raise ValueError('final lineage path, branch or readback differs')
    terminal = TRAIN / rid / 'runs' / run_id / 'run_end_record.json'
    terminal_ref = bind(terminal)
    end = read(terminal)
    last = end['last_complete_checkpoint']
    if (end['terminal_state'], end['completed_epochs'], last['epoch'],
            last['checkpoint_path'], last['checkpoint_sha256']) != ('finished', 150, 150, str(checkpoint), expected_sha):
        raise ValueError('run terminal and lineage disagree')
    checkpoint_ref = bind(checkpoint, expected_sha)
    if expected is not None and dict(epoch=150, **checkpoint_ref) != expected:
        raise ValueError('terminal lineage differs from the supplied production checkpoint')
    return dict(seed=seed, terminal_state='finished', completed_epochs=150, epoch=150, **checkpoint_ref,
                terminal=terminal_ref, lineage=dict(path=str(lineage), sha256=sha256(data).hexdigest()))


def gpu_preflight(work, op):
    probe = bind(BUNDLE / 'runmeta/step1_142_cl788.sh', PROBE_SHA)
    output = subprocess.run(['bash', '--noprofile', '--norc', probe['path']], capture_output=True)
    log = work / (op + '.preflight.txt')
    errors = work / (op + '.preflight.stderr.txt')
    with log.open('xb') as file:
        file.write(output.stdout)
        file.flush()
        os.fsync(file.fileno())
    with errors.open('xb') as file:
        file.write(output.stderr)
        file.flush()
        os.fsync(file.fileno())
    if output.returncode:
        event('FULL02_PREFLIGHT_ERROR', dict(op=op, rc=output.returncode, stdout=bind(log), stderr=bind(errors)))
        raise ValueError('read-only preflight command failed')
    records = dict(line.split(' ', 1) for line in output.stdout.decode().splitlines() if line.startswith('CL788_'))
    card = json.loads(records['CL788_142'])
    training = json.loads(records['CL788_142_TRAINING'])
    event('FULL02_GPU_PREFLIGHT', dict(op=op, card=card, training=training, witness=bind(log)))
    if (card['gpu0_mig'], card['gpu0_idle'], card['enough_space'], card['required_work_bytes'], training['seed']) != (
            MIG, True, True, 160_000_000_000, 20261008):
        raise ValueError('failed the documented GPU, disk or trainer preflight')
    if training['state'] == 'running':
        if training['rows'] != 60:
            raise ValueError('training baseline does not contain 60 complete steps')
        return dict(training_pid=training['pid'], timing=training['timing'], timing_device=training['timing_device'],
                    timing_inode=training['timing_inode'])
    if training['state'] != 'finished' or training['result']['completed_epochs'] != 150:
        raise ValueError('training is neither running on GPU 1 nor finished at epoch 150')
    return {}


def outcome_is_control_completed(rc, status, guard_rc, acceptable_ratio):
    return rc == 0 and status == guard_rc == 'pass' and acceptable_ratio


def install_imports():
    sys.path.insert(0, str(BUNDLE / TASK / 'code'))
    sys.path.insert(0, str(BUNDLE / 'cl471_wayformer_training/cl787_stage_a'))


def verify_control(witness, inputs, expected_sha):
    from control04 import read04
    from r6_scope import control_windows
    from wfledger.history import load_cache_index

    control = read(witness['path'])
    model = control['model']
    if (model['checkpoint_sha256'], model['epoch'], model['device']) != (expected_sha, 150, 'cuda:0'):
        raise ValueError('control receipt model identity is not the bound seed checkpoint')
    inputs_with_control = dict(**witness, input_preflight=inputs)
    cache = load_cache_index(FULL_CACHE / 'receive', CACHE_SHA)
    rows = control_windows(inputs_with_control, cache['windows'])
    if len(rows) != 100:
        raise ValueError('full control window list is not the accepted 100-window list')
    _, record = read04(inputs_with_control, CACHE_SHA, model, rows)
    event('FULL02_T5',dict(status='pass',checked=len(rows),control_receipt=witness,
          synchronised=sum(r['informative'] for r in record['details'])))
    return record['status']


def gpu_footer(path):
    stats = read(path)
    return dict(receipt=bind(path), card=stats['cuda_visible'], status=stats['status'], reason=stats['reason'],
                actions=stats['actions'], baseline=stats['baseline'], wall_seconds=stats['wall_seconds'],
                forward_seconds=stats['forward_seconds'], batch_histogram=stats['batch_histogram'],
                max_training_ratio=max((r['ratio'] for r in stats['during'] if r['ratio'] is not None), default=None),
                guard_samples=len(stats['during']))


def ledger_ref(work, role, control, expected_sha, inputs):
    from control04 import require04, recheck04
    directory = work / role
    header = read(directory / 'HEADER.json')
    require04(header)
    if (header['controls_sha256'], sha256(header['control_record_utf8'].encode()).hexdigest(),
            header['packing'], header['cache_sha256'], header['model']['checkpoint_sha256']) != (
            control['sha256'], control['sha256'], role, CACHE_SHA, expected_sha):
        raise ValueError('predecessor ledger differs from the bound control, cache or model')
    completed = read(directory / 'COMPLETE.json')
    if (completed['windows'], completed['actions']) != (2915, COUNT):
        raise ValueError('predecessor ledger does not cover all accepted windows and actions')
    index = bind(directory / 'INDEX.json', completed['ledger_sha256'])
    reopened = recheck04(directory, index['sha256'], role, FULL_CACHE / 'receive', CACHE_SHA,
                         dict(**control, input_preflight=inputs), expected_model=header['model'])
    if reopened.header != header or sum(len(w['actions']) for w in reopened.windows) != COUNT:
        raise ValueError('ledger metadata mismatch')
    stats = read(work / (role + '.gpu.json'))
    if stats['status'] != 'pass' or stats['cuda_visible'] != MIG:
        raise ValueError('predecessor ledger device or protection receipt differs')
    return dict(directory=str(directory), sha256=index['sha256'])


def stage(work, op, seed, checkpoint, source):
    manifest, entry, binding, inputs = source
    gpu = op in GPU_OPS
    destination = work / (op + '.json') if op in ('model_check', 'access_check') else work / op
    if destination.exists():
        raise ValueError(f'destination already exists: {destination}')
    request = dict(step=op, bindings=binding, destination=str(destination), cache=str(FULL_CACHE / 'receive'),
                   cache_sha256=CACHE_SHA, seed=seed)
    if gpu:
        receipt = work / (op + '.gpu.json')
        request['training_watch'] = dict(gpu_preflight(work, op), gpu_receipt=str(receipt))
        if seed == 20261008:
            request['third_checkpoint'] = checkpoint
    expected_sha = read(checkpoint['path'])['sha256']
    if op == 'model_check':
        request['controls'] = inputs
    else:
        approved = read(work / 'model_check.step.json')
        from control04 import require04
        require04(approved)
        if (approved['status'] != 'completed' or approved['seed'] != seed
                or approved['op'] != 'model_check' or approved['rc'] != 0):
            raise ValueError('no completed model_check receipt for this seed')
        control = bind(work / 'model_check.json', approved['output']['sha256'])
        if control != approved['output'] or verify_control(control, inputs, expected_sha) != 'pass':
            raise ValueError('missing bound model_check')
        request['controls'] = dict(**control, input_preflight=inputs)
        if op != 'formal':
            request['formal'] = ledger_ref(work, 'formal', control, expected_sha, inputs)
        if op in ('compare', 'access_check'):
            request['certificate'] = ledger_ref(work, 'certificate', control, expected_sha, inputs)
        if op == 'access_check':
            comparison = read(work / 'compare.step.json')
            if comparison['status'] != 'completed':
                raise ValueError('compare did not satisfy the registered investigation gate')
            request['packing'] = bind(work / 'compare/RECEIPT.json', comparison['output']['sha256'])
    req = write(work / (op + '.request.json'), request)
    release = write(work / (op + '.release.json'), dict(schema='cl788-step-release-v1',
                    approved_by='owner-supplied GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2', host=142, step=op,
                    request_sha256=req['sha256'], code_sha256=MANIFEST_SHA, release_sha256=RELEASE_SHA))
    cmd = [PYTHON, '-B', entry['path'], '--request', req['path'], '--request-sha', req['sha256'],
           '--release', release['path'], '--release-sha', release['sha256'], '--code-root', str(BUNDLE),
           '--code-manifest', manifest['path'], '--code-sha', MANIFEST_SHA]
    original = read(binding['path'])['launch'][str(seed)]['required_process_env']
    paths = [str(BUNDLE / 'cl471_wayformer_training/cl787_stage_a'), str(BUNDLE / 'cl131_post_seed2_tools/tools')]
    if gpu:
        paths.extend(original['PYTHONPATH'].split(os.pathsep))
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(paths), PYTHONDONTWRITEBYTECODE='1',
               PYTHONHASHSEED=original['PYTHONHASHSEED'], CUDA_VISIBLE_DEVICES=MIG if gpu else '',
               CUDA_DEVICE_ORDER='PCI_BUS_ID', CUBLAS_WORKSPACE_CONFIG=':4096:8', PYTHONBREAKPOINT='0')
    stdout, stderr = work / (op + '.stdout.txt'), work / (op + '.stderr.txt')
    event('FULL02_STEP_START', dict(seed=seed, op=op, time=now(), command=cmd, card=MIG if gpu else None))
    with stdout.open('xb', buffering=0) as out, stderr.open('xb', buffering=0) as err:
        child = subprocess.Popen(cmd, env=env, stdin=subprocess.DEVNULL, stdout=out, stderr=err)
        event('FULL02_CHILD', dict(seed=seed, op=op, parent=os.getpid(), child=child.pid))
        rc = child.wait()
    step = dict(seed=seed, op=op, time=now(), rc=rc, request=req, release=release, stdout=bind(stdout), stderr=bind(stderr))
    outcome = None
    try:
        if gpu and receipt.is_file():
            step['gpu'] = gpu_footer(receipt)
        if op == 'model_check' and destination.is_file() and 'gpu' in step:
            witness = bind(destination)
            step['output'] = witness
            status = verify_control(witness, inputs, expected_sha)
            g = step['gpu']
            if not outcome_is_control_completed(rc, status, g['status'],
                                                g['max_training_ratio'] is None or g['max_training_ratio'] <= 1.10):
                raise ValueError('model check did not complete under the bound control and training rules')
            step['control_protocol'] = '04r5-r1'
        elif rc != 0 or gpu and ('gpu' not in step or step['gpu']['status'] != 'pass'):
            raise ValueError(f'{op} failed or held before a passing result was emitted')
        elif op in ('formal', 'certificate'):
            ref = ledger_ref(work, op, control, expected_sha, inputs)
            step.update(output=bind(destination / 'COMPLETE.json'), ledger=ref)
        elif op == 'compare':
            output = destination / 'RECEIPT.json'
            step['output'] = bind(output)
            comparison = read(output)
            step['comparison'] = comparison
            if comparison['actions'] != COUNT or comparison['status'] != 'ready' or comparison['max_xy_mm'] > 0.1:
                raise ValueError('comparison requires the registered investigation')
        else:
            step['output'] = bind(destination)
            disposition = read(destination)
            step['access_check'] = disposition
            if (disposition['status'], disposition['comparison'], disposition['packing_sha256']) != (
                    'settled', 'include', request['packing']['sha256']):
                raise ValueError('access_check disposition does not bind the passing comparison')
    except Exception as exc:
        outcome = f'{type(exc).__name__}: {exc}'
    step['status'] = 'stopped' if outcome is not None else 'completed'
    step['reason'] = outcome
    write(work / (op + '.step.json'), step)
    event('FULL02_STEP_END', step)
    if outcome is not None:
        raise RuntimeError(outcome)


def start_work(seed, phase):
    source = ensure_source()
    work = ROOT / f'seed_{seed}'
    stamp = work / f'{phase}.launch.json'
    if phase == 'initial':
        work.mkdir()
    out = work / f'{phase}.runner.stdout.txt'
    err = work / f'{phase}.runner.stderr.txt'
    cmd = [PYTHON, '-B', str(Path(__file__).resolve()), 'work', phase, str(seed)]
    with out.open('xb', buffering=0) as of, err.open('xb', buffering=0) as ef:
        proc = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=of, stderr=ef, start_new_session=True)
    rec = dict(seed=seed, phase=phase, time=now(), pid=proc.pid, command=cmd, operator=bind(__file__),
               manifest=source[0], entry=source[1], release_sha256=RELEASE_SHA, stdout=str(out), stderr=str(err))
    write(stamp, rec)
    event('FULL02_LAUNCH', rec)


def run_work(seed, phase):
    work = ROOT / f'seed_{seed}'
    stamp = work / f'{phase}.terminal.json'
    summary = dict(seed=seed, phase=phase, pid=os.getpid())
    try:
        source = ensure_source()
        install_imports()
        bindings = read(source[2]['path'])
        if phase == 'initial':
            final = final_checkpoint(seed, bindings['checkpoints'].get(str(seed)))
            checkpoint = write(work / 'final_checkpoint.json', final)
        else:
            checkpoint = bind(work / 'final_checkpoint.json')
        for op in PHASES[phase]:
            stage(work, op, seed, checkpoint, source)
        summary['status'] = 'completed'
    except Exception as exc:
        summary.update(status='stopped', reason=f'{type(exc).__name__}: {exc}')
        traceback.print_exc()
    summary['time'] = now()
    write(stamp, summary)
    event('FULL02_TERMINAL', summary)
    return 0 if summary['status'] == 'completed' else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('start', 'work'))
    parser.add_argument('phase', choices=PHASES)
    parser.add_argument('seed', type=int, choices=SEEDS)
    opts = parser.parse_args()
    if opts.mode == 'start':
        start_work(opts.seed, opts.phase)
        return 0
    return run_work(opts.seed, opts.phase)


if __name__ == '__main__':
    sys.exit(main())
