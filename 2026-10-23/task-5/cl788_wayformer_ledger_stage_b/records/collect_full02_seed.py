"""Read back only a completed seed's digest-bound ledger and release evidence."""

import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
import re
import subprocess


TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
SSH = T5 / 'cl471_wayformer_training/remote'
REMOTE = PurePosixPath('/tmp3/thsxw_wf/cl788/full02_20261130_r6')
COUNT = 2_563_170
MIG = 'MIG-1f985427-c4d5-5325-8248-9d6294931ce8'


def check(name, observed, expected):
    print(f'{name} observed={observed!r} expected={expected!r}', flush=True)
    if observed != expected:
        raise ValueError(name)


def sha(path):
    result = sha256()
    with path.open('rb') as stream:
        for data in iter(lambda: stream.read(2**20), b''):
            result.update(data)
    return result.hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def parse_delivery(seed, call):
    log = SSH / 'ssh142_log' / f'{call:04}_10.2.15.142'
    meta = read(log/'meta.json')
    content = log/'stdout.txt'
    check('wrapped delivery observation', (meta['rc'], sha(content)), (0, meta['stdout_sha256']))
    marker = 'FULL02_DELIVERY '
    candidates = [json.loads(line[len(marker):]) for line in content.read_text(encoding='utf-8').splitlines()
                  if line.startswith(marker)]
    witness, = [item for item in candidates if item['data']['seed'] == seed]
    data = witness['data']
    check('delivery seed, state and card', (data['seed'], data['terminal']['status'], data['card']), (seed, 'completed', MIG))
    if data['method'] not in ('r7_parallel','serial_fallback'):
        raise ValueError('unexpected production method')
    return witness


def expected_names(seed, method):
    work = REMOTE/f'seed_{seed}'
    parallel = work/'certificate_r7_a01'
    activity = parallel if method == 'r7_parallel' else work
    paths = {'model_check':work/'model_check.json', 'final_checkpoint':work/'final_checkpoint.json',
             'formal_gpu':work/'formal.gpu.json', 'compare':activity/'compare/RECEIPT.json',
             'differences':activity/'compare/DIFFERENCES.jsonl', 'access_check':activity/'access_check.json',
             'r7_audit':parallel/'SERIAL_AUDIT.json'}
    if method == 'r7_parallel':
        paths.update(certificate_gpu=parallel/'parallel.gpu.json', audit_gpu=parallel/'audit.gpu.json',
                     certificate_result=parallel/'CERTIFICATE_RESULT.json')
    else:
        paths['certificate_gpu'] = work/'certificate.gpu.json'
    certificate = parallel/'ledger' if method == 'r7_parallel' else work/'certificate'
    for role, directory in (('formal',work/'formal'),('certificate',certificate)):
        for name in ('HEADER.json','INDEX.json','COMPLETE.json'):
            paths[role+'_'+name.split('.')[0].lower()] = directory/name
    return paths


def transfer(folder, files):
    batch = folder/'readback.sftp'
    with batch.open('x',encoding='utf-8',newline='\n') as stream:
        for item in files.values():
            stream.write(f'get {item["remote"]} "{item["local"].as_posix()}"\n')
        stream.write('bye\n')
    command = ['sftp.exe','-C','-b',str(batch),'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
               '-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4',
               '-o',f'UserKnownHostsFile={SSH/"known_hosts_142"}','thsxw@10.2.15.142']
    subprocess.run(command, check=True, stdin=subprocess.DEVNULL)
    for key, item in files.items():
        check(key + ' SHA-256', sha(item['local']), item['sha256'])


def ledger(files, role):
    header = files[role+'_header']
    index = files[role+'_index']
    completed = read(files[role+'_complete']['local'])
    check(role + ' final ledger identity', (completed['ledger_sha256'],completed['windows'],completed['actions']),
          (index['sha256'],2915,COUNT))
    with index['local'].open('rb') as stream:
        prefix = stream.read(84)
    if not prefix.startswith(b'{"header_sha256":"' + header['sha256'].encode() + b'"'):
        raise ValueError(role + ' canonical index header binding differs')
    return read(header['local']), index['sha256']


