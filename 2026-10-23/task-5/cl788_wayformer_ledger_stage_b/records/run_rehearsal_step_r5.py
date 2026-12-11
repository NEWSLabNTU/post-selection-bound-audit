"""Resume exactly the signed four-window rehearsal in its existing task root."""
from datetime import datetime
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

CODE = '5d87e52a72f648e2e99ea97cc4cc8a953c393ee15af461c5305407e22ac89a8a'
BINDING = 'd23bf8779ba17abb78f5b03f2d280d9eeec6dbdd9c1568ad01e7324566fd09ac'
CACHE = '3346ca5964a84631692acd91d5d16bf44da8f739519d9e763f9d0dbc289efa8e'
INPUT = '50a611b6bbc87176af16a823cd9f427ae3799240c7be0ca9bce38aefc46d29a3'
CONTROL = '1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8'
SUBSET = 'b195fc983c699baa51929b288ad202fce57af5dc535507c5a2a664befd685053'
RELEASE = '5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b'
S3 = 'cf6226c8dbcd112d4a0c9dcf442a9791c33d807f0f19ace1b2a028dddcc98abd'
S4 = '3461fa4777a7de7fe6326ebe02087cf57c8f6c06bc3146db98f38561230ff777'
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'
STAGES = ('i2','formal','certificate','compare','access_check')
GPU = ('i2','formal','certificate')

def now():
    return datetime.now().astimezone().isoformat(timespec='milliseconds')

def bind(path, expected=None):
    data = Path(path).read_bytes()
    digest = sha256(data).hexdigest()
    if expected and digest != expected:
        raise ValueError(f'{path} expected {expected}, observed {digest}')
    return dict(path=str(path), sha256=digest)

def decode(path):
    return json.loads(Path(path).read_bytes())

def write(path, value):
    with Path(path).open('x',encoding='utf-8',newline='\n') as stream:
        json.dump(value, stream, ensure_ascii=False, sort_keys=True, allow_nan=False)
        stream.write('\n')
        stream.flush()
        os.fsync(stream.fileno())
    return bind(path)

