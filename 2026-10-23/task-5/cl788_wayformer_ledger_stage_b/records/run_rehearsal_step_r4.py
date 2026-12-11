"""Turn the owner's current release and completed step receipts into exact CLI inputs."""
from datetime import datetime
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

CODE = '31bb652b4acc956ba15e541a3a46e3c9cb0d2c816e7341db23d63b3124896914'
BINDING = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
SUBSET = 'b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053'
RELEASE = '5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b'
SUPPLEMENT = '4db695d1395a58ff67e70be3124497ba0b1f055b9c16fc214837b4a43ec6cd6b'
REGISTRATION = 'bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63'
SIGNATURE = '31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
HOSTS = dict(cache=241, transfer=241, receive=142, input_check=142, model_check=142,
             formal=142, certificate=142, compare=142, access_check=142)
GPU = ('model_check', 'formal', 'certificate')

def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')

def digest(path):
    h = sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda: f.read(1<<20), b''):
            h.update(block)
    return h.hexdigest()

def binding(path, expected=None):
    path = Path(path)
    got = digest(path)
    if expected is not None and got != expected:
        raise ValueError(f'{path}: observed={got}, expected={expected}')
    return dict(path=str(path), sha256=got)

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(',',':')).encode()

def create(path, obj):
    with path.open('xb') as f:
        f.write(canonical(obj)+b'\n')
        f.flush()
        os.fsync(f.fileno())
    return binding(path)

def load(path):
    return json.loads(Path(path).read_bytes())

def verdict(path, field, value):
    out = load(path)
    if out[field] != value:
        raise ValueError(f'completed predecessor receipt disagrees: {path}')
    return out

