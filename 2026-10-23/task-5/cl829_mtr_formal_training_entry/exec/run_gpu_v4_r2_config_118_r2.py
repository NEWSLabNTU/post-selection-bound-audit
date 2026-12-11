"""Send one approved v4 r2 scope smoke and recover evidence via the pinned transport."""

import argparse
import ast
import base64
import hashlib
import json
import subprocess
import sys
from pathlib import Path, PurePosixPath
from types import ModuleType

from gpu_v4_r2_target_boundary import EVIDENCE


HERE = Path(__file__).resolve().parent
BUNDLE = HERE / 'prepared_gpu_boundary_v4_r2_config'
MANIFEST = '97a18a5ec63ae1a281c747b3d92ba4b54af059d24658bfc38b1ea7d91ebc4bc3'
TRANSPORT = HERE.parent.parent / 'cl820_labdrive_loader/exec/transport.py'
TRANSPORT_SHA = '4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3'
BOUNDARY = HERE / 'gpu_v4_r2_target_boundary.py'
BOUNDARY_SHA = 'e9073994347102473bfdb58b09e5a8c67839ff45c0c620f2d2a1391574eb9ee1'
PROGRAM = 'candidate_remote_program.py'
OUTER = 'candidate_outer_argv.json'
AUDITOR = 'audit_gpu_boundary_v4_r2.py'
HOST = '118'
GPU = ['GPU-911e7491-9515-5b40-860a-2a3e24c60be8', '00000000:41:00.0', '1']
H5 = '/home/thsxw/labdrive_home/cl820_sample1024/0.h5'
TASK = '/home/thsxw/mtr_formal_118/scope_recovery_v2'
REPLICA = '/home/thsxw/labdrive_home/mtr_formal/scope_recovery_v2'
TARGET_TIMEOUT = 500  # Includes preflight and controller I/O. Child deadline stays 400 + 20 + 10.


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True) + '\n').encode()


def write(path, raw):
    with path.open('xb') as handle:
        handle.write(raw)


def checked(path, digest):
    raw = path.read_bytes()
    if sha(raw) != digest:
        raise ValueError(f'Bound bytes differ: {path.name}')
    return raw


def load_bundle(directory):
    manifest = json.loads(checked(directory / 'manifest.json', MANIFEST))
    files = {name: checked(directory / name, digest) for name, digest in manifest.items()}
    return manifest, files


def marker(raw, prefix):
    matches = [line.removeprefix(prefix) for line in raw.splitlines() if line.startswith(prefix)]
    if len(matches) != 1:
        raise ValueError('Expected one target marker: ' + prefix)
    return json.loads(matches[0])


def verify_evidence(raw_stdout, wire, manifest, files, spec):
    stdout = raw_stdout.decode('utf-8')
    proof = marker(stdout, 'CL829_V4_R2_PREFLIGHT ')
    paths = {spec['mount']['path'], str(PurePosixPath(REPLICA).parent), H5}
    if (proof['host'] != 'newslab-118-server' or proof['gpu'] != [*GPU, 'NVIDIA GeForce RTX 4090']
            or proof['fresh_roots'] != [TASK, REPLICA] or proof['sources'] != spec['sources']
            or set(proof['tools']) != {'/usr/bin/bwrap', '/usr/bin/strace'} or set(proof['mounts']) != paths):
        raise ValueError('Pre-write target proof is incomplete')
    for row in proof['mounts'].values():
        if ((row['target'], row['source'], row['fstype'])
                != (spec['mount']['path'], spec['mount']['source'], spec['mount']['fstype'])
                or 'rw' not in row['options'].split(',')):
            raise ValueError('Pre-write NAS proof differs')
    if set(wire['files']) != set(EVIDENCE):
        raise ValueError('Required evidence files are missing or unexpected')
    raw = {name: base64.b64decode(value, validate=True) for name, value in wire['files'].items()}
    receipt, policy = json.loads(raw['exit.json']), json.loads(raw['policy.json'])
    if receipt != marker(stdout, 'CL829_V2_EXIT '):
        raise ValueError('Durable exit differs from attached exit')
    if (type(receipt['status']) is not int or receipt['status'] != 0 or receipt['issue'] is not None
            or receipt['signals'] != [] or receipt['ready_for_offline_scope_audit'] is not True):
        raise ValueError('Target exit is not ready for offline audit')
    for key, name in (('trace', 'trace.txt'), ('stdout', 'stdout.txt'), ('policy', 'policy.json')):
        if not raw[name] or receipt[key + '_sha256'] != sha(raw[name]):
            raise ValueError(f'Missing or mismatched {name}')
    if (receipt['configuration_sha256'] != manifest['config.json']
            or policy['argv'] != json.loads(files['candidate_inner_argv.json'])
            or policy['environment'] != json.loads(files['packet.json'])['environment']
            or policy['runtime_binaries'] != proof['tools']
            or any(policy['sources'].get(path) != digest for path, digest in spec['sources'].items())):
        raise ValueError('Policy does not bind the approved configuration, sources, tools or argv')
    for name, item in json.loads(files['packet.json'])['files'].items():
        if name.endswith('.py') and policy['sources'].get(f'{TASK}/code/{name}') != item['sha256']:
            raise ValueError('Policy does not bind the staged source: ' + name)
    samples = receipt['samples']
    attached = [line.split(' ', 2)[1:] for line in stdout.splitlines() if line.startswith('CL829_V2_ATTACHED ')]
    if [(int(index), ast.literal_eval(sample)) for index, sample in attached] != list(enumerate(samples, 1)):
        raise ValueError('Attached GPU samples differ from the durable receipt')
    observed = [row for sample in samples for row in sample]
    if not observed or any(uuid != GPU[0] or type(pid) is not int or pid <= 0 for uuid, pid in observed):
        raise ValueError('Scoped compute was not observed exclusively on the assigned GPU')
    seen = {pid for _, pid in observed}
    if (receipt['remaining_sampled_own_gpu_processes'] != []
            or any(int(pid) in seen for _, pid in wire['gpu_processes']) or wire['task_gpu_processes'] != []):
        raise ValueError('Sampled or task-associated GPU processes remain')
    if receipt['own_ipc_entries_left'] != [] or wire['private_ipc_entries'] != []:
        raise ValueError('Private IPC residue remains')
    before, after = policy['before_gpu_settings'], receipt['card_settings_after']
    if (receipt['settings_equal'] is not True or not any(row[0] == GPU[0] for row in before)
            or before != after or after != wire['gpu_settings']):
        raise ValueError('GPU settings evidence differs')
    return raw