def main():
    p = argparse.ArgumentParser()
    p.add_argument('op', choices=STAGES)
    op = p.parse_args().op
    root = '/tmp3/thsxw_wf/cl788/rehearsal01_20261130_r4/bundle_r5'
    stage = Path(__file__).resolve().parent
    if str(stage) != root:
        raise ValueError('r5 must act inside the already approved CL788 rehearsal root')
    meta = stage/'runmeta'
    for name, expected in (
        ('GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md',RELEASE),
        ('GATE_AND_SUPPLEMENT_03_CL788_PERMUTATION_HOLD.md',S3),
        ('SUPPLEMENT_04_CL788_I1_I3_SCOPE.md',S4)
    ):
        bind(meta/name,expected)
    c = stage/'cl788_wayformer_ledger_stage_b'
    b = bind(c/'PRODUCTION_BINDINGS_CL788.json',BINDING)
    witness = decode(b['path'])
    manifest = bind(c/'SHA256SUMS_CL788_CODE_r5.txt',CODE)
    work = stage.parent/'rehearsal'
    cache = work/'receive'
    bind(cache/'INDEX.json',CACHE)
    fi = bind(work/'input_check'/'INPUT_PREFLIGHT.json',INPUT)
    outcome = decode(fi['path'])
    if outcome['checks'] != 'pass' or outcome['scope'] != 'rehearsal' or outcome['cache_sha256'] != CACHE:
        raise ValueError('rehearsal preflight identity differs')
    controls = dict(**bind(work/'model_check.json',CONTROL),input_preflight=fi)
    directory = work/op
    destination = work/(op+'.json') if op in ('i2','access_check') else directory
    r = dict(step=op,bindings=b,cache=str(cache),cache_sha256=CACHE,destination=str(destination))
    if op in GPU:
        r.update(seed=20261007, subset=bind(c/'REHEARSAL_WINDOWS_CL788.json',SUBSET)['path'], controls=controls,
                 training_watch=dict(decode(meta/'training_watch_142.json'), gpu_receipt=str(work/(op+'.r5.gpu.json'))))
    needed = {'certificate':('formal',),'compare':('formal','certificate'),'access_check':('formal','certificate')}.get(op,())
    for role in needed:
        ledger = work/role
        header = decode(ledger/'HEADER.json')
        raw = header['control_record_utf8'].encode()
        if sha256(raw).hexdigest() != CONTROL or not header['fixed_permutation_hold'] or header['controls_sha256'] != CONTROL:
            raise ValueError('predecessor ledger does not embed the exact original hold')
        r[role] = dict(directory=str(ledger),sha256=decode(ledger/'COMPLETE.json')['ledger_sha256'])
    if op == 'access_check':
        r['packing'] = bind(work/'compare'/'RECEIPT.json')
    req = write(work/(op+'.r5.request.json'), r)
    rel = write(work/(op+'.r5.release.json'), dict(schema='cl788-step-release-v1', approved_by='owner-supplied release and supplements 03/04',
                request_sha256=req['sha256'], step=op, host=142, code_sha256=CODE,
                release_sha256=RELEASE, supplement_03_sha256=S3, supplement_04_sha256=S4))
    command = [sys.executable,'-B',str(c/'code/run_stage_b_r5.py'),
                '--request',req['path'],'--request-sha',req['sha256'],'--release',rel['path'],'--release-sha',rel['sha256'],
                '--code-root',str(stage),'--code-manifest',manifest['path'],'--code-sha',CODE]
    sources = [str(stage/'cl471_wayformer_training/cl787_stage_a'),str(stage/'cl131_post_seed2_tools/tools')]
    launch_env = witness['launch']['20261007']['required_process_env']
    if op in GPU:
        sources += launch_env['PYTHONPATH'].split(os.pathsep)
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(sources), PYTHONDONTWRITEBYTECODE='1',
               PYTHONHASHSEED=launch_env['PYTHONHASHSEED'], CUDA_VISIBLE_DEVICES=MIG if op in GPU else '',
               CUDA_DEVICE_ORDER='PCI_BUS_ID', CUBLAS_WORKSPACE_CONFIG=':4096:8', PYTHONBREAKPOINT='0')
    print('CL788_R5_START',json.dumps(dict(time=now(),op=op,command=command,parent_pid=os.getpid())),flush=True)
    done = subprocess.run(command,env=env)
    key = {'i2':destination, 'formal':directory/'COMPLETE.json', 'certificate':directory/'COMPLETE.json',
           'compare':directory/'RECEIPT.json','access_check':destination}[op]
    result = dict(time=now(), op=op, rc=done.returncode, request_sha256=req['sha256'])
    if key.is_file():
        result['receipt'] = bind(key)
        data = decode(key)
        result['receipt_body'] = data if op != 'i2' else {k:data[k] for k in ('all_passed','diagnostic_only','original_parameter_equal','controls_sha256')}
    stats = work/(op+'.r5.gpu.json')
    if op in GPU and stats.is_file():
        data = decode(stats)
        result['gpu'] = {k:data[k] for k in ('status','baseline','actions','batch_histogram','forward_seconds','wall_seconds','output_logical_bytes','concurrency')}
        result['gpu']['guard_sample_count'] = len(data['during'])
        result['gpu']['guard_max_ratio'] = max((g['ratio'] for g in data['during'] if g['ratio'] is not None),default=None)
        result['gpu']['peak_allocated_bytes'] = max((g['peak_allocated_bytes'] for g in data['forward_batches']),default=None)
        result['gpu']['peak_reserved_bytes'] = max((g['peak_reserved_bytes'] for g in data['forward_batches']),default=None)
        result['gpu']['receipt'] = bind(stats)
    write(work/(op+'.r5.step.json'),result)
    print('CL788_R5_END',json.dumps(result,sort_keys=True),flush=True)
    return done.returncode

if __name__ == '__main__':
    sys.exit(main())
