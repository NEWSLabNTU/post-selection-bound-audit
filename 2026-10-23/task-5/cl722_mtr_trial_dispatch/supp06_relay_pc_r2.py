"""Resume exact 243 nuPlan products on 142 and pace streams against Wayformer timing."""

import argparse
import concurrent.futures
import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path

from relay_transfer_r3 import ORIGINAL_142, verify_source_pin
from supp04_relay_subset import ssh


HERE = Path(__file__).resolve().parent
OUT = HERE / 'records/supp06_20261129'
ROOT = '/tmp3/thsxw_cl722_supp06_20261129'
FILE_NAMES = ('0.h5', 'file_list.pkl', 'record_digests.jsonl')
CHUNK = 128 * 2**20
LIMIT = 16 * 2**20
FLOOR = 1 * 2**20
BATCH1_ROOT = '/mnt/disk1/thsxw/cl722_supp04_20261129'
NUPLAN_ROOT = '/mnt/disk1/thsxw/cl722_supp06_20261129'


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def unpack(output):
    rows = [line for line in output.decode().splitlines() if line.startswith('SUPP06_RELAY_142 ')]
    if len(rows) != 1:
        raise ValueError('142 returned an ambiguous controller response')
    return json.loads(rows[0].partition(' ')[2])


def remote_142(mode, batch, data):
    args = ['/usr/bin/python3', '-I', '-S', '-B', ROOT + '/supp06_relay_142.py', mode, batch,
            json.dumps(data, separators=(',', ':'))]
    return ssh('142', 'nice -n 19 ionice -c3 ' + shlex.join(args))


def control(mode, batch, data, limit=40):
    result = subprocess.run(remote_142(mode, batch, data), capture_output=True, timeout=limit)
    if result.returncode:
        raise RuntimeError(f'142 {mode} refusal: {result.stderr.decode(errors="replace")}')
    return unpack(result.stdout)


def source_meta(batch):
    if batch.endswith('0001'):
        code = shlex.quote('import os,sys,json; f=sys.argv[1]; v=json.load(open(f+"/repack_result.json")); print(json.dumps({"facts":v,"proof_bytes":os.stat(f+"/record_digests.jsonl").st_size}))')
        proc = subprocess.run(ssh('243', f'/usr/bin/python3 -I -S -B -c {code} {BATCH1_ROOT}'),
                              capture_output=True, check=True, timeout=40)
        info = json.loads(proc.stdout)
        result = info['facts']
        files = result['files']['lzf768']
        if (result['records'], files['0.h5']['bytes'], files['0.h5']['sha256'], files['file_list.pkl']['sha256'],
            result['digest_manifest_sha256']) != (15772, 6797268088,
              '3874c13827319f108585c01730798f436cb57985bf1d8d0015377f91f75334b6',
              '9947dcbda1a44e3675345f0a8925d490a241664dace758979e68815c097f6fe7',
              '4275f4f266e96276511305e6ad8da4a293b86d1c7273590aed9d0e65ccb090a3'):
            raise ValueError('Batch 0001 differs from its Supplement 04 receipt')
        files['record_digests.jsonl'] = {'bytes': info['proof_bytes'], 'sha256': result['digest_manifest_sha256']}
        paths = {name: f'{BATCH1_ROOT}/lzf768/{name}' for name in FILE_NAMES}
        paths['record_digests.jsonl'] = f'{BATCH1_ROOT}/record_digests.jsonl'
        return files, paths
    root = f'{NUPLAN_ROOT}/products/{batch}'
    query = ('import sys,pathlib; p=pathlib.Path(sys.argv[1]); t=pathlib.Path(sys.argv[2]); '
             'pid=(t/"build.pid").read_text().strip(); running=pathlib.Path("/proc")/pid; '
             'print(p.read_text() if p.is_file() else "WAIT" if running.is_dir() else "BUILD_ABSENT")')
    command = f'/usr/bin/python3 -I -S -B -c {shlex.quote(query)} {root}/complete.json {NUPLAN_ROOT}'
    proc = subprocess.run(ssh('243', command), capture_output=True, check=True, timeout=40)
    if proc.stdout.strip() == b'WAIT':
        return None
    if proc.stdout.strip() == b'BUILD_ABSENT':
        raise ValueError('243 build process absent before certification of ' + batch)
    binding = json.loads(proc.stdout)
    if binding['scope_sha256'] != '12070f48c2f491a09eca143988b9e982b89838c9b5dd3839a78854098158f036' or binding['label'] != batch:
        raise ValueError('243 completed training batch has the wrong binding')
    return binding['pack']['files'], {name: f'{root}/lzf/{name}' for name in FILE_NAMES}