def main():
    p = argparse.ArgumentParser()
    p.add_argument('host', type=int, choices=(241,142))
    p.add_argument('scope', choices=('rehearsal','full'))
    p.add_argument('op', choices=tuple(HOSTS))
    p.add_argument('--start-log-sha')
    a = p.parse_args()
    if HOSTS[a.op] != a.host or (a.scope == 'full' and a.op not in ('cache','transfer','receive','input_check')):
        raise ValueError('operation exceeds the release host or scope')
    base = Path('/home/thsxw/cl788' if a.host == 241 else '/tmp3/thsxw_wf/cl788')
    stage = Path(__file__).resolve().parent
    if stage.parent.parent != base:
        raise ValueError('execution root is outside the task directory')
    code_dir = stage / 'cl788_wayformer_ledger_stage_b'
    meta = stage / 'runmeta'
    manifest = binding(code_dir / 'SHA256SUMS_CL788_CODE_r4.txt', CODE)
    for name, value in (
        ('GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md', RELEASE),
        ('SUPPLEMENT_02_CL788_REHEARSAL_FACT_CORRECTION.md', SUPPLEMENT),
        ('BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md', REGISTRATION),
        ('SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md', SIGNATURE),
    ):
        binding(meta / name, value)
    b = binding(code_dir / 'PRODUCTION_BINDINGS_CL788.json', BINDING)
    production = load(b['path'])
    dev = production['dev']
    work = stage.parent / a.scope
    work.mkdir(exist_ok=True)
    if a.scope == 'full':
        predecessor = stage.parent / 'rehearsal_clearance.json'
        verdict(predecessor, 'scope', 'rehearsal')
        verdict(predecessor, 'input_check', 'pass')
    op = a.op
    request = dict(step=op, bindings=b)
    target = work / op
    cache_here = work / ('cache' if a.host == 241 else 'receive')
    archive = work / 'history_cache.tar'
    tar_receipt = archive.with_suffix('.receipt.json')
    if op == 'cache':
        build_log = binding(meta / f'build_log_{a.scope}.json')
        start = binding(work / 'access_log_start.json', a.start_log_sha)
        if not a.start_log_sha:
            raise ValueError('signed build needs a pre-open append receipt')
        observed = verdict(start['path'], 'build_log_sha256', build_log['sha256'])
        if not observed['ok'] or observed['phase'] != 'start' or observed['scope'] != a.scope:
            raise ValueError('the access log start does not bind this operation')
        request.update(coverage=str(meta/'ego_coverage.csv'), build_log=build_log)
        if a.scope == 'rehearsal':
            request['subset'] = str(code_dir / 'REHEARSAL_WINDOWS_CL788.json')
    elif op == 'receive':
        request.update(archive=str(archive), transfer_receipt=binding(tar_receipt))
    else:
        index = cache_here / 'INDEX.json'
        cache_sha = digest(index)
        request.update(cache=str(cache_here), cache_sha256=cache_sha)
        if op == 'transfer':
            target = archive
            request['build_receipt'] = binding(cache_here.with_suffix('.receipt.json'))
        elif op == 'input_check':
            received = verdict(cache_here.with_suffix('.receipt.json'), 'cache_sha256', cache_sha)
            if int(received['members']) != len(load(index)['windows'])+1:
                raise ValueError('received cache receipt count differs')
            source = verdict(work/'cache_build_241.receipt.json', 'cache_sha256', cache_sha)
            registered_window = SUBSET if a.scope == 'rehearsal' else dev['windows']['sha256']
            if source['status'] != 'pass' or source['h5_sha256'] != dev['h5']['sha256'] or source['window_manifest_sha256'] != registered_window:
                raise ValueError('241 build receipt differs from the released input identity')
            request.update(scope=a.scope, autobot=binding(meta/'autobot_positive_L.json'),
                           cache_bindings={k: source[k] for k in ('h5_sha256','window_manifest_sha256','projection_sha256','source_sha256')})
        elif op in GPU:
            inputroot = work / 'input_check' / 'INPUT_PREFLIGHT.json'
            verdict(inputroot, 'cache_sha256', cache_sha)
            verdict(inputroot, 'checks', 'pass')
            request['subset'] = binding(code_dir / 'REHEARSAL_WINDOWS_CL788.json', SUBSET)['path']
            request['seed'] = 20261007
            request['training_watch'] = dict(load(meta / 'training_watch_142.json'),
                                             gpu_receipt=str(work / (op + '.gpu.json')))
            if op == 'model_check':
                target = work/'model_check.json'
                request['controls'] = binding(inputroot)
            else:
                request['controls'] = binding(work/'model_check.json')
                if op == 'certificate':
                    done = load(work/'formal'/'COMPLETE.json')
                    request['formal'] = dict(directory=str(work/'formal'), sha256=done['ledger_sha256'])
        elif op in ('compare', 'access_check'):
            for role in ('formal','certificate'):
                done = load(work/role/'COMPLETE.json')
                request[role] = dict(directory=str(work/role), sha256=done['ledger_sha256'])
            if op == 'access_check':
                target = work/'access_check.json'
                request['packing'] = binding(work/'compare'/'RECEIPT.json')
    request['destination'] = str(target)
    req = create(work / (op + '.request.json'), request)
    rel = create(work / (op + '.release.json'),
                 dict(schema='cl788-step-release-v1', approved_by='owner-supplied release 01 r2 and supplement 02',
                      request_sha256=req['sha256'], step=op, host=a.host, code_sha256=CODE,
                      release_sha256=RELEASE, supplement_sha256=SUPPLEMENT,
                      registration_sha256=REGISTRATION, signature_sha256=SIGNATURE))
    command = [sys.executable, '-B', str(code_dir/'code/run_stage_b_r4.py'),
               '--request', req['path'], '--request-sha', req['sha256'],
               '--release', rel['path'], '--release-sha', rel['sha256'],
               '--code-root', str(stage), '--code-manifest', manifest['path'], '--code-sha', CODE]
    env = dict(os.environ, PYTHONPATH=os.pathsep.join((
        str(stage/'cl471_wayformer_training/cl787_stage_a'),
        str(stage/'cl131_post_seed2_tools/tools'),
        )), PYTHONDONTWRITEBYTECODE='1', CUDA_DEVICE_ORDER='PCI_BUS_ID', PYTHONBREAKPOINT='0',
               CUDA_VISIBLE_DEVICES=MIG if op in GPU else '',
               CUBLAS_WORKSPACE_CONFIG=':4096:8')
    if a.host == 142 and op in GPU:
        # Restore the two editable training dependencies from the exact launch metadata.
        cfg = production['launch']['20261007']['required_process_env']
        env['PYTHONPATH'] += os.pathsep + cfg['PYTHONPATH']
        env['PYTHONHASHSEED'] = cfg['PYTHONHASHSEED']
    print('CL788_STEP_START', json.dumps(dict(time=now(), stage=a.scope, step=op, command=command, parent_pid=os.getpid())), flush=True)
    done = subprocess.run(command, env=env)
    result = dict(time=now(), step=op, scope=a.scope, host=a.host, rc=done.returncode, request_sha256=req['sha256'])
    key = {'cache':cache_here.with_suffix('.receipt.json'), 'transfer':tar_receipt,
           'receive':cache_here.with_suffix('.receipt.json'), 'input_check':target/'INPUT_PREFLIGHT.json',
           'model_check':target, 'formal':target/'COMPLETE.json', 'certificate':target/'COMPLETE.json',
           'compare':target/'RECEIPT.json', 'access_check':target}[op]
    if key.is_file():
        result['receipt'] = binding(key)
        result['receipt_body'] = load(key) if op != 'model_check' else {k: load(key)[k] for k in ('status','cache_sha256')}
    gpu = work / (op + '.gpu.json')
    if op in GPU and gpu.is_file():
        stats = load(gpu)
        result['gpu'] = {k: stats[k] for k in ('status','baseline','during','actions','batch_histogram','forward_seconds','wall_seconds','output_logical_bytes','concurrency')}
        result['gpu']['peak_allocated'] = max((x['peak_allocated_bytes'] for x in stats['forward_batches']), default=None)
        result['gpu']['peak_reserved'] = max((x['peak_reserved_bytes'] for x in stats['forward_batches']), default=None)
        result['gpu']['receipt'] = binding(gpu)
    create(work/(op+'.step.json'), result)
    print('CL788_STEP_END', json.dumps(result, ensure_ascii=False, sort_keys=True), flush=True)
    return done.returncode

if __name__ == '__main__':
    sys.exit(main())
