"""Read bounded gzip ranges of the same signed CL788 archive through SSH."""
import argparse
from hashlib import sha256
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import time
import zlib

from relay_full_s05 import directory as original, insist, scp, sha, source_root, target_root, terminal, t5


HERE = Path(__file__).resolve().parent
RUN = HERE/'s05_full_relay_gzip_01'
ARCHIVE = RUN/'history_cache.tar'
PREFIX = 3494150144
BYTES = 4564572160
SHA = '5f84d423b47fcf78354fec103494bbc4a18dc114035d66f04941a6e4bb26a18d'
PREFIX_SHA = '338c8ff505e5f54df25833229abde4a213077a9dedc6a491d70e1fca2d75eebf'
SAMPLE = 32 << 20


def read_range(destination, label, offset, count):
    if not PREFIX <= offset < offset + count <= BYTES:
        raise ValueError('requested bytes are outside the signed archive tail')
    command = RUN/(label+'.sh')
    script = f'''set -euo pipefail
nvidia-smi -L >&2
p='{source_root}/history_cache.tar'
test "$(stat -c %s -- "$p")" = '{BYTES}'
dd if="$p" bs=1M iflag=skip_bytes,count_bytes skip={offset} count={count} status=none | gzip -1 -c
'''
    with command.open('xb') as request:
        request.write(script.encode())
    start = time.monotonic()
    print(f'CL788_GZIP_START offset={offset} bytes={count} command_sha256={sha(command)}',flush=True)
    options = ['ssh.exe','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15',
               '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4','thsxw@10.4.42.241',
               'bash --noprofile --norc -s']
    decoder = zlib.decompressobj(31)
    coded, decoded = 0, 0
    checksum = sha256()
    with command.open('rb') as request, (RUN/(label+'.stderr.txt')).open('xb') as errors:
        with subprocess.Popen(options, stdin=request, stdout=subprocess.PIPE, stderr=errors) as proc:
            for chunk in iter(lambda: proc.stdout.read1(64 << 10), b''):
                coded += len(chunk)
                data = decoder.decompress(chunk)
                if decoded + len(data) > count or decoder.unused_data:
                    raise ValueError('gzip response exceeded the requested range')
                decoded += len(data)
                checksum.update(data)
                destination.write(data)
            rc = proc.wait()
    insist(label+' stream receipt', (rc, decoder.eof, decoded), (0, True, count))
    print(f'CL788_GZIP_END label={label} seconds={time.monotonic()-start:.3f} compressed_bytes={coded} '
          f'logical_bytes={decoded} sha256={checksum.hexdigest()}',flush=True)


def probe():
    RUN.mkdir()
    with (RUN/'first_range.bin').open('xb') as output:
        read_range(output,'sample',PREFIX,SAMPLE)


def complete():
    checksum = sha256()
    remaining = PREFIX
    with (original/'history_cache.tar').open('rb') as source, ARCHIVE.open('xb') as output:
        while remaining:
            data = source.read(min(remaining, 4 << 20))
            if not data:
                raise ValueError('old transfer ended inside the verified prefix')
            output.write(data)
            checksum.update(data)
            remaining -= len(data)
        insist('reused prefix digest',checksum.hexdigest(),PREFIX_SHA)
        sample = RUN/'first_range.bin'
        insist('sample length',sample.stat().st_size,SAMPLE)
        with sample.open('rb') as data:
            shutil.copyfileobj(data,output,4 << 20)
        read_range(output,'remaining',PREFIX+SAMPLE,BYTES-PREFIX-SAMPLE)
        output.flush()
        os.fsync(output.fileno())
    insist('complete archive byte count',ARCHIVE.stat().st_size,BYTES)
    insist('complete archive SHA-256',sha(ARCHIVE),SHA)
    print('CL788_GZIP_ARCHIVE_VERIFIED',flush=True)


def upload():
    built = terminal(3346,'cache')
    sent = terminal(3401,'transfer')
    insist('ready archive SHA-256',sha(ARCHIVE),sent['receipt_body']['archive_sha256'])
    with tarfile.open(ARCHIVE,'r:') as stream:
        members = stream.getmembers()
        names = {m.name for m in members}
        insist('history archive members', (len(members),len(names),all(m.isfile() and '/' not in m.name and
               (m.name=='INDEX.json' or m.name.endswith('.npz')) for m in members)), (2916,2916,True))
    for name, out, expected in (
        ('history_cache.receipt.json','history_cache.receipt.json',sent['receipt']['sha256']),
        ('cache.receipt.json','cache_build_241.receipt.json',built['receipt']['sha256']),
    ):
        path = original/out
        insist('fresh receipt destination',path.exists(),False)
        scp(f'thsxw@10.4.42.241:{source_root}/{name}',path,241)
        insist('receipt hash '+out,sha(path),expected)
    target = f'thsxw@10.2.15.142:{target_root}/{ARCHIVE.name}'
    hostkey = t5/'cl471_wayformer_training/remote/known_hosts_142'
    started = time.monotonic()
    print(f'CL788_RELAY_UPLOAD_START {ARCHIVE} -> {target}',flush=True)
    subprocess.run(['scp.exe','-q','-B','-C','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=15',
                    '-o','ServerAliveInterval=15','-o','ServerAliveCountMax=4',f'UserKnownHostsFile={hostkey}',
                    str(ARCHIVE),target],check=True)
    print(f'CL788_RELAY_UPLOAD_END seconds={time.monotonic()-started:.3f} bytes={BYTES}',flush=True)
    for name in ('history_cache.receipt.json','cache_build_241.receipt.json'):
        scp(original/name,f'thsxw@10.2.15.142:{target_root}/{name}',142)
    print(f'CL788_RELAY_COMPLETE archive_sha256={SHA} transfer_sha256={sent["receipt"]["sha256"]} '
          f'build_sha256={built["receipt"]["sha256"]}',flush=True)


if __name__ == '__main__':
    cli = argparse.ArgumentParser()
    tasks = {'probe':probe,'complete':complete,'upload':upload}
    cli.add_argument('operation',choices=tasks)
    tasks[cli.parse_args().operation]()
