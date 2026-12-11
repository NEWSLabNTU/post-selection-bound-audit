"""Copy only the frozen CL799 train-cache archive between its two new roots."""

from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[2]
RECORDS = HERE / 'records'
SRC = '/home/thsxw/cl799_train_cache_20261130_01/CACHE_TRAIN.tar.gz'
DST = '/home/thsxw/cl417_exposure/cl799_train_20261130_01/incoming.CACHE_TRAIN.tar.gz'
HOST243, HOST241 = '10.4.42.243', '10.4.42.241'


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')


def receive_slot(number):
    raw_root = T5 / 'cl131_post_seed2_tools/phase_b/ssh_log' / f'{number:04d}_{HOST241}'
    meta = json.loads((raw_root / 'meta.json').read_bytes())
    stdout = (raw_root / 'stdout.txt').read_bytes()
    request = (HERE / 'read_241_cache_transfer_slot.sh').read_bytes()
    require(meta['n'] == number and meta['host'] == HOST241 and meta['rc'] == 0 and
            meta['stdout_sha256'] == sha(stdout) and meta['request_sha256'] == sha(request),
            'transfer-slot receipt differs')
    data, = [json.loads(line.split(' ', 1)[1]) for line in stdout.decode().splitlines()
             if line.startswith('CL799_TRANSFER_SLOT ')]
    return data


def main(slot_number):
    slot = receive_slot(slot_number)
    contract = json.loads((RECORDS / '08_ledger_request_pins.json').read_bytes())
    raw_cache = (RECORDS / 'cache.pass.json').read_bytes()
    cache = json.loads(raw_cache)
    require(contract['cache_archive_from'] == SRC and contract['cache_archive_to'] == DST and
            contract['cache_receipt_sha256'] == sha(raw_cache) and contract['archive_sha256'] == cache['archive_sha256'] and
            cache['status'] == 'P3_PASS' and slot['target'] == DST and slot['exists'] is False and
            slot['available_bytes'] > cache['archive_bytes'], 'archive or reserved transfer slot differs')
    scp = shutil.which('scp.exe')
    require(scp is not None, 'Windows OpenSSH SCP is missing')
    stdout = RECORDS / 'cache_archive_transfer.stdout.txt'
    stderr = RECORDS / 'cache_archive_transfer.stderr.txt'
    receipt = RECORDS / 'cache_archive_transfer.meta.json'
    require(not any(p.exists() or p.is_symlink() for p in (stdout, stderr, receipt)), 'archive transfer already has evidence')
    argv = [scp, '-3', '-B', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes',
            '-o', 'ConnectTimeout=20', '-o', 'ServerAliveInterval=15', '-o', 'ServerAliveCountMax=4',
            f'thsxw@{HOST243}:{SRC}', f'thsxw@{HOST241}:{DST}']
    start = now()
    with stdout.open('xb') as out, stderr.open('xb') as err:
        proc = subprocess.run(argv, stdout=out, stderr=err, check=False)
    data = dict(argv=argv, rc=proc.returncode, start_taipei=start, end_taipei=now(), slot_receipt=slot_number,
                archive_sha256=cache['archive_sha256'], archive_bytes=cache['archive_bytes'])
    with receipt.open('x', encoding='utf-8') as out:
        json.dump(data, out, sort_keys=True, indent=2)
        out.write('\n')
    print('CACHE_ARCHIVE_TRANSFER', json.dumps(data, sort_keys=True), flush=True)
    if proc.returncode:
        print(stderr.read_text(encoding='utf-8', errors='replace')[-4000:], file=sys.stderr, flush=True)
    return proc.returncode


if __name__ == '__main__':
    sys.exit(main(int(sys.argv[1])))
