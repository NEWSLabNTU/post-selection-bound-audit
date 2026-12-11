"""Resume the byte-identical archive in a new PC directory while preserving the first transfer."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import tarfile
import time

from relay_full_s05 import directory as original, insist, log_dir, scp, sha, source_root, target_root, terminal


records = Path(__file__).resolve().parent
retry = records/'s05_full_relay_resume_03'
archive = retry/'history_cache.tar'
prefix_bytes = 3594942464
archive_bytes = 4564572160
archive_sha = '5f84d423b47fcf78354fec103494bbc4a18dc114035d66f04941a6e4bb26a18d'


def copy_prefix():
    retry.mkdir()
    checksum = sha256()
    remaining = prefix_bytes
    with (records/'s05_full_relay_resume_02/history_cache.tar').open('rb') as source, archive.open('xb') as target:
        while remaining:
            block = source.read(min(4 << 20, remaining))
            if not block:
                raise ValueError('local transfer does not contain the admitted prefix')
            target.write(block)
            checksum.update(block)
            remaining -= len(block)
        target.flush()
        os.fsync(target.fileno())
    print('CL788_LOCAL_PREFIX', json.dumps(dict(bytes=prefix_bytes, sha256=checksum.hexdigest()), sort_keys=True))


def resume(number):
    here = log_dir/f'{number:04d}_10.4.42.241'
    meta = json.loads((here/'meta.json').read_bytes())
    raw = here/'stdout.txt'
    insist('241 prefix probe rc',meta['rc'],0)
    insist('241 prefix output SHA-256', sha(raw),meta['stdout_sha256'])
    row, = [json.loads(line.split(' ',1)[1]) for line in raw.read_text(encoding='utf-8').splitlines() if line.startswith('CL788_RELAY_PREFIX ')]
    insist('resume offset', (archive.stat().st_size,row['bytes']), (prefix_bytes,prefix_bytes))
    insist('exact prefix SHA-256',sha(archive),row['sha256'])
    batch = retry/'resume.sftp'
    with batch.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(f'reget {source_root}/history_cache.tar "{archive.as_posix()}"\nbye\n')
    started = time.monotonic()
    print(f'CL788_RELAY_RESUME_START offset={prefix_bytes} archive={archive}',flush=True)
    subprocess.run(['sftp.exe','-q','-C','-b',str(batch),'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
                    '-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4',
                    'thsxw@10.4.42.241'],check=True)
    insist('retrieved archive bytes',archive.stat().st_size,archive_bytes)
    insist('retrieved archive SHA-256',sha(archive),archive_sha)
    print(f'CL788_RELAY_RESUME_VERIFIED received={archive_bytes-prefix_bytes} seconds={time.monotonic()-started:.3f}',flush=True)


def upload():
    build = terminal(3346,'cache')
    sent = terminal(3401,'transfer')
    insist('ready relay archive size',archive.stat().st_size,sent['archive_logical_bytes'])
    insist('ready relay archive immutable SHA-256',sha(archive),sent['receipt_body']['archive_sha256'])
    with tarfile.open(archive,'r:') as stream:
        members = stream.getmembers()
        names = {m.name for m in members}
        insist('registered history-only archive', (len(members),len(names),all(m.isfile() and '/' not in m.name and
               (m.name=='INDEX.json' or m.name.endswith('.npz')) for m in members)), (2916,2916,True))
    for remote_name, local_name, expected in (
        ('history_cache.receipt.json','history_cache.receipt.json',sent['receipt']['sha256']),
        ('cache.receipt.json','cache_build_241.receipt.json',build['receipt']['sha256']),
    ):
        path = original/local_name
        insist('local receipt target absent',path.exists(),False)
        scp(f'thsxw@10.4.42.241:{source_root}/{remote_name}',path,241)
        insist('receipt SHA-256 '+local_name,sha(path),expected)
    from relay_full_s05 import t5
    hosts = t5/'cl471_wayformer_training/remote/known_hosts_142'
    target = f'thsxw@10.2.15.142:{target_root}/{archive.name}'
    begin = time.monotonic()
    print(f'CL788_RELAY_UPLOAD_START compressed_SSH {archive} -> {target}',flush=True)
    subprocess.run(['scp.exe','-q','-B','-C','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15',
                    '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4',
                    f'UserKnownHostsFile={hosts}',str(archive),target],check=True)
    print(f'CL788_RELAY_UPLOAD_END seconds={time.monotonic()-begin:.3f} bytes={archive_bytes}',flush=True)
    for path in (original/'history_cache.receipt.json',original/'cache_build_241.receipt.json'):
        scp(path,f'thsxw@10.2.15.142:{target_root}/{path.name}',142)
    print('CL788_RELAY_COMPLETE', json.dumps(dict(cache_sha256=sent['receipt_body']['cache_sha256'],
          archive_sha256=archive_sha, bytes=archive_bytes, transfer_sha256=sent['receipt']['sha256'],
          build_sha256=build['receipt']['sha256']),sort_keys=True))


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    cli.add_argument('step', choices=('copy-prefix','resume','upload'))
    cli.add_argument('--prefix-log',type=int)
    args = cli.parse_args()
    if args.step=='copy-prefix':
        copy_prefix()
    elif args.step=='resume':
        resume(args.prefix_log)
    else:
        upload()
