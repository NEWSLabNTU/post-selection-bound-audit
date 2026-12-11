"""Continue the three released ledgers, stopping at the bound scientific and resource gates."""

import argparse
import json
from pathlib import Path
import os
import subprocess
import sys
import time
import traceback


ROOT = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
R7_SHA = 'e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4'
R7 = ROOT / 'bundle_r7/run_full_ledger02_r7.py'
R7_SHA_CODE = '6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d'
R6 = ROOT / 'bundle/run_full_ledger02.py'
R6_SHA_CODE = 'af9c4aa2d19e32ee067dc50833e553f60f18f8bcfed8510a089c15e898da9b6a'

if Path(__file__).resolve().parent == ROOT:
    sys.path.insert(0, str(ROOT / 'bundle'))

import run_full_ledger02 as base


def active(pid, script):
    path = Path('/proc') / str(int(pid)) / 'cmdline'
    try:
        return str(script).encode() in path.read_bytes().split(b'\x00')
    except FileNotFoundError:
        return False


def complete_document(path):
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        return None
    return json.loads(data) if data.endswith(b'\n') else None


def wait_terminal(launch, terminal, entry):
    stamp = base.read(launch)
    while True:
        result = complete_document(terminal)
        if result is not None:
            if result['pid'] != stamp['pid'] or result['seed'] != stamp['seed']:
                raise ValueError('terminal receipt does not bind the launched seed and PID')
            return result
        if not active(stamp['pid'], entry):
            result = complete_document(terminal)
            if result is not None and (result['pid'],result['seed']) == (stamp['pid'],stamp['seed']):
                return result
            raise RuntimeError(f'worker {stamp["seed"]} stopped without a complete terminal receipt')
        time.sleep(20)


def ready_initial(work, seed):
    status = wait_terminal(work/'initial.launch.json', work/'initial.terminal.json', R6)
    base.event('FULL02_SEQUENCE_INITIAL', status)
    if status['status'] != 'completed' or status['seed'] != seed:
        raise RuntimeError(f'initial ledger stopped for seed {seed}: {status.get("reason")}')


def wait_third_terminal():
    last = None
    while True:
        run = base.read(base.DAEMON)['runs']['formal-s20261008-v1']
        state = run.get('state')
        result = run.get('result') or {}
        if state == 'finished' and (result.get('status'),result.get('exit_code'),result.get('completed_epochs')) == ('finished',0,150):
            base.event('FULL02_SEQUENCE_THIRD', dict(seed=20261008, state=state, completed_epochs=150, time=base.now()))
            return
        if state != 'running':
            raise RuntimeError(f'third training did not reach the required terminal state: {state}')
        if state != last:
            base.event('FULL02_SEQUENCE_WAIT', dict(seed=20261008, state='waiting for finished 150 epochs', time=base.now()))
        last = state
        time.sleep(60)


def serial_route(work, seed):
    subprocess.run([base.PYTHON, '-B', str(R6), 'start', 'serial', str(seed)], check=True, stdin=subprocess.DEVNULL)
    state = wait_terminal(work/'serial.launch.json', work/'serial.terminal.json', R6)
    if state['status'] != 'completed':
        raise RuntimeError(f'fallback serial route stopped for seed {seed}: {state.get("reason")}')
    return work/'certificate', work, state, 'serial_fallback'


def certificate_route(work, seed):
    attempt = work/'certificate_r7_a01'
    subprocess.run([base.PYTHON, '-B', str(R7), 'launch', str(seed), 'a01', R7_SHA, '--workers', '8'],
                   check=True, stdin=subprocess.DEVNULL)
    state = wait_terminal(attempt/'launch.json', attempt/'terminal.json', R7)
    if state['status'] == 'completed':
        return attempt/'ledger', attempt, state, 'r7_parallel'
    audit_file = attempt/'SERIAL_AUDIT.json'
    if audit_file.is_file() and base.read(audit_file)['all_identical'] is False and state.get('reason','').startswith(
            'RuntimeError: serial audit disagrees:'):
        base.event('FULL02_SEQUENCE_SERIAL_FALLBACK', dict(seed=seed, audit=base.bind(audit_file), terminal=state))
        return serial_route(work, seed)
    raise RuntimeError(f'certificate stopped for seed {seed}: {state.get("reason")}')