def gpu_summary(path):
    stats = read(path)
    check(path.name + ' device and protection', (stats['cuda_visible'],stats['status']), (MIG,'pass'))
    ratios = [row['ratio'] for row in stats['during'] if row['ratio'] is not None]
    return dict(card=stats['cuda_visible'], concurrency=stats['concurrency'], wall_seconds=stats['wall_seconds'],
                forward_seconds=stats['forward_seconds'], actions=stats['actions'], guard_max_ratio=max(ratios,default=None),
                guard_samples=len(stats['during']), baseline=stats['baseline'])


def delivered_summary(seed, method, files):
    formal_header, formal = ledger(files,'formal')
    certificate_header, certificate = ledger(files,'certificate')
    check('same full inputs and model', (formal_header['cache_sha256'],formal_header['model'],formal_header['controls_sha256']),
          (certificate_header['cache_sha256'],certificate_header['model'],certificate_header['controls_sha256']))
    control = read(files['model_check']['local'])
    check('bound control digest and window count', (files['model_check']['sha256'],len(control['results'])),
          (formal_header['controls_sha256'],100))
    compare = read(files['compare']['local'])
    check('post-packing comparison', (compare['status'],compare['actions'],compare['formal_sha256'],
          compare['certificate_sha256'],compare['differences_sha256']), ('ready',COUNT,formal,certificate,files['differences']['sha256']))
    access = read(files['access_check']['local'])
    check('post-comparison access_check', (access['status'],access['comparison'],access['packing_sha256']),
          ('settled','include',files['compare']['sha256']))
    audit = read(files['r7_audit']['local'])
    check('four-window audit disposition', (len(audit['windows']),audit['all_identical']), (4,method=='r7_parallel'))
    return dict(seed=seed, method=method, windows=2915, comparison=compare, access_check=access, audit=audit,
                formal_gpu=gpu_summary(files['formal_gpu']['local']), certificate_gpu=gpu_summary(files['certificate_gpu']['local']),
                gpu_audit=gpu_summary(files['audit_gpu']['local']) if 'audit_gpu' in files else None,
                certificate_result=read(files['certificate_result']['local']) if 'certificate_result' in files else None,
                formal_index_sha256=formal, certificate_index_sha256=certificate)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('seed',type=int,choices=(20261006,20261007,20261008))
    parser.add_argument('observation',type=int)
    args = parser.parse_args()
    witness = parse_delivery(args.seed,args.observation)
    record = witness['data']
    root = TASK/'records'/f'full02_delivery_{args.seed}'
    paths = expected_names(args.seed,record['method'])
    check('closed file names', set(record['artefacts']), set(paths))
    inputs = {**record['artefacts'],'delivery':dict(path=witness['path'],sha256=witness['sha256'])}
    paths['delivery'] = REMOTE/f'seed_{args.seed}'/'DELIVERY.json'
    files = {}
    for key, expected in paths.items():
        entry = inputs[key]
        if entry['path'] != str(expected) or not re.fullmatch('[a-f0-9]{64}',entry['sha256']):
            raise ValueError('unbound remote evidence name or digest ' + key)
        files[key] = dict(remote=expected,local=root/(key+expected.suffix),sha256=entry['sha256'])
    root.mkdir()
    transfer(root,files)
    if record['method'] == 'serial_fallback':
        audit = read(files['r7_audit']['local'])
        mismatch = {}
        for row in audit['windows']:
            if row['identical'] and row['receipt_identical']:
                continue
            wid = row['window_id']
            if not re.fullmatch('[a-f0-9]{64}',wid):
                raise ValueError('unbound audit window')
            for arm,directory in (('parallel','ledger'),('serial','serial_four')):
                origin = REMOTE/f'seed_{args.seed}/certificate_r7_a01'/directory
                for suffix, expected_key in (('.npz',arm+'_sha256'),('.json',arm+'_receipt_sha256')):
                    key = arm+'_'+wid+suffix
                    mismatch[key] = dict(remote=origin/(wid+suffix),local=root/'mismatch'/key,sha256=row[expected_key])
        branch = root/'mismatch'
        branch.mkdir()
        transfer(branch,mismatch)
    summary = delivered_summary(args.seed,record['method'],files)
    evidence = root/'LOCAL_DELIVERY_CHECK.json'
    with evidence.open('x',encoding='utf-8',newline='\n') as out:
        json.dump(summary,out,sort_keys=True,allow_nan=False)
        out.write('\n')
    print('FULL02_READBACK_PASS', json.dumps(dict(seed=args.seed, evidence=str(evidence), sha256=sha(evidence)),sort_keys=True),flush=True)


if __name__ == '__main__':
    main()
