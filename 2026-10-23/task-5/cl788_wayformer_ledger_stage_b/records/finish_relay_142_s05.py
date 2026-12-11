"""Send the verified archive and receipts using the fingerprint of any remote prefix."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import time

from relay_full_s05 import directory, insist, sha, target_root, terminal, t5


def prefix_hash(path, length):
    digest = sha256()
    with path.open('rb') as stream:
        while length:
            block = stream.read(min(length, 4 << 20))
            if not block:
                raise ValueError('local file ended inside its expected prefix')
            digest.update(block)
            length -= len(block)
    return digest.hexdigest()


def observed_destination(number):
    folder = t5/'cl471_wayformer_training/remote/ssh142_log'/f'{number:04d}_10.2.15.142'
    metadata = json.loads((folder/'meta.json').read_bytes())
    insist('142 destination probe rc', metadata['rc'], 0)
    stdout = folder/'stdout.txt'
    insist('142 destination probe transcript digest', sha(stdout), metadata['stdout_sha256'])
    tag = 'CL788_DESTINATION_RELAY '
    result, = [json.loads(line[len(tag):]) for line in stdout.read_text(encoding='utf-8').splitlines() if line.startswith(tag)]
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('probe_log', type=int)
    args = parser.parse_args()
    observed = observed_destination(args.probe_log)
    built = terminal(3346, 'cache')
    sent = terminal(3401, 'transfer')
    archive = directory.parent/'s05_full_relay_resume_03/history_cache.tar'
    items = (
        (archive, sent['receipt_body']['archive_sha256']),
        (directory/'history_cache.receipt.json', sent['receipt']['sha256']),
        (directory/'cache_build_241.receipt.json', built['receipt']['sha256']),
    )
    commands = []
    for path, expected in items:
        insist('local verified identity '+path.name, sha(path), expected)
        remote = observed[path.name]
        logical_size = path.stat().st_size
        if not 0 <= remote['size'] <= logical_size:
            raise ValueError(f'remote size is outside its registered file: {path.name}')
        if remote['present']:
            insist('received prefix identity '+path.name, prefix_hash(path, remote['size']), remote['sha256'])
            if remote['size'] == logical_size:
                continue
        operation = 'reput' if remote['present'] else 'put'
        commands.append(f'{operation} "{path.as_posix()}" "{target_root}/{path.name}"\n')
    if commands:
        request = directory/f'upload_142_probe_{args.probe_log}.sftp'
        with request.open('x', encoding='utf-8', newline='\n') as stream:
            stream.writelines(commands)
            stream.write('bye\n')
        print(f'CL788_RELAY_142_BATCH {request} sha256={sha(request)} files={len(commands)}', flush=True)
        trust = t5/'cl471_wayformer_training/remote/known_hosts_142'
        start = time.monotonic()
        subprocess.run(['sftp.exe','-q','-C','-b',str(request),'-o','BatchMode=yes','-o','StrictHostKeyChecking=yes',
                        '-o','ConnectTimeout=15','-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4',
                        '-o',f'UserKnownHostsFile={trust}','thsxw@10.2.15.142'], check=True)
        print(f'CL788_RELAY_142_BATCH_DONE seconds={time.monotonic()-start:.3f}', flush=True)
    print('CL788_RELAY_COMPLETE', json.dumps(dict(archive_sha256=items[0][1],
          archive_logical_bytes=archive.stat().st_size, transfer_sha256=items[1][1],
          build_sha256=items[2][1]), sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
