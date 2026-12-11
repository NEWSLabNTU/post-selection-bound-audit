"""Launch the optional r7 certificate path, followed by the exact r6 CPU checks."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import time
import traceback


ROOT = Path('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
BUNDLE = ROOT / 'bundle_r7'
TASK = 'cl788_wayformer_ledger_stage_b'
SUBSET_SHA = 'b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053'

if Path(__file__).resolve().parent == BUNDLE:
    sys.path.insert(0, str(ROOT / 'bundle'))
    sys.path.insert(0, str(BUNDLE / 'code'))

import run_full_ledger02 as base


def ensure_bundle(sha):
    if Path(__file__).resolve().parent != BUNDLE:
        raise ValueError('expected the installed r7 bundle')
    base.install_imports()
    manifest = base.bind(BUNDLE / 'SHA256SUMS_CL788_CODE_r7.txt', sha)
    lines = Path(manifest['path']).read_text(encoding='utf-8').splitlines()
    contents = {name: expected for expected, name in (line.split('  ', 1) for line in lines)}
    paths = {'run_full_ledger02_r7.py': Path(__file__), 'code/certificate_parallel_r7.py': BUNDLE / 'code/certificate_parallel_r7.py',
             'r6/run_full_ledger02.py': ROOT / 'bundle/run_full_ledger02.py',
             'r6/SHA256SUMS_CL788_CODE_r6.txt': ROOT / f'bundle/{TASK}/SHA256SUMS_CL788_CODE_r6.txt'}
    if set(paths) != set(contents):
        raise ValueError('r7 manifest scope differs')
    for name, path in paths.items():
        base.bind(path, contents[name])
    source = base.ensure_source()
    from run_stage_b_r6 import verify_bundle

    verify_bundle(base.BUNDLE, source[0]['path'], base.MANIFEST_SHA)
    return source


def choose_four(rows, subset):
    fields = ('recording_id', 'anchor_us', 'center_id')
    positions = {tuple(row['key'][name] for name in fields): i for i, row in enumerate(rows)}
    selected = [positions[tuple(row[name] for name in fields)] for row in subset]
    if len(selected) != 4 or len(set(selected)) != 4:
        raise ValueError('serial audit must use the four signed rehearsal windows')
    return selected


def prior_receipts(work, previous):
    if previous is None:
        return None
    older = work / f'certificate_r7_{previous}'
    terminal = base.read(older / 'terminal.json')
    if terminal['status'] != 'stopped':
        raise ValueError('resume requires a prior stopped attempt before new work')
    ledger = older / 'ledger'
    header = base.bind(ledger / 'HEADER.json')['sha256']
    windows = {p.stem: base.bind(p)['sha256'] for p in ledger.iterdir()
               if re.fullmatch('[a-f0-9]{64}\\.json', p.name)}
    return dict(path=str(ledger), header=header, windows=windows, terminal=base.bind(older / 'terminal.json'))


def run_children(attempt, plan, ranks, role, manifest_sha, watch, env, expected, destination):
    from certificate_parallel_r7 import ParallelGuard, read_worker

    watch = dict(watch, gpu_receipt=str(attempt / f'{role}.gpu.json'))
    guard = ParallelGuard(destination, watch, len(ranks))
    with guard:
        try:
            for rank in ranks:
                command = [base.PYTHON, '-B', str(Path(__file__).resolve()), 'worker', str(plan['seed']),
                           plan['attempt'], manifest_sha, '--plan-sha', plan['sha256'], '--role', role, '--rank', str(rank)]
                guard.start(role, command, env, attempt / f'{role}_{rank}.log')
            guard.wait()
            for rank, (_, child) in zip(ranks, guard.children):
                report = base.read(attempt / f'{role}_{rank}.json')
                if (report['role'], report['rank'], report['pid']) != (role, rank, child.pid):
                    raise ValueError('child report identity differs')
                guard.summaries.append(report)
        finally:
            if any(child.poll() is None for _, child in guard.children):
                guard.stop_children()
    if guard.failure:
        raise RuntimeError(guard.failure)
    reports = [read_worker(attempt, role, rank, child.pid, expected[rank], destination)
               for rank, (_, child) in zip(ranks, guard.children)]
    return reports


def checks_after_certificate(attempt, seed, source, refs):
    manifest, entry, bindings, _ = source
    packing = None
    for op in ('compare', 'access_check'):
        dest = attempt / (op if op == 'compare' else 'access_check.json')
        request = dict(step=op, seed=seed, bindings=bindings, destination=str(dest), cache_sha256=base.CACHE_SHA,
                       cache=str(base.FULL_CACHE / 'receive'), **refs)
        if op == 'access_check':
            request['packing'] = packing
        req = base.write(attempt / f'{op}.request.json', request)
        release = base.write(attempt / f'{op}.release.json', dict(schema='cl788-step-release-v1',
                             approved_by='owner-supplied full ledger release after r7 audit', host=142, step=op,
                             request_sha256=req['sha256'], code_sha256=base.MANIFEST_SHA, release_sha256=base.RELEASE_SHA))
        command = [base.PYTHON, '-B', entry['path'], '--request', req['path'], '--request-sha', req['sha256'],
                   '--release', release['path'], '--release-sha', release['sha256'], '--code-root', str(base.BUNDLE),
                   '--code-manifest', manifest['path'], '--code-sha', base.MANIFEST_SHA]
        env = dict(os.environ, CUDA_VISIBLE_DEVICES='', PYTHONDONTWRITEBYTECODE='1',
                   PYTHONPATH=os.pathsep.join((str(base.BUNDLE / 'cl471_wayformer_training/cl787_stage_a'),
                                              str(base.BUNDLE / 'cl131_post_seed2_tools/tools'))))
        stdout, stderr = attempt / f'{op}.stdout.txt', attempt / f'{op}.stderr.txt'
        with stdout.open('xb', buffering=0) as out, stderr.open('xb', buffering=0) as err:
            proc = subprocess.run(command, env=env, stdout=out, stderr=err, stdin=subprocess.DEVNULL)
        base.event('R7_CPU_END', dict(seed=seed, op=op, rc=proc.returncode, request=req, release=release,
                                     stdout=base.bind(stdout), stderr=base.bind(stderr)))
        if proc.returncode:
            raise RuntimeError(f'r6 {op} refused the bound ledgers')
        if op == 'compare':
            packing = base.bind(dest / 'RECEIPT.json')
            result = base.read(packing['path'])
            base.event('R7_PACKING', result)
            if result['actions'] != base.COUNT or result['status'] != 'ready' or result['max_xy_mm'] > 0.1:
                raise RuntimeError('comparison requires the registered investigation before access_check')
        else:
            output = base.read(dest)
            if (output['status'], output['comparison'], output['packing_sha256']) != ('settled', 'include', packing['sha256']):
                raise ValueError('r6 access_check does not bind the passing comparison')
            base.event('R7_ACCESS_CHECK', dict(receipt=base.bind(dest), result=output))


def run_certificate(work, attempt, opts, source):
    from certificate_parallel_r7 import action_count, assignments, same_shards, write_complete
    from wfledger.history import load_cache_index
    from wfledger.storage import file_sha, json_new, json_verified

    _, _, bindings, _ = source
    model_gate = base.read(work / 'model_check.step.json')
    formal_gate = base.read(work / 'formal.step.json')
    if (model_gate['status'], formal_gate['status']) != ('completed', 'completed'):
        raise ValueError('r7 requires completed model check and formal ledger')
    control = base.bind(work / 'model_check.json', model_gate['output']['sha256'])
    checkpoint = base.bind(work / 'final_checkpoint.json')
    ckpt = base.read(checkpoint['path'])
    formal = base.ledger_ref(work, 'formal', control, ckpt['sha256'])
    if formal != formal_gate['ledger'] or ckpt['seed'] != opts.seed:
        raise ValueError('formal ledger identity or seed differs from the initial run')
    cache = base.FULL_CACHE / 'receive'
    rows = load_cache_index(cache, base.CACHE_SHA)['windows']
    if len(rows) != 2915 or sum(map(action_count, rows)) != base.COUNT:
        raise ValueError('r7 cache action scope differs')
    original = base.read(bindings['path'])
    if opts.seed == 20261008:
        actual = base.final_checkpoint(opts.seed, None)
        if actual != ckpt:
            raise ValueError('third seed final record changed before certificate')
    workers = assignments(rows, opts.workers)
    subset = json_verified(base.BUNDLE / TASK / 'REHEARSAL_WINDOWS_CL788.json', SUBSET_SHA)
    four = choose_four(rows, subset)
    parallel = attempt / 'ledger'
    audit = attempt / 'serial_four'
    parallel.mkdir()
    audit.mkdir()
    prior = prior_receipts(work, opts.previous)
    header = dict(base.read(work / 'formal/HEADER.json'), packing='certificate', batch_size=1,
                  stage_b_tool_sha256=opts.manifest_sha)
    json_new(parallel / 'HEADER.json', header)
    if prior is not None:
        json_new(attempt / 'PRIOR.json', prior)
    base.event('R7_BIND', dict(seed=opts.seed, formal=formal, controls=control, checkpoint=checkpoint,
                              release_sha256=base.RELEASE_SHA, r7_manifest_sha256=opts.manifest_sha))
    plan = dict(seed=opts.seed, attempt=opts.attempt, parent_pid=os.getpid(), bindings=bindings, cache=str(cache),
                cache_sha256=base.CACHE_SHA, header_sha256=file_sha(parallel / 'HEADER.json'),
                third_checkpoint=checkpoint if opts.seed == 20261008 else None, assignments=workers,
                audit=four, prior=prior)
    json_new(attempt / 'PLAN.json', plan)
    plan['sha256'] = file_sha(attempt / 'PLAN.json')
    env = dict(os.environ, CUDA_VISIBLE_DEVICES=base.MIG, CUDA_DEVICE_ORDER='PCI_BUS_ID', CUBLAS_WORKSPACE_CONFIG=':4096:8',
               PYTHONDONTWRITEBYTECODE='1', PYTHONBREAKPOINT='0',
               PYTHONHASHSEED=original['launch'][str(opts.seed)]['required_process_env']['PYTHONHASHSEED'])
    external = original['launch'][str(opts.seed)]['required_process_env']['PYTHONPATH']
    env['PYTHONPATH'] = os.pathsep.join((str(base.BUNDLE / 'cl131_post_seed2_tools/tools'), external))
    values = [[rows[i]['window_id'] for i in group] for group in workers]
    timer = time.perf_counter()
    parallel_receipts = run_children(attempt, plan, range(opts.workers), 'parallel', opts.manifest_sha,
                                    base.gpu_preflight(attempt, 'parallel'), env, values, parallel)
    parallel_s = time.perf_counter() - timer
    proofs = {wid: report for receipt in parallel_receipts for wid, report in receipt['windows'].items()}
    sampled = [rows[i]['window_id'] for i in four]
    serial, = run_children(attempt, plan, range(1), 'audit', opts.manifest_sha,
                           base.gpu_preflight(attempt, 'audit'), env, [sampled], audit)
    comparisons = same_shards(proofs, serial['windows'], sampled)
    matched = all(row['identical'] and row['receipt_identical'] for row in comparisons)
    audit_witness = base.write(attempt / 'SERIAL_AUDIT.json', dict(seed=opts.seed, all_identical=matched, windows=comparisons,
                                serial_actions=serial['logical_actions'], serial_steps=serial['new_actions'],
                                serial_gpu=base.bind(attempt / 'audit.gpu.json')))
    base.event('R7_AUDIT_RESULT', dict(seed=opts.seed, all_identical=matched, witness=audit_witness, windows=comparisons))
    if not matched:
        raise RuntimeError('serial audit disagrees: preserve sampled shards and switch this seed to the r6 serial route')
    certificate = write_complete(parallel, rows, proofs, base.COUNT)
    measured = dict(seed=opts.seed, certificate=certificate, audit=audit_witness,
                    new_parallel_actions=sum(r['new_actions'] for r in parallel_receipts),
                    logical_actions=base.COUNT, parallel_wall_s=parallel_s, workers=opts.workers,
                    gpu=base.bind(attempt / 'parallel.gpu.json'), card=base.MIG)
    base.write(attempt / 'CERTIFICATE_RESULT.json', measured)
    base.event('R7_CERTIFICATE_END', measured)
    checks_after_certificate(attempt, opts.seed, source, dict(formal=formal, certificate=certificate))


def launch(attempt, opts):
    attempt.mkdir()
    command = [base.PYTHON, '-B', str(Path(__file__).resolve()), 'work', str(opts.seed), opts.attempt, opts.manifest_sha,
               '--workers', str(opts.workers)]
    if opts.previous is not None:
        command += ['--previous', opts.previous]
    with (attempt / 'runner.stdout.txt').open('xb', buffering=0) as out, (attempt / 'runner.stderr.txt').open('xb', buffering=0) as err:
        job = subprocess.Popen(command, start_new_session=True, stdin=subprocess.DEVNULL, stdout=out, stderr=err)
    stamp = dict(seed=opts.seed, pid=job.pid, command=command, time=base.now(), manifest_sha256=opts.manifest_sha)
    base.write(attempt / 'launch.json', stamp)
    base.event('R7_LAUNCH', stamp)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=('launch', 'work', 'worker'))
    parser.add_argument('seed', type=int, choices=base.SEEDS)
    parser.add_argument('attempt')
    parser.add_argument('manifest_sha')
    parser.add_argument('--workers', type=int, choices=(4,8), default=8)
    parser.add_argument('--previous')
    parser.add_argument('--plan-sha')
    parser.add_argument('--role', choices=('parallel','audit'))
    parser.add_argument('--rank', type=int)
    opts = parser.parse_args()
    if not re.fullmatch('a[0-9]{2}', opts.attempt) or (opts.previous and not re.fullmatch('a[0-9]{2}', opts.previous)):
        raise ValueError('invalid attempt identifier')
    source = ensure_bundle(opts.manifest_sha)
    work = ROOT / f'seed_{opts.seed}'
    attempt = work / f'certificate_r7_{opts.attempt}'
    if opts.mode == 'worker':
        from certificate_parallel_r7 import worker

        worker(attempt, opts.plan_sha, opts.role, opts.rank)
        return 0
    if opts.mode == 'launch':
        launch(attempt, opts)
        return 0
    status = dict(seed=opts.seed, attempt=opts.attempt, pid=os.getpid())
    try:
        run_certificate(work, attempt, opts, source)
        status['status'] = 'completed'
    except Exception as exc:
        status.update(status='stopped', reason=f'{type(exc).__name__}: {exc}')
        traceback.print_exc()
    status['time'] = base.now()
    base.write(attempt / 'terminal.json', status)
    base.event('R7_TERMINAL', status)
    return 0 if status['status'] == 'completed' else 1


if __name__ == '__main__':
    sys.exit(main())
