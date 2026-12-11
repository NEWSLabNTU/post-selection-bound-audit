"""Relay the signed full history cache and its two receipts through the PC."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import tarfile
import time


task = Path(__file__).resolve().parents[1]
t5 = task.parent
directory = task / 'records/s05_full_01'
log_dir = t5 / 'cl131_post_seed2_tools/phase_b/ssh_log'
source_root = '/home/thsxw/cl788/full01_20261130_s05/full'
target_root = '/tmp3/thsxw_wf/cl788/full01_20261130_s05/full'


def sha(path):
    digest = sha256()
    with path.open('rb') as handle:
        for block in iter(lambda: handle.read(4 << 20), b''):
            digest.update(block)
    return digest.hexdigest()


def insist(label, actual, expected):
    print(f'{label} observed={actual} expected={expected}', flush=True)
    if actual != expected:
        raise ValueError(label)


def terminal(number, op):
    here = log_dir / f'{number:04d}_10.4.42.241'
    meta = json.loads((here/'meta.json').read_bytes())
    raw = here/'stdout.txt'
    insist(f'{op} wrapper stdout SHA-256', sha(raw), meta['stdout_sha256'])
    row, = [json.loads(line.split(' ', 1)[1]) for line in raw.read_text(encoding='utf-8').splitlines() if line.startswith('CL788_STEP_END ')]
    insist('terminal step and status', (row['step'], row['host'], row['scope'], row['rc'], meta['rc']), (op, 241, 'full', 0, 0))
    return row


def scp(source, target, host):
    options = ['scp.exe','-q','-B','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15',
               '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4']
    if host == 142:
        options.extend(['-o', f'UserKnownHostsFile={t5 / "cl471_wayformer_training/remote/known_hosts_142"}'])
    started = time.monotonic()
    print(f'CL788_RELAY_START {source} -> {target}', flush=True)
    subprocess.run(options + [str(source), str(target)], check=True)
    print(f'CL788_RELAY_END seconds={time.monotonic()-started:.3f} {source} -> {target}', flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('cache_log', type=int)
    parser.add_argument('transfer_log', type=int)
    args = parser.parse_args()
    build = terminal(args.cache_log, 'cache')
    sent = terminal(args.transfer_log, 'transfer')
    insist('241 build receipt scope', (build['receipt_body']['status'], build['receipt_body']['windows']), ('pass',2915))
    insist('archive INDEX SHA-256', sent['receipt_body']['cache_sha256'], build['receipt_body']['cache_sha256'])
    insist('archive member count', sent['receipt_body']['members'], 2916)
    end = json.loads((task/'records/rehearsal_r4_exec_01/full_access_log_end.json').read_bytes())
    insist('closing build log scope and status', (end['scope'],end['phase'],end['ok']), ('full','end',True))
    insist('closing build log binds actual receipt SHA-256', build['receipt']['sha256'] in end['entry'], True)

    files = [
        ('history_cache.tar','history_cache.tar',sent['receipt_body']['archive_sha256']),
        ('history_cache.receipt.json','history_cache.receipt.json',sent['receipt']['sha256']),
        ('cache.receipt.json','cache_build_241.receipt.json',build['receipt']['sha256']),
    ]
    for _, name, _ in files:
        insist(f'{name} local target absent', (directory/name).exists(), False)
    free = shutil.disk_usage(directory).free
    print(f'PC available bytes observed={free} required_at_least={sent["archive_logical_bytes"]}', flush=True)
    if free < sent['archive_logical_bytes']:
        raise ValueError('full archive does not fit on the relay drive')
    for remote_name, local_name, expected in files:
        path = directory / local_name
        scp(f'thsxw@10.4.42.241:{source_root}/{remote_name}', path, 241)
        insist(f'{local_name} SHA-256', sha(path), expected)
    archive = directory/'history_cache.tar'
    insist('archive logical bytes', archive.stat().st_size, sent['archive_logical_bytes'])
    with tarfile.open(archive, 'r:') as stream:
        members = stream.getmembers()
        names = {m.name for m in members}
        insist('archive distinct members', (len(members), len(names)), (2916,2916))
        insist('archive history-only member types', all(m.isfile() and '/' not in m.name and (m.name == 'INDEX.json' or m.name.endswith('.npz')) for m in members), True)
    for _, local_name, _ in files:
        scp(directory / local_name, f'thsxw@10.2.15.142:{target_root}/{local_name}', 142)
    print('CL788_RELAY_COMPLETE', json.dumps(dict(cache_sha256=sent['receipt_body']['cache_sha256'],
          archive_sha256=sent['receipt_body']['archive_sha256'], bytes=sent['archive_logical_bytes'],
          transfer_sha256=sent['receipt']['sha256'], build_sha256=build['receipt']['sha256']), sort_keys=True))


if __name__ == '__main__':
    main()