def pipe(batch, src, name, offset, nbytes, cap):
    # Idle-class source reads can take several minutes under disk contention.
    timeout = int(nbytes / cap + 300)
    sender = (f'timeout {timeout}s nice -n 19 ionice -c3 dd if={shlex.quote(src)} bs=1048576 '
              f'skip={offset} count={nbytes} iflag=skip_bytes,count_bytes,fullblock status=none')
    spec = {'name': name, 'offset': offset, 'bytes': nbytes, 'cap': cap}
    with subprocess.Popen(ssh('243', sender), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as source:
        with subprocess.Popen(remote_142('chunk', batch, spec), stdin=source.stdout, stdout=subprocess.PIPE, stderr=subprocess.PIPE) as dest:
            source.stdout.close()
            try:
                output, error = dest.communicate(timeout=timeout + 25)
                exit_code = source.wait(timeout=10)
            except subprocess.TimeoutExpired:
                dest.terminate()
                source.terminate()
                raise
            if dest.returncode or exit_code:
                raise RuntimeError(f'Stream stopped for {batch}/{name}@{offset} '
                                   f'(sender rc={exit_code}, receiver rc={dest.returncode}): '
                                   f'{error.decode(errors="replace")} {source.stderr.read().decode(errors="replace")}')
    receipt = unpack(output)
    if any(receipt[key] != value for key, value in spec.items()):
        raise ValueError('Chunk receiver receipt differs from the sender range')
    return receipt


def event(log, label, **data):
    value = {'event': label, 'clock': time.time(), **data}
    line = json.dumps(value, sort_keys=True)
    log.write(line + '\n')
    log.flush()
    os.fsync(log.fileno())
    print('SUPP06_RELAY', line, flush=True)


def transfer(batch, files, sources, log):
    before = control('open', batch, files)
    event(log, 'open', batch=batch, evidence=before)
    if before['already_complete']:
        return
    existing = set(before['present_chunks'])
    pending = [(name, start, min(CHUNK, files[name]['bytes'] - start)) for name in FILE_NAMES
               for start in range(0, files[name]['bytes'], CHUNK) if f'{name}.{start}.json' not in existing]
    baseline = before['baseline']['batch_s']['median']
    cap = LIMIT
    began = time.monotonic()
    written = 0
    for wave_start in range(0, len(pending), 4):
        wave = pending[wave_start:wave_start + 4]
        mark = control('mark', batch, {})
        sent_at = time.monotonic()
        with concurrent.futures.ThreadPoolExecutor(max_workers=len(wave)) as pool:
            requests = [pool.submit(pipe, batch, sources[name], name, first, amount, cap // len(wave))
                        for name, first, amount in wave]
            receipts = [request.result() for request in requests]
        seconds = time.monotonic() - sent_at
        written += sum(r['bytes'] for r in receipts)
        reading = control('during', batch, mark)
        event(log, 'wave', batch=batch, bytes=sum(r['bytes'] for r in receipts), seconds=seconds,
              aggregate_cap=cap, baseline=before['baseline'], during=reading, chunks=receipts)
        if reading['steps'] and reading['batch_s']['median'] > 1.10 * baseline:
            if cap == FLOOR:
                raise ValueError('Wayformer exceeds the 10% guard at the minimum transfer rate')
            new_cap = max(FLOOR, int(cap * .75))
            event(log, 'rate_lowered', batch=batch, old=cap, new=new_cap, rate_change_percent=
                  100 * (reading['batch_s']['median'] / baseline - 1))
            cap = new_cap
    transfer_s = time.monotonic() - began
    cap_verify = min(cap, 12 * 2**20)
    result = control('verify', batch, {'cap': cap_verify}, limit=int(sum(r['bytes'] for r in files.values()) / cap_verify + 180))
    if result['files'] != files:
        raise ValueError('142 final verified bytes and SHAs differ')
    event(log, 'complete', batch=batch, new_bytes=written, transfer_seconds=transfer_s,
          end_to_end_s=time.monotonic() - began, evidence=result)


def stage():
    raw = (HERE / 'supp06_relay_142.py').read_bytes()
    if b'\r' in raw or not raw.endswith(b'\n') or b'SUPP06_RELAY_RECEIVER' in raw:
        raise ValueError('Invalid embedded receiver source')
    request = OUT / 'relay_stage_142.sh'
    body = f'''set -euo pipefail
nvidia-smi -L
date -Ins
umask 077
test ! -e {ROOT}
mkdir -m 700 {ROOT}
cd {ROOT}
set -C
cat > supp06_relay_142.py <<'SUPP06_RELAY_RECEIVER'
'''.encode() + raw + f'''SUPP06_RELAY_RECEIVER
printf '%s  %s\\n' {digest(raw)} supp06_relay_142.py | sha256sum -c -
date -Ins
'''.encode()
    with request.open('xb') as f:
        f.write(body)
    print('SUPP06_RECEIVER_REQUEST_SHA', digest(body), request)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--stage', action='store_true')
    p.add_argument('--first', type=int, default=1)
    p.add_argument('--last', type=int, default=1)
    args = p.parse_args()
    if args.stage:
        stage()
        return
    if not 1 <= args.first <= args.last <= 20:
        raise ValueError('Relay batch range differs from the dispatch')
    verify_source_pin()
    if digest(ORIGINAL_142.read_bytes()) != 'c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e':
        raise ValueError('142 host key file differs')
    if sys.platform != 'win32':
        raise ValueError('Expected the approved Windows PC relay host')
    import msvcrt
    with (OUT / 'relay_runner.lock').open('ab') as lock, (OUT / 'relay_events.jsonl').open('a', encoding='utf-8') as log:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        for n in range(args.first, args.last + 1):
            label = f'train-s02-batch-{n:04d}'
            while (available := source_meta(label)) is None:
                time.sleep(55)
            transfer(label, *available, log)
            if n != args.last:
                time.sleep(120)


if __name__ == '__main__':
    main()