def delivery(work, seed, certificate, action_root, terminal, method):
    expected_files = {
        'model_check':work/'model_check.json', 'final_checkpoint':work/'final_checkpoint.json',
        'formal_gpu':work/'formal.gpu.json', 'compare':action_root/'compare/RECEIPT.json',
        'differences':action_root/'compare/DIFFERENCES.jsonl', 'access_check':action_root/'access_check.json',
        'r7_audit':work/'certificate_r7_a01/SERIAL_AUDIT.json',
    }
    if method == 'r7_parallel':
        expected_files.update(certificate_gpu=action_root/'parallel.gpu.json', audit_gpu=action_root/'audit.gpu.json',
                              certificate_result=action_root/'CERTIFICATE_RESULT.json')
    else:
        expected_files['certificate_gpu'] = work/'certificate.gpu.json'
    for role, directory in (('formal', work/'formal'), ('certificate',certificate)):
        for name in ('HEADER.json','INDEX.json','COMPLETE.json'):
            expected_files[role+'_'+name.split('.')[0].lower()] = directory/name
    proof = dict(seed=seed, time=base.now(), method=method, terminal=terminal, card=base.MIG,
                 artefacts={key:base.bind(path) for key,path in expected_files.items()})
    report = base.write(work/'DELIVERY.json', proof)
    base.event('FULL02_SEQUENCE_SEED_DONE', dict(seed=seed, method=method, delivery=report))
    return report


def execute():
    closed = []
    try:
        for seed in base.SEEDS:
            work = ROOT/f'seed_{seed}'
            if seed == 20261008:
                wait_third_terminal()
            if seed != 20261006:
                subprocess.run([base.PYTHON, '-B', str(R6), 'start', 'initial', str(seed)],
                               check=True, stdin=subprocess.DEVNULL)
            ready_initial(work, seed)
            outputs = certificate_route(work, seed)
            closed.append(delivery(work, seed, *outputs))
        result = dict(status='completed', deliveries=closed)
    except Exception as exc:
        traceback.print_exc()
        result = dict(status='stopped', deliveries=closed, reason=f'{type(exc).__name__}: {exc}')
    result['time'] = base.now()
    base.write(ROOT/'sequence.terminal.json', result)
    base.event('FULL02_SEQUENCE_END', result)
    return 0 if result['status'] == 'completed' else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('launch','work'))
    args = parser.parse_args()
    if Path(__file__).resolve().parent != ROOT:
        raise ValueError('coordinator must be installed in the bound production task directory')
    base.bind(R6,R6_SHA_CODE)
    base.bind(R7,R7_SHA_CODE)
    base.bind(ROOT/'bundle_r7/SHA256SUMS_CL788_CODE_r7.txt',R7_SHA)
    base.ensure_source()
    if args.mode == 'work':
        return execute()
    logs = ROOT/'sequence.stdout.txt', ROOT/'sequence.stderr.txt'
    command = [base.PYTHON, '-B', str(Path(__file__).resolve()), 'work']
    with logs[0].open('xb',buffering=0) as out, logs[1].open('xb',buffering=0) as err:
        proc = subprocess.Popen(command, stdin=subprocess.DEVNULL, stdout=out, stderr=err, start_new_session=True)
    receipt = dict(pid=proc.pid, time=base.now(), command=command, operator=base.bind(__file__),
                   r7_manifest_sha256=R7_SHA, release_sha256=base.RELEASE_SHA)
    base.write(ROOT/'sequence.launch.json',receipt)
    base.event('FULL02_SEQUENCE_LAUNCH',receipt)
    return 0


if __name__ == '__main__':
    sys.exit(main())