def run_once(client, directory, record):
    manifest, files = load_bundle(directory)
    boundary = checked(BOUNDARY, BOUNDARY_SHA)
    outer = json.loads(files[OUTER])
    packet = json.loads(files['packet.json'])
    mount = json.loads(files['config.json'])['mtr']['mount']
    spec = {'task': TASK, 'replica': REPLICA, 'h5': H5, 'gpu': GPU, 'mount': mount,
            'sources': packet['existing_sources']}
    guarded_outer = [*outer[:-1], '-c', boundary.decode('utf-8'), 'preflight-exec',
                     json.dumps(spec, sort_keys=True), *outer]
    record.mkdir()
    client.RECORDS = record
    write(record / 'dispatch.json', encode({
        'manifest': MANIFEST, 'outer_argv': outer, 'target_sha256': manifest[PROGRAM],
        'config_sha256': manifest['config.json'], 'audit_sha256': manifest[AUDITOR],
        'boundary_sha256': sha(boundary), 'transport_sha256': TRANSPORT_SHA,
        'host': HOST, 'local_transport_timeout_seconds': TARGET_TIMEOUT,
    }))
    try:
        client.logged(HOST, ['nvidia-smi'], 'first_nvidia_smi.txt', timeout=30)
        client.logged(HOST, guarded_outer, 'target_ssh.txt', files[PROGRAM], (PROGRAM, manifest[PROGRAM]),
                      'target_stdout.txt', timeout=TARGET_TIMEOUT)
        client.logged(HOST, [*outer, 'collect', TASK], 'readback_ssh.txt', boundary,
                      (BOUNDARY.name, sha(boundary)), 'readback_wire.json', timeout=90)
        raw = verify_evidence((record / 'target_stdout.txt').read_bytes(),
                              json.loads((record / 'readback_wire.json').read_bytes()), manifest, files, spec)
        for name, data in raw.items():
            write(record / name, data)
        load_bundle(directory)
        audit_output = record / 'offline_audit.json'
        isolate = (
            'import runpy, sys\n'
            'from pathlib import Path\n'
            'sys.argv.pop(0)\n'
            'sys.path.insert(0, str(Path(sys.argv[0]).parent))\n'
            'runpy.run_path(sys.argv[0], run_name="__main__")'
        )
        command = [sys.executable, '-I', '-B', '-c', isolate, str((directory / AUDITOR).resolve()),
                   *[str((record / name).resolve()) for name in ('trace.txt', 'stdout.txt', 'policy.json', 'exit.json')],
                   str(audit_output.resolve())]
        result = subprocess.run(command, capture_output=True, timeout=90)
        write(record / 'offline_audit_stdout.txt', result.stdout)
        write(record / 'offline_audit_stderr.txt', result.stderr)
        if result.returncode or json.loads(audit_output.read_bytes())['result'] != 'SCOPE_CHECKED_DEVICE_EVIDENCE_REVIEW_REQUIRED':
            raise ValueError('Offline audit did not reach separate device evidence review')
    except (Exception, KeyboardInterrupt) as error:
        write(record / 'disposition.json', encode({'result': 'STOP_FIRST_FAILURE', 'reason': repr(error)}))
        raise
    disposition = {'result': 'SCOPE_CHECKED_DEVICE_EVIDENCE_REVIEW_REQUIRED',
                   'offline_audit_sha256': sha(audit_output.read_bytes()),
                   'wire_sha256': sha((record / 'readback_wire.json').read_bytes())}
    write(record / 'disposition.json', encode(disposition))
    return disposition


def load_transport():
    raw = checked(TRANSPORT, TRANSPORT_SHA)
    client = ModuleType('cl829_pinned_transport')
    client.__file__ = str(TRANSPORT)
    exec(compile(raw, str(TRANSPORT), 'exec'), vars(client))
    return client


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--after-ruling', required=True, type=Path)
    parser.add_argument('--ruling-sha256', required=True)
    args = parser.parse_args()
    ruling = checked(args.after_ruling, args.ruling_sha256)
    authorization = f'CL829_GPU_V4_R2_CONFIG_118_AUTHORIZATION {MANIFEST} {sha(Path(__file__).read_bytes())}' + ' [C06][C07]'
    receipt_prefix = 'CLAIMS_' + args.after_ruling.stem
    receipts = [path.read_text(encoding='utf-8') for path in args.after_ruling.parent.glob(receipt_prefix + '*.txt')]
    if (authorization not in ruling.decode('utf-8').splitlines()
            or not any(item.rstrip().endswith('RESULT: PASS')
                       and f'draft sha256 after fill: {args.ruling_sha256}' in item.splitlines() for item in receipts)):
        raise ValueError('Separate digest-bound authorization is absent')
    record = HERE / 'records/gpu_v4_r2_config_scope_validation_118'
    print(json.dumps(run_once(load_transport(), BUNDLE, record), sort_keys=True))


if __name__ == '__main__':
    main()
